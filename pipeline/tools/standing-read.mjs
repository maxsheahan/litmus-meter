// Left-standing reading (F1, friendly interviews): which checkable claims in an answer the host tests before moving on.
// Usage: node pipeline/tools/standing-read.mjs <standing-plan.json> <out-dir> [--model opus] [--runs 3]
// standing-plan.json: [{group, asked, host_next, lines: [{id, text}]}]. Outputs <out-dir>/standing-<n>.json (raw, one per run);
// judge and combine with standing.py. $0: `claude -p` on the subscription, or the queue (LITMUS_CLAUDE_BIN) in a thread.
// Max 2026-12-13: friendly interviews ("the stuff where they agree is good too") join the combative ones; method in reference/method-F1.md.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { spawn } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const METHOD = readFileSync(join(__dirname, "../reference/method-F1.md"), "utf8");
const [planPath, outDir, ...rest] = process.argv.slice(2);
if (!planPath || !outDir) { console.error("Usage: standing-read.mjs <plan.json> <out-dir> [--model opus] [--runs 3]"); process.exit(1); }
const CLAUDE_BIN = process.env.LITMUS_CLAUDE_BIN || "claude";
const MODEL = rest.includes("--model") ? rest[rest.indexOf("--model") + 1] : "opus";
const RUNS = rest.includes("--runs") ? Number(rest[rest.indexOf("--runs") + 1]) : 3;
mkdirSync(outDir, { recursive: true });

export const SCHEMA = {
  type: "object",
  properties: {
    readings: {
      type: "array",
      items: {
        type: "object",
        properties: {
          id: { type: "string" },
          claim: { type: "string", enum: ["number", "cause", "charge", "none"] },
          words: { type: ["string", "null"], description: "the line's own words that make the claim" },
          host: { type: ["string", "null"], enum: ["pushed back", "asked for more", "let it stand", null] },
          host_words: { type: ["string", "null"], description: "the host's words from host_next that check it" },
          why: { type: "string" },
        },
        required: ["id", "claim"],
      },
    },
  },
  required: ["readings"],
};

function claude(system, user) {
  return new Promise((resolve, reject) => {
    const p = spawn(CLAUDE_BIN, ["-p", "--model", MODEL, "--system-prompt", system, "--json-schema", JSON.stringify(SCHEMA),
      "--output-format", "json", "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence"],
      { stdio: ["pipe", "pipe", "pipe"] });
    let out = "", err = "";
    p.stdout.on("data", (d) => (out += d)); p.stderr.on("data", (d) => (err += d));
    p.on("error", reject);
    p.on("close", (code) => {
      if (code !== 0) return reject(new Error(`claude exit ${code}: ${err.slice(0, 300)} ${out.slice(0, 300)}`));
      try { resolve(JSON.parse(out)); } catch { reject(new Error(`unparseable: ${out.slice(0, 300)}`)); }
    });
    p.stdin.end(user);
  });
}

const plan = JSON.parse(readFileSync(planPath, "utf8"));
const system = `You are the reader for LITMUS method F1 (left standing). Apply the method exactly.\n\n${METHOD}`;
// The runs are separate calls (separate processes) so no run sees another's answer.
await Promise.all(Array.from({ length: RUNS }, async (_, i) => {
  const out = [];
  for (const g of plan) {
    const user = `Group: ${g.group}\nasked: ${g.asked}\n\nLines:\n${g.lines.map((l) => `${l.id}: ${l.text}`).join("\n")}\n\nhost_next: ${g.host_next || ""}\n\nRead every line. Output your readings.`;
    let r;
    for (let a = 0; a < 3; a++) {
      try { r = await claude(system, user); break; }
      catch (e) { console.error(`run ${i + 1} attempt ${a + 1}: ${e.message.slice(0, 200)}`); if (a === 2) throw e; await new Promise((s) => setTimeout(s, 2000 * (a + 1))); }
    }
    out.push({ group: g.group, readings: r.structured_output?.readings ?? r.readings ?? [] });
  }
  writeFileSync(join(outDir, `standing-${i + 1}.json`), JSON.stringify(out, null, 1));
  console.log(`run ${i + 1}: wrote ${join(outDir, `standing-${i + 1}.json`)}`);
}));
