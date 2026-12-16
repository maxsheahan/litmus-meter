import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)("playwright");
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + process.argv[2]); await p.evaluate(() => document.fonts.ready);
const r = await p.evaluate(() => [...document.querySelectorAll(".mark,.big,.sub,.eb")].map(e => { const q = e.getBoundingClientRect(); return [e.className, q.left|0, q.top|0, q.right|0, q.bottom|0]; }));
await p.screenshot({ path: process.argv[3] }); await b.close();
const { outside } = await import("../tools/safe_box.mjs");
let bad = r.filter(([, x0, y0, x1, y1]) => outside(x0, y0, x1, y1, 0)); console.log(JSON.stringify(r)); console.log(bad.length ? "OUTSIDE: " + JSON.stringify(bad) : "all text inside safe box");
