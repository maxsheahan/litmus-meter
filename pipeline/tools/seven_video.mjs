// Render a ONE <EVENT>. SEVEN HEADLINES. video (pipeline/cards/seven-headlines.html) to a silent 1080x1920 30 fps mp4
// plus <out>-info.json. Data comes from seven_data.py (the paper's own headlines and heat). Same renderer and safe-box
// gate as story_video.mjs. --thumb writes <out>-thumb.jpg: the intro's settled frame, which IS the thumbnail design
// (Max 2026-12-13: every Short opens on its thumbnail), so the thumbnail and the first second always match.
// Usage: node seven_video.mjs <seven-data.json> <out.mp4> <fontsource-dir> [--check|--stills <t>...|--thumb]
// GATE: exit 1 on a page error or any text box outside the Shorts safe box (x 60..888, y 230..1500) once its segment has landed.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { spawn } from "node:child_process";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const [dataPath, out, fonts, flag, ...stills] = process.argv.slice(2);
if (!dataPath || !out || !fonts) { console.error("usage: node seven_video.mjs <seven-data.json> <out.mp4> <fontsource-dir> [--stills <t>...]"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
const page = join(mkdtempSync(join(tmpdir(), "seven-")), "seven-headlines.html");
writeFileSync(page, readFileSync(join(here, "..", "cards", "seven-headlines.html"), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const d = JSON.parse(readFileSync(dataPath, "utf8"));
if (d.photo && !d.photo.startsWith("data:")) { const f = resolve(dirname(resolve(dataPath)), d.photo); d.photo = `data:image/${f.endsWith(".png") ? "png" : "jpeg"};base64,` + readFileSync(f).toString("base64"); }
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on("pageerror", (e) => errs.push(String(e)));
await p.goto("file://" + page); await p.evaluate(() => document.fonts.ready);
const total = await p.evaluate((x) => setData(x), d); await p.waitForTimeout(200);
if (errs.length || !(total > 0)) { console.error("seven_video: page error", errs.join(" | ")); await b.close(); process.exit(1); }
// Safe-box gate: check every segment at its last settled frame.
const plan = await p.evaluate(() => T.map((s) => ({ id: s.id, start: +(B(s.k0) + 0.03 * (s.k0 > 0)).toFixed(3), t: +(B(s.k1) - 0.1).toFixed(3) })));
const bad = [];
for (const s of plan) {
  const o = await p.evaluate((t) => { frame(t); return [...document.querySelectorAll(".seg")].filter((e) => getComputedStyle(e).opacity !== "0")
    .flatMap((e) => [...e.querySelectorAll(".big,.big2,.ev,.sx,.card,.mini,.think,.below,.tag,.lane,#sum,#endurl,#tagline")])
    .filter((e) => getComputedStyle(e).opacity !== "0")
    .map((e) => { const r = e.getBoundingClientRect(); return { cls: e.className || e.id, l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom) }; })
    .filter((r) => r.r > 889 || r.l < 59 || r.t < 229 || r.b > 1501); }, s.t);
  if (o.length) bad.push({ seg: s.id, boxes: o });
}
if (bad.length) { console.error("seven_video: OUTSIDE SAFE BOX", JSON.stringify(bad)); await b.close(); process.exit(1); }
if (flag === "--check") {
  // gate only: setData + the safe-box check above, no frames written
} else if (flag === "--thumb") {
  await p.evaluate(() => frame(thumbT())); await p.screenshot({ path: out.replace(/\.mp4$/, "") + "-thumb.jpg", type: "jpeg", quality: 92 });
} else if (flag === "--stills") {
  const ts = stills.length ? stills.map(Number) : plan.map((s) => +(s.t).toFixed(2));
  for (const t of ts) { await p.evaluate((x) => frame(x), t); await p.screenshot({ path: out.replace(/\.mp4$/, "") + `-${t}.png` }); }
} else {
  const N = Math.round(total * 30);
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", String(N / 30),
    "-vf", "scale=in_range=jpeg:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
  for (let f = 0; f < N; f++) { await p.evaluate((x) => frame(x), f / 30); const buf = await p.screenshot({ type: "jpeg", quality: 92 }); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r)); }
  ff.stdin.end(); const code = await new Promise((r) => ff.on("close", r)); if (code !== 0) { await b.close(); process.exit(1); }
}
await b.close();
if (flag === "--check") { console.log(JSON.stringify({ ok: true, secs: Math.round(total * 30) / 30, segments: plan.length })); process.exit(0); }
const info = { format: "seven-headlines", secs: Math.round(total * 30) / 30, segments: plan };
writeFileSync(out.replace(/\.mp4$/, "") + "-info.json", JSON.stringify(info));
console.log(JSON.stringify({ out, ...info }));
