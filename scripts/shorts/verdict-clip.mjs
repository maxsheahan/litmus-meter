// Whole-excerpt verdict for an already scored clip, from the real meter's /api/synopsis.
// Usage: node scripts/shorts/verdict-clip.mjs <scored.json> [first-seq] [base-url]   (first-seq: skip lines before this 0-based seq)
import { readFileSync } from "node:fs";
const [inPath, first = "0", base = "http://127.0.0.1:8796", brief = process.env.BRIEF ?? ""] = process.argv.slice(2);
const passcode = readFileSync(new URL("../../.dev.vars", import.meta.url), "utf8").match(/^METER_PASSCODE=(.*)$/m)?.[1]?.trim();
const login = await fetch(`${base}/api/login`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ passcode }) });
if (!login.ok) { console.error(`login failed (${login.status})`); process.exit(1); }
const cookie = login.headers.get("set-cookie").split(";")[0];
const session = await (await fetch(`${base}/api/session`, { headers: { cookie } })).json();
if (session.stub) { console.error("STUB_MODE; refusing"); process.exit(1); }
const lines = JSON.parse(readFileSync(inPath, "utf8")).lines.filter((l) => l.seq >= Number(first) && l.status !== "dropped");
const res = await fetch(`${base}/api/synopsis`, { method: "POST", headers: { "content-type": "application/json", cookie },
  body: JSON.stringify({ lines: lines.filter((l) => l.status === "scored").map((l) => ({ seq: l.seq, text: l.text, score: l.score, reason: l.reason })), transcript: lines.map((l) => l.text), brief }) });
const b = await res.json();
console.log(JSON.stringify({ verdict: b.verdict, style_name: b.style_name, summary_text: b.summary_text, why: b.why, line_stats: b.summary, cost_usd: b.cost_usd }, null, 1));
