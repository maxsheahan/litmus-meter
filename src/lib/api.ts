// Calls to this app's own /api routes. The session cookie rides along
// automatically (same origin, HttpOnly); the card inside Claude sends a token.

import { inCard, meterOrigin } from "./host.ts";
import type { ScoreResult } from "./pipeline.ts";
import { parseDial } from "./playedDownMeter.ts";
import type { Appeal, Device } from "../../server/labels.ts";

export interface SpendFields {
  total_usd: number;
  warn: boolean;
  capped: boolean;
}

export interface SessionInfo extends SpendFields {
  stub: boolean;
  rates: { deepgram_usd_per_min: number; cap_usd: number; warn_usd: number };
}

export class BudgetReached extends Error {}

// Inside Claude the page is a card on another origin: calls go to the meter's
// full address with a session token, since the cookie does not travel there.
const TOKEN_KEY = "litmus-meter:session";
let token: string | null = null;

function storedToken(): string | null {
  try {
    return localStorage.getItem(TOKEN_KEY);
  } catch {
    return null; // storage blocked in this frame: the passcode is asked again
  }
}

function keepToken(t: string): void {
  token = t;
  try {
    localStorage.setItem(TOKEN_KEY, t);
  } catch {
    // kept in memory for this card only
  }
}

function headers(): Record<string, string> {
  if (!inCard) return {};
  token ??= storedToken();
  return token ? { authorization: `Bearer ${token}` } : {};
}

async function post(path: string, body: unknown): Promise<Response> {
  return fetch(meterOrigin + path, {
    method: "POST",
    headers: { "content-type": "application/json", ...headers() },
    body: JSON.stringify(body),
  });
}

export async function getSession(): Promise<SessionInfo | null> {
  const res = await fetch(`${meterOrigin}/api/session`, { headers: headers() });
  if (res.status === 401) return null;
  if (!res.ok) throw new Error(`session check failed (${res.status})`);
  return (await res.json()) as SessionInfo;
}

export async function login(passcode: string): Promise<boolean> {
  const res = await post("/api/login", inCard ? { passcode, want: "token" } : { passcode });
  if (res.ok && inCard) keepToken(((await res.json()) as { token: string }).token);
  return res.ok;
}

export async function deepgramToken(): Promise<{ access_token: string; stub: boolean } & SpendFields> {
  const res = await post("/api/deepgram-token", {});
  if (res.status === 402) throw new BudgetReached();
  if (!res.ok) throw new Error(`Could not start transcription (${res.status}).`);
  return res.json();
}

export async function listenTick(seconds: number): Promise<SpendFields & { cost_usd: number }> {
  const res = await post("/api/listen-tick", { seconds });
  if (!res.ok) throw new Error(`listen tick failed (${res.status})`);
  return res.json();
}

// The second reading (server/readings.ts), asked in parallel with the score so
// it adds no wait. Its failure never drops the line: the dial call stands
// alone and the line is marked as read without it (shrink null).
async function readShrink(text: string, context: string[], brief: string): Promise<{ shrink: { shrinks: boolean; what: string } | null; costUsd: number }> {
  try {
    const res = await post("/api/readings", { text, context, brief });
    const body = (await res.json().catch(() => ({}))) as Record<string, unknown>;
    const costUsd = Number(body.cost_usd) || 0;
    if (!res.ok || typeof body.shrinks !== "boolean") {
      console.warn("second reading unavailable; dial call stands alone", { status: res.status, text });
      return { shrink: null, costUsd };
    }
    return { shrink: { shrinks: body.shrinks, what: typeof body.shrinks_what === "string" ? body.shrinks_what : "" }, costUsd };
  } catch (err) {
    console.warn("second reading failed; dial call stands alone", { text, err });
    return { shrink: null, costUsd: 0 };
  }
}

// `brief` is the question or charge put to the speaker, typed by the listener.
// The rubric calls a line downplaying only when that charge is in what it was
// given, so without it the meter can rarely say played down.
export async function scoreSentence(text: string, context: string[] = [], brief = ""): Promise<ScoreResult> {
  const [res, second] = await Promise.all([post("/api/score", { text, context, brief }), readShrink(text, context, brief)]);
  if (res.status === 402) return { kind: "budget" };
  const body = (await res.json().catch(() => ({}))) as Record<string, unknown>;
  if (res.ok) {
    return {
      kind: "scored",
      score: Number(body.score),
      reason: String(body.reason),
      claim: body.claim !== false,
      text: typeof body.text === "string" && body.text ? body.text : text,
      continues: body.continues === true,
      marks: Array.isArray(body.marks) ? (body.marks as unknown[]).filter((m): m is string => typeof m === "string") : [],
      marksRaw: Array.isArray(body.marks_raw) ? (body.marks_raw as unknown[]).filter((m): m is string => typeof m === "string") : [],
      devices: Array.isArray(body.devices) ? (body.devices as Device[]) : [],
      devicesRaw: Array.isArray(body.devices_raw) ? (body.devices_raw as unknown[]) : [],
      appeal: typeof body.appeal === "string" ? (body.appeal as Appeal) : null,
      dial: parseDial(body.dial),
      shrink: second.shrink,
      costUsd: (Number(body.cost_usd) || 0) + second.costUsd,
      warn: body.warn === true,
    };
  }
  // 422 malformed model output, 502 scorer down: the sentence is dropped.
  return { kind: "dropped", costUsd: (Number(body.cost_usd) || 0) + second.costUsd, warn: body.warn === true };
}

export interface SynopsisLine {
  seq: number;
  text: string;
  score: number;
  reason: string;
}

export interface Synopsis {
  summary: {
    lines: number;
    score: number;
    band: string;
    counts: Record<string, number>;
    hottest: SynopsisLine[];
    calmest: SynopsisLine[];
  } | null;
  verdict: { score: number; band: string; raised: string[] } | null;
  why: string | null;
  summary_text: string | null;
  style_name: string | null;
}

export async function synopsis(lines: SynopsisLine[], transcript: string[], brief = ""): Promise<Synopsis> {
  const res = await post("/api/synopsis", { lines, transcript, brief });
  if (!res.ok) throw new Error(`synopsis failed (${res.status})`);
  return res.json();
}
