// render23w3r (2026-12-07): TEST REFERENCE ONLY. render23w3.mjs (md5 ea3a1f1b...) byte for byte except (search "23w3r"):
//  1. Optional args after the three positionals: --from S --to S [--dump DIR]. Shoots body frames round((S-OPEN)*30) to round((to-OPEN)*30)
//     (end exclusive) on the ONE page, in order, after calling frame(f/30) for every earlier frame with no screenshot (the same warm-up
//     render23w4 gives its workers; 23w3 shoots those frames instead). Video only, no opening, no audio; graph = 23w3's with the page
//     input shifted by setpts=PTS+F0 and trim=start_frame=F0 after the last overlay (render23w4 edit 4, same text). --dump keeps each PNG.
//  2. Without --from/--to it is render23w3 (same code path). Not for real renders.
// render23w3 (2026-12-07, LITMUS weekly long-form, template-wide04: footage full frame, page overlays on top). render23w2 plus (search "23w3"):
//  1. Layer order flipped: paper, then the footage, then the page. render23/23w laid the footage OVER an opaque page screenshot, which
//     would cover every overlay of a full-frame layout. The page is now shot with a transparent background (omitBackground; wide04's body
//     is transparent except its band paper) and laid over the footage; the base under both is a paper (#F1F0ED) color source. Where no
//     footage is up (slates, end card) the page is opaque, as before. Stills and the full render both.
//  2. Full render: page frames go to ffmpeg as PNG (alpha kept) instead of JPEG; one filter graph builds paper + footage + page.
//  3. Usage line names render23w3. Footage box still from .vbox (23w2 edit 1); wide04 gives 0,0 1920x1080.
// render23w2 (2026-12-07, LITMUS weekly long-form, template-wide03 "Full-width band"): render23w with two edits (search "23w2"):
//  1. The footage box is read from the page: after setup(), T.voice.video = the .vbox element's frame rect (x, y, w, h, rounded; w and h
//     must be even and 16:9 within 1 px, else exit 2). render23w took it from the template script (wide02 (w1): 54,202 928x522), which
//     wide03 keeps byte for byte, so the box now lives in one place, the template's CSS. No crop (wide02 has none either).
//  2. Usage line names render23w2. Everything else, stills mode, guards, fills, fades, loudness, concat, is render23w's.
// render23w (2026-12-07, LITMUS weekly long-form): render23 for a 16:9 page, 1920x1080, 30 fps. Was render23.mjs (md5 b8816c1e...).
// Usage: NODE_PATH=<dir with playwright> node render23w.mjs <spec.json> <out.mp4> <fontsource-dir> [--stills <outdir> <t>...]
//   The template named by spec.template is read from THIS file's folder. <out.mp4> and <fontsource-dir> are required in stills mode too.
// Edits against render23.mjs (search "23w"):
//  1. Page viewport 1080x1920 -> 1920x1080 (W, H constants). Frames, the body encode and the stills take their size from it.
//  2. Opening: the vertical blurred-fill (16:9 footage centered over a blurred 1080x1920 copy of itself) is replaced by a plain cover
//     fill, scale-to-cover then crop to 1920x1080: 16:9 footage fills a 16:9 frame, aspect kept, nothing blurred. Both uses (stills, concat).
//  3. Footage is not laid over the page while a slate is up (T.slates from the wide template, body-clock [start,end] pairs): the slate
//     uses the whole frame. render23 laid the footage box over every frame before T.videoUntil and relied on the slate sitting below it.
//     Stills: a time inside a slate is the page alone. Full render: the overlay's enable expression excludes the slate spans.
//  4. Guard for the known footgun: "--stills" anywhere but the 4th argument (an argument left out before it), or --stills with no out dir
//     or no times, exits 2 with the usage line instead of starting a full render.
//  5. Stills only: the opening layer is shot with the page's "slated" class cleared. In render23 a still of the opening taken right after
//     a still of a slate came out as blank paper (body.slated hides every layer but the slates and paints the page); the full render
//     was never affected, because it shoots the opening after the end card.
//  6. Not changed: footage box and scale come from the template (T.voice.video; wide01 gives 54,172 928x522, no crop, so SC is a plain
//     scale=928:522 of the 1920x1080 tape, aspect kept); fps, codecs, loudness, fades, tick track, concat are render23's.
// render23 (2026-12-06, audit v14): footage alpha-fades over the 0.4 s card crossfade instead of cutting. Was render22.
// render22 = render21 + footage crop (see SC below).
// render21 (2026-12-06, Blanche vs McCaul, template-meter21): render19 plus (1) spec.opening: the page's opening layer
// (openingLayer(), transparent PNG) laid over spec.opening.footage, blurred-fill vertical, video only, for opening.secs, then the
// body (as render19) appended, with the opening as silence on the voice track; (2) --stills <outdir> <t>...: composite single frames at
// FINAL-file times through the same geometry (opening, or page + footage frame at 60,340 960x540) without rendering anything.
// Usage: node render21.mjs <spec.json> <out.mp4> <fontsource-dir> [--stills <outdir> <t>...]
// Render one "One line, scored" vertical short (1080x1920, 30 fps) from a spec of scored lines.
// Usage: node render.mjs <spec.json> <out.mp4> <fontsource-dir>
// The spec carries the transcript lines and the meter's own scores; this script never scores anything.
// On screen: text, needle, heat graph, end card. No music and no broadcast picture.
// Text mode: one soft tick as each score lands.
// Voice mode (spec.voice = { file, start, end } and each line has at/until, all in seconds of that file): the speaker's
// own audio is the soundtrack at about -14 LUFS and there is no tick. Timings come from the meter's Deepgram words.
// spec.voice.video (optional): the speaker's footage on the same clock as voice.file, shown above the needle.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright"); // the machine's installed Playwright
import { spawn } from "node:child_process";
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
const [specPath, outPath, fonts, flag, stillDir, ...stillTimes] = process.argv.slice(2);
const USAGE = "usage: node render23w3.mjs <spec.json> <out.mp4> <fontsource-dir> [--stills <outdir> <t>...]";
if (!specPath || !outPath || !fonts) { console.error(USAGE); process.exit(2); }
if (process.argv.includes("--stills") && (flag !== "--stills" || !stillDir || !stillTimes.length)) { console.error("--stills must be the 4th argument, followed by an out dir and at least one time. " + USAGE); process.exit(2); }   // 23w edit 4
const OPT = { from: null, to: null, dump: null };   // 23w3r edit 1
if (flag !== "--stills") { const rest = process.argv.slice(5); for (let i = 0; i < rest.length; i += 2) { const a = rest[i], v = rest[i + 1];
  if (a === "--from" || a === "--to") OPT[a.slice(2)] = Number(v); else if (a === "--dump") OPT.dump = resolve(v); else { console.error("unknown argument " + a + ". " + USAGE); process.exit(2); } } }
