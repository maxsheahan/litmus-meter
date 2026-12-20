// dash-qa.mjs (2026-12-15): layout QA for a dashboard template (template-dash2 and later). QA only: nothing here is
// ever drawn into an export. For each sample time it checks every visible text element:
//   - inside the 1080x1920 canvas;
//   - clear of each REQUIRED safe-area profile (pipeline/analysis/safe-areas/profiles.json), advisory profiles reported;
//   - not overflowing its box (text cut off without an ellipsis rule) and not overlapping a sibling text element;
//   - font size, reported as CSS px on phones 320/360/390/430 CSS px wide (the video scales to the phone width).
// It also writes overlay previews (TikTok / YouTube organic zones over the frame) for the eyes.
// Usage: node dash-qa.mjs <spec.json> <fontsource-dir> <outdir> [t ...]
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const [specPath, fonts, outDir, ...ts] = process.argv.slice(2);
if (!specPath || !fonts || !outDir) { console.error("usage: node dash-qa.mjs <spec.json> <fonts> <outdir> [t...]"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const prof = JSON.parse(readFileSync(join(here, "../../pipeline/analysis/safe-areas/profiles.json"), "utf8"));
mkdirSync(outDir, { recursive: true });
const tmp = mkdtempSync(join(tmpdir(), "dqa-"));
const html = join(tmp, "p.html");
writeFileSync(html, readFileSync(join(here, spec.template), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const PHONES = [320, 360, 390, 430];
const MIN_CANVAS_PX = 22; // floor for any text: 6.5 CSS px on a 320 px phone, 7.9 on 390. Footnotes only; values are >= 36.

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto("file://" + html);
await page.evaluate(() => document.fonts.ready);
const T = await page.evaluate((s) => setup(s), spec);
const times = ts.length ? ts.map(Number) : [...new Set(spec.timeline.map((e) => +(e.t + 0.6).toFixed(2)))].filter((t) => t < T.close).concat([T.close + 3]);

function zoneHits(b, p) {
  const W = 1080, H = 1920, out = [];
  if (b.y < p.top) out.push("top");
  if (b.y + b.h > H - p.bottom) out.push("bottom");
  if (b.x < p.left) out.push("left");
  if (b.x + b.w > W - p.right && b.y + b.h > p.right_from_y) out.push("right");
  return out;
}

const report = { spec: specPath, template: spec.template, times: [], failures: [], warnings: [], min_font: null };
// Massie lesson 3: with meter marks in the spec, every overplay/downplay/ph highlight must lie inside one (every underline is a meter mark).
if (Array.isArray(spec.meter_marks)) {
  const words = new Map(spec.pages.flatMap((p) => p.words.map((w) => [w.i, w])));
  for (const h of spec.highlights || []) {
    if (!["downplay", "overplay", "ph"].includes(h.kind)) continue;
    const ws = []; for (let i = h.w0; i <= h.w1; i++) if (words.has(i)) ws.push(words.get(i));
    if (!ws.length) continue;
    const a = ws[0].t0, b = ws[ws.length - 1].t1;
    if (!spec.meter_marks.some((m) => m.at0 - 0.2 <= a && b <= m.at1 + 0.2)) report.failures.push({ kind: "not-a-meter-mark", t: a, text: ws.map((w) => w.w).join(" "), highlight: h.kind });
  }
}
let minFont = { px: 1e9 };
for (const t of times) {
  await page.evaluate((x) => frame(x), t);
  const els = await page.evaluate(() => {
    const vis = (el) => { for (let e = el; e; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === "none" || cs.visibility === "hidden" || +cs.opacity < 0.5) return false; } return true; };
    const out = [], all = [...document.querySelectorAll("body *")];
    for (const el of all) {
      if (el.closest("svg") || !vis(el)) continue;
      const own = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
      if (!own) continue;
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      if (!r.width || !r.height) continue;
      const clipped = (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) && cs.overflow === "hidden";
      const ellipsis = cs.textOverflow === "ellipsis" || cs.webkitLineClamp !== "none";
      const anc = []; for (let e = el.parentElement; e; e = e.parentElement) anc.push(all.indexOf(e));
      out.push({ k: all.indexOf(el), anc, id: el.id || el.className || el.tagName, text: el.textContent.trim().slice(0, 60), x: r.x, y: r.y, w: r.width, h: r.height,
        font: parseFloat(cs.fontSize), clipped, ellipsis, pane: el.closest("#gp") ? "guest" : el.closest("#ip") ? "interviewer" : el.closest("#end") ? "end" : "frame" });
    }
    return out;
  });
  const row = { t, elements: els.length, issues: [] };
  for (const e of els) {
    if (e.x < 0 || e.y < 0 || e.x + e.w > 1080 || e.y + e.h > 1920) row.issues.push({ kind: "off-canvas", el: e.id, text: e.text });
    // the LITMUS house box (profiles.json house_box, Max 2026-12-16): required on every vertical format
    { const H = prof.house_box; if (e.x < H.x0 - 1 || e.x + e.w > H.x1 + 1 || e.y < H.y0 - 1 || e.y + e.h > H.y1 + 1) row.issues.push({ kind: "safe-area", profile: "house_box", sides: [], el: e.id, text: e.text }); }
    for (const name of prof.required) { const z = zoneHits(e, prof.profiles[name]); if (z.length) row.issues.push({ kind: "safe-area", profile: name, sides: z, el: e.id, text: e.text }); }
    for (const name of prof.advisory) { const z = zoneHits(e, prof.profiles[name]); if (z.length) report.warnings.push({ t, kind: "safe-area-advisory", profile: name, sides: z, el: e.id }); }
    if (e.clipped && !e.ellipsis) row.issues.push({ kind: "overflow", el: e.id, text: e.text });
    if (e.clipped && e.ellipsis) report.warnings.push({ t, kind: "truncated", el: e.id, text: e.text });
    if (e.font < minFont.px) minFont = { px: e.font, el: e.id, text: e.text };
  }
  // overlaps between text boxes in the same pane (ignores containment: a label inside its row)
  for (let i = 0; i < els.length; i++) for (let j = i + 1; j < els.length; j++) {
    const a = els[i], b = els[j]; if (a.pane !== b.pane) continue;
    const ix = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), iy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
    const contains = (p, q) => p.x <= q.x && p.y <= q.y && p.x + p.w >= q.x + q.w && p.y + p.h >= q.y + q.h;
    const related = a.anc.includes(b.k) || b.anc.includes(a.k);
    if (ix > 4 && iy > 4 && !related && !contains(a, b) && !contains(b, a)) row.issues.push({ kind: "overlap", a: a.id, b: b.id, text: [a.text, b.text] });
  }
  report.times.push(row);
  for (const i of row.issues) report.failures.push({ t, ...i });
}
report.min_font = { canvas_px: minFont.px, el: minFont.el, text: minFont.text,
  phones: Object.fromEntries(PHONES.map((w) => [w, +(minFont.px * w / 1080).toFixed(1)])) };
if (report.min_font.canvas_px < MIN_CANVAS_PX) report.failures.push({ kind: "min-font", ...report.min_font, floor_canvas_px: MIN_CANVAS_PX });

// overlay previews: guest frame and interviewer frame, each with both organic profiles
const pick = (mode) => { const m = spec.modes.find((x) => x.mode === mode); return m ? m.t0 + 2 : 1; };
for (const [mode, t] of [["guest", pick("guest")], ["interviewer", pick("interviewer")]]) {
  await page.evaluate((x) => frame(x), t);
  for (const name of ["youtube-organic", "tiktok-organic", "youtube-ads"]) {
    const p = prof.profiles[name];
    await page.evaluate(({ p, name }) => {
      const d = document.createElement("div"); d.id = "qa-ov"; d.style.cssText = "position:absolute;inset:0;pointer-events:none;z-index:99";
      const band = (css) => { const b = document.createElement("div"); b.style.cssText = "position:absolute;background:rgba(220,30,60,.28);outline:2px dashed rgba(220,30,60,.9);" + css; d.appendChild(b); };
      band(`left:0;top:0;width:1080px;height:${p.top}px`); band(`left:0;bottom:0;width:1080px;height:${p.bottom}px`);
      band(`left:0;top:${p.top}px;width:${p.left}px;bottom:${p.bottom}px`);
      band(`right:0;top:${Math.max(p.top, p.right_from_y)}px;width:${p.right}px;bottom:${p.bottom}px`);
      const l = document.createElement("div"); l.textContent = "QA OVERLAY · " + name + " (never exported)";
      l.style.cssText = "position:absolute;left:12px;bottom:12px;font:600 26px sans-serif;color:#b0102c;background:#fff;padding:4px 8px"; d.appendChild(l);
      document.body.appendChild(d);
    }, { p, name });
    await page.screenshot({ path: join(outDir, `overlay-${mode}-${name}.png`) });
    await page.evaluate(() => document.getElementById("qa-ov").remove());
  }
}
await browser.close();
writeFileSync(join(outDir, "layout-qa.json"), JSON.stringify(report, null, 1));
console.log(JSON.stringify({ times: report.times.length, failures: report.failures.length, warnings: report.warnings.length, min_font: report.min_font }));
process.exit(report.failures.length ? 1 : 0);
