// Stills of a meter Short at given times (the 2026-11-30 Hassett session's scratchpad stills.mjs, saved).
// Usage: NODE_PATH=... node stills.mjs <spec.json> <template.html> <fontsource-dir> <out-dir> <t>...
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync } from "node:fs";
const [specPath, tpl, fonts, out, ...times] = process.argv.slice(2);
const spec = JSON.parse(readFileSync(specPath, "utf8"));
writeFileSync(out + "/page.html", readFileSync(tpl, "utf8").replaceAll("FONTS", "file://" + fonts));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + out + "/page.html"); await p.evaluate(() => document.fonts.ready);
const T = await p.evaluate((s) => setup(s), spec);
for (const t of times) { await p.evaluate((x) => frame(x), Number(t)); await p.screenshot({ path: `${out}/s${t}.png` }); }
console.log(JSON.stringify({ close: T.close, total: T.total })); await b.close();
