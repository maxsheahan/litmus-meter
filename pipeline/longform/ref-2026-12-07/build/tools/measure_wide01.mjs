// measure_wide01.mjs: walk a template + spec every 0.1 s and report extents of text-box parts and overflow. Read only.
// Usage: NODE_PATH=<playwright dir> node measure_wide01.mjs <spec.json> <template.html> <fonts-dir> <W> <H>
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
const [specPath, tpl, fonts, W, H] = process.argv.slice(2);
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "mw-")); const html = join(tmp, "page.html");
writeFileSync(html, readFileSync(tpl, "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: +W, height: +H }, deviceScaleFactor: 1 });
  await page.goto("file://" + html);
  await page.evaluate(async () => { await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); await document.fonts.ready; });
  const T = await page.evaluate((s) => setup(s), spec);
  const out = await page.evaluate(([total, W, H]) => {
    const R = { note: { w: 0 }, noteN: 0, chips: { w: 0 }, tag: { w: 0 }, capFs: {}, capH: 0, capLong: "", askedW: 0, whoW: 0, off: {}, clipped: {}, minFs: {} };
    const bx = (e) => e.getBoundingClientRect();
    for (let k = 0; k * 0.1 < total; k++) { const t = k * 0.1; frame(t);
      if (document.body.classList.contains("slated")) continue;
      const nt = document.getElementById("note"); const ns = [...nt.children].filter((d) => +d.style.opacity > 0.5);
      R.noteN = Math.max(R.noteN, ns.length);
      for (const d of ns) { const w = bx(d.firstElementChild).width; if (w > R.note.w) R.note = { w, fs: d.style.fontSize, s: d.textContent, t }; }
      const ch = document.getElementById("chips"); if (ch.children.length) { const a = bx(ch.firstElementChild), b = bx(ch.lastElementChild); const w = b.right - a.left; if (w > R.chips.w) R.chips = { w, n: ch.children.length, s: ch.textContent, t }; }
      const tg = document.getElementById("tag"); if (+tg.style.opacity > 0.5 && tg.firstElementChild) { const w = bx(tg.firstElementChild).width; if (w > R.tag.w) R.tag = { w, fs: tg.style.fontSize, s: tg.textContent, t }; }
      const q = document.getElementById("q"); if (+q.style.opacity > 0.5) { R.capFs[q.style.fontSize] = (R.capFs[q.style.fontSize] || 0) + 1; const h = bx(q).height; if (h > R.capH) { R.capH = h; R.capLong = q.style.fontSize + " " + q.textContent.slice(0, 50) + " t=" + t; }
        const cap = q.parentElement; if (q.offsetHeight > cap.clientHeight + 1) R.clipped["cap@" + t.toFixed(1)] = q.offsetHeight + ">" + cap.clientHeight; }
      // every visible text run: outside the frame margins? rendered size?
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n; (n = w.nextNode());) { const s = n.textContent.trim(); if (!s) continue; const el = n.parentElement; if (el.closest("#guides,#open,style,script")) continue;
        let vis = true, sc = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === "none" || cs.visibility === "hidden" || +cs.opacity < 0.05) { vis = false; break; } }
        if (!vis) continue; const r = document.createRange(); r.selectNodeContents(n); const q = r.getBoundingClientRect(); if (!q.width) continue;
        let fs = parseFloat(getComputedStyle(el).fontSize); const lh = [...r.getClientRects()][0]; 
        // effective scale: SVG CTM or CSS transforms/zoom measured from offset vs client box of nearest html element
        if (el instanceof SVGElement) { const m = el.getScreenCTM(); fs *= Math.hypot(m.a, m.b); }
        else { let e = el; const r1 = e.getBoundingClientRect(); if (e.offsetWidth) fs *= r1.width / e.offsetWidth; }
        const key = (el.closest("[id]")?.id || "") + "." + (el.className?.baseVal ?? el.className) ; if (!(key in R.minFs) || fs < R.minFs[key].fs) R.minFs[key] = { fs: Math.round(fs * 10) / 10, s: s.slice(0, 30), t };
        if (q.left < 53 || q.right > W - 53 || q.top < 53 || q.bottom > H - 53) R.off[key] = [Math.round(q.left), Math.round(q.top), Math.round(q.right), Math.round(q.bottom), s.slice(0, 30), t];
        for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.overflow !== "visible" && !(e instanceof SVGElement && e.tagName !== "svg")) { const rr = e.getBoundingClientRect(); if (q.bottom > rr.bottom + 1 || q.right > rr.right + 1 || q.left < rr.left - 1 || q.top < rr.top - 1) R.clipped[key] = [s.slice(0, 30), t, Math.round(q.right), Math.round(rr.right), Math.round(q.bottom), Math.round(rr.bottom)]; break; } } }
    }
    return R; }, [T.total, +W, +H]);
  console.log(JSON.stringify({ T: { close: T.close, total: T.total, video: T.voice.video }, ...out }, null, 1));
} finally { await browser.close(); }
