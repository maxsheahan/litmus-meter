// Transcribes one audio clip through the meter's own Deepgram path and scores chosen sentences with the real meter.
// Usage:
//   node scripts/shorts/score-clip.mjs transcribe <audio> <transcript.json> [base-url]
//   node scripts/shorts/score-clip.mjs score <transcript.json> <first> <last> <scored.json> [base-url] [--fix "heard=>fixed" ...]
// transcribe: streams the audio at real-time speed over the meter's WebSocket settings (deepgramSocket.ts), with a token
//   from /api/deepgram-token, cuts sentences with the meter's SentenceAssembler, and keeps Deepgram's word timings.
// score: sends sentences first..last (1-based, in order) to /api/score with the previous two lines of the excerpt as
//   context, the way record-replay.mjs does. --fix replaces a misheard NAME before scoring; every fix is recorded.
// Real spend, read from the meter's own cost fields. The passcode and keys are never printed. Refuses STUB_MODE.
import { spawn } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";
import { deepgramUrl } from "../../src/lib/deepgramSocket.ts";
import { SentenceAssembler } from "../../src/lib/sentences.ts";

const argv = process.argv.slice(2);
const fixes = [];
for (let i = argv.indexOf("--fix"); i >= 0; i = argv.indexOf("--fix")) {
  const [from, to] = argv[i + 1].split("=>");
  fixes.push({ from, to });
  argv.splice(i, 2);
}
const mode = argv.shift();
const DEFAULT_BASE = "http://127.0.0.1:8796";

const passcode = readFileSync(new URL("../../.dev.vars", import.meta.url), "utf8").match(/^METER_PASSCODE=(.*)$/m)?.[1]?.trim();
if (!passcode) { console.error("METER_PASSCODE not found in .dev.vars"); process.exit(2); }

async function signIn(base) {
  const login = await fetch(`${base}/api/login`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ passcode }) });
  if (!login.ok) { console.error(`login failed (${login.status})`); process.exit(1); }
  const cookie = login.headers.get("set-cookie").split(";")[0];
  const post = async (path, body) => {
    const res = await fetch(`${base}${path}`, { method: "POST", headers: { "content-type": "application/json", cookie }, body: JSON.stringify(body) });
    return { status: res.status, body: await res.json().catch(() => ({})) };
  };
  const session = await (await fetch(`${base}/api/session`, { headers: { cookie } })).json();
  if (session.stub) { console.error("the meter is in STUB_MODE; these would be fake results. Refusing."); process.exit(1); }
  return post;
}

