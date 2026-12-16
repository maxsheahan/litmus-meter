// Render the spotlight end screen (pipeline/cards/focus-end.html) to a silent 1080x1920 30 fps mp4, plus <out>.json with its
// length and every hit time (end-screen seconds; add the close to place them in the Short).
// Usage: node focus_end_render.mjs <data.json from focus_end.py> <out.mp4> <fontsource-dir> [--stills <t>...]
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { spawn } from "node:child_process";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const [dataPath, out, fonts, flag, ...stills] = process.argv.slice(2);
if (!dataPath || !out || !fonts) { console.error("usage: node focus_end_render.mjs <data.json> <out.mp4> <fontsource-dir>"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
// data.card picks another end card from pipeline/cards (end-friendly.html for the friendly-interview format, 2026-12-13); default focus-end.html
const CARD = JSON.parse(readFileSync(dataPath, "utf8")).card || "focus-end.html";
if (!/^[a-z0-9-]+\.html$/.test(CARD)) { console.error("focus_end_render: bad card name"); process.exit(2); }
const page = join(mkdtempSync(join(tmpdir(), "fe-")), CARD);
writeFileSync(page, readFileSync(join(here, "..", "cards", CARD), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on("pageerror", (e) => errs.push(String(e)));
await p.goto("file://" + page); await p.evaluate(() => document.fonts.ready);
const total = await p.evaluate((d) => setData(d), JSON.parse(readFileSync(dataPath, "utf8")));
const info = await p.evaluate(() => ({ order: ORDER, starts: S, hits: D._hits }));
if (errs.length || !(total > 0)) { console.error("focus_end_render: page error", errs.join(" | ")); await b.close(); process.exit(1); }
// GATE (Max 2026-12-16, measured TikTok overlays): every text run on each beat's settled frame and the last frame sits in the
// LITMUS safe box (profiles.json house_box), checked by safe_box.mjs textOutside (all text, not a selector list).
{ const { textOutside } = await import("./safe_box.mjs");
  const st = Array.isArray(info.starts) ? info.starts : Object.values(info.starts || {}); const ts = [...st.slice(1).map((s) => s - 0.05), total - 0.05].filter((t) => t > 0);
  const bad = []; for (const t of ts) { await p.evaluate((x) => frame(x), t); for (const q of await textOutside(p)) bad.push({ t: +t.toFixed(2), ...q }); }
  if (bad.length) { console.error("focus_end_render: OUTSIDE SAFE BOX", JSON.stringify(bad)); await b.close(); process.exit(1); } }
if (flag === "--stills") {
  for (const t of stills) { await p.evaluate((x) => frame(x), +t); await p.screenshot({ path: out.replace(/\.mp4$/, "") + `-${t}.png` }); }
} else {
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
  const N = Math.ceil(total * 30);
  for (let f = 0; f < N; f++) { await p.evaluate((x) => frame(x), f / 30); const buf = await p.screenshot({ type: "jpeg", quality: 92 }); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r)); }
  ff.stdin.end(); const code = await new Promise((r) => ff.on("close", r)); if (code !== 0) { await b.close(); process.exit(1); }
}
await b.close();
writeFileSync(out.replace(/\.mp4$/, "") + ".json", JSON.stringify({ secs: total, ...info }, null, 1));
console.log(JSON.stringify({ out, secs: total, order: info.order }));
