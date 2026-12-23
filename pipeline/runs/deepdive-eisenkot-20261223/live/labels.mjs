// Transparent 1080x1920 PNGs for the footage: captions in the stage's own caption style, name and source tags.
import { createRequire } from "node:module"; import { readFileSync } from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright");
const [stage, specP, out] = process.argv.slice(2);
const css = readFileSync(stage, "utf8").match(/<style>[\s\S]*?<\/style>/)[0];
const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + stage); 
for (const x of JSON.parse(readFileSync(specP, "utf8"))) {
  const tag = x.name || x.source ? `<div style="position:absolute;left:60px;top:${x.top ?? 1190}px;padding:12px 24px;background:rgba(27,28,32,.86);border-left:10px solid #E4581E;font-family:A;font-weight:800;color:#EFE6D4;font-size:40px;line-height:1.2">${esc(x.name || "")}${x.source ? `<div style="font-size:28px;color:#F0A060;font-weight:600">${esc(x.source)}</div>` : ""}</div>` : "";
  const cap = x.cap ? `<div style="position:absolute;box-sizing:border-box;left:60px;width:800px;top:1330px;min-height:160px;padding:16px 24px;font-family:N;font-weight:${x.said ? 700 : 500};font-size:${x.said ? 60 : 54}px;line-height:64px;color:#EFE6D4;background:rgba(27,28,32,.86);border-left:10px solid #E4581E">${x.said ? "“" + esc(x.cap) + "”" : esc(x.cap)}</div>` : "";
  await p.evaluate(h => { document.body.innerHTML = h; document.documentElement.style.background = document.body.style.background = "transparent"; }, tag + cap);
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: `${out}/${x.id}.png`, omitBackground: true });
}
await b.close();
