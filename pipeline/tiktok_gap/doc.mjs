#!/usr/bin/env node
// doc.mjs <url> <quote> <out.png>: a picture of the source's own page around the quoted words, and where each line of
// the quote sits in it, as {"w","h","marks":[[x,y,w,h]]} in CSS px. The page is drawn 800 px wide at 2x.
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const [url, quote, out] = process.argv.slice(2);
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 800, height: 1000 }, deviceScaleFactor: 2 });
await p.goto(url, { waitUntil: 'load', timeout: 60000 }); await p.waitForTimeout(1500);
const on = await p.evaluate((q) => {
  const n = (s) => s.replace(/\s+/g, ' ').replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"');
  const w = document.createTreeWalker(document.body, 4), at = []; let all = '';
  while (w.nextNode()) { const e = w.currentNode.parentElement; if (!e || /SCRIPT|STYLE|NOSCRIPT/.test(e.tagName) || !e.getClientRects().length) continue;
    const t = w.currentNode.data; for (let i = 0; i < t.length; i++) { const c = n(t[i]); if (c === ' ' && all.endsWith(' ')) continue; all += c; at.push([w.currentNode, i]); } }
  const k = all.indexOf(n(q).trim()); if (k < 0) return null;
  const a = at[k], z = at[k + n(q).trim().length - 1], g = document.createRange(); g.setStart(...a); g.setEnd(z[0], z[1] + 1);
  for (const e of document.querySelectorAll('*')) if (/fixed|sticky/.test(getComputedStyle(e).position)) { e.style.visibility = 'hidden'; e.style.setProperty('opacity', '0', 'important'); }
  scrollTo({ top: g.getBoundingClientRect().top + scrollY - 150, behavior: 'instant' }); window.quoted = g; return true;
}, quote);
if (!on) { console.error('doc: those words are not on the page: ' + url); await b.close(); process.exit(1); }
await p.waitForTimeout(1200);
const r = await p.evaluate(() => {
  const lines = []; for (const q of window.quoted.getClientRects()) { if (q.width < 2) continue; const l = lines.find((m) => Math.abs(m[1] - q.top) < 6);
    if (l) { const x = Math.min(l[0], q.left); l[2] = Math.max(l[0] + l[2], q.right) - x; l[0] = x; } else lines.push([q.left, q.top, q.width, q.height]); }
  return lines;
});
const y = Math.max(0, r[0][1] - 150);
await p.screenshot({ path: out, clip: { x: 0, y, width: 800, height: 418 } });
console.log(JSON.stringify({ w: 800, h: 418, marks: r.map(([a, t, w, h]) => [a, t - y, w, h]) }));
await b.close();
