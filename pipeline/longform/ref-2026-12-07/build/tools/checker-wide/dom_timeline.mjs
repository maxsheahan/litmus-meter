// dom_timeline.mjs: walk a meter Short's page (template + spec) frame by frame, the same DOM render23 screenshots, and dump
// (1) per-frame overlay state on the 30 fps output grid (chips, call badge, tag, notes, underlines, caption, header, footage box,
//     dashboard, card pages, end card): text, box, effective opacity (opacity x filter:opacity, up the ancestor chain);
// (2) a layout pass every LAYOUT_STEP_FRAMES: every visible text run with its rendered font size (SVG text scaled by its CTM),
//     line boxes, clipping, and a PNG of the page when two runs sit close enough that the ink gap must be measured from pixels;
// (3) at every layout step, the same page rendered at Max's phone width: a second page whose device scale maps the 1080 frame to
//     PHONE_W px (checklist 17 "at 320 px phone scale"), so the text is rasterized at phone size, not scaled down afterwards.
// Read only: writes JSON and PNGs into <outdir>. Starts one headless Chromium and closes it before exit.
// Usage: NODE_PATH=<dir with playwright> node dom_timeline.mjs <spec.json> <template.html> <fonts-dir> <open_s> <outdir>
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join, resolve } from "node:path";

