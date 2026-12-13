// geom_wide03.mjs: load a template + spec, and at each body time print the frame rects of the layout parts, caption fit, and any overlap
// between parts that must not touch. Read only. Usage: NODE_PATH=<playwright dir> node geom_wide03.mjs <spec.json> <template.html> <fonts-dir> <tb>...
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
const [specPath, tpl, fonts, ...times] = process.argv.slice(2);
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "gw3-")); const html = join(tmp, "page.html");
writeFileSync(html, readFileSync(tpl, "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto("file://" + html);
  await page.evaluate(async () => { await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); await document.fonts.ready; });
  await page.evaluate((s) => { window.__T = setup(s); }, spec);
  for (const tb of times) {
    const r = await page.evaluate((t) => { frame(t);
      const R = (sel) => { const e = document.querySelector(sel); if (!e) return null; const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; };
      const parts = { asked: ".asked", vbox: ".vbox", who: "#who", cap: ".cap", q: "#q", chips: "#chips", tag: "#tag", tagspan: "#tag>span", note: "#note", dash: "#dash", gcol: ".gcol", gsvg: ".gcol svg", feet: ".feet3", vbx: "#vbx", rcol: ".rcol", sg: "#sg", reads: ".reads", rh: "#rh", rl: "#rl" };
      const o = {}; for (const k in parts) o[k] = R(parts[k]);
      const q = document.getElementById("q"), cap = q.parentElement;
      o.capfit = { fs: q.style.fontSize, qh: q.offsetHeight, caph: cap.clientHeight, over: q.offsetHeight > cap.clientHeight, text: q.textContent.slice(0, 40) };
      const ns = [...document.getElementById("note").children].map((d) => { const b = d.firstElementChild.getBoundingClientRect(); return [Math.round(b.right), +d.style.opacity > 0.5]; });
      o.notes = ns; o.vbxtext = document.getElementById("vbl").textContent; o.dashq = document.getElementById("dash").className;
      return o; }, +tb);
    console.log("tb=" + tb, JSON.stringify(r));
  }
  console.log("T.voice.video", JSON.stringify(await page.evaluate(() => window.__T.voice.video)));
} finally { await browser.close(); }