function pcm16k(path) {
  return new Promise((resolve, reject) => {
    const ff = spawn("ffmpeg", ["-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]);
    const chunks = [];
    ff.stdout.on("data", (c) => chunks.push(c));
    ff.on("close", (code) => (code === 0 ? resolve(Buffer.concat(chunks)) : reject(new Error(`ffmpeg exit ${code}`))));
  });
}

if (mode === "transcribe") {
  const [audio, outPath, base = DEFAULT_BASE] = argv;
  const post = await signIn(base);
  const pcm = await pcm16k(audio);
  const seconds = pcm.length / 2 / 16000;
  const token = await post("/api/deepgram-token", {});
  if (token.status !== 200) { console.error(`token refused (${token.status} ${token.body.error ?? ""})`); process.exit(1); }

  const assembler = new SentenceAssembler();
  const tokens = []; // every word of every final, in order: { t, start, end }
  const sentences = [];
  let exact = true;
  const release = (list) => { for (const text of list) sentences.push(text); };
  await new Promise((resolve, reject) => {
    const ws = new WebSocket(deepgramUrl(), ["bearer", token.body.access_token]);
    ws.binaryType = "arraybuffer";
    ws.onerror = () => reject(new Error("deepgram socket error"));
    ws.onclose = () => resolve();
    ws.onmessage = (e) => {
      if (typeof e.data !== "string") return;
      const m = JSON.parse(e.data);
      if (m.type === "UtteranceEnd") return release(assembler.flush());
      if (m.type !== "Results" || !m.is_final) return;
      const alt = m.channel?.alternatives?.[0];
      const transcript = (alt?.transcript ?? "").trim();
      if (!transcript) return;
      const shown = transcript.split(/\s+/);
      const words = alt.words ?? [];
      if (shown.length === words.length) shown.forEach((t, i) => tokens.push({ t, start: words[i].start, end: words[i].end }));
      else { // formatting joined or split words: spread the segment's time evenly and say so
        exact = false;
        const a = m.start, d = m.duration / shown.length;
        shown.forEach((t, i) => tokens.push({ t, start: a + i * d, end: a + (i + 1) * d, estimated: true }));
      }
      release(assembler.addFinal(transcript));
    };
    ws.onopen = async () => {
      const CHUNK = 3200; // 100 ms of 16 kHz 16-bit mono, sent at real-time speed like the browser does
      for (let o = 0; o < pcm.length; o += CHUNK) {
        ws.send(pcm.subarray(o, o + CHUNK));
        await new Promise((r) => setTimeout(r, 100));
      }
      ws.send(JSON.stringify({ type: "CloseStream" }));
    };
  });
  release(assembler.flush());

  // Give each sentence its words: sentences are the finals' words in order, so walk both together.
  let k = 0;
  const lines = sentences.map((text, i) => {
    const n = text.split(/\s+/).length;
    const own = tokens.slice(k, k + n);
    k += n;
    if (own.map((w) => w.t).join(" ") !== text) throw new Error(`sentence ${i + 1} does not line up with Deepgram's words`);
    return { n: i + 1, text, start: +own[0].start.toFixed(3), end: +own[own.length - 1].end.toFixed(3), words: own.map((w) => ({ t: w.t, start: +w.start.toFixed(3), end: +w.end.toFixed(3) })) };
  });

  let cost = 0; // the meter charges listening in ticks of at most 60 s
  for (let left = seconds; left > 0; left -= 60) cost += Number((await post("/api/listen-tick", { seconds: Math.min(60, left) })).body.cost_usd) || 0;
  writeFileSync(outPath, JSON.stringify({ audio, audio_seconds: +seconds.toFixed(2), transcribed_at: new Date().toISOString(), model: "nova-3", word_timings_exact: exact, deepgram_cost_usd: +cost.toFixed(5), lines }, null, 2));
  for (const l of lines) console.log(`${String(l.n).padStart(2)} ${l.start.toFixed(1).padStart(6)}-${l.end.toFixed(1).padStart(6)}  ${l.text}`);
  console.log(`wrote ${outPath}; ${lines.length} sentences; ${seconds.toFixed(1)} s; deepgram $${cost.toFixed(5)}; word timings ${exact ? "exact" : "partly estimated"}`);
} else if (mode === "score") {
  const [inPath, first, last, outPath, base = DEFAULT_BASE] = argv;
  const t = JSON.parse(readFileSync(inPath, "utf8"));
  const pick = t.lines.filter((l) => l.n >= Number(first) && l.n <= Number(last));
  if (!pick.length || pick.length > 40) { console.error(`refusing ${pick.length} lines`); process.exit(2); }
  const post = await signIn(base);
  const applied = [];
  const fixed = pick.map((l) => {
    let text = l.text;
    for (const f of fixes) if (text.includes(f.from)) { text = text.replaceAll(f.from, f.to); applied.push({ sentence: l.n, ...f }); }
    return text;
  });
  let cost = 0;
  const lines = [];
  for (let i = 0; i < pick.length; i++) {
    const r = await post("/api/score", { text: fixed[i], context: fixed.slice(Math.max(0, i - 2), i) });
    cost += Number(r.body.cost_usd) || 0;
    const timing = { start: pick[i].start, end: pick[i].end, words: pick[i].words };
    if (r.status !== 200) {
      console.error(`  line ${i + 1}: ${r.status} ${r.body.error ?? ""}`);
      lines.push({ seq: i, heard: pick[i].text, text: fixed[i], status: "dropped", ...timing });
      if (r.status === 402) throw new Error("meter budget reached");
      continue;
    }
    const b = r.body;
    lines.push({ seq: i, heard: pick[i].text, sent: fixed[i], text: b.text, status: b.claim ? "scored" : "noclaim", score: b.score, reason: b.reason, continues: b.continues, marks: b.marks, devices: b.devices, appeal: b.appeal, cost_usd: b.cost_usd, ...timing });
    console.log(`  ${i + 1}/${pick.length} ${b.claim ? b.score.toFixed(1) : "no claim"}  ${b.text}`);
  }
  writeFileSync(outPath, JSON.stringify({ scored_at: new Date().toISOString(), model: "claude-haiku-4-5", source_transcript: inPath, audio: t.audio, name_fixes: applied, score_cost_usd: +cost.toFixed(5), lines }, null, 2));
  console.log(`wrote ${outPath}; ${lines.length} lines; scoring $${cost.toFixed(5)}`);
} else {
  console.error("usage: score-clip.mjs transcribe <audio> <transcript.json> | score <transcript.json> <first> <last> <scored.json>");
  process.exit(2);
}
