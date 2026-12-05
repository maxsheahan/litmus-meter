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
const [specPath, outPath, fonts] = process.argv.slice(2);
if (!specPath || !outPath || !fonts) { console.error("usage: node render.mjs <spec.json> <out.mp4> <fontsource-dir>"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "ols-"));
const page_html = join(tmp, "page.html");
writeFileSync(page_html, readFileSync(join(here, spec.template || "template.html"), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const FPS = 30;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto("file://" + page_html);
await page.evaluate(() => document.fonts.ready);
const T = await page.evaluate((s) => setup(s), spec);
// tick track: a short decaying tone at each moment a score lands
const SR = 48000, n = Math.ceil(T.total * SR), pcm = new Int16Array(n);
for (const at of T.ticks) for (let i = 0; i < SR * 0.09; i++) { const k = Math.floor(at * SR) + i; if (k < n) pcm[k] += Math.round(32767 * 0.22 * Math.exp(-i / (SR * 0.018)) * Math.sin(2 * Math.PI * 740 * i / SR)); }
const wav = Buffer.alloc(44 + n * 2);
wav.write("RIFF", 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write("WAVEfmt ", 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22);
wav.writeUInt32LE(SR, 24); wav.writeUInt32LE(SR * 2, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write("data", 36); wav.writeUInt32LE(n * 2, 40);
Buffer.from(pcm.buffer).copy(wav, 44);
let wavPath = join(tmp, "ticks.wav"); writeFileSync(wavPath, wav);
if (T.voice) { // the cut span, measured then normalized to -14 LUFS (two passes), placed after the lead-in, padded to the full length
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
const vid = T.voice?.video ? (() => { // footage: cut to the span, held on its first frame through the lead-in and on its last to the end card
  const b = T.voice.video, src = resolve(dirname(resolve(specPath)), spec.voice.video);
  return ["-ss", String(T.voice.start), "-to", String(T.voice.end), "-i", src, "-filter_complex",
    `[2:v]fps=${FPS},scale=${b.w}:${b.h},tpad=start_duration=${T.voice.lead}:start_mode=clone:stop_duration=30:stop_mode=clone[f];[0:v][f]overlay=${b.x}:${b.y}:enable='lt(t,${(T.videoUntil ?? T.endcard).toFixed(3)})'[v]`, "-map", "[v]", "-map", "1:a"];
})() : [];
const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-i", wavPath, ...vid,
  "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-c:a", "aac", "-b:a", "160k", "-shortest", "-t", T.total.toFixed(3), "-movflags", "+faststart", outPath], { stdio: ["pipe", "inherit", "inherit"] });
const frames = Math.ceil(T.total * FPS);
for (let f = 0; f < frames; f++) {
  await page.evaluate((t) => frame(t), f / FPS);
  const buf = await page.screenshot({ type: "jpeg", quality: 95 });
  if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
}
ff.stdin.end(); await new Promise((r) => ff.on("close", r)); await browser.close();
console.log(JSON.stringify({ out: outPath, seconds: +T.total.toFixed(2), frames, lines: spec.lines.length, mode: T.voice ? (T.voice.video ? "voice+video" : "voice") : "text" }));
