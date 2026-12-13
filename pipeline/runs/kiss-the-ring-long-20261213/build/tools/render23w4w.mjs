// render23w4w (2026-12-07, render 4) = render23w4.mjs + one change to WINDOW mode only (search "23w4w"); the full-render path is unchanged.
//   Window mode composited the page 2 frames late at the window's start: the page PNGs were right (dumped at body 2847-2852, band alpha
//   249 on every one), but the encode's frames 0 and 1 had no page (frame 0 bare paper, frame 1 bare footage), frame 2 on. Found as the
//   one-frame "shots" at render 3's card-to-footage joins (check-v3 item 1) and the dark box at its close (item 33): render23w5 starts a
//   window at every join. Fix: the page input starts PRE = 4 frames before the window (those frames are shot too), shifted by
//   setpts=PTS+P0, and the composite is still trimmed at F0, so the overlay has page frames before the first frame it keeps.
// render23w4 (2026-12-07, LITMUS weekly long-form): render23w3 with the page frames shot by N browsers in parallel (search "23w4").
// Usage: NODE_PATH=<dir with playwright> node render23w4.mjs <spec.json> <out.mp4> <fontsource-dir> [--workers N] [--from S --to S] [--dump DIR] [--no-warm]
//        NODE_PATH=<dir with playwright> node render23w4.mjs <spec.json> <out.mp4> <fontsource-dir> --stills <outdir> <t>...   (23w3's stills, unchanged)
// Same output as render23w3 (same tick/voice track, same filter graph, codec, settings and opening concat); only who shoots the page changes.
// Edits against render23w3.mjs (md5 ea3a1f1b2749166513c1909e364be338):
//  1. --workers N (default 8, 1-32): the body's frame range is split into N contiguous chunks. Worker 0 is 23w3's own browser and page;
//     workers 1..N-1 each launch their own headless Chromium (chromium.launch(), no args, as 23w3) and load the page exactly as 23w3 does
//     (goto, fonts.ready, setup(spec), the .vbox check). Each worker's setup() result must equal worker 0's byte for byte, else exit 1.
//  2. Warm-up: frame() keeps a few caches in the DOM (the caption's font-fit key q.dataset.k, the note stack key, the tag key) and leaves
//     inline styles from earlier frames. Before its first shot, each worker calls frame(f/30) for every frame f before its chunk, inside
//     the page with no screenshot (batches of 2000), so its DOM reaches its first frame in the state 23w3's sequential page is in.
//     --no-warm skips this (diagnostic only; not for a real render).
//  3. Disk first, then ONE ffmpeg pass: every worker writes each PNG (the screenshot buffer, unchanged bytes) to <tmp>/frames/fNNNNNN.png;
//     after the last worker finishes, one ffmpeg reads the numbered files (-f image2 -framerate 30 -start_number F0 -i f%06d.png) with
//     23w3's exact filter graph, codec and output settings. No pipe, so nothing in the encode depends on when a frame arrived (see 8).
//     Cost: the encode no longer overlaps the shoot. Peak disk ~ frames x ~110-170 KB (about 2.8 GB for the long-form); deleted at the end.
//  4. --from S --to S (final-file seconds, like --stills; S >= the opening's length): render only body frames round((S-OPEN)*30) to
//     round((to-OPEN)*30) (end exclusive), video only, no opening, no audio. The graph is 23w3's with the page input shifted by
//     setpts=PTS+F0 and trim=start_frame=F0 after the last overlay, so footage, fades and slate enables keep their full-render clocks.
//     For tests; a full render takes neither flag. render23w3r.mjs carries the same window code for the single-page reference.
//  5. --dump DIR: also keep every page PNG as DIR/fNNNNNN.png (body frame index), for byte comparison. Test only.
//  6. The body ffmpeg's exit status is checked (exit 1 on failure); 23w3 did not check it. Every frame file is checked present first.
//  7. Stills (--stills, 4th argument) are 23w3's code path on worker 0's page, unchanged. Opening PNG (full render) is shot on the page
//     that shot the LAST chunk, after its last frame, which is the state 23w3's page is in when it shoots the opening.
//  8. Every page frame enters ffmpeg as an RGBA PNG. Chromium writes a screenshot as RGBA (PNG color type 6) when any pixel is transparent
//     and as RGB (type 2) when the page is fully opaque (slates, the card, the end card). ffmpeg's CLI rebuilds the whole filter graph
//     whenever an input's pixel format changes (rgba <-> rgb24), and what is in flight at that moment depends on read timing: measured
//     2026-12-07, the same PNG bytes piped at different speeds into 23w3's exact command gave different frames next to a slate start
//     (bare paper, or footage without the page). Here each run of consecutive RGB frames is converted to RGBA PNG (alpha 255, same RGB,
//     lossless) by one ffmpeg per run (constant input format, so no rebuild there either), and every frame file is checked to be type 6
//     before the encode (exit 1 otherwise). The encode then never rebuilds its graph. The page decoder also runs one thread.
// --- render23w3's history follows ---
// render23w3 (2026-12-07, LITMUS weekly long-form, template-wide04: footage full frame, page overlays on top). render23w2 plus (search "23w3"):
//  1. Layer order flipped: paper, then the footage, then the page. (see render23w3.mjs for the full 23w3/23w2/23w/23 history)
//  2. Full render: page frames go to ffmpeg as PNG (alpha kept) instead of JPEG; one filter graph builds paper + footage + page.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright"); // the machine's installed Playwright

