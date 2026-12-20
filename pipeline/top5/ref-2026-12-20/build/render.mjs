// node render.mjs <data.json> <out.mp4> <fonts> [--stills t...]
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync } from "node:fs";
import { spawn } from "node:child_process";
const [dataPath, out, fonts, flag, ...ts] = process.argv.slice(2);
const html = readFileSync("/tmp/s3/s3cards.html", "utf8").replaceAll("FONTS", "file://" + fonts);
writeFileSync("/tmp/s3/_page.html", html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on("pageerror", (e) => errs.push(String(e)));
await p.goto("file:///tmp/s3/_page.html"); await p.evaluate(() => document.fonts.ready);
const total = await p.evaluate((d) => setData(d), JSON.parse(readFileSync(dataPath, "utf8")));
const plan = await p.evaluate(() => plan());
writeFileSync(out.replace(/\.mp4$/, "") + "-plan.json", JSON.stringify({ total, plan }, null, 1));
const { textOutside } = await import("/home/user/litmus-meter/pipeline/tools/safe_box.mjs");
const bad = [];
for (const s of plan) { await p.evaluate((t) => frame(t), s.end - 0.1); await p.waitForTimeout(80); const o = await textOutside(p); if (o.length) bad.push({ s, o }); }
if (errs.length) { console.error("page error", errs); process.exit(1); }
if (bad.length) console.error("OUTSIDE SAFE BOX", JSON.stringify(bad).slice(0, 1500));
if (flag === "--stills") {
  const list = ts.length ? ts.map(Number) : plan.map((s) => s.end - 0.1);
  for (const t of list) { await p.evaluate((t) => frame(t), t); await p.waitForTimeout(80); await p.screenshot({ path: `/tmp/s3/st-${t.toFixed(2)}.jpg`, type: "jpeg", quality: 80 }); }
} else {
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast", out]);
  const N = Math.round(total * 30);
  for (let i = 0; i < N; i++) { await p.evaluate((t) => frame(t), i / 30); const buf = await p.screenshot({ type: "jpeg", quality: 90 }); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r)); }
  ff.stdin.end(); await new Promise((r) => ff.on("close", r));
}
console.log(JSON.stringify({ total, segs: plan.length, outside: bad.length }));
await b.close();
