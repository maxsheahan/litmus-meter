// Every /api route goes through handle(). The passcode route is the only one
// reachable without a session cookie; every other path, including unknown
// ones, is refused with 401 before any route code runs.

import { checkPasscode, hasValidSession, issueSessionCookie, issueSessionToken, isValidToken, readBearer } from "./auth.ts";
import { DEEPGRAM_TOKEN_TTL_SECONDS, grantDeepgramToken, type DeepgramToken } from "./deepgram.ts";
import { anthropicCostUsd, deepgramCostUsd, DEEPGRAM_USD_PER_MIN, SPEND_CAP_USD, SPEND_WARN_USD } from "./prices.ts";
import { acceptCorrection, buildRequest, parseBrief, parseContext, MAX_SENTENCE_CHARS, realAnthropic, SCORER_MODEL, validateToolOutput, type CallAnthropic } from "./score.ts";
import { buildReviewRequest } from "./review.ts";
import { buildReadingsRequest, parseReadings } from "./readings.ts";
import { assessmentProblem, buildAssessmentRequest, parseAssessLines, WHY_PARTS } from "./assessment.ts";
import { ledgerFor, spendState, type SpendLedger, type SpendStore } from "./spend.ts";
import { isLocalHost, stubAnthropic } from "./stub.ts";
import { validateMarks } from "./marks.ts";
import { parseAppeal, validateDevices } from "./labels.ts";
import { buildVerdictRequest, parseLines, parseTranscript, summarize, verdictInput, whyQuotesALine } from "./synopsis.ts";
import { computeVerdict, parseVerdict, type NamedFallacy, type Verdict } from "./verdict.ts";

export interface Env {
  METER_KV: SpendStore;
  DEEPGRAM_API_KEY?: string;
  ANTHROPIC_API_KEY?: string;
  METER_PASSCODE?: string;
  STUB_MODE?: string;
}

export interface Deps {
  now: () => number;
  waitUntil: (p: Promise<unknown>) => void;
  ledger: SpendLedger;
  anthropic: CallAnthropic;
  deepgramToken: () => Promise<DeepgramToken>;
  log: (event: Record<string, unknown>) => void;
}

// The most audio seconds one listen tick may report. The client ticks every
// 10 s; this bounds what a buggy or hostile client can claim in one call.
export const MAX_TICK_SECONDS = 60;

export const BUDGET_MESSAGE = "Meter budget reached";

function json(body: unknown, status = 200, headers: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store", ...headers },
  });
}

async function readJson(request: Request): Promise<Record<string, unknown> | null> {
  try {
    const body = await request.json();
    return body && typeof body === "object" ? (body as Record<string, unknown>) : null;
  } catch {
    return null;
  }
}

export function defaultDeps(env: Env, request: Request, waitUntil: (p: Promise<unknown>) => void): Deps {
  const stub = env.STUB_MODE === "1";
  return {
    now: () => Date.now(),
    waitUntil,
    ledger: ledgerFor(env.METER_KV),
    anthropic: stub ? stubAnthropic() : realAnthropic(env.ANTHROPIC_API_KEY ?? ""),
    deepgramToken: stub
      ? async () => ({ access_token: "stub", expires_in: DEEPGRAM_TOKEN_TTL_SECONDS })
      : () => grantDeepgramToken(env.DEEPGRAM_API_KEY ?? ""),
    log: (e) => console.log(JSON.stringify(e)),
  };
}

// The card inside Claude calls these routes from Claude's own origin. "*" never
// allows cookies, so another site still cannot use a signed-in browser's session.
const CORS = { "access-control-allow-origin": "*" };
const PREFLIGHT = {
  ...CORS,
  "access-control-allow-methods": "GET, POST",
  "access-control-allow-headers": "authorization, content-type",
  "access-control-max-age": "86400",
};

export async function handle(request: Request, env: Env, deps: Deps): Promise<Response> {
  if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: PREFLIGHT });
  const res = await route(request, env, deps);
  for (const [k, v] of Object.entries(CORS)) res.headers.set(k, v);
  return res;
}

