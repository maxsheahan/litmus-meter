// node thumb.mjs <intro.html> <out.png> <t> : the intro's settled frame with the 'then' half un-dimmed, as the thumbnail
import { createRequire } from "node:module";
const { chromium } = createRequire(process.env.NODE_PATH + "/")("playwright");
const [html, out, t] = process.argv.slice(2);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.evaluate((x) => { window.frame(x); ["y1","q1","c1","c2"].forEach(i => document.getElementById(i).style.filter = "none"); document.body.style.transform = "none"; document.getElementById("flash").style.opacity = 0; }, +t);
await p.screenshot({ path: out }); await b.close();
