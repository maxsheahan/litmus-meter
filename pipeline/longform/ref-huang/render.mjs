// Look A renderer for the Huang long-form. Data-driven: one spec JSON -> one segment MP4 per spec segment -> concat -> program loudness.
//   NODE_PATH=/Users/maxsheahan/Code/ff/ff-assistant/node_modules node render.mjs <spec.json> [--only=a,b] [--force] [--no-concat]
// (render-v1.mjs is the proof-v2 version, kept.)
// Segments render independently into segments/<id>.mp4 with a <id>.hash over their spec entry, their computed plan (card length,
// music offset), the template, the narration file and the audio settings. A segment whose hash matches is skipped, so a failed
// long render restarts at the failed segment. Each segment is written to a .part file and renamed only after ffmpeg exits 0.
// Overlays: the look A HTML templates in templates/ are loaded in headless Chromium (not Max's Chrome), filled from the spec,
// and screenshotted, one PNG per on-screen state. This ffmpeg has no drawtext, so the hearing timecode is drawn into each
// state PNG and changes per caption line, not every second.
// Audio (spec.audio): hearing audio is normalized per footage segment (two-pass, linear) to hearing_lufs; narration files are
// gained to narration_lufs and start vo_start into their card; the music bed plays under cards only, continuing from where the
// previous card left it, faded at card edges and ducked under narration. The concatenated program is then normalized (two-pass,
// linear) to program_lufs / program_tp; video is copied, never re-encoded, at that step.
import { createRequire } from "node:module";
import { readFileSync, writeFileSync, existsSync, mkdirSync, renameSync, rmSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const { chromium } = createRequire(import.meta.url)("playwright");
const ROOT = dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
if (!args[0]) { console.error("usage: node render.mjs <spec.json> [--only=a,b] [--force] [--no-concat]"); process.exit(2); }
const specPath = resolve(args[0]);
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const only = (args.find(a => a.startsWith("--only=")) || "").slice(7).split(",").filter(Boolean);
const FORCE = args.includes("--force");
const NO_CONCAT = args.includes("--no-concat");
const { width: W, height: H, fps: FPS } = spec.output;
const ENC = spec.encode;
const AU = spec.audio || null; // null = the spec-v1/v2 path (raw hearing audio, silent cards)
const SRC = resolve(dirname(specPath), spec.source);
const SEG_DIR = join(ROOT, spec.segments_dir || "segments");
const WORK = join(ROOT, "work");
mkdirSync(SEG_DIR, { recursive: true }); mkdirSync(WORK, { recursive: true });
if (!existsSync(SRC)) { console.error("source missing:", SRC); process.exit(1); }

const secs = s => { const p = String(s).split(":").map(Number); if (p.some(Number.isNaN)) throw new Error("bad time " + s); return p.reduce((a, v) => a * 60 + v, 0); };
const tc = t => { const h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), s = Math.floor(t % 60); return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`; };
const run = (cmd, argv) => { const r = spawnSync(cmd, argv, { encoding: "utf8", maxBuffer: 1 << 26 }); if (r.status !== 0) throw new Error(`${cmd} failed (${r.status}): ${(r.stderr || "").slice(-1500)}`); return r; };
const probeDur = f => Number(run("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout.trim());
const fileSig = f => f && existsSync(f) ? `${f}:${statSync(f).size}:${statSync(f).mtimeMs}` : null;
const VCODEC = ["-c:v", "libx264", "-preset", ENC.preset, "-crf", String(ENC.crf), "-pix_fmt", "yuv420p", "-r", String(FPS)];
const ACODEC = ["-c:a", "aac", "-b:a", ENC.audio_bitrate, "-ar", String(ENC.audio_rate), "-ac", "2"];

// loudness: integrated LUFS of a whole file, cached by file signature
const lufsCache = join(WORK, "lufs-cache.json");
const LUFS = existsSync(lufsCache) ? JSON.parse(readFileSync(lufsCache, "utf8")) : {};
function lufsOf(f) {
  const k = fileSig(f); if (LUFS[k] !== undefined) return LUFS[k];
  const err = spawnSync("ffmpeg", ["-hide_banner", "-nostats", "-i", f, "-af", "ebur128", "-f", "null", "-"], { encoding: "utf8", maxBuffer: 1 << 26 }).stderr;
  const m = [...err.matchAll(/I:\s+(-?[\d.]+) LUFS/g)].at(-1); if (!m) throw new Error("no loudness for " + f);
  LUFS[k] = Number(m[1]); writeFileSync(lufsCache, JSON.stringify(LUFS, null, 1)); return LUFS[k];
}
// two-pass loudnorm: measure the given filter graph's output, return the linear second-pass filter
function loudnormPass(inputArgs, graphToA, I, TP) {
  const err = run("ffmpeg", ["-hide_banner", "-nostats", ...inputArgs, "-filter_complex", `${graphToA};[a]loudnorm=I=${I}:TP=${TP}:LRA=11:print_format=json[o]`, "-map", "[o]", "-f", "null", "-"]).stderr;
  const j = JSON.parse(err.slice(err.lastIndexOf("{"), err.lastIndexOf("}") + 1));
  return { measured: Number(j.input_i), filter: `loudnorm=I=${I}:TP=${TP}:LRA=11:measured_I=${j.input_i}:measured_TP=${j.input_tp}:measured_LRA=${j.input_lra}:measured_thresh=${j.input_thresh}:offset=${j.target_offset}:linear=true,aresample=${ENC.audio_rate}` };
}

// plan: card lengths (from narration) and the music bed's running offset across cards
// music: a card may name its own piece (seg.music) and either start it from 0 (music_mode "start") or continue that piece from
// where the previous card using it left off ("continue", the default); without seg.music the spec-wide AU.music continues
const MUSIC = AU && AU.music;
const durs = {}, runAt = {}, usage = {};
const plan = new Map();
for (const seg of spec.segments) {
  if (seg.type !== "card") continue;
  const vo = seg.narration && existsSync(seg.narration) ? seg.narration : null;
  const len = seg.secs ?? (vo ? Math.max(seg.min_secs || 4, (AU ? AU.vo_start : 0.5) + probeDur(vo) + (seg.pad ?? 1)) : seg.pending_secs);
  if (!(len > 0)) throw new Error(`${seg.id}: no length`);
  const secsR = Math.round(len * FPS) / FPS;
  const m = (AU && (seg.music || MUSIC)) || null;
  let bed = 0;
  if (m) {
    if (!existsSync(m)) throw new Error(`${seg.id}: music missing ${m}`);
    durs[m] ??= probeDur(m);
    const at = seg.music_mode === "start" ? 0 : (runAt[m] || 0);
    if (seg.music_mode !== "start") runAt[m] = at + secsR;
    const u = usage[m] ??= { cards: [], secs: 0, max_end: 0 };
    u.cards.push(`${seg.id}@${at.toFixed(2)}+${secsR.toFixed(2)}`); u.secs += secsR; u.max_end = Math.max(u.max_end, at + secsR);
    bed = at % durs[m];
  }
  plan.set(seg.id, { secs: secsR, vo, pending: !!(AU && seg.narration_name && !vo), bed, music: m });
}
writeFileSync(join(WORK, "music-usage.json"), JSON.stringify(Object.fromEntries(Object.entries(usage).map(([k, u]) => [k, { ...u, file_secs: durs[k], loops: u.max_end > durs[k] + 1e-6 }])), null, 1));
const hashOf = o => createHash("sha256").update(JSON.stringify([o, plan.get(o.id) || null, W, H, FPS, ENC, AU, fileSig(MUSIC), fileSig((plan.get(o.id) || {}).music), spec.people, spec.source,
  readFileSync(join(ROOT, "templates", o.template || "frame.html"), "utf8"), fileSig(o.narration)])).digest("hex").slice(0, 16);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H } });
async function load(template) {
  await page.goto("file://" + join(ROOT, "templates", template));
  await page.evaluate(() => document.fonts.ready);
}
async function shot(path, transparent) { await page.screenshot({ path, omitBackground: !!transparent }); }

async function renderCard(seg, dir) {
  const p = plan.get(seg.id), D = p.secs;
  await load(seg.template);
  if (seg.css) await page.addStyleTag({ content: seg.css });
  const missing = await page.evaluate(set => {
    const miss = [];
    for (const [sel, html] of Object.entries(set || {})) { const el = document.querySelector(sel); if (!el) miss.push(sel); else el.innerHTML = html; }
    return miss;
  }, seg.set);
  if (missing.length) throw new Error(`${seg.id}: selectors not in ${seg.template}: ${missing.join(", ")}`);
  if (p.pending) await page.evaluate(name => {
    const d = document.createElement("div");
    d.textContent = `NARRATION PENDING · ${name}.wav`;
    d.style.cssText = "position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:99;font:800 30px JetBrains Mono,Mono,monospace;background:#FFE8A3;color:#1E1F22;padding:6px 16px;border:3px solid #1E1F22;white-space:nowrap";
    document.body.appendChild(d);
  }, seg.narration_name);
  const png = join(dir, "card.png"); await shot(png, false);
  const vin = ["-loop", "1", "-framerate", String(FPS), "-t", D.toFixed(3), "-i", png];
  if (!AU) return [...vin, "-f", "lavfi", "-t", D.toFixed(3), "-i", `anullsrc=r=${ENC.audio_rate}:cl=stereo`, ...VCODEC, ...ACODEC, "-shortest"];
  const F = AU.bed_fade, R = ENC.audio_rate, st = "aformat=sample_fmts=fltp:channel_layouts=stereo";
  const bedGain = AU.bed_alone_lufs - lufsOf(p.music);
  const ins = [...vin, "-stream_loop", "-1", "-ss", p.bed.toFixed(3), "-i", p.music];
  const f = [`[1:a]atrim=0:${D.toFixed(3)},asetpts=PTS-STARTPTS,aresample=${R},${st},volume=${bedGain.toFixed(2)}dB,afade=t=in:d=${F},afade=t=out:st=${(D - F).toFixed(3)}:d=${F}[bed0]`];
  if (p.vo) {
    ins.push("-i", p.vo);
    const g = AU.narration_lufs - lufsOf(p.vo), dl = Math.round(AU.vo_start * 1000);
    f.push(`[2:a]aresample=${R},${st},volume=${g.toFixed(2)}dB,adelay=${dl}:all=1,apad=whole_dur=${D.toFixed(3)},atrim=0:${D.toFixed(3)},asplit=2[nar][key]`);
    // duck the bed from bed_alone_lufs toward bed_under_vo_lufs while the narrator speaks
    const ratio = Math.max(2, Math.min(20, (AU.bed_alone_lufs - AU.bed_under_vo_lufs) / 1.2));
    f.push(`[bed0][key]sidechaincompress=threshold=0.02:ratio=${ratio.toFixed(1)}:attack=40:release=450[bed]`);
    f.push(`[bed][nar]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=0[a]`);
  } else f.push(`[bed0]alimiter=limit=0.84:level=0[a]`);
  return [...ins, "-filter_complex", f.join(";"), "-map", "0:v", "-map", "[a]", "-t", D.toFixed(3), ...VCODEC, ...ACODEC];
}

// hearing time -> output time inside one footage segment
function rangesOf(seg) {
  const a = secs(seg.in), b = secs(seg.out);
  const keep = (seg.keep && seg.keep.length ? seg.keep : [[seg.in, seg.out]]).map(([x, y]) => [secs(x), secs(y)]);
  let cum = 0; const out = [];
  for (const [x, y] of keep) { if (x < a || y > b || y <= x) throw new Error(`${seg.id}: keep range ${x}-${y} outside ${a}-${b}`); out.push({ x, y, o: cum }); cum += y - x; }
  return { a, b, ranges: out, total: cum };
}

const CHIP = { "MADE SMALLER": "c-smaller", "STRAIGHT": "c-straight", "MADE BIGGER": "c-bigger" };
async function renderFootage(seg, dir, stillAt) {
  if (seg.captions_pending) throw new Error(`${seg.id}: captions pending (long-lines-v1.json not in yet); not rendered`);
  const { a, ranges, total } = rangesOf(seg);
  const lines = seg.lines.map(l => ({ ...l, s: secs(l.at), e: secs(l.until) }));
  const labels = (seg.labels || []).map(l => ({ ...l, s: secs(l.at), e: secs(l.until) }));
  for (const l of lines) if (!spec.people[l.speaker]) throw new Error(`${seg.id}: unknown speaker ${l.speaker}`);
  const scored = lines.filter(l => l.speaker === "huang" && l.call !== undefined);
  const v2 = (seg.template || "frame.html") !== "frame.html", v3 = seg.template === "frame-v3.html";
  const dial = (seg.dial || []).map(d => ({ ...d, s: secs(d.at) })), hows = (seg.hows || []).map(h => ({ ...h, s: secs(h.at), e: secs(h.until) }));
  const cuts = new Set();
  for (const r of ranges) { cuts.add(r.x); cuts.add(r.y); }
  for (const l of [...lines, ...labels]) { cuts.add(l.s); cuts.add(l.e); if (l.line_until) cuts.add(secs(l.line_until)); }
  for (const x of seg.counts || []) { cuts.add(secs(x.until)); if (x.at) cuts.add(secs(x.at)); }
  for (const d of dial) cuts.add(d.s);
  for (const h of hows) { cuts.add(h.s); cuts.add(h.e); }
  const pts = stillAt !== undefined ? [stillAt - 0.001, stillAt + 0.001] : [...cuts].sort((p, q) => p - q);
  const states = [];
  const pngFor = new Map();
  await load(seg.template || "frame.html");
  await page.addStyleTag({ content: "html,body{background:transparent!important}.foot{display:none!important}" });
  for (let i = 0; i < pts.length - 1; i++) {
    const s = pts[i], e = pts[i + 1], mid = (s + e) / 2;
    const r = ranges.find(r => mid > r.x && mid < r.y); if (!r) continue;
    const line = lines.find(l => mid >= l.s && mid < l.e);
    const prev = [...lines].reverse().find(l => l.s <= mid) || lines[0];
    let spk = (line || prev || { speaker: "huang" }).speaker;
    if (v3 && spk === "other") throw new Error(`${seg.id}: unattributed caption at ${mid}; the spec must name the speaker or CROSSTALK`);
    const who = spec.people[spk];
    const label = labels.find(l => mid >= l.s && mid < l.e);
    const st = { whoStyle: who.style || "", ch: seg.chapter, nm: who.name, role: who.role + (seg.sublabel && spk === "huang" ? ` · ${seg.sublabel}` : ""),
      tag: tc(line ? line.s : s), cap: line ? line.text : "", note: label ? label.text : "", notePos: label ? label.pos || "" : "", v2, box: seg.box || "reading", reading: seg.reading };
    if (v3) {
      // v3 counts a claim from the moment its line starts, so the count, the needle and HOW move together
      const ended = (seg.counts || []).filter(x => secs(x.at ?? x.until) <= mid + 1e-6);
      const sm = ended.filter(l => l.call === "MADE SMALLER").length, bg = ended.filter(l => l.call === "MADE BIGGER").length;
      st.count = ended.length ? `${sm} of ${ended.length}<small>made smaller${bg ? ` <span class=bg>· ${bg} bigger</span>` : ""}</small>` : `0 of 0<small>claims so far</small>`;
      st.countDim = !ended.length;
      const d = [...dial].reverse().find(x => x.s <= mid + 1e-6);
      st.angle = d ? { down: -60, over: 60 }[d.pos] || 0 : 0; st.needleDim = !d;
      const h = hows.find(x => mid >= x.s && mid < x.e);
      st.how = h ? `<b class=${h.kind}>HOW</b>${h.text}` : "";
      st.lean = (seg.counts || []).map(x => secs(x.at ?? x.until) <= mid + 1e-6 && x.appeal ? x.appeal : "");
      delete st.tag;
    } else if (v2) {
      // counts: seg.counts (scored lines by c8 index, each counted once its line has ended); older specs count captions
      const ended = seg.counts ? seg.counts.filter(x => secs(x.until) <= mid + 1e-6)
        : [...new Map(scored.map(l => [l.idx ?? l.s, l])).values()].filter(l => (l.line_until ? secs(l.line_until) : l.e) <= mid + 1e-6);
      const ph = ended.some(l => !CHIP[l.call]);
      st.cnt = ph ? `MADE SMALLER<br><span class=ph>PLACEHOLDER</span> OF ${ended.length}` : `MADE SMALLER ${ended.filter(l => l.call === "MADE SMALLER").length} OF ${ended.length}`;
      st.call = line && line.call !== undefined ? line.call : "";
      st.chip = st.call ? (CHIP[st.call] || "c-ph") : "";
      st.callText = st.call ? (CHIP[st.call] ? st.call : "PLACEHOLDER") : "";
    }
    const key = JSON.stringify(st);
    if (!pngFor.has(key)) {
      const png = join(dir, `state-${String(pngFor.size).padStart(4, "0")}.png`);
      await page.evaluate(st => {
        const q = s => document.querySelector(s);
        if (st.ch) { q(".tab").classList.remove("hide"); q(".tab .n").textContent = st.ch.n; q(".tab .t").textContent = st.ch.title; }
        else q(".tab").classList.add("hide");
        q(".who").classList.toggle("crosstalk", st.whoStyle === "crosstalk");
        q(".who .nm").innerHTML = st.nm; q(".who .role").textContent = st.role; if (st.tag !== undefined) q(".who .tag").textContent = st.tag;
        q(".cap").innerHTML = st.cap;
        q(".note").style.display = st.note ? "" : "none"; q(".note .nt").textContent = st.note;
        if (st.notePos === "left") { q(".note").style.left = "48px"; q(".note").style.right = "auto"; } else { q(".note").style.left = ""; q(".note").style.right = ""; }
        if (st.angle !== undefined) {
          q(".live").classList.toggle("hide", st.box === "hidden");
          q(".count").innerHTML = st.count; q(".count").classList.toggle("dim", st.countDim);
          const n = q("#needle"); n.setAttribute("transform", `rotate(${st.angle} 100 104)`); n.style.opacity = st.needleDim ? 0.25 : 1;
          q(".how").innerHTML = st.how;
          const C = { reasoning: "#2F7F86", trust: "#B7AE8E", emotion: "#C05A16" };
          q(".lean2").innerHTML = st.lean.map(a => a ? `<i style="background:${C[a]};border-color:${C[a]}"></i>` : "<i></i>").join("");
          return;
        }
        if (!st.v2) { q(".live .num").innerHTML = `<span class=ph>${st.reading}</span>`; return; }
        q(".live").classList.toggle("hide", st.box === "hidden");
        q(".live .cnt").innerHTML = st.cnt;
        const c = q(".chip"); c.className = "chip " + st.chip; c.textContent = st.callText;
      }, st);
      await shot(png, true);
      pngFor.set(key, png);
    }
    const prevState = states[states.length - 1];
    if (prevState && prevState.png === pngFor.get(key)) prevState.dur += e - s; else states.push({ png: pngFor.get(key), dur: e - s });
  }
  if (stillAt !== undefined) return states[0] && states[0].png;
  const sum = states.reduce((t, x) => t + x.dur, 0);
  if (Math.abs(sum - total) > 0.01) throw new Error(`${seg.id}: overlay timeline ${sum} != footage ${total}`);
  const list = join(dir, "overlay.ffconcat");
  writeFileSync(list, "ffconcat version 1.0\n" + states.map(x => `file '${x.png}'\nduration ${x.dur.toFixed(3)}`).join("\n") + `\nfile '${states.at(-1).png}'\n`);
  const src = ["-ss", String(a), "-t", String(secs(seg.out) - a), "-i", SRC];
  const at = ranges.map((r, i) => `[0:a]atrim=start=${(r.x - a).toFixed(3)}:end=${(r.y - a).toFixed(3)},asetpts=PTS-STARTPTS[a${i}]`);
  const acat = `${at.join(";")};${ranges.map((_, i) => `[a${i}]`).join("")}concat=n=${ranges.length}:v=0:a=1[a]`;
  let norm = "";
  if (AU) { const ln = loudnormPass(src, acat, AU.hearing_lufs, -2); norm = ln.filter + ","; seg._measured = ln.measured; }
  const f = [];
  ranges.forEach((r, i) => {
    f.push(`[0:v]trim=start=${(r.x - a).toFixed(3)}:end=${(r.y - a).toFixed(3)},setpts=PTS-STARTPTS[v${i}]`);
    f.push(`[0:a]atrim=start=${(r.x - a).toFixed(3)}:end=${(r.y - a).toFixed(3)},asetpts=PTS-STARTPTS[a${i}]`);
  });
  f.push(`${ranges.map((_, i) => `[v${i}][a${i}]`).join("")}concat=n=${ranges.length}:v=1:a=1[vc][ac]`);
  f.push(`[vc]scale=${W}:${H}:flags=lanczos,fps=${FPS},setsar=1[vb]`);
  f.push(`[1:v]fps=${FPS},format=rgba[ov]`);
  f.push(`[vb][ov]overlay=0:0:eof_action=repeat,format=yuv420p[v]`);
  f.push(`[ac]${norm}aresample=${ENC.audio_rate},aformat=channel_layouts=stereo,afade=t=in:d=${ENC.fade},afade=t=out:st=${(total - ENC.fade).toFixed(3)}:d=${ENC.fade}[a]`);
  return [...src, "-f", "concat", "-safe", "0", "-i", list,
    "-filter_complex", f.join(";"), "-map", "[v]", "-map", "[a]", "-t", total.toFixed(3), ...VCODEC, ...ACODEC];
}

// --stills=<json>: [{seg, at?, out}] -> full-frame PNGs (footage: overlay at hearing time `at` over the source frame; card: the card)
const STILLS = (args.find(a => a.startsWith("--stills=")) || "").slice(9);
if (STILLS) {
  for (const j of JSON.parse(readFileSync(STILLS, "utf8"))) {
    const seg = spec.segments.find(x => x.id === j.seg); if (!seg) throw new Error("no segment " + j.seg);
    const dir = join(WORK, "still-" + seg.id); mkdirSync(dir, { recursive: true });
    if (seg.type === "card") { await renderCard(seg, dir); run("cp", [join(dir, "card.png"), j.out]); }
    else {
      const t = secs(j.at), png = await renderFootage(seg, dir, t);
      run("ffmpeg", ["-v", "error", "-y", "-ss", String(t), "-i", SRC, "-i", png, "-filter_complex", `[0:v]scale=${W}:${H}:flags=lanczos,setsar=1[b];[b][1:v]overlay=0:0`, "-frames:v", "1", j.out]);
    }
    console.log("still", j.out);
  }
  await browser.close(); process.exit(0);
}
const done = [], failed = [];
const t0 = Date.now();
try {
  for (const seg of spec.segments) {
    const out = join(SEG_DIR, `${seg.id}.mp4`), hf = join(SEG_DIR, `${seg.id}.hash`), h = hashOf(seg);
    done.push(out);
    if (only.length && !only.includes(seg.id)) continue;
    if (!FORCE && existsSync(out) && existsSync(hf) && readFileSync(hf, "utf8") === h) { console.log(`skip ${seg.id} (unchanged)`); continue; }
    if (seg.captions_pending) { console.log(`wait ${seg.id} (captions pending)`); failed.push(seg.id); continue; }
    const dir = join(WORK, seg.id); rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true });
    const ts = Date.now();
    try {
      const argv = seg.type === "card" ? await renderCard(seg, dir) : seg.type === "footage" ? await renderFootage(seg, dir) : (() => { throw new Error("unknown type " + seg.type); })();
      const part = out + ".part.mp4";
      run("ffmpeg", ["-y", "-hide_banner", "-loglevel", "error", ...argv, "-movflags", "+faststart", part]);
      const d = probeDur(part);
      renameSync(part, out); writeFileSync(hf, h);
      const p = plan.get(seg.id);
      console.log(`made ${seg.id}: ${d.toFixed(2)} s of output in ${((Date.now() - ts) / 1000).toFixed(1)} s${seg._measured !== undefined ? ` (hearing measured ${seg._measured} LUFS)` : ""}${p && p.pending ? " NARRATION PENDING" : ""}`);
    } catch (e) { console.log(`FAIL ${seg.id}: ${e.message.split("\n")[0]}`); failed.push(seg.id); }
  }
} finally { await browser.close(); }

if (!NO_CONCAT && !only.length) {
  const final = join(ROOT, spec.output.file);
  if (failed.length) throw new Error(`not concatenating: ${failed.length} segment(s) missing: ${failed.join(", ")}`);
  if (existsSync(final)) throw new Error(`${final} exists; bump spec.output.file instead of overwriting`);
  const list = join(WORK, "concat.txt");
  writeFileSync(list, done.map(f => `file '${f}'`).join("\n") + "\n");
  if (!AU) run("ffmpeg", ["-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", "-movflags", "+faststart", final]);
  else {
    const raw = join(WORK, "program-raw.mp4");
    run("ffmpeg", ["-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", raw]);
    const ln = loudnormPass(["-i", raw], "[0:a]anull[a]", AU.program_lufs, AU.program_tp);
    // the encoder can overshoot the limiter; measure the encoded true peak and retry with a lower ceiling until it holds
    let tp = Infinity;
    for (let margin = 1.0; margin <= 4.0 && tp > AU.program_tp; margin += 1.0) {
      const lim = Math.pow(10, (AU.program_tp - margin) / 20).toFixed(4);
      run("ffmpeg", ["-y", "-hide_banner", "-loglevel", "error", "-i", raw, "-map", "0:v", "-map", "0:a", "-c:v", "copy",
        "-af", `${ln.filter},aresample=192000,alimiter=limit=${lim}:attack=1:release=50:level=0,aresample=${ENC.audio_rate}`, ...ACODEC, "-movflags", "+faststart", final]);
      const err = spawnSync("ffmpeg", ["-hide_banner", "-nostats", "-i", final, "-af", "ebur128=peak=true", "-f", "null", "-"], { encoding: "utf8", maxBuffer: 1 << 26 }).stderr;
      tp = Number([...err.matchAll(/Peak:\s+(-?[\d.]+) dBFS/g)].at(-1)[1]);
      console.log(`final pass: limiter ${(AU.program_tp - margin).toFixed(1)} dBFS -> true peak ${tp} dBTP`);
    }
    if (tp > AU.program_tp) throw new Error(`true peak ${tp} still above ${AU.program_tp}`);
    rmSync(raw);
    console.log(`program measured ${ln.measured} LUFS before the final pass; now ${lufsOf(final)} LUFS`);
  }
  console.log(`wrote ${final}: ${probeDur(final).toFixed(2)} s`);
}
console.log(`wall clock ${((Date.now() - t0) / 1000).toFixed(1)} s${failed.length ? `; not rendered: ${failed.join(", ")}` : ""}`);
