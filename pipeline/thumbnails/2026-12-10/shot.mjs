import { createRequire } from "node:module";
const { chromium } = createRequire("/opt/node-tools/node_modules/")("playwright");
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
for (const id of process.argv.slice(2)) { await p.goto("file:///tmp/thumbwork/thumb.html#" + id); await p.reload(); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); await p.screenshot({ path: `/tmp/thumbwork/out-${id}.png` }); }
await b.close();
