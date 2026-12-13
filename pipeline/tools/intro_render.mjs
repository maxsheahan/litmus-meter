// Render the animated on-beat intro (pipeline/cards/intro-<format>.html) to a silent 1080x1920 30 fps mp4, plus <out>-info.json
// with its length. Max 2026-12-10: every format opens on an animated intro, take B (hits on the theme's beat, music never
// edited); it replaces the 2.5 s still opening card. The bed starts at file 0 (mix-throughout.sh), so the intro must be first.
// Usage: node intro_render.mjs <format> <data.json> <out.mp4> <fontsource-dir> [--stills <t>...]
// format: did-they-answer | pivot | friendly (producer.md) | same-question | countdown | then-vs-now | echo (producer-compilation.md) | head-to-head
// data.json: did-they-answer {asked, last, bg?}; friendly {asked, host, last, bg?}; pivot {last, about, turn, bg?}. bg = a jpg path (first footage frame).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { spawn } from "node:child_process";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const [fmt, dataPath, out, fonts, flag, ...stills] = process.argv.slice(2);
const CARD = { "did-they-answer": "intro-dta.html", pivot: "intro-pivot.html", "same-question": "intro-many.html", countdown: "intro-countdown.html",
  "then-vs-now": "intro-thennow.html", echo: "intro-echo.html", "head-to-head": "intro-headtohead.html", friendly: "intro-friendly.html" }[fmt];
if (!CARD || !dataPath || !out || !fonts) { console.error("usage: node intro_render.mjs <did-they-answer|pivot|same-question|countdown|then-vs-now|echo|head-to-head> <data.json> <out.mp4> <fontsource-dir>"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
const page = join(mkdtempSync(join(tmpdir(), "intro-")), CARD);
writeFileSync(page, readFileSync(join(here, "..", "cards", CARD), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const d = JSON.parse(readFileSync(dataPath, "utf8"));
const img = (p) => (p && !p.startsWith("data:") ? "data:image/jpeg;base64," + readFileSync(p).toString("base64") : p);
d.bg = img(d.bg); if (d.then) d.then.bg = img(d.then.bg); if (d.now) d.now.bg = img(d.now.bg);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on("pageerror", (e) => errs.push(String(e)));
await p.goto("file://" + page); await p.evaluate(() => document.fonts.ready);
const total = await p.evaluate((x) => setData(x), d); await p.waitForTimeout(200);
if (errs.length || !(total > 0)) { console.error("intro_render: page error", errs.join(" | ")); await b.close(); process.exit(1); }
// GATE: every box stays inside the Shorts safe box once it has landed (x 60..888, y 230..1500: check_short.py SAFE_BOX, precheck.mjs SAFE)
const over = await p.evaluate((T) => { frame(T); return [...document.querySelectorAll(".ob,.cp,.row,.qt,.chs")].filter((e) => getComputedStyle(e).display !== "none").map((e) => { const r = e.getBoundingClientRect(); return { id: e.id, l: r.left, r: r.right, t: r.top, b: r.bottom }; }).filter((r) => r.r > 889 || r.l < 59 || r.t < 229 || r.b > 1501); }, total - 0.05);
if (over.length) { console.error("intro_render: OUTSIDE SAFE BOX", JSON.stringify(over)); await b.close(); process.exit(1); }
if (flag === "--stills") {
  for (const t of stills) { await p.evaluate((x) => frame(x), +t); await p.screenshot({ path: out.replace(/\.mp4$/, "") + `-${t}.png` }); }
} else {
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", String(Math.round(total * 30) / 30),
    "-vf", "scale=in_range=jpeg:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
  const N = Math.round(total * 30);
  for (let f = 0; f < N; f++) { await p.evaluate((x) => frame(x), f / 30); const buf = await p.screenshot({ type: "jpeg", quality: 92 }); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r)); }
  ff.stdin.end(); const code = await new Promise((r) => ff.on("close", r)); if (code !== 0) { await b.close(); process.exit(1); }
}
await b.close();
writeFileSync(out.replace(/\.mp4$/, "") + "-info.json", JSON.stringify({ format: fmt, secs: Math.round(total * 30) / 30 }));
console.log(JSON.stringify({ out, format: fmt, secs: Math.round(total * 30) / 30 }));
