// Second-look test: for every line the first pass did not call downplaying, in a group that has a question, ask /api/review.
// Usage: node scripts/shorts/review-key.mjs <plan.json> <first-pass.json> <out.json> [base-url]
// Real spend, read from the meter's own cost field. Never prints the passcode. Refuses STUB_MODE. Stops at MAX_USD.
import { readFileSync, writeFileSync } from "node:fs";

const [planPath, firstPath, outPath, base = "http://127.0.0.1:8796"] = process.argv.slice(2);
const MAX_USD = Number(process.env.MAX_USD) || 0.3;
const passcode = readFileSync(new URL("../../.dev.vars", import.meta.url), "utf8").match(/^METER_PASSCODE=(.*)$/m)?.[1]?.trim();
const login = await fetch(`${base}/api/login`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ passcode }) });
if (!login.ok) { console.error(`login failed (${login.status})`); process.exit(1); }
const cookie = login.headers.get("set-cookie").split(";")[0];
const session = await (await fetch(`${base}/api/session`, { headers: { cookie } })).json();
if (session.stub) { console.error("STUB_MODE; refusing"); process.exit(1); }

const first = JSON.parse(readFileSync(firstPath, "utf8")).lines;
const jobs = [];
for (const g of JSON.parse(readFileSync(planPath, "utf8"))) {
  if (!g.brief) continue;
  g.lines.forEach((t, i) => {
    const k = `${g.group}-${i + 1}`;
    if (first[k] && first[k].dial !== "downplaying") jobs.push({ k, body: { text: t, context: g.lines.slice(Math.max(0, i - 2), i), brief: g.brief } });
  });
}
const out = {};
let cost = 0;
let next = 0;
const worker = async () => {
  while (next < jobs.length && cost < MAX_USD) {
    const j = jobs[next++];
    const res = await fetch(`${base}/api/review`, { method: "POST", headers: { "content-type": "application/json", cookie }, body: JSON.stringify(j.body) });
    const b = await res.json().catch(() => ({}));
    cost += Number(b.cost_usd) || 0;
    out[j.k] = res.status === 200 ? { shrinks: b.shrinks, how: b.how, criticism: b.criticism, text: j.body.text } : { dropped: res.status };
  }
};
await Promise.all(Array.from({ length: 6 }, worker));
writeFileSync(outPath, JSON.stringify({ cost_usd: +cost.toFixed(5), lines: out }, null, 1));
console.log(`wrote ${outPath}; ${Object.keys(out).length} of ${jobs.length} lines; $${cost.toFixed(5)}`);
