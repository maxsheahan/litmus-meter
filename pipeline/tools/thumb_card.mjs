// Render a Short's thumbnail in the faces-and-names design (Max 2026-12-11: the opening-card thumbnails "look just like
// the dashboard. I think we can do a better job."). Fills cards/thumb-template.html, screenshots 1080x1920, writes a JPEG.
// Usage: node thumb_card.mjs <thumb.json> <fontsource-dir> <out.jpg>
//        node thumb_card.mjs --check <thumb.json>      (validate only, no browser)
// thumb.json:
//   {"layout": "solo" | "stack" | "lineup",
//    "headline": "Who won *2020?*"       lineup only (required); *word* = orange accent, _word_ = teal accent
//    "kicker":   "on *Jensen Huang*"     solo: line under the name; lineup: small italic line beside the headline
//    "band":     "Same Trump. New leader." stack only: the strip between the two panels
//    "tally":    "Three yes. _One no._"  optional closing line
//    deepdive (the Daily Deep Dive video; Max 2026-12-13 "Deep dive sucks too", the 12-12 card was too busy):
//                exactly 1 panel (one big face, last name), "words" (the story in 3 to 5 plain words, at most 34
//                characters, *word* for orange), "series" (default "Daily Deep Dive"). No heat lane, no tally.
//    headlines (ONE <NOUN>. <COUNT> HEADLINES., Max 2026-12-16): no panels; "noun", "count" (outlets, as a word), "cards":
//                1 to 3 {outlet, heat, headline (verbatim; *phrase* = orange underline)}; optional "hook" (Max 2026-12-17): one orange
//                strip under the cards, at most 44 characters. The video's opening frame uses the same rules.
//    seven (ONE <NOUN>. SEVEN HEADLINES., Max 2026-12-15): exactly 1 panel, the night's own photo, drawn UNCROPPED as a print
//                over the orange circle; "noun" (1 word, at most 9 letters: DINNER, VOTE), "credit" (required, on screen),
//                "strips" (0 to 4 headline-card images, relative to thumb.json, drawn whole behind the photo). No name.
//    "look":    0 to 4 (optional): the background family, see LOOKS in the template. Left out, look_pick.mjs picks the one used longest
//                ago and never the previous video's, keyed by the thumb.json's folder, and this file is rewritten with it. Look 0 is the approved graphite.
//    "panels": [{"photo": "<jpg/png path, relative to thumb.json>", "name": "<LAST NAME, never a job>",
//                "stamp": {"text": "Ducked", "tone": "up" | "down"}, "quote": "<their words, verbatim>",
//                "big": "2020" (stack: big label instead of the name), "lead": true (lineup: first panel drawn large),
//                "zoom": 1.15, "focus": "50% 0%"}]}
// Gates (exit 1): a name missing or longer than 16 characters, a stamp tone other than up/down, a photo that does not
// exist, wrong panel count for the layout, two text boxes overlapping, any text box outside x 8-1072 / y 30-1890 (the band is measured by its words) or overflowing its own box.
import { readFileSync, writeFileSync, mkdtempSync, existsSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { join, resolve, dirname } from "node:path";
import { pathToFileURL } from "node:url";
import { choose, LOOK_COUNT } from "./look_pick.mjs";

const COUNTS = { solo: [1, 1], stack: [2, 2], lineup: [2, 6], deepdive: [1, 1], seven: [1, 1], headlines: [0, 0] };

export function validate(d, base = ".") {
  const errs = [];
  if (!COUNTS[d.layout]) return [`layout must be one of ${Object.keys(COUNTS).join(", ")}`];
  if (d.look !== undefined && !(Number.isInteger(d.look) && d.look >= 0 && d.look < LOOK_COUNT)) errs.push(`look must be a whole number 0 to ${LOOK_COUNT - 1} (or left out, so look_pick.mjs picks one)`);
  const [lo, hi] = COUNTS[d.layout];
  const P = Array.isArray(d.panels) ? d.panels : [];
  if (P.length < lo || P.length > hi) errs.push(`${d.layout} takes ${lo === hi ? lo : `${lo} to ${hi}`} panels, got ${P.length}`);
  if (d.layout === "lineup" && !d.headline) errs.push("lineup needs a headline");
  if (d.layout === "deepdive") {
    const w = String(d.words || "").replace(/[*_]/g, "").trim(), n = w ? w.split(/\s+/).length : 0;
    if (!w) errs.push("deepdive needs words (the story in 3 to 5 plain words)");
    else if (n < 3 || n > 5) errs.push(`deepdive words must be 3 to 5 words, got ${n}`);
    else if (w.length > 34) errs.push("deepdive words longer than 34 characters");
    for (const k of ["headline", "heat", "tally"]) if (d[k] !== undefined) errs.push(`deepdive no longer takes "${k}" (one face, the name, 3 to 5 words)`);
  }
  if (d.layout === "headlines") {
    if (!/^[A-Za-z0-9]{2,9}$/.test(String(d.noun || "").trim())) errs.push("headlines needs noun: one word, 2 to 9 letters or digits (G20, DINNER)");
    if (!/^[A-Za-z-]{3,12}$/.test(String(d.count || "").trim())) errs.push("headlines needs count: the outlet count as a word (THIRTEEN), counted in the final package");
    const C = Array.isArray(d.cards) ? d.cards : [];
    if (C.length < 1 || C.length > 3) errs.push("headlines takes 1 to 3 cards");
    if (d.hook !== undefined && !/^[^*_]{3,44}$/.test(String(d.hook))) errs.push("headlines hook: one short line, 3 to 44 characters (the orange strip under the cards)");
    C.forEach((c, i) => {
      if (!String(c.outlet || "").trim()) errs.push(`card ${i}: outlet missing`);
      if (!String(c.headline || "").trim()) errs.push(`card ${i}: headline missing (the report's own, verbatim)`);
      if (!(Number(c.heat) >= 1 && Number(c.heat) <= 5)) errs.push(`card ${i}: heat must be the report's score, 1.0 to 5.0`);
    });
  }
  if (d.layout === "seven") {
    const n = String(d.noun || "").trim();
    if (!/^[A-Za-z]{2,9}$/.test(n)) errs.push("seven needs noun: one word, 2 to 9 letters (DINNER, VOTE)");
    if (!String(d.credit || "").trim()) errs.push("seven needs credit (the photo's source, shown on the thumbnail)");
    const S = d.strips || [];
    if (!Array.isArray(S) || S.length > 4) errs.push("seven takes 0 to 4 strips");
    else S.forEach((x, i) => { if (!existsSync(resolve(base, x))) errs.push(`strip ${i}: ${x} not found`); });
  }
  P.forEach((p, i) => {
    if (d.layout === "seven") { /* the night's photo carries no name: the credit is the label */ }
    else if (!p.name || !String(p.name).trim()) errs.push(`panel ${i}: name missing (names, never jobs)`);
    else if (p.name.length > 16) errs.push(`panel ${i}: name "${p.name}" is longer than 16 characters; use the last name`);
    if (!p.photo) errs.push(`panel ${i}: photo missing`);
    else if (!existsSync(resolve(base, p.photo))) errs.push(`panel ${i}: photo ${p.photo} not found`);
    if (p.stamp && !["up", "down"].includes(p.stamp.tone)) errs.push(`panel ${i}: stamp tone must be up or down`);
    if (p.stamp && !String(p.stamp.text || "").trim()) errs.push(`panel ${i}: stamp text empty`);
    if (p.lead && (d.layout !== "lineup" || i !== 0)) errs.push(`panel ${i}: only a lineup's first panel can be the lead`);
  });
  return errs;
}

// headlines opens the video for seconds (the stage draws the same layers), so it lives in the LITMUS safe box like every
// video frame (Max 2026-12-16, measured TikTok overlays): the title shrinks until each line is <= 800 px wide and the
// cards' bottom is <= 1500. pipeline/headlines/render.mjs calls this too, so the video's opening IS the thumbnail.
export function fitHeadlines(pg) {
  return pg.evaluate(async () => {
    // measure with the real faces: fonts.ready alone can resolve before a face the new text uses has loaded, and a
    // fallback face is wider, so the title would shrink further than it should (the video and the thumbnail differed)
    const t = document.querySelector(".hx .ttl");
    await Promise.all([...document.querySelectorAll(".hx .ttl, .hx .lg, .hx .on, .hx .chip, .hx .h, .hx .hook")].map((e) => { const c = getComputedStyle(e);
      return document.fonts.load(`${c.fontStyle} ${c.fontWeight} ${c.fontStretch} ${c.fontSize} ${c.fontFamily}`, e.textContent).catch(() => null); }));
    await document.fonts.ready;
    let fs = parseFloat(getComputedStyle(t).fontSize);
    while ([...t.children].some((c) => c.scrollWidth > 800) && fs > 110) { fs -= 4; t.style.fontSize = fs + "px"; }
    const hk = document.querySelector(".hx .hook"); if (hk) { let hs = parseFloat(getComputedStyle(hk).fontSize); while (hk.scrollWidth > 800 && hs > 30) { hs -= 2; hk.style.fontSize = hs + "px"; } }
    const cs = document.querySelector(".hx .cards"), hx = document.querySelector(".hx"), lg = document.querySelector(".hx .lg");
    // the look (thumb-template.html HX) sets the order of the blocks (title, cards, strip OR cards, strip, title), how far the
    // block sits down the frame, and its alignment; look 0 reproduces the original fixed positions exactly
    const order = hx.dataset.order || "tcs", dy = Number(hx.dataset.dy || 0), right = hx.dataset.ta === "right";
    const place = () => {
      lg.style.top = 270 + dy + "px";
      if (order === "tcs") { t.style.top = 336 + dy + "px"; if (cs) cs.style.top = Math.round(t.getBoundingClientRect().bottom + 44) + "px"; }
      else { if (cs) cs.style.top = 336 + dy + "px"; }
      if (cs && hk) hk.style.top = Math.round(cs.getBoundingClientRect().bottom + 18) + "px";
      if (hk && right) hk.style.left = 60 + 800 - hk.offsetWidth + "px";
      if (order === "cts") t.style.top = Math.round(((hk || cs).getBoundingClientRect().bottom) + 46) + "px"; };
    const bottom = () => order === "cts" ? t.getBoundingClientRect().bottom : (hk || cs).getBoundingClientRect().bottom;
    place(); while (cs && bottom() > 1500 && fs > 110) { fs -= 4; t.style.fontSize = fs + "px"; place(); } });
}

// TikTok keeps only the centered 3:4 of a 1080x1920 cover (Max 2026-12-17: "DID HE ANSWER?" and "DUCKED" were cut, the past
// few covers were oversized). The cover is the same design scaled to 0.75 (810x1440) and centered in that box, the sides
// filled with a blurred copy of the card; every word then sits in y 240-1680. Returns the card's boxes mapped into cover space.
export const COVER_SCALE = 0.75;
export const coverPath = (out) => out.replace(/\.jpg$/i, "") + "-tiktok-cover.jpg";
export async function makeCover(browser, src, out) {
  const pg = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  const url = pathToFileURL(resolve(src)).href, w = Math.round(1080 * COVER_SCALE), h = Math.round(1920 * COVER_SCALE);
  const page = join(mkdtempSync(join(tmpdir(), "cover-")), "cover.html");
  writeFileSync(page, `<!doctype html><body style="margin:0;width:1080px;height:1920px;overflow:hidden;background:#141518;position:relative">
<img src="${url}" style="position:absolute;left:-60px;top:-60px;width:1200px;height:2040px;object-fit:cover;filter:blur(36px) brightness(.55)">
<img src="${url}" style="position:absolute;left:${(1080 - w) / 2}px;top:${(1920 - h) / 2}px;width:${w}px;height:${h}px"></body>`);
  await pg.goto(pathToFileURL(page).href);
  await pg.evaluate(() => Promise.all([...document.images].map((im) => im.complete ? 0 : new Promise((ok) => { im.onload = im.onerror = ok; }))));
  await pg.screenshot({ path: out, type: "jpeg", quality: 92 });
  await pg.close();
}

async function main() {
  const args = process.argv.slice(2);
  if (args[0] === "--cover") { // node thumb_card.mjs --cover <thumb.jpg> [out.jpg]: cover from an existing 1080x1920 thumbnail
    const { chromium } = createRequire(import.meta.url)("playwright"); const b = await chromium.launch();
    const out = args[2] || coverPath(args[1]); await makeCover(b, args[1], out); await b.close(); console.log(out); return;
  }
  if (args[0] === "--check") {
    const f = args[1]; const d = JSON.parse(readFileSync(f, "utf8")); const errs = validate(d, dirname(resolve(f)));
    if (errs.length) { console.error(errs.join("\n")); process.exit(1); }
    console.log("thumb.json ok"); return;
  }
  const [f, fonts, out] = args;
  if (!f || !fonts || !out) { console.error("usage: node thumb_card.mjs <thumb.json> <fontsource-dir> <out.jpg>"); process.exit(2); }
  const d = JSON.parse(readFileSync(f, "utf8")); const base = dirname(resolve(f));
  const errs = validate(d, base);
  if (errs.length) { console.error(errs.join("\n")); process.exit(1); }
  if (d.look === undefined) { d.look = choose(dirname(resolve(f))); writeFileSync(f, JSON.stringify(d, null, 1) + "\n"); }
  d.panels = (d.panels || []).map((p) => ({ ...p, photo: pathToFileURL(resolve(base, p.photo)).href }));
  if (d.strips) d.strips = d.strips.map((x) => pathToFileURL(resolve(base, x)).href);
  const tpl = readFileSync(new URL("../cards/thumb-template.html", import.meta.url), "utf8").replaceAll("{{FONTS}}", pathToFileURL(resolve(fonts)).href);
  const page = join(mkdtempSync(join(tmpdir(), "thumb-")), "thumb.html"); writeFileSync(page, tpl);
  const { chromium } = createRequire(import.meta.url)("playwright");
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const perr = []; pg.on("pageerror", (e) => perr.push(String(e)));
  await pg.goto(pathToFileURL(page).href); await pg.evaluate(() => document.fonts.ready);
  await pg.evaluate((x) => window.draw(x), d);
  if (d.layout === "headlines") await fitHeadlines(pg);
  await pg.evaluate(() => Promise.all([...document.images].map((im) => im.complete ? 0 : new Promise((ok) => { im.onload = im.onerror = ok; }))));
  await pg.evaluate(() => Promise.all([...document.querySelectorAll(".ph")].map((e) => new Promise((ok) => {
    const im = new Image(); im.onload = im.onerror = ok; im.src = getComputedStyle(e).backgroundImage.slice(5, -2);
  }))));
  // one box per element; headline-type text (.hl, .band) is measured line by line on its glyphs, trimmed to cap height
  const boxes = await pg.evaluate(() => [...document.querySelectorAll("[data-text]")].flatMap((e) => {
    const text = e.textContent.slice(0, 40), over = e.scrollWidth > e.clientWidth + 2;
    if (e.classList.contains("hl") || e.classList.contains("band")) {
      const r = document.createRange(); r.selectNodeContents(e);
      return [...r.getClientRects()].filter((q) => q.width > 2).map((q) => {
        const trim = q.height * 0.17;
        return { text, x0: q.left | 0, y0: (q.top + trim) | 0, x1: q.right | 0, y1: (q.bottom - trim) | 0, over };
      });
    }
    const q = e.getBoundingClientRect();
    return [{ text, x0: q.left | 0, y0: q.top | 0, x1: q.right | 0, y1: q.bottom | 0, over }];
  }));
  await pg.screenshot({ path: out, type: "jpeg", quality: 90 });
  const cover = coverPath(out); await makeCover(b, out, cover);
  await b.close();
  // two text boxes may not overlap (a stamp over a name hides the name)
  const hit = (a, b) => a.text !== b.text && Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0) > 10 && Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0) > 10;
  const clash = [];
  boxes.forEach((a, i) => boxes.slice(i + 1).forEach((b) => { if (hit(a, b)) clash.push([a.text, b.text]); }));
  if (clash.length) { console.error("TEXT OVERLAPS: " + JSON.stringify(clash)); process.exit(1); }
  const { SAFE } = await import("./safe_box.mjs");
  const frameLayout = d.layout === "headlines"; // a video frame too: the house box, not the thumbnail margin
  const bad = boxes.filter((q) => (frameLayout ? (q.x0 < SAFE.x0 - 1 || q.x1 > SAFE.x1 + 1 || q.y0 < SAFE.y0 - 1 || q.y1 > SAFE.y1 + 1) : (q.x0 < 8 || q.x1 > 1072 || q.y0 < 30 || q.y1 > 1890)) || q.over);
  if (perr.length) { console.error("page error: " + perr.join(" | ")); process.exit(1); }
  if (bad.length) { console.error("TEXT OUTSIDE or OVERFLOWING: " + JSON.stringify(bad)); process.exit(1); }
  // the TikTok cover is the card at 0.75 centered: check every word's mapped box against what TikTok keeps
  const { COVER } = await import("./safe_box.mjs"), m = (v, o) => o + (v - o) * COVER_SCALE;
  const cbad = boxes.filter((q) => m(q.x0, 540) < COVER.x0 || m(q.x1, 540) > COVER.x1 || m(q.y0, 960) < COVER.y0 || m(q.y1, 960) > COVER.y1);
  if (cbad.length) { console.error("TEXT OUTSIDE THE TIKTOK COVER BOX: " + JSON.stringify(cbad)); process.exit(1); }
  console.log(`${out} + ${cover}: ${boxes.length} text boxes, all inside`);
  // Provenance stamp (Max 2026-12-13, fifth wrong thumbnail in two days: a rebuild re-used an earlier run's thumb.jpg in a
  // retired layout). upload_youtube.py and set_thumbnail.py refuse a thumbnail without a stamp that matches its bytes.
  const { createHash } = await import("node:crypto");
  const sha = createHash("sha256").update(readFileSync(out)).digest("hex");
  writeFileSync(out + ".stamp.json", JSON.stringify({ layout: d.layout, sha256: sha, thumb_json: resolve(f), rendered_at: new Date().toISOString() }) + "\n");
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) main();
