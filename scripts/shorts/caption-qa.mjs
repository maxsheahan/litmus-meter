// caption-qa.mjs (2026-12-17): measures what Max saw wrong on the Lutnick/Warren Shorts, in the real template, on the real
// spec. Read-only: nothing here is drawn into an export. For every caption page (after the template's own repage) at the
// moment its last word is up it checks:
//   fill     a page that is not the last of its speaker's turn holds TWO full lines (captions fill line 1, then line 2, and
//            page only when full; a page that turns early on one line wastes the box)
//   clipped  no page needs more than two lines (the box clips at two: the end of the sentence is cut off)
//   band     no blank band between the caption box and the next thing on screen (host pane: the 76 px chip band stays empty,
//            so the dashboard rides up; a gap over 80 px under host captions is the "blank spot")
//   solid    every underlined word is a SOLID underline (dotted reads as noise)
// Usage: node caption-qa.mjs <dash-spec.json> <fontsource-dir> <out.json>      exit 0 = no failures, 1 = failures, 2 = usage
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const [specPath, fonts, outPath] = process.argv.slice(2);
if (!specPath || !fonts || !outPath) { console.error("usage: node caption-qa.mjs <dash-spec.json> <fonts> <out.json>"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "cqa-"));
const html = join(tmp, "p.html");
writeFileSync(html, readFileSync(resolve(here, spec.template), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const BAND_MAX_HOST = 80, BAND_MAX_GUEST = 130;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto("file://" + html);
await page.evaluate(() => document.fonts.ready);
const T = await page.evaluate((s) => setup(s), spec);
const pages = await page.evaluate(() => PAGES.map((p) => ({ uid: p.uid, role: p.role, t0: p.t0, t1: p.t1, n: p.words.length })));
const res = { spec: specPath, template: spec.template, pages: pages.length, fails: [], measured: [], underlines: 0, solid: 0 };
for (let i = 0; i < pages.length; i++) {
  const p = pages[i], t = Math.max(p.t0 + 0.01, Math.min(p.t1 - 0.03, T.close - 0.01)), lastOfTurn = !pages[i + 1] || pages[i + 1].uid !== p.uid;
  await page.evaluate((x) => frame(x), t);
  const m = await page.evaluate(() => {
    const tx = document.getElementById("tx"), spans = [...tx.querySelectorAll(".w")];
    const tops = [...new Set(spans.map((s) => Math.round(s.getBoundingClientRect().top)))];
    const box = tx.getBoundingClientRect(), dash = document.getElementById("dash").getBoundingClientRect();
    const chips = [...document.querySelectorAll("#cr1 .chip, #cr2 .chip")].filter((c) => { for (let e = c; e; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === "none" || cs.visibility === "hidden" || +cs.opacity < 0.5) return false; } return true; });
    const below = chips.length ? Math.min(...chips.map((c) => c.getBoundingClientRect().top)) : dash.top;
    const ul = spans.filter((s) => getComputedStyle(s).textDecorationLine.includes("underline")).map((s) => getComputedStyle(s).textDecorationStyle);
    return { lines: tops.length, band: below - box.bottom, host: tx.classList.contains("int"), ul };
  });
  res.measured.push({ i, t: +t.toFixed(2), role: p.role, lines: m.lines, band: Math.round(m.band) });
  if (m.lines > 2) res.fails.push({ kind: "clipped", t: +t.toFixed(2), why: `page needs ${m.lines} lines, the box shows 2 (text cut off)` });
  if (!lastOfTurn && m.lines < 2 && p.n > 1) res.fails.push({ kind: "fill", t: +t.toFixed(2), why: `page turned early with ${m.lines} line (not the end of the speaker's turn)` });
  if (p.role !== "guest" && m.band > BAND_MAX_HOST) res.fails.push({ kind: "band", t: +t.toFixed(2), why: `${Math.round(m.band)} px blank under host captions (limit ${BAND_MAX_HOST})` });
  if (p.role === "guest" && m.band > BAND_MAX_GUEST) res.fails.push({ kind: "band", t: +t.toFixed(2), why: `${Math.round(m.band)} px blank under guest captions (limit ${BAND_MAX_GUEST})` });
  for (const s of m.ul) { res.underlines++; if (s === "solid") res.solid++; else res.fails.push({ kind: "solid", t: +t.toFixed(2), why: `underline style ${s}, not solid` }); }
}
res.verdict = res.fails.length ? "FAIL" : "PASS";
await browser.close();
writeFileSync(outPath, JSON.stringify(res, null, 1));
console.log(JSON.stringify({ verdict: res.verdict, pages: res.pages, fails: res.fails.length, underlines: res.underlines, solid: res.solid }));
process.exit(res.fails.length ? 1 : 0);
