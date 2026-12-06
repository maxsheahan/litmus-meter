// Parallel copy of score-key.mjs: asks /api/score (the accepted dial) for every line of a plan, several at once.
// Usage: node scripts/shorts/score-key-par.mjs <plan.json> <out.json> [base-url]
// plan.json: [{ group, brief, lines: [text...] }]. Each line's context is the previous two lines of its group,
// known in advance, so lines run PARALLEL (default 8). Resumable: keys already in <out.json> are skipped.
// Real spend, read from the meter's own cost field. Never prints the passcode. Refuses STUB_MODE. Stops at MAX_USD.
import { existsSync, readFileSync, writeFileSync } from "node:fs";

const [planPath, outPath, base = "http://127.0.0.1:8796"] = process.argv.slice(2);
const MAX_USD = Number(process.env.MAX_USD) || 0.3;
const PARALLEL = Number(process.env.PARALLEL) || 6;
const passcode = readFileSync(new URL("../../.dev.vars", import.meta.url), "utf8").match(/^METER_PASSCODE=(.*)$/m)?.[1]?.trim();
if (!passcode) { console.error("METER_PASSCODE not found"); process.exit(2); }
const login = await fetch(`${base}/api/login`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ passcode }) });
if (!login.ok) { console.error(`login failed (${login.status})`); process.exit(1); }
const cookie = login.headers.get("set-cookie").split(";")[0];
const session = await (await fetch(`${base}/api/session`, { headers: { cookie } })).json();
if (session.stub) { console.error("STUB_MODE; refusing"); process.exit(1); }

const out = existsSync(outPath) ? JSON.parse(readFileSync(outPath, "utf8")).lines : {};
const jobs = [];
for (const g of JSON.parse(readFileSync(planPath, "utf8"))) {
  g.lines.forEach((t, i) => {
    const k = `${g.group}-${i + 1}`;
    if (!out[k] || out[k].dropped) jobs.push({ k, body: { text: t, context: g.lines.slice(Math.max(0, i - 2), i), brief: g.brief || "" } });
  });
}
let cost = 0;
let next = 0;
let stopped = "";
const started = Date.now();
const worker = async () => {
  while (next < jobs.length && !stopped) {
    const j = jobs[next++];
    let res, b = {};
    for (let attempt = 0; attempt < 3; attempt++) {
      res = await fetch(`${base}/api/score`, { method: "POST", headers: { "content-type": "application/json", cookie }, body: JSON.stringify(j.body) });
      b = await res.json().catch(() => ({}));
      cost += Number(b.cost_usd) || 0;
      if (res.status !== 502) break;
      await new Promise((r) => setTimeout(r, 1500 * (attempt + 1)));
    }
    out[j.k] = res.status === 200
      ? { status: b.claim ? "scored" : "noclaim", score: b.score, dial: b.dial, move: b.move, dial_reason: b.dial_reason, reason: b.reason, devices: (b.devices || []).map((d) => d.label), device_detail: b.devices || [], appeal: b.appeal ?? null, text: b.text }
      : { dropped: res.status };
    if (res.status === 402) stopped = "meter budget";
    else if (cost > MAX_USD) stopped = `MAX_USD ${MAX_USD}`;
  }
};
await Promise.all(Array.from({ length: PARALLEL }, worker));
writeFileSync(outPath, JSON.stringify({ scored_at: new Date().toISOString(), cost_usd: +cost.toFixed(5), lines: out }, null, 1));
const dropped = Object.values(out).filter((v) => v.dropped).length;
console.log(`wrote ${outPath}; ${jobs.length} asked, ${dropped} dropped, ${((Date.now() - started) / 1000).toFixed(0)} s, $${cost.toFixed(5)}${stopped ? `; STOPPED: ${stopped}` : ""}`);
