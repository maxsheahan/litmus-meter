import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { writeFileSync } from "node:fs";
const F = process.argv[2];
const { textOutside } = await import("/home/user/litmus-meter/pipeline/tools/safe_box.mjs");
const T = [
 {id:"t1", img:"/tmp/s3/th/house.png", pos:"50% 30%", quote:"“The bill is passed.”", who:"U.S. House overrides Trump’s Epstein files veto, 415\u20115", n:"No. 1"},
 {id:"t2", img:"/tmp/s3/th/vance.png", pos:"50% 30%", quote:"“Get your a-- on up here”", who:"JD Vance to his hecklers at AmericaFest", n:"No. 5"}];
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
for (const t of T) {
 const html = `<html><head><style>
@font-face{font-family:A;src:url(file://${F}/archivo/files/archivo-latin-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:I;font-weight:600;src:url(file://${F}/instrument-sans/files/instrument-sans-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#1b1c20}
#bg{position:absolute;inset:0;background:url(${t.img}) ${t.pos}/cover;filter:saturate(1.1)}
#sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,21,24,.85) 0,rgba(20,21,24,.1) 30%,rgba(20,21,24,.1) 45%,rgba(20,21,24,.92) 68%)}
#top{position:absolute;left:60px;top:290px;width:800px;display:flex;gap:18px;align-items:center}
#top b{font-family:A;font-weight:900;font-stretch:80%;font-size:54px;color:#1E1F22;background:#F1F0ED;padding:8px 18px 4px;letter-spacing:.04em}
#top span{font-family:A;font-weight:900;font-stretch:72%;font-size:80px;color:#C05A16;text-shadow:0 3px 12px rgba(0,0,0,.6)}
#q{position:absolute;left:60px;width:800px;top:1060px;font-family:A;font-weight:900;font-stretch:72%;font-size:132px;line-height:.92;color:#fff;text-transform:uppercase;text-shadow:0 4px 18px rgba(0,0,0,.7)}
#w{position:absolute;left:60px;width:800px;font-family:I;font-weight:600;font-size:40px;line-height:1.15;color:#F1F0ED;border-left:12px solid #C05A16;padding-left:18px}
</style></head><body><div id=bg></div><div id=sh></div><div id=top><b>THIS WEEK'S TOP 5</b><span>${t.n}</span></div><div id=q>${t.quote}</div><div id=w>${t.who}</div></body></html>`;
 writeFileSync(`/tmp/s3/th/${t.id}.html`, html); await p.goto(`file:///tmp/s3/th/${t.id}.html`); await p.evaluate(() => document.fonts.ready);
 await p.evaluate(() => { const q = document.getElementById("q"); let fs = 132; while (q.getBoundingClientRect().height > 300 && fs > 80) { fs -= 4; q.style.fontSize = fs + "px"; } document.getElementById("w").style.top = (q.getBoundingClientRect().bottom + 28) + "px"; });
 console.log(t.id, JSON.stringify(await textOutside(p)));
 await p.screenshot({ path: `/tmp/s3/th/${t.id}.jpg`, type: "jpeg", quality: 90 });
}
await b.close();
