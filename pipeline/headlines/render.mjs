// Step 7 of the headlines video: the thumbnail (thumb_card.mjs layout "headlines", the reviewed design, stamped), the
// opening's layers cut from that same render, then the stage (stage.html) drawn from timeline.json, frame by frame.
// Checks here (exit 1): the stack fits; every text run and every page graphic is inside the LITMUS safe box at each
// item's settled moment, every caption, the payoff, the echo and the sign-off.
//   node render.mjs <production.json> <work-dir> <fontsource-dir> [--no-video]
// Writes <work-dir>/thumb.jpg (+ .stamp.json), layers/, thumb-frame.png (the stage at the thumbnail moment),
// stills/*.jpg (one per beat, the payoff and the sign-off), silent.mp4, render.json.
import { createRequire } from "node:module";
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";
import { renderPieces, shownHtml, keyWithFiles, fileHasher } from "./chunks.mjs";
import { execFileSync, spawn } from "node:child_process";
import { tmpdir } from "node:os";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { fitHeadlines } from "../tools/thumb_card.mjs";
import { SAFE, textOutside } from "../tools/safe_box.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(join(here, "../tools/seven_video.mjs"))("playwright");
const FPS = 30;

const [prodPath, workArg, fontsArg] = process.argv.slice(2).filter((a) => !a.startsWith("--"));
const NO_VIDEO = process.argv.includes("--no-video");
if (!prodPath || !workArg || !fontsArg) { console.error("usage: node render.mjs <production.json> <work-dir> <fonts> [--no-video]"); process.exit(2); }
const work = resolve(workArg), fonts = resolve(fontsArg);
const prod = JSON.parse(readFileSync(prodPath, "utf8"));
const tl = JSON.parse(readFileSync(join(work, "timeline.json"), "utf8"));
const fails = [];

// ---- thumbnail: the reviewed design, rendered and stamped by thumb_card (the uploader accepts only its stamp)
// Cover variety (Max 2026-12-17/18, 2026-12-19 run refused the ink cover as too close to 12-16): production.json may name thumbnail.theme;
// otherwise take the first look cover_gate.py says is unused in the last 14 days, so the cover varies without a hand edit.
let theme = prod.thumbnail.theme;
if (!theme) {
  try {
    const free = execFileSync("python3", [join(here, "../tools/cover_gate.py"), "suggest", "--layout", "headlines", "--day", prod.date || new Date().toISOString().slice(0, 10)], { encoding: "utf8" }).split("\n").map((l) => l.trim().split("|")).filter((a) => a[0] === "headlines");
    // dark grounds first: the video body takes the theme's ground, and orange fails the sparse-screen check on a quote card (2026-12-19)
    const rank = (t) => { const i = ["blue", "teal", "ink", "orange", "cream"].indexOf(t); return i < 0 ? 9 : i; };
    theme = free.length ? free.map((a) => a[1]).sort((a, b) => rank(a) - rank(b))[0] : undefined;
  } catch { /* no registry or no Pillow: keep the default look; videos_page stage still gates it */ }
}
const thumb = { layout: "headlines", ...(theme && theme !== "ink" ? { theme } : {}), ...(prod.title.lines ? { lines: prod.title.lines } : { noun: prod.title.noun, count: prod.title.count }), cards: prod.thumbnail.cards, ...(prod.thumbnail.hook ? { hook: prod.thumbnail.hook } : {}), ...(prod.thumbnail.faces ? { faces: prod.thumbnail.faces } : {}), ...(prod.thumbnail.punch ? { punch: prod.thumbnail.punch } : {}), ...(prod.thumbnail.transcript ? { transcript: prod.thumbnail.transcript } : {}) };
writeFileSync(join(work, "thumb.json"), JSON.stringify(thumb, null, 1));
execFileSync("node", [join(here, "../tools/thumb_card.mjs"), join(work, "thumb.json"), fonts, join(work, "thumb.jpg")], { stdio: "inherit" });
// The TikTok cover is the one 1080x1440 house cover (Max 2026-12-21: covers "wildly inconsistently sized"; TikTok's cover
// editor is 3:4), from production.json "tiktok_cover" or cold_open + the title. polish.py gates it.
execFileSync("python3", [join(here, "../tools/tiktok_cover.py"), "production", resolve(prodPath), join(work, "tiktok-cover.jpg")], { stdio: "inherit" });

