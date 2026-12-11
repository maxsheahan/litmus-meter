// The meter's own request handler (router.ts handle()) served on 127.0.0.1, with one thing swapped:
// the model call goes to a local model through `claude -p` on the subscription instead of the paid API.
// Every prompt, tool schema, validation and verdict computation is the meter's code, unchanged.
// Usage: MODEL=opus PORT=8797 [METER_PASSCODE=...] node pipeline/tools/local-meter.mjs     (then point the scripts/shorts scripts at http://127.0.0.1:8797)
import { createServer } from "node:http";
import { spawn } from "node:child_process";
import { readFileSync, appendFileSync, existsSync, mkdirSync } from "node:fs";
import { handle } from "../../server/router.ts";
import { SpendLedger } from "../../server/spend.ts";

// `claude -p` by default; where Claude Code is not signed in (project threads), LITMUS_CLAUDE_BIN=pipeline/tools/claude-queue.py
// hands each call to the session (pipeline/reference/queue-scoring.md). The prompts and schemas are unchanged either way.
const CLAUDE_BIN = process.env.LITMUS_CLAUDE_BIN || "claude";
const MODEL = process.env.MODEL || "opus";
const PORT = Number(process.env.PORT) || 8797;
const EMPTY = process.env.LOCAL_METER_EMPTY || new URL("./empty/", import.meta.url).pathname;
mkdirSync(EMPTY, { recursive: true });
const LOG = process.env.LOCAL_METER_LOG || "local-meter.log";
const DEV_VARS = new URL("../../.dev.vars", import.meta.url).pathname;
const passcode = process.env.METER_PASSCODE || (existsSync(DEV_VARS) ? readFileSync(DEV_VARS, "utf8").match(/^METER_PASSCODE=(.*)$/m)?.[1]?.trim() : undefined);
if (!passcode) { console.error("METER_PASSCODE not found"); process.exit(2); }

const map = new Map();
const store = { get: async (k) => map.get(k) ?? null, put: async (k, v) => void map.set(k, v) };
let calls = 0;
const models = new Set();

function claude(system, user, schema) {
  return new Promise((resolve, reject) => {
    const p = spawn(CLAUDE_BIN, ["-p", "--model", MODEL, "--system-prompt", system, "--json-schema", JSON.stringify(schema),
      "--output-format", "json", "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence"],
      { cwd: EMPTY, stdio: ["pipe", "pipe", "pipe"] });
    let out = "", err = "";
    p.stdout.on("data", (d) => (out += d)); p.stderr.on("data", (d) => (err += d));
    p.on("error", reject);
    p.on("close", (code) => {
      if (code !== 0) return reject(new Error(`claude exit ${code}: ${err.slice(0, 300)} ${out.slice(0, 300)}`));
      try { resolve(JSON.parse(out)); } catch { reject(new Error(`unparseable reply: ${out.slice(0, 300)}`)); }
    });
    p.stdin.end(user);
  });
}

// Same shape the API returns for a forced tool call. Usage is zero: nothing is billed per token here.
async function anthropic(body) {
  const system = Array.isArray(body.system) ? body.system.map((s) => s.text).join("\n\n") : body.system;
  const tool = body.tools[0];
  const user = body.messages.map((m) => (typeof m.content === "string" ? m.content : JSON.stringify(m.content))).join("\n\n");
  const r = await claude(system, user, tool.input_schema);
  calls++;
  for (const m of Object.keys(r.modelUsage || {})) models.add(m);
  appendFileSync(LOG, JSON.stringify({ at: new Date().toISOString(), tool: tool.name, models: Object.keys(r.modelUsage || {}), ok: r.structured_output != null }) + "\n");
  if (r.structured_output == null) throw new Error(`no structured output: ${String(r.result).slice(0, 200)}`);
  return { stop_reason: "tool_use", content: [{ type: "tool_use", name: tool.name, input: r.structured_output }], usage: { input_tokens: 0, output_tokens: 0 } };
}

const env = { METER_KV: store, METER_PASSCODE: passcode };
const deps = { now: () => Date.now(), waitUntil: () => {}, ledger: new SpendLedger(store, async () => {}), anthropic,
  deepgramToken: async () => { throw new Error("no transcription on the local meter"); }, log: (e) => appendFileSync(LOG, JSON.stringify(e) + "\n") };

createServer(async (req, res) => {
  if (req.url === "/local/status") { res.setHeader("content-type", "application/json"); return res.end(JSON.stringify({ scorer: `${CLAUDE_BIN} -p --model ${MODEL}`, models: [...models], calls })); }
  const chunks = []; for await (const c of req) chunks.push(c);
  const request = new Request(`http://127.0.0.1:${PORT}${req.url}`, { method: req.method, headers: req.headers, body: ["GET", "HEAD"].includes(req.method) ? undefined : Buffer.concat(chunks) });
  const r = await handle(request, env, deps);
  res.statusCode = r.status; r.headers.forEach((v, k) => res.setHeader(k, v)); res.end(await r.text());
}).listen(PORT, "127.0.0.1", () => console.error(`local meter on 127.0.0.1:${PORT}, model ${MODEL}`));