const W = 1920, H = 1080;   // 23w edit 1
const here = dirname(fileURLToPath(import.meta.url));
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "ols-"));
const page_html = join(tmp, "page.html");
writeFileSync(page_html, readFileSync(join(here, spec.template || "template.html"), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const FPS = 30;
const BG = `color=c=0xF1F0ED:s=1920x1080:r=${FPS}`;   // 23w3 edit 1: the paper under footage and page
// render22 (2026-12-06, Blanche vs McCaul v7): footage box may CROP instead of squash: T.voice.video.crop = {full_h, top} scales to w x full_h, keeps h rows from top.
const SC = (b) => b.crop ? `scale=${b.w}:${b.crop.full_h},crop=${b.w}:${b.h}:0:${b.crop.top}` : `scale=${b.w}:${b.h}`;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await page.goto("file://" + page_html);
await page.evaluate(() => document.fonts.ready);
const T = await page.evaluate((s) => setup(s), spec);
if (T.voice && T.voice.video) { const b = await page.evaluate(() => { const r = document.querySelector(".vbox").getBoundingClientRect(); return { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) }; });   // 23w2 edit 1
  if (b.w % 2 || b.h % 2 || Math.abs(b.w * 9 / 16 - b.h) > 1) { console.error("footage box from .vbox is not even 16:9: " + JSON.stringify(b)); process.exit(2); }
  T.voice.video = b; console.error("footage box (from .vbox): " + JSON.stringify(b)); }
const OPEN = spec.opening ? spec.opening.secs : 0;
const FILL = `scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1`;   // 23w edit 2 (was BLUR, the vertical blurred fill)
const SLATES = T.slates || [], inSlate = (tb) => SLATES.some(([a, b]) => tb >= a && tb <= b);   // 23w edit 3
const NOSLATE = SLATES.length ? "*not(" + SLATES.map(([a, b]) => `between(t,${a.toFixed(3)},${b.toFixed(3)})`).join("+") + ")" : "";   // 23w edit 3
const specDir = dirname(resolve(specPath));
async function openingPng(path) { await page.evaluate(() => { document.body.classList.remove("slated"); openingLayer(); });   // 23w edit 5
  await page.screenshot({ path, omitBackground: true }); await page.evaluate(() => document.body.classList.remove("opening")); }
if (flag === "--stills") {
  const run = (a) => { const r = spawnSync("ffmpeg", ["-v", "error", "-y", ...a], { stdio: "inherit" }); if (r.status !== 0) throw new Error("ffmpeg failed"); };
  for (const ts of stillTimes) { const t = Number(ts), out = join(stillDir, `t${ts}.png`), pg = join(tmp, `p${ts}.png`);
    if (t < OPEN) { await openingPng(pg);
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
const WINDOW = OPT.from != null;   // 23w3r edit 1
if (T.voice && !WINDOW) { // the cut span, measured then normalized to -14 LUFS (two passes), placed after the lead-in, padded to the full length
  const src = resolve(dirname(resolve(specPath)), spec.voice.file), cut = ["-ss", String(T.voice.start), "-to", String(T.voice.end), "-i", src];
  const LN = "loudnorm=I=-14:TP=-1.5:LRA=11";
  const m = spawnSync("ffmpeg", ["-hide_banner", "-nostats", ...cut, "-af", LN + ":print_format=json", "-f", "null", "-"], { encoding: "utf8" });
  const j = JSON.parse(m.stderr.slice(m.stderr.lastIndexOf("{"), m.stderr.lastIndexOf("}") + 1));
  // render19 (2026-12-03, Huang v10 ending cut): the fade-out length comes from spec.voice.fade_out (s), default 0.15 as in render.mjs
  const FO = spec.voice.fade_out ?? 0.15, fade = (T.voice.end - T.voice.start - FO).toFixed(3);
  const af = `${LN}:measured_I=${j.input_i}:measured_TP=${j.input_tp}:measured_LRA=${j.input_lra}:measured_thresh=${j.input_thresh}:offset=${j.target_offset}:linear=true,afade=t=in:d=0.08,afade=t=out:st=${fade}:d=${FO},adelay=${Math.round(T.voice.lead * 1000)}:all=1,apad=whole_dur=${T.total.toFixed(3)}`;
  wavPath = join(tmp, "voice.wav");
  const r = spawnSync("ffmpeg", ["-v", "error", "-y", ...cut, "-af", af, "-ar", "48000", "-ac", "2", wavPath], { stdio: "inherit" });
  if (r.status !== 0) { console.error("voice track failed"); process.exit(1); }
}
const frames = Math.ceil(T.total * FPS);
const F0 = WINDOW ? Math.max(0, Math.round((OPT.from - OPEN) * FPS)) : 0, F1 = WINDOW ? Math.min(frames, Math.round((OPT.to - OPEN) * FPS)) : frames;   // 23w3r edit 1
const WIN = (fc) => WINDOW ? fc.replace(/\[b\]\[0:v\]overlay=0:0\[v\]$/, `[0:v]setpts=PTS+${F0}[pw];[b][pw]overlay=0:0,trim=start_frame=${F0},setpts=PTS-STARTPTS[v]`) : fc;   // 23w3r edit 1
const vid = T.voice?.video ? (() => { // footage: cut to the span, held on its first frame through the lead-in and on its last to the end card
  const b = T.voice.video, src = resolve(dirname(resolve(specPath)), spec.voice.video);
  return ["-ss", String(T.voice.start), "-to", String(T.voice.end), "-i", src, "-filter_complex",
    WIN(`[2:v]fps=${FPS},${SC(b)},tpad=start_duration=${T.voice.lead}:start_mode=clone:stop_duration=30:stop_mode=clone,format=yuva420p,fade=t=out:st=${T.close.toFixed(3)}:d=0.4:alpha=1[f];${BG}[bg];[bg][f]overlay=${b.x}:${b.y}:enable='lt(t,${(T.videoUntil ?? T.endcard).toFixed(3)})${NOSLATE}'[b];[b][0:v]overlay=0:0[v]`), "-map", "[v]", "-map", "1:a"];
})() : ["-filter_complex", `${BG}[bg];[bg][0:v]overlay=0:0:shortest=1[v]`, "-map", "[v]", "-map", "1:a"];   // 23w3 edit 2
const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "png", "-i", "-", "-i", wavPath, ...vid,
  ...(WINDOW ? ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-an", "-frames:v", String(F1 - F0), "-movflags", "+faststart", outPath]   // 23w3r edit 1
  : ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-c:a", "aac", "-b:a", "160k", "-shortest", "-t", T.total.toFixed(3), "-movflags", "+faststart", outPath])], { stdio: ["pipe", "inherit", "inherit"] });
if (WINDOW) { for (let s = 0; s < F0; s += 2000) await page.evaluate(([x, y, fps]) => { for (let f = x; f < y; f++) frame(f / fps); }, [s, Math.min(F0, s + 2000), FPS]); if (OPT.dump) (await import("node:fs")).mkdirSync(OPT.dump, { recursive: true }); }   // 23w3r edit 1
const t0r = Date.now();
for (let f = F0; f < F1; f++) {
  await page.evaluate((t) => frame(t), f / FPS);
  const buf = await page.screenshot({ type: "png", omitBackground: true });   // 23w3 edit 2
  if (OPT.dump) writeFileSync(join(OPT.dump, `f${String(f).padStart(6, "0")}.png`), buf);   // 23w3r edit 1
  if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
}
ff.stdin.end(); await new Promise((r) => ff.on("close", r));
console.error(`23w3r shoot+encode ${((Date.now() - t0r) / 1000).toFixed(1)}s`);
if (OPEN && !WINDOW) { // the opening: blurred-fill footage under the transparent opening layer, silent, then the body; one re-encode
  const pg = join(tmp, "open.png"); await openingPng(pg); const body = join(tmp, "body.mp4"); spawnSync("mv", [outPath, body]);
  const r = spawnSync("ffmpeg", ["-v", "error", "-y", "-t", String(OPEN), "-i", resolve(specDir, spec.opening.footage), "-i", pg, "-f", "lavfi", "-t", String(OPEN), "-i", "anullsrc=r=48000:cl=stereo", "-i", body,
    "-filter_complex", `[0:v]fps=${FPS},${FILL}[o0];[o0][1:v]overlay=0:0,format=yuv420p,setsar=1[o];[3:v]setsar=1[m];[o][2:a][m][3:a]concat=n=2:v=1:a=1[v][au]`,
    "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", outPath], { stdio: "inherit" });
  if (r.status !== 0) { console.error("opening concat failed"); process.exit(1); } }
await browser.close();
console.log(JSON.stringify({ out: outPath, seconds: +(OPEN + T.total).toFixed(2), close: +(OPEN + T.close).toFixed(3), endcard: +(OPEN + T.endcard).toFixed(3), frames, lines: spec.lines.length, mode: T.voice ? (T.voice.video ? "voice+video" : "voice") : "text" }));