const [specPath, tpl, fonts, openS, outDir] = process.argv.slice(2);
if (!outDir) { console.error("usage: node dom_timeline.mjs <spec.json> <template.html> <fonts-dir> <open_s> <outdir>"); process.exit(2); }
const FPS = 30;                 // render23 frame rate
const LAYOUT_STEP_FRAMES = 15;  // checklist item 17: every half second
const NEAR_PX = 21.33;   // checker-wide G3;             // two text runs closer than this (line boxes) get a page PNG so the ink gap can be measured
const JOBS = Math.max(1, Number(process.env.DOM_JOBS || 4));   // parallel page pairs for the frame walk
const PHONE_W = 640;   // checker-wide G2;            // checklist 17: Max's iPhone renders the 1080-wide Short 320 CSS px wide (tech-stack.md)
mkdirSync(outDir, { recursive: true });
const spec = JSON.parse(readFileSync(specPath, "utf8")); delete spec.guides;
const pageHtml = join(outDir, "page.html");
writeFileSync(pageHtml, readFileSync(tpl, "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const browser = await chromium.launch();
let exitCode = 0;
try {
  // helpers live in the page
  const HELPERS = () => {
    // countdown v17 local (2026-12-07, Max's word "Fix both checker rules"): grayVisible counts a duck gray-out
    // (a filter with grayscale > 0 and opacity >= 0.3, template 56+ .gcol) as visible, not as a hide; any other filter or a deeper fade still counts.
    window.__eop = (el, grayVisible) => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e);
      if (cs.display === "none" || cs.visibility === "hidden") return 0; o *= parseFloat(cs.opacity);
      const m = /opacity\(([\d.]+)\)/.exec(cs.filter || ""); if (m) { const f = parseFloat(m[1]); const gs = /grayscale\(([\d.]+)\)/.exec(cs.filter || "");
        if (!(grayVisible && gs && parseFloat(gs[1]) > 0 && f >= 0.3)) o *= f; } } return o; };
    window.__box = (el) => { const r = el.getBoundingClientRect(); return [Math.round(r.left * 10) / 10, Math.round(r.top * 10) / 10, Math.round(r.right * 10) / 10, Math.round(r.bottom * 10) / 10]; };
    window.__ov = () => {
      const o = {}; const g = (id) => document.getElementById(id);
      const chips = g("chips") ? [...g("chips").children].map((c) => ({ text: c.textContent.trim(), cls: c.className, box: __box(c), op: __eop(c) })) : [];
      const tg = g("tag"); const tagSpan = tg && tg.firstElementChild;
      const notes = g("note") ? [...g("note").children].map((d) => ({ text: d.textContent.trim(), box: __box(d.firstElementChild || d), op: __eop(d) })) : [];
      const q = g("q"); const us = q ? [...q.querySelectorAll("u")].map((u) => { const bs = (u.style.backgroundSize || "0% 0").split(" ")[0];
        return { text: u.textContent, prog: parseFloat(bs) / 100, box: __box(u), op: __eop(u) }; }) : [];
      const vb = document.querySelector(".vbox"); const hold = g("hold"); const end = g("end"); const dash = g("dash");
      const pages = hold ? [...hold.querySelectorAll(".page")].map((pg) => ({ id: pg.id, op: __eop(pg), text: pg.innerText.replace(/\s+/g, " ").trim().slice(0, 4000) })) : [];
      o.chips = chips; o.tag = tagSpan ? { text: tg.textContent.trim(), box: __box(tagSpan), op: __eop(tg) } : null;
      o.notes = notes; o.us = us;
      o.cap = q ? { text: q.textContent.trim(), op: __eop(q), cls: q.className } : null;
      o.header = { k: g("askk")?.textContent.trim() ?? "", text: g("asked")?.textContent.trim() ?? "", op: g("askbox") ? __eop(g("askbox")) : 0 };
      o.who = g("who") ? { text: g("who").textContent.trim(), op: __eop(g("who")) } : null;
      o.vbox = vb ? __eop(vb) : null; o.hold = hold ? __eop(hold) : 0; o.end = end ? __eop(end) : 0; o.dash = dash ? __eop(dash) : 0;
      o.pages = pages; o.rh = g("rh")?.textContent.trim() ?? ""; o.rl = g("rl")?.textContent.trim() ?? "";
      o.fpill = g("fpill") ? { text: g("fpill").textContent.trim(), op: __eop(g("fpill")) } : null;
      const nd = g("needle"); const rm = nd && /rotate\(([-\d.]+)/.exec(nd.getAttribute("transform") || "");
      o.needle = rm ? parseFloat(rm[1]) : null; o.needleOp = nd ? __eop(nd, true) : null; o.needleOpRaw = nd ? __eop(nd) : null;
      // heat meter rows (template 33A+): per speaker group, lit segments and the peak box's segment index
      const sg = g("sg"); o.meter = sg ? [...sg.querySelectorAll(":scope > g")].map((gr) => {
        const name = gr.querySelector("text")?.textContent.trim() || ""; const segs = [...gr.querySelectorAll("rect")].filter((r) => r.getAttribute("fill") !== "none");
        const lit = segs.filter((r) => (r.getAttribute("fill") || "").toUpperCase() !== "#DEDCD7").length;
        const pk = gr.querySelector('rect[fill="none"]'); let pi = null;
        if (pk) { const px = parseFloat(pk.getAttribute("x")) + 2; let best = 1e9; segs.forEach((r, i) => { const d = Math.abs(parseFloat(r.getAttribute("x")) - px); if (d < best) { best = d; pi = i; } }); }
        return { name, lit, n: segs.length, peak: pi, op: parseFloat(gr.getAttribute("opacity") || "1"), y: pk ? parseFloat(pk.getAttribute("y")) : null }; }) : [];
      return o; };
    // every visible text run: font size as rendered, line boxes, clipping by an overflow ancestor, region
    window.__layout = () => {
      const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n; (n = w.nextNode()); ) { const s = n.textContent.replace(/\s+/g, " ").trim(); if (!s) continue; const el = n.parentElement;
        if (el.closest("#guides") || el.closest("#open") || el.tagName === "STYLE" || el.tagName === "SCRIPT") continue;
        const op = __eop(el); if (op < 0.5) continue;
        const r = document.createRange(); r.selectNodeContents(n); const rects = [...r.getClientRects()].filter((q) => q.width > 0 && q.height > 0); if (!rects.length) continue;
        let fs = parseFloat(getComputedStyle(el).fontSize); const svg = el.closest("svg"); if (svg && el instanceof SVGElement) { const m = el.getScreenCTM(); if (m) fs = fs * Math.hypot(m.a, m.b); } else { for (let a = el; a && a !== document.body; a = a.parentElement) { const tf = getComputedStyle(a).transform; if (tf && tf !== "none") { const m = new DOMMatrix(tf); fs = fs * Math.hypot(m.a, m.b); } } }   // checker-wide G8
        const x0 = Math.min(...rects.map((q) => q.left)), x1 = Math.max(...rects.map((q) => q.right)), y0 = Math.min(...rects.map((q) => q.top)), y1 = Math.max(...rects.map((q) => q.bottom));
        let clip = null; for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e);
          if (cs.overflow !== "visible" && !(e instanceof SVGElement && e.tagName !== "svg")) { const rr = e.getBoundingClientRect(); if (y1 > rr.bottom + 1 || x1 > rr.right + 1 || x0 < rr.left - 1 || y0 < rr.top - 1) { clip = [rr.left, rr.top, rr.right, rr.bottom].map((v) => Math.round(v)); break; } } }
        const region = el.closest("#end") ? "end" : el.closest("#hold") ? "card" : el.closest("#dash") ? "dash" : el.closest("#askbox") ? "header" : "live";
        const colEl = el.closest(".col"); const col = colEl ? [...colEl.parentElement.children].indexOf(colEl) : -1;
        const owner = el.closest("[id]")?.id || ""; let top = el; while (top.parentElement && top.parentElement !== document.body) top = top.parentElement;
        const comp = top.id || String(top.className || ""); const cls = el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className;
        // occluded: at every line box's center the topmost painted element (effective opacity >= 0.05) is neither this element, inside it, nor around it
        const occ = rects.every((q) => { const hits = document.elementsFromPoint((q.left + q.right) / 2, (q.top + q.bottom) / 2);
          const h = hits.find((e) => !e.closest("#guides") && __eop(e) >= 0.05); return h && !(h === el || el.contains(h) || h.contains(el)); });
        out.push({ s: s.slice(0, 60), occ, x0, x1, y0, y1, rects: rects.map((q) => [q.left, q.top, q.right, q.bottom].map((v) => Math.round(v * 10) / 10)), fs: Math.round(fs * 10) / 10, clip, region, col, owner, comp, cls: String(cls || ""), op: Math.round(op * 100) / 100 }); }
      return out; };
    // dashboard graphics (checklist 17): each SVG rect's box against its SVG's box, and each row label's box against its own row's rects
    window.__gfx = () => { const out = []; const dash = document.getElementById("dash"); if (!dash || __eop(dash) < 0.5) return out;
      for (const svg of dash.querySelectorAll("svg")) { if (__eop(svg) < 0.5) continue; const sb = __box(svg);
        for (const g of svg.querySelectorAll(":scope > g, :scope g")) { const lab = g.querySelector(":scope > text"); if (!lab || __eop(g) < 0.5) continue;
          const rects = [...g.querySelectorAll(":scope > rect")].filter((r) => __eop(r) >= 0.5).map((r) => ({ box: __box(r), peak: r.getAttribute("fill") === "none" }));
          if (rects.length) out.push({ svg: sb, label: lab.textContent.trim(), lbox: __box(lab), rects }); } }
      return out; };
  };
  // every @font-face loaded before the first frame: fonts.ready alone resolves before a face the page has not used yet, so the first
  // note in that face was measured in the fallback font (a 7 px wider box at frame 126 on the 2026-12-07 countdown)
  const LOAD_FONTS = async () => { await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); await document.fonts.ready; };
  const pagePair = async () => {
    const p = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });   // checker-wide G2
    await p.goto("file://" + pageHtml); await p.evaluate(LOAD_FONTS);
    const T = await p.evaluate((s) => setup(s), spec);
    T.voice.video = await p.evaluate(() => { const r = document.querySelector(".vbox").getBoundingClientRect(); return { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) }; });   // checker-wide G7
    // the phone render: same page, same spec, device scale PHONE_W/1080, so a 1080x1920 page rasterizes to 320x569 px
    const p320 = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: PHONE_W / 1920 });   // checker-wide G2
    await p320.goto("file://" + pageHtml); await p320.evaluate(LOAD_FONTS);
    await p320.evaluate((s) => setup(s), spec);
    await p.evaluate(HELPERS);
    p.__T = T; return [p, p320];
  };
  const [p0, p320_0] = await pagePair(); const T = p0.__T;
  const OPENF = Math.round(Number(openS) * FPS);   // the opening layer's frames before the body (2.43 s -> 73 frames)
  const nBody = Math.ceil(T.total * FPS);
  // frames are independent (frame(t) sets the page for time t from the spec alone; checked byte for byte against a single pass),
  // so the walk runs as DOM_JOBS page pairs over contiguous frame ranges and the pieces are joined in frame order
  const walk = async (k0, k1) => {
  const frames = []; const layout = []; const shots = [];
  const [p, p320] = k0 === 0 ? [p0, p320_0] : await pagePair();
  // the template keeps state between frames (an ended tag keeps its text at opacity 0), so a shard first replays every earlier
  // frame in one in-page loop, on both pages, and reaches k0 in exactly the state a single pass would
  if (k0 > 0) for (const q of [p, p320]) await q.evaluate(([n, fps]) => { for (let k = 0; k < n; k++) frame(k / fps); }, [k0, FPS]);
  for (let k = k0; k < k1; k++) {
    const t = k / FPS;
    const ov = await p.evaluate((x) => { frame(x); return __ov(); }, t);
    frames.push({ n: OPENF + k, t: +((OPENF + k) / FPS).toFixed(4), tb: +t.toFixed(4), ...ov });
    if (t >= T.close - 0.25 && t <= T.cut + 0.25) {   // checklist 33: what sits behind the footage while it fades
      const vb = T.voice.video; const buf = await p.screenshot({ clip: { x: vb.x, y: vb.y, width: vb.w, height: vb.h } });
      const fn = join(outDir, `box${String(OPENF + k).padStart(5, "0")}.png`); writeFileSync(fn, buf); frames[frames.length - 1].boxShot = fn; }
    if (k % LAYOUT_STEP_FRAMES === 0) {
      const runs = await p.evaluate(() => __layout());
      const endUp = ov.end > 0.5; const live = runs.filter((r) => !endUp || r.region === "end");
      let near = false;
      for (let i = 0; i < live.length && !near; i++) for (let j = i + 1; j < live.length; j++) { const A = live[i], B = live[j];
        const hx = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0), vy = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0);
        const gapY = Math.max(A.y0, B.y0) - Math.min(A.y1, B.y1), gapX = Math.max(A.x0, B.x0) - Math.min(A.x1, B.x1);
        if ((hx > 0 && gapY >= -2 && gapY < NEAR_PX) || (vy > 0 && gapX >= -2 && gapX < NEAR_PX)) { if (A.owner !== B.owner || A.region === "card") { near = true; break; } } }
      let shot = null;
      if (near) { shot = join(outDir, `f${String(OPENF + k).padStart(5, "0")}.png`); await p.screenshot({ path: shot }); shots.push(shot); }
      const gfx = await p.evaluate(() => __gfx());
      await p320.evaluate((x) => frame(x), t);
      const shot320 = join(outDir, `p320_${String(OPENF + k).padStart(5, "0")}.png`); await p320.screenshot({ path: shot320 });
      layout.push({ n: OPENF + k, t: +((OPENF + k) / FPS).toFixed(4), tb: +t.toFixed(4), endUp, shot, shot320, runs: live, gfx }); }
  }
  return { frames, layout, shots };
  };
  const per = Math.ceil(nBody / JOBS); const parts = await Promise.all([...Array(JOBS).keys()].map((j) => walk(j * per, Math.min(nBody, (j + 1) * per))));
  const frames = parts.flatMap((x) => x.frames); const layout = parts.flatMap((x) => x.layout); const shots = parts.flatMap((x) => x.shots);
  const timing = { ...T, open: Number(openS), openFrames: OPENF, fps: FPS,
    clips: spec.clips.map((c) => ({ at: c.at, start: c.at - spec.voice.start, speaker: c.speaker, question: !!c.question, src: c.src || "", file: c.file || "", asked: c.asked || "", answerer: c.answerer || "" })) };
  writeFileSync(join(outDir, "timeline.json"), JSON.stringify({ timing, frames }));
  writeFileSync(join(outDir, "layout.json"), JSON.stringify({ timing, layout }));
  console.log(JSON.stringify({ frames: frames.length, layout: layout.length, shots: shots.length, close: T.close, cut: T.cut, endcard: T.endcard, total: T.total }));
} catch (e) { console.error(String(e && e.stack || e)); exitCode = 1; }
finally { await browser.close(); }
process.exit(exitCode);
