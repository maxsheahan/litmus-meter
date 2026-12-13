// render23w5b (2026-12-07, render 4) = render23w5.mjs with its windows rendered by render23w4w.mjs instead of render23w4.mjs (search
// "w5b"). Why: render 3's full check (check-v3 items 1 and 33) found the first two frames of every window composited without the page
// (window mode only; the page PNGs were right). render23w4w starts the page input 4 frames before the window (RENDER23W4-NOTES.md).
// A first draft snapped cuts to static-page frames instead; measured, that could not help (the page is missing, not stale), so the
// cuts are render23w5's. render23w5.mjs is kept as it was.
// --- render23w5's header follows ---
// render23w5 (2026-12-07, LITMUS weekly long-form): a segment cache over render23w4 (render23w4.mjs is called, never edited).
// Usage: NODE_PATH=<dir with playwright> node render23w5.mjs <spec.json> <out.mp4> <fontsource-dir> --mix <mix.m4a> [--workers N] [--seg-dir DIR] [--force]
// Port of ~/litmus-shorts-work/huang-long/render/render.mjs's resume cache (segments/<id>.mp4 + <id>.hash, .part renamed only on
// ffmpeg exit 0, a matching hash skips the segment, concat -c copy), adapted to the long-form's one-page timeline:
//  1. Segments: the opening (s00-open), then the body cut at every slate start and end, every clip start, the close and the end card
//     (body frames, snapped to 1/30 s; a piece under 1 s joins the piece before it).
//  2. Hash per segment, sha256 over: the segment's frame range; the page's state on EVERY frame of the segment (frame(t) is run in the
//     page with no screenshot and the body's outerHTML hashed in the page, 64-bit FNV-1a, with every subtree at inline opacity 0 or
//     display none reduced to its tag and id (first proof run: every slate sits in the DOM, hidden, all film long, so one card's text
//     changed all 32 body hashes): what the page draws is the DOM, so a changed card
//     text changes exactly the frames that show it, and carried state such as a held needle or a count is caught where it shows);
//     the template text; the fonts directory listing (name + size); render23w4.mjs's bytes; the encode settings; the footage file
//     signature (size, mtime, sha256 of its first and last MiB) and the footage clock (voice start/end/lead, close, videoUntil, the slate
//     windows); every image file the spec names. The opening's hash: the opening spec block, the template, the fonts and its footage.
//  3. A body segment renders through `node render23w4.mjs <spec> <part> <fonts> --workers 1 --from A --to B` (23w4 edit 4: window
//     mode, video only, the full render's graph with the page input shifted), up to --workers segments at once. The opening renders here
//     with 23w4's opening graph, video only. Each part is remuxed -c copy with -video_track_timescale 15360 (lessons ~5323: concat does
//     not rescale between timescales), its frame count checked, then renamed to segments/<id>.mp4 and its hash written.
//  4. Join: concat demuxer, -c copy, video only. Proved before the mix goes on: frame count = opening + body frames, every video PTS step
//     exactly 1/30 s (no step other than 512 ticks at 15360), each segment's first frame at its expected time. Then the mix (AAC) is muxed
//     -c copy; video and audio durations must agree within one frame, else exit 1.
//  5. Static frames: written to <seg-dir>/static.json: per segment, how many frames have a page DOM identical to the frame before
//     (no needle, bar, caption or card motion on the page; footage may still move under it).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync, mkdirSync, existsSync, renameSync, rmSync, readdirSync, statSync, openSync, readSync, closeSync } from "node:fs";
import { spawn, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ARGV = process.argv.slice(2);
const [specPath, outPath, fonts] = ARGV;
const USAGE = "usage: node render23w5b.mjs <spec.json> <out.mp4> <fontsource-dir> --mix <mix.m4a> [--workers N] [--seg-dir DIR] [--force] [--dry]";
if (!specPath || !outPath || !fonts) { console.error(USAGE); process.exit(2); }
const OPT = { workers: 4, segDir: null, force: false, mix: null };
for (let i = 3; i < ARGV.length; i++) {
  const a = ARGV[i], v = ARGV[i + 1];
  if (a === "--workers") { OPT.workers = Number(v); i++; if (!Number.isInteger(OPT.workers) || OPT.workers < 1 || OPT.workers > 16) { console.error("--workers takes 1-16. " + USAGE); process.exit(2); } }
  else if (a === "--seg-dir") { if (!v) { console.error(USAGE); process.exit(2); } OPT.segDir = resolve(v); i++; }
  else if (a === "--mix") { if (!v || !existsSync(v)) { console.error("--mix needs an existing file. " + USAGE); process.exit(2); } OPT.mix = resolve(v); i++; }
  else if (a === "--force") OPT.force = true;
  else if (a === "--dry") OPT.dry = true;   // print each segment's id, frames and hash as JSON and stop (no render, nothing written but static.json)
  else { console.error("unknown argument " + a + ". " + USAGE); process.exit(2); }
}
if (!OPT.mix && !OPT.dry) { console.error("--mix is required (the program audio is muxed -c copy). " + USAGE); process.exit(2); }
if (!OPT.dry && existsSync(outPath)) { console.error("refusing to overwrite " + outPath + " (versioned names only)"); process.exit(2); }

const here = dirname(fileURLToPath(import.meta.url)), W4 = join(here, "render23w4w.mjs")   /* w5b */;
const FPS = 30, TS = 15360, STEP = TS / FPS, W = 1920, H = 1080;
const specAbs = resolve(specPath), specDir = dirname(specAbs), spec = JSON.parse(readFileSync(specAbs, "utf8"));
const SEG = OPT.segDir || join(dirname(resolve(outPath)), "segments"); mkdirSync(SEG, { recursive: true });
const sha = (x) => createHash("sha256").update(x).digest("hex");
const tplText = readFileSync(join(here, spec.template || "template.html"), "utf8");
const fontsSig = readdirSync(fonts, { recursive: true }).sort().map((f) => { const p = join(fonts, String(f)); const s = statSync(p); return s.isFile() ? `${f}:${s.size}` : ""; }).join("|");
function fileSig(p) {   // size, mtime, sha256 of the first and last MiB
  const s = statSync(p), fd = openSync(p, "r"), n = Math.min(1 << 20, s.size), a = Buffer.alloc(n), b = Buffer.alloc(n);
  readSync(fd, a, 0, n, 0); readSync(fd, b, 0, n, s.size - n); closeSync(fd);
  return `${s.size}:${s.mtimeMs}:${sha(Buffer.concat([a, b]))}`;
}
const imgSigs = [...new Set(JSON.stringify(spec).match(/[\w./-]+\.(?:jpg|jpeg|png|webp)/gi) || [])].sort().map((p) => { const q = resolve(specDir, p); return existsSync(q) ? `${p}:${fileSig(q)}` : `${p}:missing`; });
const ENC = "libx264 medium crf18 yuv420p r30 (render23w4w window mode, page from F0-4); remux -c copy ts15360";
const W4SIG = sha(readFileSync(W4));

// ---- the page: T, and the per-frame DOM hash ----
const tmp = mkdtempSync(join(tmpdir(), "w5-")), page_html = join(tmp, "page.html");
writeFileSync(page_html, tplText.replaceAll("FONTS", "file://" + resolve(fonts)));
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await page.goto("file://" + page_html); await page.evaluate(() => document.fonts.ready);
const T = await page.evaluate((s) => setup(s), spec);
const OPEN = spec.opening ? spec.opening.secs : 0, OPEN_F = Math.round(OPEN * FPS);
if (Math.abs(OPEN_F / FPS - OPEN) > 1e-3) { console.error(`opening ${OPEN}s is not a whole number of frames`); process.exit(1); }
const frames = Math.ceil(T.total * FPS);
const t0 = Date.now(), fh = new Array(frames);
for (let s = 0; s < frames; s += 500) {
  const hs = await page.evaluate(([x, y, fps]) => {
    const h64 = (str) => { let a = 0x811c9dc5, b = 0x01000193 ^ 0x5bd1e995; for (let i = 0; i < str.length; i++) { const c = str.charCodeAt(i); a = Math.imul(a ^ c, 16777619) >>> 0; b = Math.imul(b ^ c, 2246822519) >>> 0; } return a.toString(16).padStart(8, "0") + b.toString(16).padStart(8, "0"); };
    // a subtree at inline opacity 0 or display none draws nothing: it enters the hash as its tag and id only, so a card's text
    // (every slate is in the DOM all film long, hidden) counts only on the frames where that card can be seen
    const state = () => { let s = document.body.outerHTML; const hid = [];
      for (const e of document.body.querySelectorAll("[style]")) { if ((e.style.opacity === "0" || e.style.display === "none") && !hid.some((h) => h.contains(e))) hid.push(e); }
      for (const e of hid) s = s.replace(e.outerHTML, `<${e.tagName} hidden-id=${e.id}>`); return s; };
    const out = []; for (let f = x; f < y; f++) { frame(f / fps); out.push(h64(state() + "|" + (document.documentElement.getAttribute("style") || ""))); } return out;
  }, [s, Math.min(frames, s + 500), FPS]);
  hs.forEach((h, k) => { fh[s + k] = h; });
}
console.error(`page state hashed: ${frames} body frames in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
const openPng = join(tmp, "open.png");
if (OPEN) { await page.evaluate(() => { document.body.classList.remove("slated"); openingLayer(); }); await page.screenshot({ path: openPng, omitBackground: true }); }
await browser.close();

// ---- segments ----
const C = [0, frames];
for (const [a, b] of T.slates || []) C.push(Math.round(a * FPS), Math.round(b * FPS));
for (const c of spec.clips || []) C.push(Math.round((T.voice.lead + (c.at - T.voice.start)) * FPS));
C.push(Math.round(T.close * FPS), Math.round(T.endcard * FPS));
let cuts = [...new Set(C.filter((f) => f >= 0 && f <= frames))].sort((x, y) => x - y);
const merged = [cuts[0]];
for (const f of cuts.slice(1)) { if (f - merged.at(-1) < FPS && f !== frames) continue; if (f === frames && f - merged.at(-1) < FPS && merged.length > 1) merged.pop(); merged.push(f); }
cuts = merged;
const footClock = { voice: T.voice, close: T.close, videoUntil: T.videoUntil, endcard: T.endcard, slates: T.slates, footage: fileSig(resolve(specDir, spec.voice.video)) };
const segs = [];
if (OPEN) segs.push({ id: "s00-open", kind: "open", a: 0, b: OPEN_F, hash: sha(JSON.stringify(["open", spec.opening, OPEN_F, sha(tplText), fontsSig, fileSig(resolve(specDir, spec.opening.footage)), sha(readFileSync(openPng)), ENC])) });
for (let i = 0; i + 1 < cuts.length; i++) {
  const a = cuts[i], b = cuts[i + 1];
  segs.push({ id: `s${String(i + 1).padStart(2, "0")}-f${String(a).padStart(5, "0")}`, kind: "body", a, b,
    hash: sha(JSON.stringify(["body", a, b, fh.slice(a, b), sha(tplText), fontsSig, W4SIG, ENC, footClock, imgSigs, OPEN])) });
}
// static frames: page DOM identical to the frame before
const stat = segs.filter((s) => s.kind === "body").map((s) => { let n = 0; for (let f = s.a + 1; f < s.b; f++) if (fh[f] === fh[f - 1]) n++; return { id: s.id, frames: s.b - s.a, static: n, pct: +(100 * n / (s.b - s.a)).toFixed(1) }; });
writeFileSync(join(SEG, "static.json"), JSON.stringify({ spec: specPath, total_frames: frames, static_frames: stat.reduce((x, s) => x + s.static, 0), segments: stat }, null, 1));

if (OPT.dry) { console.log(JSON.stringify(segs.map((s) => ({ id: s.id, a: s.a, b: s.b, hash: s.hash })))); process.exit(0); }
// ---- render what changed ----
const run = (cmd, args) => new Promise((res, rej) => { const p = spawn(cmd, args, { stdio: ["ignore", "ignore", "pipe"], env: process.env }); let e = ""; p.stderr.on("data", (d) => { e += d; }); p.on("close", (c) => c === 0 ? res(e) : rej(new Error(`${cmd} exit ${c}: ${e.slice(-800)}`))); });
const probeFrames = (p) => Number(spawnSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], { encoding: "utf8" }).stdout.trim());
const todo = segs.filter((s) => OPT.force || !existsSync(join(SEG, s.id + ".mp4")) || !existsSync(join(SEG, s.id + ".hash")) || readFileSync(join(SEG, s.id + ".hash"), "utf8").trim() !== s.hash);
console.error(`segments: ${segs.length}, to render: ${todo.length} (${todo.map((s) => s.id).join(", ") || "none"}), cached: ${segs.length - todo.length}`);
async function renderSeg(s) {
  const raw = join(SEG, s.id + ".raw.mp4"), part = join(SEG, s.id + ".part.mp4"), out = join(SEG, s.id + ".mp4"), t1 = Date.now();
  rmSync(raw, { force: true }); rmSync(part, { force: true });
  if (s.kind === "open") await run("ffmpeg", ["-v", "error", "-y", "-t", String(OPEN), "-i", resolve(specDir, spec.opening.footage), "-i", openPng, "-filter_complex",
    `[0:v]fps=${FPS},scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1[o0];[o0][1:v]overlay=0:0,format=yuv420p,setsar=1[v]`, "-map", "[v]",
    "-frames:v", String(OPEN_F), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-an", raw]);
  else await run("node", [W4, specAbs, raw, fonts, "--workers", "1", "--from", (OPEN + s.a / FPS).toFixed(6), "--to", (OPEN + s.b / FPS).toFixed(6)]);
  await run("ffmpeg", ["-v", "error", "-y", "-i", raw, "-map", "0:v", "-c", "copy", "-video_track_timescale", String(TS), "-movflags", "+faststart", part]);
  const n = probeFrames(part); if (n !== s.b - s.a) throw new Error(`${s.id}: ${n} frames, expected ${s.b - s.a}`);
  rmSync(raw); renameSync(part, out); writeFileSync(join(SEG, s.id + ".hash"), s.hash + "\n");
  console.error(`rendered ${s.id} (${s.b - s.a} frames) in ${((Date.now() - t1) / 1000).toFixed(1)}s`);
}
const queue = [...todo]; let failed = null;
await Promise.all(Array.from({ length: Math.min(OPT.workers, queue.length) }, async () => { while (queue.length && !failed) { const s = queue.shift(); try { await renderSeg(s); } catch (e) { failed = e; } } }));
if (failed) { console.error("render23w5: " + failed.message + " (not concatenating)"); process.exit(1); }

// ---- join, prove, mux ----
const list = join(tmp, "concat.txt"), vOnly = join(tmp, "video.mp4");
writeFileSync(list, segs.map((s) => `file '${join(SEG, s.id + ".mp4")}'`).join("\n") + "\n");
const tbs = new Set(segs.map((s) => spawnSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=time_base,r_frame_rate,width,height,pix_fmt,profile", "-of", "csv=p=0", join(SEG, s.id + ".mp4")], { encoding: "utf8" }).stdout.trim()));
if (tbs.size !== 1) { console.error("segments differ in timescale/format: " + [...tbs].join(" / ")); process.exit(1); }
await run("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", "-video_track_timescale", String(TS), vOnly]);
const pts = spawnSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts", "-of", "csv=p=0", vOnly], { encoding: "utf8", maxBuffer: 1 << 28 }).stdout.trim().split("\n").map(Number).sort((x, y) => x - y);
const want = OPEN_F + frames, badStep = pts.findIndex((p, i) => i > 0 && p - pts[i - 1] !== STEP);
const starts = segs.map((s) => ({ id: s.id, at: pts[s.kind === "open" ? 0 : OPEN_F + s.a] / TS, want: (s.kind === "open" ? 0 : OPEN_F + s.a) / FPS }));
const startBad = starts.filter((x) => Math.abs(x.at - x.want) > 1e-6);
if (pts.length !== want || badStep !== -1 || startBad.length) { console.error(`join proof FAILED: frames ${pts.length} (want ${want}), first bad PTS step at packet ${badStep}, segment starts off: ${JSON.stringify(startBad.slice(0, 3))}`); process.exit(1); }
await run("ffmpeg", ["-v", "error", "-y", "-i", vOnly, "-i", OPT.mix, "-map", "0:v", "-map", "1:a", "-c", "copy", "-video_track_timescale", String(TS), "-movflags", "+faststart", outPath]);
const dur = (sel) => Number(spawnSync("ffprobe", ["-v", "error", "-select_streams", sel, "-show_entries", "stream=duration", "-of", "csv=p=0", outPath], { encoding: "utf8" }).stdout.trim());
const vd = dur("v:0"), ad = dur("a:0");
rmSync(tmp, { recursive: true, force: true });
const report = { out: outPath, segments: segs.length, rendered: todo.map((s) => s.id), cached: segs.length - todo.length, frames: pts.length, pts_step: "all 1/30 s", video_s: vd, audio_s: ad, av_delta_frames: +((vd - ad) * FPS).toFixed(2), wall_s: +((Date.now() - t0) / 1000).toFixed(1) };
console.log(JSON.stringify(report));
if (Math.abs(vd - ad) > 1 / FPS) { console.error(`video ${vd}s and audio ${ad}s differ by more than one frame`); process.exit(1); }