const browser = await chromium.launch();

// ---- opening layers, cut from thumb_card's own template + fit, one element at a time on a transparent page
const L = join(work, "layers"); mkdirSync(L, { recursive: true });
// The layers are a pure function of thumb.json, the template, thumb_card's fit and the fonts: when none changed since the
// last run, the files on disk are kept as they are (re-shot PNGs need not be byte-identical, and their bytes key the
// opening's video pieces).
const layersIn = createHash("sha1").update(JSON.stringify(thumb)).update(fonts)
  .update(readFileSync(join(here, "../cards/thumb-template.html"))).update(readFileSync(join(here, "../tools/thumb_card.mjs")))
  .update(readFileSync(fileURLToPath(import.meta.url))).digest("hex");
const layersKeyFile = join(L, "inputs.sha1");
const layersFresh = existsSync(join(L, "layers.json")) && existsSync(layersKeyFile) && readFileSync(layersKeyFile, "utf8").trim() === layersIn;
if (!layersFresh) {
  const tpl = readFileSync(join(here, "../cards/thumb-template.html"), "utf8").replaceAll("{{FONTS}}", pathToFileURL(fonts).href);
  const tp = join(mkdtempSync(join(tmpdir(), "hvthumb-")), "t.html"); writeFileSync(tp, tpl);
  const pg = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto(pathToFileURL(tp).href); await pg.evaluate(() => document.fonts.ready);
  await pg.evaluate((x) => window.draw(x), thumb); await fitHeadlines(pg);
  await pg.screenshot({ path: join(L, "bg.png"), clip: { x: 0, y: 0, width: 1080, height: 1920 } , omitBackground: false, style: ".hx .lg,.hx .ttl,.hx .cards,.hx .hook,.hx .faces{visibility:hidden!important}" });
  const els = await pg.evaluate(() => {
    const R = (e) => { const r = e.getBoundingClientRect(); return { x: Math.floor(r.left) - 8, y: Math.floor(r.top) - 8, w: Math.ceil(r.width) + 16, h: Math.ceil(r.height) + 16 }; };
    const tag = (e, id) => { e.setAttribute("data-layer", id); return id; };
    const out = { lg: { id: tag(document.querySelector(".hx .lg"), "lg"), ...R(document.querySelector(".hx .lg")) }, title: [], cards: [] };
    const hk = document.querySelector(".hx .hook"); if (hk) out.hook = { id: tag(hk, "hook"), ...R(hk) };
    const fc = document.querySelector(".hx .faces"); if (fc) out.faces = { id: tag(fc, "faces"), ...R(fc) };
    [...document.querySelectorAll(".hx .ttl > div")].forEach((e, i) => out.title.push({ id: tag(e, "t" + i), ...R(e) }));
    [...document.querySelectorAll(".hx .card")].forEach((e, i) => out.cards.push({ id: tag(e, "c" + i), ...R(e) }));
    return out;
  });
  const shoot = async (l, name, extraCss = "") => {
    // only this layer is visible, on a transparent page: its pixels (with their edges' alpha) composite back over bg.png
    await pg.screenshot({ path: join(L, name), omitBackground: true, clip: { x: l.x, y: l.y, width: l.w, height: l.h },
      style: `html,body,.hx,.t{background:transparent!important}.hx .bgx,.hx .tex{display:none!important}[data-layer]{visibility:hidden!important}[data-layer="${l.id}"],[data-layer="${l.id}"] *{visibility:visible!important}${extraCss}` });
    return { src: name, x: l.x, y: l.y, w: l.w, h: l.h };
  };
  const layers = { lg: await shoot(els.lg, "lg.png"), title: [], cards: [] };
  for (const [i, l] of els.title.entries()) layers.title.push(await shoot(l, `t${i}.png`));
  for (const [i, l] of els.cards.entries()) {
    const c = await shoot(l, `c${i}.png`, ".hx mark{box-shadow:none!important}");
    c.ink = await shoot(l, `c${i}-ink.png`);
    layers.cards.push(c);
  }
  if (els.hook) layers.hook = await shoot(els.hook, "hook.png");
  if (els.faces) layers.faces = await shoot(els.faces, "faces.png");
  writeFileSync(join(L, "layers.json"), JSON.stringify(layers, null, 1));
  writeFileSync(layersKeyFile, layersIn + "\n");
  await pg.close();
}
const layers = JSON.parse(readFileSync(join(L, "layers.json"), "utf8"));

