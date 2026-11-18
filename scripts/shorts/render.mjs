// Render one "One line, scored" vertical short (1080x1920, 30 fps) from a spec of scored lines.
// Usage: node render.mjs <spec.json> <out.mp4> <fontsource-dir>
// The spec carries the transcript lines and the meter's own scores; this script never scores anything.
// On screen: text, needle, heat graph, end card. Sound: one soft tick as each score lands. No music, no broadcast audio.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright"); // the machine's installed Playwright
import { spawn } from "node:child_process";
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const [specPath, outPath, fonts] = process.argv.slice(2);
if (!specPath || !outPath || !fonts) { console.error("usage: node render.mjs <spec.json> <out.mp4> <fontsource-dir>"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "ols-"));
const page_html = join(tmp, "page.html");
writeFileSync(page_html, readFileSync(join(here, "template.html"), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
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
const wavPath = join(tmp, "ticks.wav"); writeFileSync(wavPath, wav);
const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-i", wavPath,
  "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", outPath], { stdio: ["pipe", "inherit", "inherit"] });
const frames = Math.ceil(T.total * FPS);
for (let f = 0; f < frames; f++) {
  await page.evaluate((t) => frame(t), f / FPS);
  const buf = await page.screenshot({ type: "jpeg", quality: 95 });
  if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
}
ff.stdin.end(); await new Promise((r) => ff.on("close", r)); await browser.close();
console.log(JSON.stringify({ out: outPath, seconds: +T.total.toFixed(2), frames, lines: spec.lines.length }));
