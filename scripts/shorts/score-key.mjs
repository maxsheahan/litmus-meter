// Scores every answer-key line with the meter at <base-url>, each with its group's setting as the event brief.
// Usage: node scripts/shorts/score-key.mjs <plan.json> <out.json> [base-url]
// plan.json: [{ group, brief, lines: [text...] }]. Context is the previous two lines of the same group, as in score-clip.mjs.
// Real spend, read from the meter's own cost field. Never prints the passcode. Refuses STUB_MODE. Stops at MAX_USD.
import { readFileSync, writeFileSync } from "node:fs";

const [planPath, outPath, base = "http://127.0.0.1:8796"] = process.argv.slice(2);
const MAX_USD = Number(process.env.MAX_USD) || 0.5;

const passcode = readFileSync(new URL("../../.dev.vars", import.meta.url), "utf8").match(/^METER_PASSCODE=(.*)$/m)?.[1]?.trim();
if (!passcode) { console.error("METER_PASSCODE not found"); process.exit(2); }
const login = await fetch(`${base}/api/login`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ passcode }) });
if (!login.ok) { console.error(`login failed (${login.status})`); process.exit(1); }
const cookie = login.headers.get("set-cookie").split(";")[0];
const session = await (await fetch(`${base}/api/session`, { headers: { cookie } })).json();
if (session.stub) { console.error("STUB_MODE; refusing"); process.exit(1); }

const plan = JSON.parse(readFileSync(planPath, "utf8"));
const out = {};
let cost = 0;
let n = 0;
const save = () => writeFileSync(outPath, JSON.stringify({ scored_at: new Date().toISOString(), base, cost_usd: +cost.toFixed(5), lines: out }, null, 1));

outer: for (const g of plan) {
  for (let i = 0; i < g.lines.length; i++) {
    const res = await fetch(`${base}/api/score`, {
      method: "POST",
      headers: { "content-type": "application/json", cookie },
      body: JSON.stringify({ text: g.lines[i], context: g.lines.slice(Math.max(0, i - 2), i), brief: g.brief }),
    });
    const b = await res.json().catch(() => ({}));
    cost += Number(b.cost_usd) || 0;
    n++;
    out[`${g.group}-${i + 1}`] = res.status === 200
      ? { status: b.claim ? "scored" : "noclaim", score: b.score, dial: b.dial, move: b.move, dial_reason: b.dial_reason, reason: b.reason, devices: (b.devices || []).map((d) => d.label), text: b.text }
      : { status: "dropped", http: res.status };
    if (res.status === 402 || cost > MAX_USD) { console.error(`stopping: status ${res.status}, cost $${cost.toFixed(4)}`); break outer; }
  }
  console.log(`${g.group}: ${g.lines.length} lines, running cost $${cost.toFixed(4)}`);
  save();
}
save();
console.log(`wrote ${outPath}; ${n} lines; $${cost.toFixed(5)}`);