// ---- stage
const stage = join(work, "stage-r.html");
writeFileSync(stage, readFileSync(join(here, "stage.html"), "utf8").replaceAll("FONTS", pathToFileURL(fonts).href)
  .replaceAll("LAYERS/", pathToFileURL(L).href + "/").replaceAll("ASSETS/", pathToFileURL(join(work, "assets")).href + "/"));
const p = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
const perr = []; p.on("pageerror", (e) => perr.push(String(e)));
await p.goto(pathToFileURL(stage).href);
// load every face before setData measures and fits text (fonts.ready alone resolves before an unused face loads)
await p.evaluate(() => Promise.all(["900 124px A", "800 60px A", "500 72px N", "600 40px I"].map((f) => document.fonts.load(f))).then(() => document.fonts.ready));
layers.theme = theme || "ink";  // stage: the outro strip gets a dark plate on mid-tone grounds (teal, orange, cream)
const res = await p.evaluate(([t, l]) => setData(t, l), [tl, layers]);
await p.evaluate(() => Promise.all([...document.images].map((i) => i.decode().catch(() => null))));
await p.waitForTimeout(200);
if (perr.length) { console.error("stage error: " + perr.join(" | ")); process.exit(1); }
fails.push(...res.errors);

// ---- safe-box check at every settled moment
const T = [];
for (const b of tl.beats) for (const it of b.items) T.push([`${b.id} ${it.name || it.kind}`, Math.min(it.tin + 0.6, it.tout - 0.05)]);
for (const c of res.captions || tl.captions) T.push([`caption "${c.t}"`, (c.a + c.b) / 2]);
T.push(["payoff", tl.payoff.tin + 1.2]); if (tl.echo) T.push(["echo", Math.min(tl.echo.tin + 0.6, tl.echo.tout - 0.05)]);
T.push(["sign-off", tl.signoff.url + 0.6]); T.push(["thumbnail moment", tl.opening.thumb_t]);
for (const [what, t] of T) {
  await p.evaluate((x) => frame(x), t);
  const out = await textOutside(p, SAFE, 1);
  for (const o of out) fails.push(`${what} at ${t.toFixed(2)} s: text outside the safe box: "${o.text}" (${o.x0},${o.y0})-(${o.x1},${o.y1})`);
  const imgs = await p.evaluate(() => [...document.querySelectorAll(".img")].filter((e) => +e.style.opacity > 0.5).map((e) => { const r = e.getBoundingClientRect(); return { x0: r.left, y0: r.top, x1: r.right, y1: r.bottom }; }));
  for (const r of imgs) if (r.x0 < SAFE.x0 - 1 || r.x1 > SAFE.x1 + 1 || r.y0 < SAFE.y0 - 1 || r.y1 > SAFE.y1 + 1) fails.push(`${what} at ${t.toFixed(2)} s: page graphic outside the safe box (${r.x0 | 0},${r.y0 | 0})-(${r.x1 | 0},${r.y1 | 0})`);
}

for (const [what, t] of [...T.filter((x) => x[0].startsWith("caption")), ["sign-off lands", tl.signoff.start + 0.08]]) {
  await p.evaluate((x) => frame(x), t);
  for (const o of await p.evaluate((x) => overlaps(x), t)) fails.push(`${what} at ${t.toFixed(2)} s: ${o}`);
}

