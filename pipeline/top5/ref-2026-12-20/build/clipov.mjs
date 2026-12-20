// Transparent overlays for the clip screens: base.png (No. N, band, who/where) + one PNG per caption.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
const F = process.argv[2]; const C = JSON.parse(readFileSync("/tmp/s3/clips.json", "utf8"));
const { textOutside } = await import("/home/user/litmus-meter/pipeline/tools/safe_box.mjs");
const css = `@font-face{font-family:A;src:url(file://${F}/archivo/files/archivo-latin-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:I;font-weight:600;src:url(file://${F}/instrument-sans/files/instrument-sans-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:transparent;position:relative;overflow:hidden}
#no{position:absolute;left:60px;top:300px;font-family:A;font-weight:900;font-stretch:72%;font-size:150px;line-height:.8;color:#C05A16;text-shadow:0 4px 14px rgba(0,0,0,.6)}
#band{position:absolute;left:0;right:0;background:rgb(30,31,34);border-top:8px solid #C05A16}
#who{position:absolute;left:60px;width:800px;font-family:A;font-weight:900;font-stretch:80%;font-size:38px;letter-spacing:.06em;color:#F1F0ED;text-transform:uppercase;line-height:1.05}
#who em{font-style:normal;color:#E07A36}
#where{position:absolute;left:60px;width:800px;font-family:I;font-weight:600;font-size:27px;color:#c9c9c4}
#cap{position:absolute;left:60px;width:800px;font-family:A;font-weight:800;font-size:56px;line-height:1.08;color:#fff}`;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const bad = [];
for (const c of C) {
  const dir = `/tmp/s3/clips/${c.n}`; mkdirSync(dir, { recursive: true });
  const top = c.kind === "wide" ? 1236 : c.band; // band top
  const html = `<html><head><style>${css}</style></head><body>${c.kind === "wide" ? `<div id=no>No. ${c.n}</div>` : ""}
<div id=band style="top:${top}px;height:${c.kind === "wide" ? 1520 - top : 318}px"></div>
<div id=who style="top:${top + 26}px">${c.kind === "wide" ? "" : `<em>No. ${c.n}</em> · `}${c.who}</div><div id=where style="top:${top + 72}px">${c.where}</div>
<div id=cap style="top:${top + 122}px"></div></body></html>`;
  writeFileSync(dir + "/ov.html", html); await p.goto("file://" + dir + "/ov.html"); await p.evaluate(() => document.fonts.ready);
  // the who line may wrap: push where/cap down
  await p.evaluate(() => { const w = document.getElementById("who"), r = w.getBoundingClientRect(); const wh = document.getElementById("where"); wh.style.top = (r.bottom + 6) + "px"; document.getElementById("cap").style.top = (wh.getBoundingClientRect().bottom + 16) + "px"; });
  await p.screenshot({ path: dir + "/base.png", omitBackground: true });
  let o = await textOutside(p); if (o.length) bad.push({ n: c.n, base: o });
  await p.evaluate(() => { document.getElementById("band").style.display = "none"; document.getElementById("who").style.visibility = "hidden"; document.getElementById("where").style.visibility = "hidden"; const n = document.getElementById("no"); if (n) n.style.visibility = "hidden"; });
  for (let i = 0; i < c.caps.length; i++) {
    const h = await p.evaluate((s) => { const e = document.getElementById("cap"); e.textContent = s; e.style.fontSize = "56px"; let fs = 56; while ((e.getBoundingClientRect().height > 125 || e.getBoundingClientRect().bottom > 1495) && fs > 34) { fs -= 2; e.style.fontSize = fs + "px"; } return [fs, e.getBoundingClientRect().bottom]; }, c.caps[i][2]);
    o = await textOutside(p); if (o.length) bad.push({ n: c.n, cap: i, o });
    await p.screenshot({ path: `${dir}/cap${i}.png`, omitBackground: true }); console.log(c.n, i, h);
  }
}
console.log("outside", JSON.stringify(bad)); await b.close();
