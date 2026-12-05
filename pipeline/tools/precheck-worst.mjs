// Worst-case pre-render check for the live panel of a meter Short (2026-12-03, lead session litmus2-8f: "FIX THE LIVE PANEL'S FIT").
// Substitutes worst-case text into a spec and runs (1) precheck.mjs unchanged on each variant (same checks: safe box, 24px floor,
// clipping, overlaps, tags) and (2) panel checks precheck.mjs cannot see: the strip and legend never move, the panel line stays
// at most three text lines and above the strip, the squares and legend stay inside the column, and the dial labels do not touch.
// Variants: A target smaller+bigger of eight long words, every claim with `grew`, 14 claims; B same with `grew` on every other claim
// (so both lines show); C no spec.target, per-claim shrank and grew of eight long words, 14 claims; D no made-smaller text at all.
// The report card is not judged: a precheck finding whose every time is at or after T.close (card and end card) is printed as CARD
// and does not decide the verdict; anything while the footage and panel are up does.
// Usage: NODE_PATH=... node precheck-worst.mjs <spec.json> <template.html> <fontsource-dir>   exit 0 = PASS, 1 = FAIL
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { tmpdir } from "node:os"; import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
const [specPath, tpl, fonts] = process.argv.slice(2);
if (!specPath || !tpl || !fonts) { console.error("usage: precheck-worst.mjs <spec.json> <template.html> <fontsource-dir>"); process.exit(2); }
const HERE = dirname(fileURLToPath(import.meta.url));
const LONG = "responsibility accountability circumvention internationally semiconductor manufacturers' distribution transshipments";
const N_CLAIMS = 14, STEP = 0.5, MIN_LABEL_GAP = 12, PINNED_TOL = 0.5, MAX_LINES = 3;
const base = JSON.parse(readFileSync(specPath, "utf8")); delete base.guides;
const isClaim = (l) => l.speaker === base.speaker && l.call && l.call !== "cannot_tell";

function withClaims(spec, n) { // repeat claim lines (same timings, no tag) until there are n claims
  const claims = spec.lines.filter(isClaim); if (!claims.length) return spec;
  const out = []; let extra = n - claims.length, k = 0;
  // the copy goes BEFORE its original, so the original (and its tag) keeps its real next caption and its real tag time
  for (const l of spec.lines) { if (isClaim(l) && extra > 0) { out.push({ ...l, tag: null }); extra--; } out.push(l); }
  while (extra-- > 0) out.push({ ...claims[k++ % claims.length], tag: null });
  return { ...spec, lines: out };
}
function variant(name) {
  let s = structuredClone(base);
  if (name === "A" || name === "B") { s.target = { ...(s.target || {}), smaller: LONG, bigger: LONG }; s = withClaims(s, N_CLAIMS);
    let i = 0; s.lines.forEach((l) => { if (isClaim(l)) { l.grew = name === "A" || i % 2 === 1 ? LONG : null; i++; } }); }
  if (name === "C") { delete s.target; s = withClaims(s, N_CLAIMS);
    let i = 0; s.lines.forEach((l) => { if (isClaim(l)) { l.shrank = LONG; l.grew = i % 2 === 1 ? LONG : null; i++; } }); }
  if (name === "D") { delete s.target; s.lines.forEach((l) => { if (isClaim(l)) { l.shrank = null; l.grew = null; } }); }
  return s;
}
const VARIANTS = { A: "target, all claims grew, 14 claims", B: "target, every other claim grew, 14 claims", C: "no target, per-claim shrank+grew, 14 claims", D: "no made-smaller text at all" };