// ---- the stage at the thumbnail moment, and stills for the review page
await p.evaluate((x) => frame(x), tl.opening.thumb_t); await p.screenshot({ path: join(work, "thumb-frame.png") });
const S = join(work, "stills"); mkdirSync(S, { recursive: true });
const stills = [["00-title", tl.opening.thumb_t]];
for (const b of tl.beats) for (const it of b.items) if (it.kind === "img" || it.kind === "pull" || it.kind === "clip") stills.push([`${b.id}-${it.name || it.kind}`, Math.min(it.tin + 1.2, it.tout - 0.1)]);
stills.push(["90-payoff", tl.payoff.tin + 1.5], ["95-signoff", tl.signoff.url + 0.8], ["99-loop", tl.total - 0.05]);
for (const [n, t] of stills) { await p.evaluate((x) => frame(x), t); await p.screenshot({ path: join(S, `${n}.jpg`), type: "jpeg", quality: 82 }); }

if (fails.length) { await browser.close(); console.error("render: FAIL\n  " + fails.join("\n  ")); process.exit(1); }

// ---- video (silent; mix.py adds the bed and the voice)
// Rendered in CHUNK-second pieces. A piece is keyed by what it shows: at each of its frames, the stage elements on screen
// (opacity above 0) and the content hash of every asset/layer file they name; plus the stage page (with the fonts and the
// background plate it names) and the draw settings. So a re-run after a gate failure re-renders only the pieces whose
// picture changed (Max 2026-12-18: three full 2.5 min renders for three small fixes), and a text or asset change in one
// beat re-draws only that beat's pieces. The pieces are joined with a stream copy.
const CHUNK = 5;
let reused = 0, drawn = 0, pieces = [];
if (!NO_VIDEO) {
  const N = Math.round(tl.total * FPS), out = join(work, "silent.mp4"), CD = join(work, "chunks");
  const hashOf = fileHasher(), stageSrc = readFileSync(stage, "utf8");
  const base = createHash("sha1").update("pieces v2 jpeg92 crf16 1080x1920\n").update(keyWithFiles(stageSrc, hashOf));
  try { base.update(readFileSync(join(here, "video.css"))); } catch {}
  const r = await renderPieces({ N, FPS, CHUNK, dir: CD, baseKey: base.digest("hex"),
    frameKey: async (f) => { await p.evaluate((x) => frame(x), f / FPS); return keyWithFiles(await p.evaluate(shownHtml, "root"), hashOf); },
    draw: async (c0, c1, tmp) => {
      const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-vf", "scale=in_range=jpeg:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-crf", "16", "-r", String(FPS), "-f", "mp4", tmp], { stdio: ["pipe", "inherit", "inherit"] });
      for (let f = c0; f < c1; f++) {
        await p.evaluate((x) => frame(x), f / FPS);
        const buf = await p.screenshot({ type: "jpeg", quality: 92 });
        if (!ff.stdin.write(buf)) await new Promise((res) => ff.stdin.once("drain", res));
      }
      ff.stdin.end(); const code = await new Promise((res) => ff.on("close", res));
      if (code) { console.error("render: ffmpeg failed"); process.exit(1); }
    } });
  drawn = r.drawn.length; reused = r.reused.length;
  pieces = r.pieces.map((q) => ({ start: q.c0 / FPS, c0: q.c0, c1: q.c1, file: q.file, drawn: q.drawn }));
  const list = join(CD, "list.txt"); writeFileSync(list, r.files.map((f) => `file '${f}'`).join("\n"));
  execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", "-movflags", "+faststart", out]);
  console.error(`render: pieces drawn at ${r.drawn.join(", ") || "none"} s; ${reused} reused`);
}
await browser.close();
writeFileSync(join(work, "render.json"), JSON.stringify({ total: tl.total, checked_moments: T.length, stills: stills.map((s) => s[0]), fps: FPS, pieces }, null, 1));
console.log(JSON.stringify({ render: "PASS", total: tl.total, checked: T.length, video: !NO_VIDEO, pieces_drawn: drawn, pieces_reused: reused }));
