import { createRequire } from "node:module";
const { chromium } = createRequire(process.env.NODE_PATH + "/")("playwright");
const [html, ...ts] = process.argv.slice(2);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
for (const t of ts) { await p.evaluate((x) => window.frame(x), +t); await p.screenshot({ path: `still-${t}.png` }); }
await b.close();