async function route(request: Request, env: Env, deps: Deps): Promise<Response> {
  const url = new URL(request.url);
  const path = url.pathname.replace(/\/+$/, "");
  const stub = env.STUB_MODE === "1";

  // Stub mode on a real host would serve fake scores as if they were real.
  if (stub && !isLocalHost(url)) return json({ error: "STUB_MODE is refused off localhost" }, 503);

  try {
    if (path === "/api/login") {
      if (request.method !== "POST") return json({ error: "method not allowed" }, 405);
      const body = await readJson(request);
      if (!checkPasscode(body?.passcode, env.METER_PASSCODE)) {
        return json({ error: "Wrong passcode" }, 401);
      }
      // Only the card asks for the token itself; the page keeps its HttpOnly cookie.
      if (body?.want === "token") return json({ ok: true, token: await issueSessionToken(env.METER_PASSCODE!, deps.now()) });
      const cookie = await issueSessionCookie(env.METER_PASSCODE!, deps.now(), url.protocol === "https:");
      return json({ ok: true }, 200, { "set-cookie": cookie });
    }

    const signedIn =
      (await hasValidSession(request.headers.get("cookie"), env.METER_PASSCODE, deps.now())) ||
      (await isValidToken(readBearer(request.headers.get("authorization")), env.METER_PASSCODE, deps.now()));
    if (!signedIn) {
      return json({ error: "Not signed in" }, 401);
    }

    if (path === "/api/session" && request.method === "GET") {
      return json({
        ok: true,
        stub,
        rates: { deepgram_usd_per_min: DEEPGRAM_USD_PER_MIN, cap_usd: SPEND_CAP_USD, warn_usd: SPEND_WARN_USD },
        ...(await deps.ledger.state()),
      });
    }

    if (path === "/api/spend" && request.method === "GET") {
      return json(await deps.ledger.state());
    }

    if (path === "/api/deepgram-token" && request.method === "POST") {
      const state = await deps.ledger.state();
      if (state.capped) return json({ error: "budget", message: BUDGET_MESSAGE, ...state }, 402);
      const token = await deps.deepgramToken();
      return json({ ...token, stub, ...state });
    }

    if (path === "/api/listen-tick" && request.method === "POST") {
      const body = await readJson(request);
      const raw = Number(body?.seconds);
      const seconds = Number.isFinite(raw) ? Math.min(Math.max(raw, 0), MAX_TICK_SECONDS) : 0;
      const cost = deepgramCostUsd(seconds);
      const before = await deps.ledger.total();
      deps.waitUntil(deps.ledger.charge(cost));
      return json({ cost_usd: cost, ...spendState(before + cost) });
    }

    if (path === "/api/score" && request.method === "POST") {
      const body = await readJson(request);
      const text = typeof body?.text === "string" ? body.text.trim() : "";
      if (text === "" || text.length > MAX_SENTENCE_CHARS) return json({ error: "text must be 1-1000 characters" }, 400);

      const before = await deps.ledger.total();
      if (before >= SPEND_CAP_USD) return json({ error: "budget", message: BUDGET_MESSAGE, ...spendState(before) }, 402);

      let response;
      try {
        response = await deps.anthropic(buildRequest(text, parseContext(body?.context), parseBrief(body?.brief)));
      } catch (err) {
        deps.log({ event: "score_call_failed", text, error: String(err) });
        return json({ error: "scorer unavailable", dropped: true }, 502);
      }
      const cost = anthropicCostUsd(response.usage);
      deps.waitUntil(deps.ledger.charge(cost));
      const after = spendState(before + cost);

      // A cut-off reply still validates (the late fields are simply missing),
      // so say so: this is how "appeal" went missing unnoticed on 2026-10-07.
      if (response.stop_reason === "max_tokens") deps.log({ event: "score_truncated", text, output_tokens: response.usage?.output_tokens ?? null });
      const valid = validateToolOutput(response);
      if (!valid) {
        deps.log({ event: "malformed_score_dropped", text, output: response.content ?? null });
        return json({ error: "malformed model output", dropped: true, cost_usd: cost, ...after }, 422);
      }
      // The sentence shown is the one heard, with at most a proper-noun fix
      // that passes acceptCorrection; never a free rewrite by the model.
      const shown = acceptCorrection(text, valid.text);
      return json({
        text: shown,
        heard: text,
        claim: valid.claim,
        // Only meaningful when there was a previous line to continue.
        continues: valid.continues && parseContext(body?.context).length > 0,
        // Marks are checked against this line only; on a merge the client
        // re-checks them against the whole merged thought.
        marks: valid.claim ? validateMarks(shown, valid.marks) : [],
        marks_raw: valid.claim && Array.isArray(valid.marks) ? valid.marks.filter((m) => typeof m === "string").slice(0, 3) : [],
        devices: valid.claim ? validateDevices(shown, valid.devices) : [],
        devices_raw: valid.claim && Array.isArray(valid.devices) ? valid.devices.slice(0, 2) : [],
        appeal: valid.claim ? parseAppeal(valid.appeal) : null,
        score: valid.score,
        reason: valid.reason,
        dial: valid.dial,
        move: valid.move,
        dial_reason: valid.dial_reason,
        cost_usd: cost,
        ...after,
      });
    }

    // Candidate second look for the dial (2026-11-21): see review.ts. Not called by the page yet.
    if (path === "/api/review" && request.method === "POST") {
      const body = await readJson(request);
      const text = typeof body?.text === "string" ? body.text.trim() : "";
      const brief = parseBrief(body?.brief);
      if (text === "" || text.length > MAX_SENTENCE_CHARS || brief === "") return json({ error: "text and brief required" }, 400);
      const before = await deps.ledger.total();
      if (before >= SPEND_CAP_USD) return json({ error: "budget", message: BUDGET_MESSAGE, ...spendState(before) }, 402);
      let response;
      try {
        response = await deps.anthropic(buildReviewRequest(SCORER_MODEL, text, parseContext(body?.context), brief));
      } catch (err) {
        deps.log({ event: "review_call_failed", text, error: String(err) });
        return json({ error: "reviewer unavailable", dropped: true }, 502);
      }
      const cost = anthropicCostUsd(response.usage);
      deps.waitUntil(deps.ledger.charge(cost));
      const input = response.content?.find((c) => c.type === "tool_use")?.input as Record<string, unknown> | undefined;
      if (!input || typeof input.shrinks !== "boolean") return json({ error: "malformed model output", dropped: true, cost_usd: cost }, 422);
      return json({ shrinks: input.shrinks && input.how !== "none", how: input.how, criticism: input.criticism, cost_usd: cost, ...spendState(before + cost) });
    }

    // Candidate whole-answer assessment (2026-11-22): see assessment.ts. Proposed, not accepted; not called by the page.
    if (path === "/api/assessment" && request.method === "POST") {
      const body = await readJson(request);
      const lines = parseAssessLines(body?.lines);
      if (lines.length < 3) return json({ error: "at least three read lines required" }, 400);
      const before = await deps.ledger.total();
      if (before >= SPEND_CAP_USD) return json({ error: "budget", message: BUDGET_MESSAGE, ...spendState(before) }, 402);
      let cost = 0;
      let problem: string | null = null;
      for (let attempt = 0; attempt < 3; attempt++) {
        let response;
        try {
          response = await deps.anthropic(buildAssessmentRequest(SCORER_MODEL, parseBrief(body?.brief), lines, problem));
        } catch (err) {
          deps.log({ event: "assessment_call_failed", error: String(err) });
          return json({ error: "assessor unavailable", dropped: true, cost_usd: cost }, 502);
        }
        cost += anthropicCostUsd(response.usage);
        const input = response.content?.find((c) => c.type === "tool_use")?.input;
        problem = assessmentProblem(input, lines.map((l) => l.text));
        if (!problem) {
          deps.waitUntil(deps.ledger.charge(cost));
          const a = input as Record<string, string>;
          return json({ style_name: a.style_name, what: a.what, why: WHY_PARTS.map((k) => a[k]!.trim()).join(" "), one_line: a.one_line, attempts: attempt + 1, cost_usd: cost, ...spendState(before + cost) });
        }
      }
      deps.waitUntil(deps.ledger.charge(cost));
      return json({ error: "assessment refused", problem, dropped: true, cost_usd: cost }, 422);
    }

    // Second reading per line: see readings.ts. Called by the page beside /api/score (Max, 2026-11-30, "Yes, wire it in").
    if (path === "/api/readings" && request.method === "POST") {
      const body = await readJson(request);
      const text = typeof body?.text === "string" ? body.text.trim() : "";
      if (text === "" || text.length > MAX_SENTENCE_CHARS) return json({ error: "text required" }, 400);
      const before = await deps.ledger.total();
      if (before >= SPEND_CAP_USD) return json({ error: "budget", message: BUDGET_MESSAGE, ...spendState(before) }, 402);
      let response;
      try {
        response = await deps.anthropic(buildReadingsRequest(SCORER_MODEL, text, parseContext(body?.context), parseBrief(body?.brief)));
      } catch (err) {
        deps.log({ event: "readings_call_failed", text, error: String(err) });
        return json({ error: "reader unavailable", dropped: true }, 502);
      }
      const cost = anthropicCostUsd(response.usage);
      deps.waitUntil(deps.ledger.charge(cost));
      const readings = parseReadings(response.content?.find((c) => c.type === "tool_use")?.input);
      if (!readings) return json({ error: "malformed model output", dropped: true, cost_usd: cost }, 422);
      return json({ ...readings, cost_usd: cost, cached_tokens: response.usage?.cache_read_input_tokens ?? 0, ...spendState(before + cost) });
    }

    if (path === "/api/synopsis" && request.method === "POST") {
      const body = await readJson(request);
      const summary = summarize(parseLines(body?.lines));
      if (!summary) return json({ summary: null, verdict: null, why: null, summary_text: null });
      const transcript = parseTranscript(body?.transcript);

      const before = await deps.ledger.total();
      // Over budget the line numbers still show; the model-scored verdict is skipped.
      if (before >= SPEND_CAP_USD || transcript.length === 0) {
        return json({ summary, verdict: null, why: null, summary_text: null, budget: before >= SPEND_CAP_USD, ...spendState(before) });
      }

      let verdict: (Verdict & { fallacies: NamedFallacy[] }) | null = null;
      let why: string | null = null;
      let summaryText: string | null = null;
      let styleName: string | null = null;
      let cost = 0;
      let problem: string | null = null;
      for (let attempt = 0; attempt < 2 && !(verdict && why); attempt++) {
        let response;
        try {
          response = await deps.anthropic(buildVerdictRequest(transcript, problem, parseBrief(body?.brief)));
        } catch (err) {
          deps.log({ event: "verdict_call_failed", error: String(err) });
          break;
        }
        cost += anthropicCostUsd(response.usage);
        const parsed = parseVerdict(verdictInput(response), transcript);
        if (!parsed.ok) {
          problem = parsed.problem;
          deps.log({ event: "verdict_refused", attempt, problem, stop_reason: response.stop_reason ?? null, output_tokens: response.usage?.output_tokens ?? null });
          continue;
        }
        const rawNamed = (verdictInput(response) as { fallacies_named?: unknown } | null)?.fallacies_named;
        if (Array.isArray(rawNamed) && rawNamed.length !== parsed.value.fallacies.length) deps.log({ event: "fallacy_dropped", raw: rawNamed, kept: parsed.value.fallacies.map((f) => f.name) });
        // A good verdict from an earlier try is kept; a retry only improves the Why.
        if (!verdict) verdict = { ...computeVerdict(parsed.value.dims, parsed.value.flags), fallacies: parsed.value.fallacies };
        summaryText = summaryText ?? parsed.value.summary;
        styleName = styleName ?? parsed.value.styleName;
        if (!parsed.value.styleName) deps.log({ event: "style_name_dropped", raw: (verdictInput(response) as { style_name?: unknown } | null)?.style_name ?? null });
        if (whyQuotesALine(parsed.value.why, transcript)) why = parsed.value.why;
        else {
          problem = "why did not quote three consecutive words of the transcript";
          deps.log({ event: "why_rejected", attempt, candidate: parsed.value.why });
        }
      }
      deps.waitUntil(deps.ledger.charge(cost));
      return json({ summary, verdict, why, summary_text: summaryText, style_name: styleName, cost_usd: cost, ...spendState(before + cost) });
    }

    return json({ error: "not found" }, 404);
  } catch (err) {
    deps.log({ event: "api_error", path, error: String(err) });
    return json({ error: "server error" }, 500);
  }
}
