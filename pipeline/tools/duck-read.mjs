// Duck reading (D1): send each answer group through the D1 method via `claude -p`, then judge and carry.
// Usage: node pipeline/tools/duck-read.mjs <video-plan.json> <out-dir> [--model opus]
// Outputs: <out-dir>/ducks.json (raw), <out-dir>/ducked.json (judged with carry)
// Real spend through claude -p on the subscription. Never prints passcodes.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { spawn } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const METHOD = readFileSync(join(__dirname, "../reference/method-D1.md"), "utf8");

const [planPath, outDir, ...rest] = process.argv.slice(2);
if (!planPath || !outDir) { console.error("Usage: duck-read.mjs <plan.json> <out-dir> [--model opus]"); process.exit(1); }
// `claude -p` by default; where Claude Code is not signed in (project threads), LITMUS_CLAUDE_BIN=pipeline/tools/claude-queue.py
// hands each call to the session (pipeline/reference/queue-scoring.md). The prompts and schemas are unchanged either way.
const CLAUDE_BIN = process.env.LITMUS_CLAUDE_BIN || "claude";
const MODEL = rest.includes("--model") ? rest[rest.indexOf("--model") + 1] : "opus";
mkdirSync(outDir, { recursive: true });

const plan = JSON.parse(readFileSync(planPath, "utf8"));
const groups = Array.isArray(plan) ? plan : plan.groups ?? [];

function claude(system, user, schema) {
  return new Promise((resolve, reject) => {
    const p = spawn(CLAUDE_BIN, ["-p", "--model", MODEL, "--system-prompt", system, "--json-schema", JSON.stringify(schema),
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

const DUCK_SCHEMA = {
  type: "object",
  properties: {
    readings: {
      type: "array",
      items: {
        type: "object",
        properties: {
          id: { type: "string" },
          reading: { type: "string", enum: ["answers", "ducks", "aside", "not asked"] },
          asked: { type: "string", description: "words of the question (from said_before)" },
          words: { type: "string", description: "this line's words that turn away" },
          how: { type: "string", enum: ["refuses", "changes the subject", "answers a different question", "attacks the questioner", "defers to someone else", "has nothing on it", "says undecided", "says does not know"] },
          answered_at: { type: ["string", "null"] },
          answer_words: { type: ["string", "null"] },
          why: { type: "string" }
        },
        required: ["id", "reading"]
      }
    }
  },
  required: ["readings"]
};

const DUCK_HOW = ["refuses", "changes the subject", "answers a different question", "attacks the questioner", "defers to someone else", "has nothing on it", "says undecided", "says does not know"];

function isEvidence(s) {
  const ws = (s ?? "").toLowerCase().replace(/['']/g, "'").split(/[^a-z0-9']+/).map((w) => w.replace(/^'+|'+$/g, "")).filter(Boolean);
  return ws.length >= 2 && ws.some((w) => w.replace(/'/g, "").length >= 4);
}

function hasWords(haystack, needle) {
  if (!haystack || !needle) return false;
  const norm = (s) => s.toLowerCase().replace(/[^a-z0-9' ]/g, " ").replace(/\s+/g, " ").trim();
  return norm(haystack).includes(norm(needle));
}

function judgeDuck(r, lineText, question, answerMap) {
  const asked = !!question?.trim();
  const out = { id: r.id, said: r.reading, asked, voided: null, answered_at: null, answer_problem: null, how: null, label: null, carried_from: null };
  if (!["answers", "ducks", "aside", "not asked"].includes(r.reading)) { out.voided = "reading not recognized"; return out; }
  if (!asked) { if (r.reading === "ducks") out.voided = "no question before this line"; return out; }
  if (r.reading !== "ducks") return out;
  if (!isEvidence(r.asked)) out.voided = "asked does not copy what was asked";
  else if (!hasWords(question, r.asked)) out.voided = "asked words not found in the question";
  else if (!isEvidence(r.words)) out.voided = "words do not copy how the line turns away";
  else if (!hasWords(lineText, r.words)) out.voided = "words not found in the line";
  else if (!DUCK_HOW.includes(r.how)) out.voided = `how is not one of ${DUCK_HOW.join(", ")}`;
  if (out.voided) return out;
  out.how = r.how;
  if (r.answered_at != null) {
    const at = String(r.answered_at), there = answerMap.get(at);
    if (at === r.id) out.answer_problem = "answered_at is the line itself";
    else if (!there) out.answer_problem = `answered_at ${at} is not in this answer`;
    else if (there.reading !== "answers") out.answer_problem = `answered_at line is read ${there.reading}, not answers`;
    else if (!isEvidence(r.answer_words)) out.answer_problem = "answer_words insufficient";
    else if (!hasWords(there.text, r.answer_words)) out.answer_problem = "answer_words not found in that line";
    else { out.answered_at = at; return out; }
  }
  out.label = "Ducked";
  return out;
}

function carryDucks(answer) {
  let from = null;
  return answer.map((j) => {
    if (j.label === "Ducked" && j.carried_from === null) { from = j.id; return { ...j }; }
    if (j.said === "answers") { from = null; return { ...j }; }
    if (from === null || !j.asked) return { ...j };
    return { ...j, label: "Ducked", carried_from: from };
  });
}

const allRaw = [];
const allJudged = [];
const started = Date.now();

for (const g of groups) {
  const question = g.said_before ?? g.brief ?? "";
  if (!g.lines?.length) continue;
  const lineBlock = g.lines.map((l) => `${l.id}: ${l.text}`).join("\n");
  const system = `You are the reader for LITMUS method D1 (ducked the question). Apply the method exactly.\n\n${METHOD}`;
  const user = `Group: ${g.group}\nsaid_before: ${question}\n\nLines:\n${lineBlock}\n\nRead every line. Output your readings.`;

  console.log(`reading ${g.group} (${g.lines.length} lines)...`);
  let result;
  for (let attempt = 0; attempt < 3; attempt++) {
    try { result = await claude(system, user, DUCK_SCHEMA); break; }
    catch (e) { console.error(`attempt ${attempt + 1}: ${e.message.slice(0, 200)}`); if (attempt === 2) throw e; await new Promise((r) => setTimeout(r, 2000 * (attempt + 1))); }
  }

  const readings = result.structured_output?.readings ?? result.readings ?? [];
  for (const r of readings) allRaw.push(r);

  const answerMap = new Map();
  for (const r of readings) {
    const lineObj = g.lines.find((l) => l.id === r.id);
    if (lineObj) answerMap.set(r.id, { text: lineObj.text, reading: r.reading });
  }

  const judged = readings.map((r) => {
    const lineObj = g.lines.find((l) => l.id === r.id);
    return judgeDuck(r, lineObj?.text ?? "", question, answerMap);
  });
  const carried = carryDucks(judged);
  for (const j of carried) allJudged.push(j);
}

writeFileSync(join(outDir, "ducks.json"), JSON.stringify(allRaw, null, 1));
writeFileSync(join(outDir, "ducked.json"), JSON.stringify(allJudged, null, 1));
const ducked = allJudged.filter((j) => j.label === "Ducked").length;
console.log(`wrote ${outDir}/ducks.json (${allRaw.length} raw), ducked.json (${ducked} Ducked of ${allJudged.length}), ${((Date.now() - started) / 1000).toFixed(0)} s`);
