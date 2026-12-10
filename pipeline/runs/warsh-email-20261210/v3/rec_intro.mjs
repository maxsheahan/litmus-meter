// node rec_intro.mjs <intro.html> <out.mp4> <secs>  : draws window.frame(t) at 30 fps and encodes
import { createRequire } from "node:module";
const { chromium } = createRequire(process.env.NODE_PATH + "/")("playwright");
import { spawn } from "node:child_process";
const [html, out, secs] = process.argv.slice(2); const N = Math.round(Number(secs) * 30);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-i", "-", "-f", "lavfi", "-t", String(N / 30), "-i", "anullsrc=r=48000:cl=stereo",
  "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-shortest", out], { stdio: ["pipe", "inherit", "inherit"] });
for (let i = 0; i < N; i++) { await p.evaluate((t) => window.frame(t), i / 30); const buf = await p.screenshot({ type: "png" }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once("drain", r)); }
ff.stdin.end(); await new Promise(r => ff.on("close", r)); await b.close(); console.log("frames", N);
