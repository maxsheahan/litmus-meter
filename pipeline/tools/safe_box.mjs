// The LITMUS vertical safe box (every word a viewer must read), one home: pipeline/analysis/safe-areas/profiles.json
// "house_box". Max 2026-12-16: measured TikTok overlays (search bar, action column, caption) covered text in the
// 60..888 x 230..1500 box every gate used before. Import { SAFE } here; never hard-code the numbers in a gate.
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const here = dirname(fileURLToPath(import.meta.url));
export const PROFILES = JSON.parse(readFileSync(join(here, "../analysis/safe-areas/profiles.json"), "utf8"));
export const SAFE = PROFILES.house_box; // {x0, x1, y0, y1}
export const COVER = PROFILES.tiktok_cover_box; // {x0, x1, y0, y1}: what TikTok keeps of a 1080x1920 cover
export const outside = (x0, y0, x1, y1, tol = 1) => x0 < SAFE.x0 - tol || x1 > SAFE.x1 + tol || y0 < SAFE.y0 - tol || y1 > SAFE.y1 + tol;

// Every visible text run on the page at time t (frame(t) already called by the caller), as page-pixel boxes, with the
// ones outside the house box. Text inside an element marked data-deco (texture, e.g. the torn-headline collage behind a
// title, never meant to be read) is skipped. Visible = no ancestor display:none / visibility:hidden and the product of ancestor
// opacities >= 0.5 (a fading entrance or exit does not count). Text with no ink (width or height < 2) is skipped.
// Used by every vertical renderer's layout gate (intro_render, focus_end_render, story_video, seven_video, open_card,
// dash-qa, headlines skill) so a gate cannot miss text by selector.
export async function textOutside(page, S = SAFE, tol = 1) {
  return page.evaluate(([S, tol]) => {
    const op = (el) => { let a = 1; for (let e = el; e; e = e.parentElement) { const cs = getComputedStyle(e);
      if (cs.display === "none" || cs.visibility === "hidden") return 0; a *= parseFloat(cs.opacity); } return a; };
    const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode()); ) {
      const s = n.textContent.trim(); if (!s) continue; const el = n.parentElement; if (op(el) < 0.5 || el.closest("[data-deco]")) continue;
      const r = document.createRange(); r.selectNodeContents(n);
      // what is painted: the text box clipped by every overflow-hidden ancestor (an ellipsis line is judged by what shows)
      const clips = []; for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e);
        if (cs.overflowX !== "visible" || cs.overflowY !== "visible") clips.push(e.getBoundingClientRect()); }
      for (const q0 of r.getClientRects()) { const tr = q0.height * 0.17; // glyph box -> ink: trim ascent/descent padding as thumb_card.mjs does
        const q = { left: q0.left, right: q0.right, top: q0.top + tr, bottom: q0.bottom - tr };
        for (const c of clips) { q.left = Math.max(q.left, c.left); q.right = Math.min(q.right, c.right); q.top = Math.max(q.top, c.top); q.bottom = Math.min(q.bottom, c.bottom); }
        if (q.right - q.left < 2 || q.bottom - q.top < 2) continue;
        if (q.left < S.x0 - tol || q.right > S.x1 + tol || q.top < S.y0 - tol || q.bottom > S.y1 + tol)
          out.push({ text: s.slice(0, 40), el: el.id || el.className || el.tagName, x0: Math.round(q.left), y0: Math.round(q.top), x1: Math.round(q.right), y1: Math.round(q.bottom) }); }
    }
    return out; }, [S, tol]);
}
