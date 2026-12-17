// dash-template-test.mjs (2026-12-17): behaviour checks for template-dash2's column layout.
// Usage: node dash-template-test.mjs <fontsource-dir>   (uses the Landry fixture spec; exits 1 on any failure)
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const here = dirname(fileURLToPath(import.meta.url));
const fonts = process.argv[2]; if (!fonts) { console.error("usage: node dash-template-test.mjs <fonts>"); process.exit(2); }
const spec = JSON.parse(readFileSync(join(here, "../../pipeline/analysis/fixtures/landry-smith-20261214/out/dash-spec.json"), "utf8"));
const html = join(mkdtempSync(join(tmpdir(), "dt-")), "p.html");
writeFileSync(html, readFileSync(join(here, "template-dash2.html"), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + html); await p.evaluate(() => document.fonts.ready);
await p.evaluate(s => { window.__T = setup(s); }, spec);
let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.error("FAIL " + m); } else console.log("ok   " + m); };
const q = (t, f) => p.evaluate(([t, f]) => { frame(t); return eval(f); }, [t, f]);
const guest = spec.timeline.filter(e => e.guest && e.guest.ph && !e.guest.ph.pending);
const tg = guest.length ? guest[0].t + 0.1 : 30;

// 1. no appeal.word in the spec -> no "Leans on" chip (never a bare or guessed one)
ok(await q(tg, `document.querySelectorAll("#cr1 .chip").length`) === 0, "no Leans-on chip without appeal.word");
// 2. with appeal.word: chip appears, shows kind and the verbatim word
await p.evaluate(() => { for (const e of TL) if (e.guest && e.guest.appeal) { e.guest.appeal.pending = false; e.guest.appeal.label = "REASONING"; e.guest.appeal.kind = "ruling"; e.guest.appeal.word = "Supreme Court"; } });
ok(await q(tg, `$("cr1").textContent`) === "Leans on ruling: Supreme Court", "chip reads Leans on <kind>: <word>");
// 3. fit: a word over 14 letters is dropped, never cut or ellipsised
await p.evaluate(() => { for (const e of TL) if (e.guest && e.guest.appeal) e.guest.appeal.word = "Antidisestablishmentarian"; });
const txt = await q(tg, `$("cr1").textContent`);
ok(txt === "Leans on ruling" && !/…|\.\.\./.test(txt), "over-long word is dropped, no ellipsis");
// 4. the chip never overflows its 598 px column
await p.evaluate(() => { for (const e of TL) if (e.guest && e.guest.appeal) e.guest.appeal.word = "Supreme Court"; });
ok(await q(tg, `(()=>{const c=$("cr1").firstElementChild;return !c||c.getBoundingClientRect().right<=860.5})()`), "chip stays inside x 860");
// 5. verdict blank before any line is scored
ok(await q(0.05, `$("vcall").textContent`) === "", "verdict blank before the first scored line");
// 6. whole dashboard sits in the right column x 262-860 and above y 1500
const box = await q(tg, `(()=>{const r=$("dash").getBoundingClientRect(),t=$("tx").getBoundingClientRect();return [r.left,r.right,r.bottom,t.left,t.right]})()`);
ok(box[0] >= 262 && box[1] <= 860.5 && box[2] <= 1500 && box[3] >= 262 && box[4] <= 860.5, "dash and transcript inside x 262-860, y <= 1500");
// 7. underlines are live: a highlighted word is underlined as soon as it is spoken, before the unit's reading lands (highlight.at)
const h = spec.highlights.find(h => h.kind !== "request" && h.at > 0);
if (h) {
  const page = spec.pages.find(pg => pg.words.some(w => w.i === Math.max(h.w0, h.w1 - 2)));
  const w = page && page.words.find(w => w.i === Math.max(h.w0, h.w1 - 2));
  if (!(w && w.t0 < h.at - 0.3)) console.log("skip underline-live check (fixture has no highlight whose word is spoken well before its reading)");
  else ok(await q(w.t0 + 0.1, `[...document.querySelectorAll("#tx .w")].some(e=>/hl-/.test(e.className)&&e.classList.contains("on"))`), "word underlined when spoken, before its reading lands");
}
// 8. underline cap: at most 3 words per highlight
const longest = await p.evaluate(() => Math.max(...HL.filter(h => h.kind !== "request").map(h => h.w1 - h.w0 + 1)));
ok(longest <= 3, "underline highlights capped at 3 words (longest " + longest + ")");
await b.close(); process.exit(fails ? 1 : 0);