import { readFileSync, writeFileSync, mkdtempSync, mkdirSync, copyFileSync, rmSync, existsSync, renameSync, openSync, readSync, closeSync } from "node:fs";
import { spawn } from "node:child_process";
import { writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
const ARGV = process.argv.slice(2);
const [specPath, outPath, fonts, flag, stillDir, ...stillTimes] = ARGV;
const USAGE = "usage: node render23w4.mjs <spec.json> <out.mp4> <fontsource-dir> [--workers N] [--from S --to S] [--dump DIR] [--no-warm] | [--stills <outdir> <t>...]";
if (!specPath || !outPath || !fonts) { console.error(USAGE); process.exit(2); }
if (process.argv.includes("--stills") && (flag !== "--stills" || !stillDir || !stillTimes.length)) { console.error("--stills must be the 4th argument, followed by an out dir and at least one time. " + USAGE); process.exit(2); }   // 23w edit 4
// 23w4 edits 1, 2, 4, 5: options after the three positionals (full-render mode only)
const OPT = { workers: 8, from: null, to: null, dump: null, warm: true };
if (flag !== "--stills") {
  const rest = ARGV.slice(3);
  for (let i = 0; i < rest.length; i++) {
    const a = rest[i], v = rest[i + 1];
    if (a === "--workers") { OPT.workers = Number(v); i++; if (!Number.isInteger(OPT.workers) || OPT.workers < 1 || OPT.workers > 32) { console.error("--workers takes an integer 1-32. " + USAGE); process.exit(2); } }
    else if (a === "--from" || a === "--to") { const x = Number(v); i++; if (v == null || !Number.isFinite(x)) { console.error(a + " takes seconds. " + USAGE); process.exit(2); } OPT[a.slice(2)] = x; }
    else if (a === "--dump") { if (!v) { console.error("--dump takes a directory. " + USAGE); process.exit(2); } OPT.dump = resolve(v); i++; }
    else if (a === "--no-warm") OPT.warm = false;
    else { console.error("unknown argument " + a + ". " + USAGE); process.exit(2); }
  }
  if ((OPT.from == null) !== (OPT.to == null)) { console.error("--from and --to go together. " + USAGE); process.exit(2); }
  if (OPT.from != null && !(OPT.to > OPT.from)) { console.error("--to must be after --from. " + USAGE); process.exit(2); }
}
const W = 1920, H = 1080;   // 23w edit 1
const here = dirname(fileURLToPath(import.meta.url));
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "ols-"));
const page_html = join(tmp, "page.html");
writeFileSync(page_html, readFileSync(join(here, spec.template || "template.html"), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const FPS = 30;
const BG = `color=c=0xF1F0ED:s=1920x1080:r=${FPS}`;   // 23w3 edit 1: the paper under footage and page
const SC = (b) => b.crop ? `scale=${b.w}:${b.crop.full_h},crop=${b.w}:${b.h}:0:${b.crop.top}` : `scale=${b.w}:${b.h}`;
// 23w4 edit 1: one loader for every worker; worker 0's is 23w3's browser and page
async function openPage() {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.goto("file://" + page_html);
  await page.evaluate(() => document.fonts.ready);
  const T = await page.evaluate((s) => setup(s), spec);
  if (T.voice && T.voice.video) { const b = await page.evaluate(() => { const r = document.querySelector(".vbox").getBoundingClientRect(); return { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) }; });   // 23w2 edit 1
    if (b.w % 2 || b.h % 2 || Math.abs(b.w * 9 / 16 - b.h) > 1) { console.error("footage box from .vbox is not even 16:9: " + JSON.stringify(b)); process.exit(2); }
    T.voice.video = b; }
  return { browser, page, T };
}
const W0 = await openPage();
const browser = W0.browser, page = W0.page, T = W0.T;
if (T.voice && T.voice.video) console.error("footage box (from .vbox): " + JSON.stringify(T.voice.video));
const OPEN = spec.opening ? spec.opening.secs : 0;
const FILL = `scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1`;   // 23w edit 2 (was BLUR, the vertical blurred fill)
const SLATES = T.slates || [], inSlate = (tb) => SLATES.some(([a, b]) => tb >= a && tb <= b);   // 23w edit 3
const NOSLATE = SLATES.length ? "*not(" + SLATES.map(([a, b]) => `between(t,${a.toFixed(3)},${b.toFixed(3)})`).join("+") + ")" : "";   // 23w edit 3
const specDir = dirname(resolve(specPath));
async function openingPng(pg, path) { await pg.evaluate(() => { document.body.classList.remove("slated"); openingLayer(); });   // 23w edit 5
  await pg.screenshot({ path, omitBackground: true }); await pg.evaluate(() => document.body.classList.remove("opening")); }
if (flag === "--stills") {   // 23w4 edit 7: 23w3's stills, unchanged
  const run = (a) => { const r = spawnSync("ffmpeg", ["-v", "error", "-y", ...a], { stdio: "inherit" }); if (r.status !== 0) throw new Error("ffmpeg failed"); };
  for (const ts of stillTimes) { const t = Number(ts), out = join(stillDir, `t${ts}.png`), pg = join(tmp, `p${ts}.png`);
    if (t < OPEN) { await openingPng(page, pg);
      run(["-ss", String(t), "-i", resolve(specDir, spec.opening.footage), "-i", pg, "-frames:v", "1", "-filter_complex", `[0:v]${FILL}[v];[v][1:v]overlay=0:0`, out]); continue; }
    const tb = t - OPEN; await page.evaluate((x) => frame(x), tb); await page.screenshot({ path: pg, omitBackground: true });   // 23w3 edit 1
    if (tb < T.videoUntil && !inSlate(tb)) { const b = T.voice.video, at = Math.min(T.voice.end - 0.04, T.voice.start + Math.max(0, tb - T.voice.lead));
      run(["-i", pg, "-ss", String(at), "-i", resolve(specDir, spec.voice.video), "-frames:v", "1", "-filter_complex", `${BG}[bg];[1:v]${SC(b)}[f];[bg][f]overlay=${b.x}:${b.y}:shortest=1[b];[b][0:v]overlay=0:0`, out]); }   // 23w3 edit 1
    else run(["-i", pg, "-frames:v", "1", "-filter_complex", `${BG}[bg];[bg][0:v]overlay=0:0:shortest=1`, out]); }   // 23w3 edit 1
  await browser.close(); console.log(JSON.stringify({ stills: stillTimes.length, open: OPEN, close: OPEN + T.close, endcard: OPEN + T.endcard, total: OPEN + T.total })); process.exit(0);
}
// tick track: a short decaying tone at each moment a score lands
const SR = 48000, n = Math.ceil(T.total * SR), pcm = new Int16Array(n);
for (const at of T.ticks) for (let i = 0; i < SR * 0.09; i++) { const k = Math.floor(at * SR) + i; if (k < n) pcm[k] += Math.round(32767 * 0.22 * Math.exp(-i / (SR * 0.018)) * Math.sin(2 * Math.PI * 740 * i / SR)); }
const wav = Buffer.alloc(44 + n * 2);
wav.write("RIFF", 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write("WAVEfmt ", 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22);
wav.writeUInt32LE(SR, 24); wav.writeUInt32LE(SR * 2, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write("data", 36); wav.writeUInt32LE(n * 2, 40);
Buffer.from(pcm.buffer).copy(wav, 44);
let wavPath = join(tmp, "ticks.wav"); writeFileSync(wavPath, wav);
const WINDOW = OPT.from != null;   // 23w4 edit 4
if (T.voice && !WINDOW) { // the cut span, measured then normalized to -14 LUFS (two passes), placed after the lead-in, padded to the full length
  const src = resolve(dirname(resolve(specPath)), spec.voice.file), cut = ["-ss", String(T.voice.start), "-to", String(T.voice.end), "-i", src];
  const LN = "loudnorm=I=-14:TP=-1.5:LRA=11";
  const m = spawnSync("ffmpeg", ["-hide_banner", "-nostats", ...cut, "-af", LN + ":print_format=json", "-f", "null", "-"], { encoding: "utf8" });
  const j = JSON.parse(m.stderr.slice(m.stderr.lastIndexOf("{"), m.stderr.lastIndexOf("}") + 1));
  const FO = spec.voice.fade_out ?? 0.15, fade = (T.voice.end - T.voice.start - FO).toFixed(3);
  const af = `${LN}:measured_I=${j.input_i}:measured_TP=${j.input_tp}:measured_LRA=${j.input_lra}:measured_thresh=${j.input_thresh}:offset=${j.target_offset}:linear=true,afade=t=in:d=0.08,afade=t=out:st=${fade}:d=${FO},adelay=${Math.round(T.voice.lead * 1000)}:all=1,apad=whole_dur=${T.total.toFixed(3)}`;
  wavPath = join(tmp, "voice.wav");
  const r = spawnSync("ffmpeg", ["-v", "error", "-y", ...cut, "-af", af, "-ar", "48000", "-ac", "2", wavPath], { stdio: "inherit" });
  if (r.status !== 0) { console.error("voice track failed"); process.exit(1); }
}
const frames = Math.ceil(T.total * FPS);
// 23w4 edit 4: the body frame range [F0, F1)
const F0 = WINDOW ? Math.max(0, Math.round((OPT.from - OPEN) * FPS)) : 0;
const F1 = WINDOW ? Math.min(frames, Math.round((OPT.to - OPEN) * FPS)) : frames;
const PRE = 4, P0 = WINDOW ? Math.max(0, F0 - PRE) : F0;   // 23w4w
if (WINDOW && (OPT.from < OPEN || F1 <= F0)) { console.error(`--from/--to must lie inside the body (${OPEN}s to ${(OPEN + T.total).toFixed(3)}s). ` + USAGE); process.exit(2); }
const WIN = (fc) => WINDOW ? fc.replace(/\[b\]\[0:v\]overlay=0:0\[v\]$/, `[0:v]setpts=PTS+${P0}[pw];[b][pw]overlay=0:0,trim=start_frame=${F0},setpts=PTS-STARTPTS[v]`) : fc;   // the page input keeps its full-render clock; everything before F0 is trimmed after the composite
const vid = T.voice?.video ? (() => { // footage: cut to the span, held on its first frame through the lead-in and on its last to the end card
  const b = T.voice.video, src = resolve(dirname(resolve(specPath)), spec.voice.video);
  return ["-ss", String(T.voice.start), "-to", String(T.voice.end), "-i", src, "-filter_complex",
    WIN(`[2:v]fps=${FPS},${SC(b)},tpad=start_duration=${T.voice.lead}:start_mode=clone:stop_duration=30:stop_mode=clone,format=yuva420p,fade=t=out:st=${T.close.toFixed(3)}:d=0.4:alpha=1[f];${BG}[bg];[bg][f]overlay=${b.x}:${b.y}:enable='lt(t,${(T.videoUntil ?? T.endcard).toFixed(3)})${NOSLATE}'[b];[b][0:v]overlay=0:0[v]`), "-map", "[v]", "-map", "1:a"];
})() : ["-filter_complex", WINDOW ? `${BG}[b];[0:v]setpts=PTS+${P0}[pw];[b][pw]overlay=0:0,trim=start_frame=${F0},setpts=PTS-STARTPTS[v]` : `${BG}[bg];[bg][0:v]overlay=0:0:shortest=1[v]`, "-map", "[v]", "-map", "1:a"];   // 23w3 edit 2
if (WINDOW && vid.includes("[b][0:v]overlay=0:0[v]")) { console.error("window graph rewrite failed"); process.exit(1); }
const OUTARGS = WINDOW
  ? ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-an", "-frames:v", String(F1 - F0), "-movflags", "+faststart", outPath]
  : ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-c:a", "aac", "-b:a", "160k", "-shortest", "-t", T.total.toFixed(3), "-movflags", "+faststart", outPath];
// 23w4 edits 1-3, 5: the parallel shoot
const NW = Math.min(OPT.workers, F1 - P0);   // 23w4w: P0
const chunks = Array.from({ length: NW }, (_, k) => [P0 + Math.floor(k * (F1 - P0) / NW), P0 + Math.floor((k + 1) * (F1 - P0) / NW)]);
const fdir = join(tmp, "frames"); mkdirSync(fdir);
if (OPT.dump) mkdirSync(OPT.dump, { recursive: true });
const fpath = (f) => join(fdir, `f${String(f).padStart(6, "0")}.png`);
let failed = null;
const fail = (e) => { if (!failed) { failed = e; console.error("render23w4: " + (e && e.stack || e)); } };
const t0 = Date.now(), WARM_BATCH = 2000;
const PAGE_DEC = ["-threads", "1"];   // 23w4 edit 8
const opaque = new Set();   // 23w4 edit 8: frames Chromium wrote as RGB (IHDR color type at byte 25)
const pages = new Array(NW);
async function worker(k) {
  const [a, b] = chunks[k];
  const W_ = k === 0 ? W0 : await openPage();
  if (k > 0 && JSON.stringify(W_.T) !== JSON.stringify(T)) throw new Error(`worker ${k}: setup() differs from worker 0`);
  pages[k] = W_;
  const pg = W_.page;
  if (OPT.warm) for (let s = 0; s < a; s += WARM_BATCH) await pg.evaluate(([x, y, fps]) => { for (let f = x; f < y; f++) frame(f / fps); }, [s, Math.min(a, s + WARM_BATCH), FPS]);
  console.error(`worker ${k}: frames ${a}-${b - 1}, warm to ${OPT.warm ? a : 0} done at ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  for (let f = a; f < b; f++) {
    if (failed) return;
    await pg.evaluate((t) => frame(t), f / FPS);
    const buf = await pg.screenshot({ type: "png", omitBackground: true });   // 23w3 edit 2
    await writeFile(fpath(f), buf);
    if (buf[25] === 2) opaque.add(f); else if (buf[25] !== 6) throw new Error(`frame ${f}: PNG color type ${buf[25]}, expected 2 or 6`);   // 23w4 edit 8
  }
  console.error(`worker ${k}: shot ${b - a} frames, done at ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
const closeAll = async () => { for (const w of pages) if (w && w !== W0) await w.browser.close().catch(() => {}); await browser.close().catch(() => {}); };
await Promise.all(chunks.map((_, k) => worker(k).catch(fail)));
if (failed) { await closeAll(); rmSync(fdir, { recursive: true, force: true }); process.exit(1); }
for (let f = P0; f < F1; f++) if (!existsSync(fpath(f))) { console.error("missing page frame " + f); await closeAll(); process.exit(1); }   // 23w4 edit 6
if (OPT.dump) for (let f = F0; f < F1; f++) copyFileSync(fpath(f), join(OPT.dump, `f${String(f).padStart(6, "0")}.png`));   // 23w4 edit 5
console.error(`shoot done at ${((Date.now() - t0) / 1000).toFixed(1)}s`);
{ // 23w4 edit 8: RGB runs -> RGBA, in place, one ffmpeg per run (runs in parallel, 8 at a time)
  const runs = []; let s0 = null;
  for (let f = P0; f <= F1; f++) { const o = f < F1 && opaque.has(f); if (o && s0 == null) s0 = f; if (!o && s0 != null) { runs.push([s0, f]); s0 = null; } }
  const cdir = join(tmp, "rgba"); mkdirSync(cdir);
  const conv = ([a, b]) => new Promise((res, rej) => { const p = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2", "-framerate", String(FPS), "-start_number", String(a), "-i", join(fdir, "f%06d.png"), "-frames:v", String(b - a), "-fps_mode", "passthrough", "-pix_fmt", "rgba", "-c:v", "png", "-start_number", String(a), join(cdir, "f%06d.png")], { stdio: ["ignore", "inherit", "inherit"] });
    p.on("close", (c) => { if (c !== 0) return rej(new Error(`rgba run ${a}-${b - 1}: ffmpeg exit ${c}`)); for (let f = a; f < b; f++) renameSync(join(cdir, `f${String(f).padStart(6, "0")}.png`), fpath(f)); res(); }); });
  try { for (let i = 0; i < runs.length; i += 8) await Promise.all(runs.slice(i, i + 8).map(conv)); }
  catch (e) { console.error("render23w4: " + e.message); await closeAll(); process.exit(1); }
  const bad = []; for (let f = P0; f < F1; f++) { const fd = openSync(fpath(f), "r"), h = Buffer.alloc(26); readSync(fd, h, 0, 26, 0); closeSync(fd); if (h[25] !== 6) bad.push(f); }
  if (bad.length) { console.error(`render23w4: ${bad.length} page frames are not RGBA PNG after conversion, first ${bad[0]}`); await closeAll(); process.exit(1); }
  console.error(`rgba: ${opaque.size} opaque frames in ${runs.length} runs converted, all ${F1 - F0} frames RGBA, at ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
// 23w4 edits 3, 8: the page frames from disk, one decoder thread
const code = spawnSync("ffmpeg", ["-v", "error", "-y", "-f", "image2", "-framerate", String(FPS), "-start_number", String(P0), "-c:v", "png", ...PAGE_DEC, "-i", join(fdir, "f%06d.png"), "-i", wavPath, ...vid, ...OUTARGS], { stdio: "inherit" }).status;
if (code !== 0) { console.error("body encode failed, ffmpeg exit " + code); await closeAll(); process.exit(1); }   // 23w4 edit 6
console.error(`encode done at ${((Date.now() - t0) / 1000).toFixed(1)}s`);
if (OPEN && !WINDOW) { // the opening: blurred-fill footage under the transparent opening layer, silent, then the body; one re-encode
  const pg = join(tmp, "open.png"); await openingPng(pages[NW - 1].page, pg); const body = join(tmp, "body.mp4"); spawnSync("mv", [outPath, body]);   // 23w4 edit 7
  const r = spawnSync("ffmpeg", ["-v", "error", "-y", "-t", String(OPEN), "-i", resolve(specDir, spec.opening.footage), "-i", pg, "-f", "lavfi", "-t", String(OPEN), "-i", "anullsrc=r=48000:cl=stereo", "-i", body,
    "-filter_complex", `[0:v]fps=${FPS},${FILL}[o0];[o0][1:v]overlay=0:0,format=yuv420p,setsar=1[o];[3:v]setsar=1[m];[o][2:a][m][3:a]concat=n=2:v=1:a=1[v][au]`,
    "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", outPath], { stdio: "inherit" });
  if (r.status !== 0) { console.error("opening concat failed"); await closeAll(); process.exit(1); } }
await closeAll();
rmSync(fdir, { recursive: true, force: true });
console.log(JSON.stringify({ out: outPath, seconds: +(OPEN + T.total).toFixed(2), close: +(OPEN + T.close).toFixed(3), endcard: +(OPEN + T.endcard).toFixed(3), frames, lines: spec.lines.length, mode: T.voice ? (T.voice.video ? "voice+video" : "voice") : "text", workers: NW, range: [F0, F1], wall_s: +((Date.now() - t0) / 1000).toFixed(1) }));
