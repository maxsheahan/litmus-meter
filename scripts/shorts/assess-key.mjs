// Candidate assessment runner: asks /api/assessment for each answer in <in.json> ({ name: { brief, lines:[{text,call,down_what,over_what,move}] } }).
// Usage: node scripts/shorts/assess-key.mjs <in.json> <out.json> [base-url]
// Real spend, read from the meter's own cost field. Never prints the passcode. Refuses STUB_MODE.
import { readFileSync, writeFileSync } from "node:fs";
const [inPath, outPath, base = "http://127.0.0.1:8796"] = process.argv.slice(2);
const passcode = readFileSync(new URL("../../.dev.vars", import.meta.url), "utf8").match(/^METER_PASSCODE=(.*)$/m)?.[1]?.trim();
if (!passcode) { console.error("METER_PASSCODE not found"); process.exit(2); }
const login = await fetch(`${base}/api/login`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ passcode }) });
if (!login.ok) { console.error(`login failed (${login.status})`); process.exit(1); }
const cookie = login.headers.get("set-cookie").split(";")[0];
if ((await (await fetch(`${base}/api/session`, { headers: { cookie } })).json()).stub) { console.error("STUB_MODE; refusing"); process.exit(1); }
const jobs = JSON.parse(readFileSync(inPath, "utf8"));
const out = {}; let cost = 0;
await Promise.all(Object.entries(jobs).map(async ([name, j]) => {
  const res = await fetch(`${base}/api/assessment`, { method: "POST", headers: { "content-type": "application/json", cookie }, body: JSON.stringify(j) });
  const b = await res.json().catch(() => ({}));
  cost += Number(b.cost_usd) || 0;
  out[name] = res.status === 200 ? { style_name: b.style_name, what: b.what, why: b.why, one_line: b.one_line, attempts: b.attempts } : { dropped: res.status, problem: b.problem };
}));
writeFileSync(outPath, JSON.stringify({ at: new Date().toISOString(), cost_usd: +cost.toFixed(5), answers: out }, null, 1));
console.log(`wrote ${outPath}; ${Object.keys(out).length} answers; $${cost.toFixed(5)}`);
