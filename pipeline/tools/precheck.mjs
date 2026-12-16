// Pre-render check for a meter Short (Max, 2026-11-30: "dude i need you to consider all these thigns before yourender").
// Walks the page every STEP s and reports: visible text outside the safe box, text under 24px, text clipped by its box,
// overlapping text blocks, tags shown under MIN_TAG s, and the report card's word count vs its still hold.
// Usage: NODE_PATH=... node precheck.mjs <spec.json> <template.html> <fontsource-dir>
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os"; import { join, resolve } from "node:path";
import { SAFE } from "./safe_box.mjs"; // house box (profiles.json house_box), Max 2026-12-16
const [specPath, tpl, fonts] = process.argv.slice(2);
// MIN_TAG: a tag label is two or three words; at ~3.5 words/s that is 0.6-0.9 s to read.
const MIN_PX = 24, STEP = 0.25, MIN_TAG = 0.8, READ_WPS = 3.5;
const spec = JSON.parse(readFileSync(specPath, "utf8")); delete spec.guides;
const dir = mkdtempSync(join(tmpdir(), "pre-")); const page_html = join(dir, "p.html");
writeFileSync(page_html, readFileSync(tpl, "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + page_html); await p.evaluate(() => document.fonts.ready);
const T = await p.evaluate((s) => setup(s), spec);
const issues = new Map(); const add = (k, t) => { if (!issues.has(k)) issues.set(k, []); const a = issues.get(k); if (a.length < 3) a.push(t.toFixed(2)); };
for (let t = 0; t < T.total; t += STEP) {
  await p.evaluate((x) => frame(x), t);
  const boxes = await p.evaluate(() => {
    const vis = (el) => { for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === "none" || cs.visibility === "hidden" || parseFloat(cs.opacity) < 0.5) return false; } return true; };
    const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode()); ) { const s = n.textContent.trim(); if (!s) continue; const el = n.parentElement; if (!vis(el)) continue;
      const r = document.createRange(); r.selectNodeContents(n); const rects = [...r.getClientRects()]; if (!rects.length) continue;
      const x0 = Math.min(...rects.map((q) => q.left)), x1 = Math.max(...rects.map((q) => q.right)), y0 = Math.min(...rects.map((q) => q.top)), y1 = Math.max(...rects.map((q) => q.bottom));
      let clip = false; for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.overflow !== "visible") { const rr = e.getBoundingClientRect(); if (y1 > rr.bottom + 1 || x1 > rr.right + 1) clip = true; } }
      const inEnd = !!el.closest("#end");
      const hold = document.getElementById("hold"); const holdUp = hold && parseFloat(getComputedStyle(hold).opacity) > 0.5;
      const hb = hold?.getBoundingClientRect(); const underHold = holdUp && !el.closest("#hold") && hb && y0 >= hb.top;
      if (underHold) continue;
      out.push({ s: s.slice(0, 40), x0, x1, y0, y1, rects: rects.map((q) => [q.left, q.right, q.top, q.bottom]), fs: parseFloat(getComputedStyle(el).fontSize), clip, inEnd }); }
    return out; });
  const endUp = await p.evaluate(() => parseFloat(getComputedStyle(document.getElementById("end")).opacity) > 0.5);
  for (const q of boxes) {
    if (endUp && !q.inEnd) continue;
    if (q.x0 < SAFE.x0 - 1 || q.x1 > SAFE.x1 + 1 || q.y0 < SAFE.y0 - 1 || q.y1 > SAFE.y1 + 1) add(`OUTSIDE SAFE BOX: "${q.s}" (${q.x0|0},${q.y0|0})-(${q.x1|0},${q.y1|0})`, t);
    if (q.fs < MIN_PX) add(`UNDER ${MIN_PX}px (${q.fs}px): "${q.s}"`, t);
    if (q.clip) add(`CLIPPED: "${q.s}"`, t);
  }
  const live = boxes.filter((q) => !(endUp && !q.inEnd));
  for (let i = 0; i < live.length; i++) for (let j = i + 1; j < live.length; j++) { const A = live[i], B = live[j];
    let hit = false; for (const [a0, a1, a2, a3] of A.rects) for (const [b0, b1, b2, b3] of B.rects) { if (Math.min(a1, b1) - Math.max(a0, b0) > 2 && Math.min(a3, b3) - Math.max(a2, b2) > 2) hit = true; }
    if (hit) add(`OVERLAP: "${A.s}" x "${B.s}"`, t); }
}
// tags: on screen from line start + 0.3 until the next caption starts
const L = spec.lines; const LEAD = 0.5;
L.forEach((l, i) => { if (!l.tag) return; const on = (l.at - spec.voice.start) + LEAD + (spec.tagDelay ?? 0.3), off = i + 1 < L.length ? (L[i + 1].at - spec.voice.start) + LEAD : T.close;
  if (off - on < MIN_TAG) add(`TAG TOO BRIEF (${(off - on).toFixed(1)}s < ${MIN_TAG}s): ${l.tag.label} on "${l.text.slice(0, 30)}"`, on); });
// report card reading time: words visible at full build vs the still hold
await p.evaluate((x) => frame(x), T.endcard - 0.05);
const words = await p.evaluate(() => document.getElementById("hold")?.innerText.split(/\s+/).filter(Boolean).length ?? 0);
const built = T.close + 0.2 + 5 * 1.1 + 0.5, still = T.endcard - built;
if (words / READ_WPS > still) add(`CARD TOO DENSE: ${words} words needs ~${(words / READ_WPS).toFixed(1)}s at ${READ_WPS} words/s, holds still ${still.toFixed(1)}s`, built);
await b.close();
console.log(`checked ${T.total.toFixed(1)}s at ${STEP}s steps; card ${words} words, still ${still.toFixed(1)}s`);
if (!issues.size) { console.log("PASS: no issues"); process.exit(0); }
for (const [k, ts] of issues) console.log(`- ${k}  @ ${ts.join(", ")}s`);
process.exit(1);
