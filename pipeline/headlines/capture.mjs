// Step 3 of the headlines video: capture the Deep Dive page's own graphics with the video stylesheet (video.css).
// No judgment here: production.json names every graphic, its page section and what to highlight; this script only
// screenshots and measures. Each PNG is captured 1600 px wide (drawn 800 px wide in the 1080x1920 frame, inside the
// LITMUS safe box x 60-860).
//   node capture.mjs <production.json> <page.html> <assets-dir>
// Writes <assets-dir>/<name>.png (+ <name>.1.png for a fact row's lit state) and meta.json:
//   {<name>: {w, h, kids: [rects of direct children], phrases: {<phrase>: [rects]}, chips?: [{t, rect}], bar?, count?, n?, N?}}
// Rects are in PNG px. Fails (exit 1) when a selector, a phrase or a chip is not found: nothing is guessed.
import { createRequire } from "node:module";
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { resolve, join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(join(here, "../tools/seven_video.mjs"))("playwright");
const TARGET = 1600; // PNG width; the stage draws it at 800

export const BANDS = [[1.5, "Calm"], [2.5, "Grounded"], [3.5, "Mixed"], [4.5, "Running hot"], [9, "Hyperbolic"]];
export const band = (h) => { const i = BANDS.findIndex(([hi]) => h < hi); return { i: i + 1, name: BANDS[i][1] }; };
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
export const marks = (s) => esc(s).replace(/\*([^*]+)\*/g, "<mark>$1</mark>");

// every phrase a production asks to highlight on a graphic (hl entries with "p"), by graphic name
export function phrasesByGraphic(prod) {
  const out = {};
  const base = (g) => (prod.graphics[g] && prod.graphics[g].of) || g;
  for (const b of prod.beats) for (const it of b.show || []) if (it.g) for (const h of it.hl || []) if (h.p) (out[base(it.g)] ||= new Set()).add(h.p);
  return Object.fromEntries(Object.entries(out).map(([k, v]) => [k, [...v]]));
}

async function main() {
  const [prodPath, pagePath, outDir] = process.argv.slice(2);
  if (!prodPath || !pagePath || !outDir) { console.error("usage: node capture.mjs <production.json> <page.html> <assets-dir>"); process.exit(2); }
  const prod = JSON.parse(readFileSync(prodPath, "utf8"));
  const css = readFileSync(join(here, "video.css"), "utf8");
  const pageUrl = pathToFileURL(resolve(pagePath)).href;
  mkdirSync(outDir, { recursive: true });
  const want = phrasesByGraphic(prod);
  const browser = await chromium.launch();
  const meta = {}, errs = [];
  for (const [name, g] of Object.entries(prod.graphics)) {
    if (g.of) continue; // a crop of another graphic: plan.py cuts it from that graphic's PNG
    const vw = g.width || 420, dpr = TARGET / (vw - 32);
    const ctx = await browser.newContext({ viewport: { width: vw, height: 1600 }, deviceScaleFactor: dpr });
    const p = await ctx.newPage();
    await p.goto(`${pageUrl}?only=${g.section}`); await p.addStyleTag({ content: css });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    // build the element to shoot
    let sel = g.select;
    if (g.card) { // a headline card in the belief wall's design, the report's own headline, *phrase* marked
      const c = g.card, b = band(+c.heat);
      await p.evaluate(({ head, body }) => { const ul = document.querySelector("ul.wall"); const li = ul.querySelector("li").cloneNode(true);
        li.className = "vid"; li.id = "vidcard"; li.innerHTML = head + body; ul.appendChild(li); },
      { head: `<b style="display:flex;align-items:center;justify-content:space-between">${esc(c.outlet)}<span class="pill" style="background:var(--b${b.i});margin-left:8px;letter-spacing:.06em">${(+c.heat).toFixed(1)} ${b.name}</span></b>`, body: marks(c.headline) });
      sel = "#vidcard";
    }
    if (g.set_html) await p.evaluate(({ s, h }) => { document.querySelector(s).innerHTML = h; }, { s: g.select, h: g.set_html });
    if (g.factrow) {
      const fr = g.factrow;
      const both = await p.evaluate((rows) => { const fl = [...document.querySelectorAll("details.fl")];
        const get = (l) => { const d = fl.find((f) => f.querySelector(".fl-h b").textContent.trim() === l); if (!d) throw new Error("fact row not on the page: " + l);
          return [...d.querySelectorAll(".chip")].map((c) => [c.textContent.trim(), c.classList.contains("y")]); };
        const R = rows.map(get); return R[0].map(([n], i) => [n, R.every((r) => r.find((x) => x[0] === n)?.[1])]); }, fr.rows).catch((e) => { errs.push(`${name}: ${e.message}`); return null; });
      if (!both) { await ctx.close(); continue; }
      const n = both.filter((x) => x[1]).length, N = both.length;
      await p.evaluate(({ both, label, n, N }) => { const fl = document.querySelector("details.fl"); const c = fl.cloneNode(true); c.open = true; c.id = "vidfl";
        c.querySelector(".fl-h b").textContent = label; c.querySelector(".fl-h span").textContent = `${n} of ${N}`;
        c.querySelector(".fl-c").innerHTML = both.filter((x) => x[1]).map(([nm]) => `<button class="c chip">${nm}</button>`).join("");
        c.querySelector(".fl-bar i").style.width = "0%"; c.style.cssText = "background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:12px 12px 14px";
        document.querySelector(".factlist").prepend(c); document.querySelector("#vidfl .fl-h span").style.visibility = "hidden"; }, { both, label: fr.label, n, N });
      const el = await p.$("#vidfl"); await el.screenshot({ path: join(outDir, name + ".png") });
      await p.evaluate(({ n, N }) => { const c = document.querySelector("#vidfl"); c.querySelector(".fl-h span").style.visibility = "visible";
        c.querySelector(".fl-bar i").style.width = Math.round(100 * n / N) + "%"; c.querySelectorAll(".chip").forEach((ch) => ch.classList.add("y")); }, { n, N });
      await el.screenshot({ path: join(outDir, name + ".1.png") });
      meta[name] = { ...(await measure(p, el, dpr, [], ".chip")), n, N, both: both.filter((x) => x[1]).map((x) => x[0]),
        bar: (await rectsOf(p, el, dpr, ".fl-bar"))[0], count: (await rectsOf(p, el, dpr, ".fl-h span"))[0] };
      await ctx.close(); continue;
    }
    if (g.clip) { // a region of the section, from one element's top to another's bottom
      const box = await p.evaluate(({ a, z }) => { const A = document.querySelector(a), Z = document.querySelector(z); if (!A || !Z) return null;
        const r = A.getBoundingClientRect(); return { x: r.left - 6, y: r.top + scrollY - 12, width: r.width + 12, height: Z.getBoundingClientRect().bottom - r.top + 24 }; }, { a: g.clip.from, z: g.clip.to });
      if (!box) { errs.push(`${name}: clip ${g.clip.from} .. ${g.clip.to} not on the page`); await ctx.close(); continue; }
      await p.screenshot({ path: join(outDir, name + ".png"), clip: box, fullPage: true });
      const m = await p.evaluate(({ box, D, chips, ph }) => {
        const R = (q) => ({ x: (q.left - box.x) * D, y: (q.top + scrollY - box.y) * D, w: q.width * D, h: q.height * D });
        return { w: Math.round(box.width * D), h: Math.round(box.height * D),
          chips: chips ? [...document.querySelectorAll(chips)].map((c) => ({ t: c.textContent.trim(), ...R(c.getBoundingClientRect()) })) : [] };
      }, { box, D: dpr, chips: g.chips });
      meta[name] = { ...m, kids: [], phrases: {} };
      if ((want[name] || []).length) errs.push(`${name}: phrases can't be highlighted on a clip graphic; use chips`);
      await ctx.close(); continue;
    }
    const els = sel ? await p.$$(sel) : [];
    const el = els[g.index || 0];
    if (!el) { errs.push(`${name}: ${sel} (index ${g.index || 0}) not on the page in section ${g.section}`); await ctx.close(); continue; }
    await el.scrollIntoViewIfNeeded(); await el.screenshot({ path: join(outDir, name + ".png") });
    meta[name] = await measure(p, el, dpr, want[name] || [], g.chips);
    for (const ph of want[name] || []) if (!meta[name].phrases[ph]?.length) errs.push(`${name}: phrase not found word for word: "${ph}"`);
    await ctx.close();
  }
  await browser.close();
  writeFileSync(join(outDir, "meta.json"), JSON.stringify(meta, null, 1));
  if (errs.length) { console.error("capture: " + errs.join("\n capture: ")); process.exit(1); }
  console.log(JSON.stringify({ graphics: Object.keys(meta).length, out: outDir }));
}

function rectsOf(p, el, D, sel) {
  return p.evaluate(([e, sel, D]) => { const eb = e.getBoundingClientRect();
    return [...e.querySelectorAll(sel)].flatMap((c) => [...c.getClientRects()].map((q) => ({ t: c.textContent.trim(), x: (q.left - eb.left) * D, y: (q.top - eb.top) * D, w: q.width * D, h: q.height * D }))); }, [el, sel, D]);
}

// size, direct children (for crops), every occurrence of each phrase (quotes normalised), optional chips
async function measure(p, el, D, phrases, chipSel) {
  const m = await p.evaluate(([e, ph, D]) => {
    const eb = e.getBoundingClientRect(), N = (s) => s.replace(/[’‘]/g, "'").replace(/[“”]/g, '"').toLowerCase();
    const R = (q) => ({ x: (q.left - eb.left) * D, y: (q.top - eb.top) * D, w: q.width * D, h: q.height * D });
    // phrases may cross text nodes (a <mark> inside a headline): search the element's whole text, map back to nodes
    const nodes = [], w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n, all = "";
    while ((n = w.nextNode())) { nodes.push([n, all.length]); all += n.textContent; }
    const at = (k) => { let i = nodes.length - 1; while (i > 0 && nodes[i][1] > k) i--; return [nodes[i][0], k - nodes[i][1]]; };
    const phrases = {};
    for (const t of ph) { const hay = N(all), nd = N(t), out = []; let i = hay.indexOf(nd);
      while (i >= 0) { const r = document.createRange(); r.setStart(...at(i)); r.setEnd(...at(i + nd.length));
        out.push(...[...r.getClientRects()].filter((q) => q.width > 1).map(R)); i = hay.indexOf(nd, i + nd.length); }
      phrases[t] = out; }
    // smallest text on the graphic, in frame px (the PNG is drawn at half its width)
    let minfont = 1e9; const w2 = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    while ((n = w2.nextNode())) { if (!n.textContent.trim()) continue; const par = n.parentElement, cs = getComputedStyle(par);
      if (cs.visibility === "hidden" || cs.display === "none" || +cs.opacity === 0) continue; minfont = Math.min(minfont, parseFloat(cs.fontSize) * D / 2); }
    return { w: Math.round(eb.width * D), h: Math.round(eb.height * D), minfont: minfont === 1e9 ? null : Math.round(minfont * 10) / 10, kids: [...e.children].map((c) => R(c.getBoundingClientRect())), phrases };
  }, [el, phrases, D]);
  if (chipSel) m.chips = await rectsOf(p, el, D, chipSel);
  return m;
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) main();