const dir = mkdtempSync(join(tmpdir(), "worst-"));
const pageHtml = join(dir, "p.html");
writeFileSync(pageHtml, readFileSync(tpl, "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const b = await chromium.launch();
let fail = false;
for (const [v, desc] of Object.entries(VARIANTS)) {
  const spec = variant(v), sp = join(dir, `spec-${v}.json`); writeFileSync(sp, JSON.stringify(spec));
  console.log(`\n== ${v}: ${desc}`);
  // (1) the standard precheck, unchanged
  const r = spawnSync(process.execPath, [join(HERE, "precheck.mjs"), sp, resolve(tpl), resolve(fonts)], { encoding: "utf8", env: process.env });
  const lines = (r.stdout + r.stderr).trim().split("\n");
  console.log("  precheck " + lines[0]);
  // (2) panel checks
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto("file://" + pageHtml); await p.evaluate(() => document.fonts.ready);
  const T = await p.evaluate((s) => setup(s), spec);
  // a precheck finding counts against the PANEL when any of its times falls while the footage and panel are up (t < T.close);
  // findings only at t >= T.close are the report card or end card, printed as CARD and not judged by this check
  const found = lines.filter((l) => l.startsWith("- "));
  const live = found.filter((l) => { const m = l.match(/@ ([\d., ]+)s$/); return !m || m[1].split(",").some((x) => parseFloat(x) < T.close); });
  for (const l of found) if (!live.includes(l)) console.log("  CARD (not judged) " + l.slice(2));
  for (const l of live) console.log("  PANEL-TIME " + l.slice(2));
  if (r.status !== 0 && !found.length) { console.log("  precheck crashed"); fail = true; }
  if (live.length) fail = true;
  const issues = new Map(); const add = (k, t) => { if (!issues.has(k)) issues.set(k, []); const a = issues.get(k); if (a.length < 3) a.push(t.toFixed(2)); };
  let strip0 = null, key0 = null;
  for (let t = 0; t < T.close; t += STEP) {
    await p.evaluate((x) => frame(x), t);
    const m = await p.evaluate(() => {
      const R = (e) => { const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom, h: r.height }; };
      const strip = document.getElementById("lean2"), key = document.getElementById("lean2k"), line = document.getElementById("lshr");
      const col = strip.closest(".col2") || strip.parentElement.parentElement, cr = col.getBoundingClientRect(), cs = getComputedStyle(col);
      const inner = { l: cr.left + parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), r: cr.right - parseFloat(cs.paddingRight) };
      const sq = [...strip.children].map(R);
      const shown = line && parseFloat(getComputedStyle(line).opacity) > 0.05 && line.textContent.trim();
      const lh = line ? parseFloat(getComputedStyle(line).lineHeight) : 0;
      const keyRange = document.createRange(); keyRange.selectNodeContents(key); const kr = keyRange.getBoundingClientRect();
      const feet = [...document.querySelectorAll(".feet3 span")].map(R);
      return { strip: R(strip), key: R(key), keyText: { l: kr.left, r: kr.right }, sq, inner, panel: R(document.querySelector(".panel")),
        line: shown ? { ...R(line), lines: Math.round(R(line).h / lh) } : null, feet };
    });
    if (strip0 === null) { strip0 = m.strip.t; key0 = m.key.t; }
    if (Math.abs(m.strip.t - strip0) > PINNED_TOL || Math.abs(m.key.t - key0) > PINNED_TOL) add(`STRIP MOVED: top ${strip0.toFixed(1)} -> ${m.strip.t.toFixed(1)}, legend ${key0.toFixed(1)} -> ${m.key.t.toFixed(1)}`, t);
    if (m.sq.some((q) => q.r > m.inner.r + 1 || q.l < m.inner.l - 1)) add(`SQUARES OUTSIDE COLUMN (${m.sq.length} squares, last ends ${m.sq.at(-1).r.toFixed(0)} > ${m.inner.r.toFixed(0)})`, t);
    if (m.keyText.r > m.inner.r + 1) add(`LEGEND WIDER THAN COLUMN: ends ${m.keyText.r.toFixed(0)} > ${m.inner.r.toFixed(0)}`, t);
    if (m.key.b > m.panel.b - 2 || m.strip.b > m.panel.b - 2) add(`STRIP/LEGEND BELOW PANEL FOOT (${m.key.b.toFixed(0)} > ${(m.panel.b - 2).toFixed(0)})`, t);
    if (m.line) {
      if (m.line.lines > MAX_LINES) add(`PANEL LINE ${m.line.lines} TEXT LINES > ${MAX_LINES}`, t);
      if (m.line.b > m.strip.t - 2) add(`PANEL LINE HITS STRIP: line bottom ${m.line.b.toFixed(0)} >= strip top ${m.strip.t.toFixed(0)} - 2`, t);
    }
    for (let i = 1; i < m.feet.length; i++) { const gap = m.feet[i].l - m.feet[i - 1].r; if (gap < MIN_LABEL_GAP) add(`DIAL LABELS TOUCH: gap ${gap.toFixed(1)}px < ${MIN_LABEL_GAP}px`, t); }
  }
  await p.close();
  if (!issues.size) console.log("  panel PASS");
  for (const [k, ts] of issues) { console.log(`  panel - ${k}  @ ${ts.join(", ")}s`); fail = true; }
}
await b.close();
console.log(`\n${fail ? "FAIL" : "PASS"}: worst-case panel check of ${tpl.split("/").pop()} (lines marked CARD are the report card, printed but not judged)`);
process.exit(fail ? 1 : 0);
