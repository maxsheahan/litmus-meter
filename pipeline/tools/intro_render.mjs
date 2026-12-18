// Render the animated on-beat intro (pipeline/cards/intro-<format>.html) to a silent 1080x1920 30 fps mp4, plus <out>-info.json
// with its length. Max 2026-12-10: every format opens on an animated intro, take B (hits on the theme's beat, music never
// edited); it replaces the 2.5 s still opening card. The bed starts at file 0 (mix-throughout.sh), so the intro must be first.
// Usage: node intro_render.mjs <format> <data.json> <out.mp4> <fontsource-dir> [--stills <t>...]
// format: did-they-answer | pivot | friendly (producer.md) | same-question | countdown | then-vs-now | echo (producer-compilation.md) | head-to-head
// data.json: justFacts {who, facts} adds the Just the facts card after the intro; did-they-answer {asked, last, bg?}; friendly {asked, host, last, bg?}; pivot {last, about, turn, bg?}. bg = a jpg path (first footage frame).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { spawn } from "node:child_process";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const [fmt, dataPath, out, fonts, flag, ...stills] = process.argv.slice(2);
const CARD = { "did-they-answer": "intro-dta.html", pivot: "intro-pivot.html", "same-question": "intro-many.html", countdown: "intro-countdown.html",
  "then-vs-now": "intro-thennow.html", echo: "intro-echo.html", "head-to-head": "intro-headtohead.html", friendly: "intro-friendly.html" }[fmt];
if (!CARD || !dataPath || !out || !fonts) { console.error("usage: node intro_render.mjs <did-they-answer|pivot|same-question|countdown|then-vs-now|echo|head-to-head> <data.json> <out.mp4> <fontsource-dir>"); process.exit(2); }
const here = dirname(fileURLToPath(import.meta.url));
const page = join(mkdtempSync(join(tmpdir(), "intro-")), CARD);
writeFileSync(page, readFileSync(join(here, "..", "cards", CARD), "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const d = JSON.parse(readFileSync(dataPath, "utf8"));
const img = (p) => (p && !p.startsWith("data:") ? "data:image/jpeg;base64," + readFileSync(p).toString("base64") : p);
d.bg = img(d.bg); if (d.then) d.then.bg = img(d.then.bg); if (d.now) d.now.bg = img(d.now.bg);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on("pageerror", (e) => errs.push(String(e)));
await p.goto("file://" + page); await p.evaluate(() => document.fonts.ready);
let total = await p.evaluate((x) => setData(x), d); await p.waitForTimeout(200);
if (errs.length || !(total > 0)) { console.error("intro_render: page error", errs.join(" | ")); await b.close(); process.exit(1); }
// "Just the facts" (Max 2026-12-17: "any video from here on out gets it"): d.justFacts {who:[{name,line,source}], facts:[{text,source}]}
// adds a full-screen card AFTER the intro's last hit, held for words/5 + 0.7 s (never under 2.0 s) after a 0.2 s fade-in, rounded up to whole beats of the bed
// (0.661 s), so every later hit stays on the beat grid. Same numbers as facts_block.py short_dwell / short_hold; check_spotlight S8
// measures the card in the finished file. The intro's own frames are untouched.
let facts = null;
const STYLE = process.env.JF_STYLE || "dark"   // dark = Max 2026-12-18 (matches the footage frame); paper = the 12-17 card, S8 accepts both;
if (d.justFacts) {
  const J = d.justFacts, lines = [...J.who.map((w) => w.line), ...J.facts.map((f) => f.text)];
  const nw = lines.reduce((a, l) => a + (l.match(/[A-Za-z0-9']+/g) || []).length, 0);
  const need = Math.round(Math.max(2.0, nw / 5 + 0.7) * 100) / 100, hold = Math.round(Math.ceil((need + 0.2) / 0.661 - 1e-9) * 0.661 * 1000) / 1000;  // + the 0.2 s fade-in
  const host = (u) => new URL(u).hostname.replace(/^www\./, "");
  await p.evaluate(([J, hostsW, hostsF, STYLE]) => {
    const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
    const dark = STYLE === "dark";
    const C = dark ? { bg: "#0F1014", ink: "#FFFFFF", sub: "#A9ABB3", rule: "#FFFFFF", tabInk: "#0F1014", chip: "#FFFFFF" } : { bg: "#F1F0ED", ink: "#1E1F22", sub: "#55565C", rule: "#1E1F22", tabInk: "#1E1F22", chip: "#1E1F22" };
    const st = document.createElement("style");
    st.textContent = `#jf{position:absolute;left:0;top:0;width:1080px;height:1920px;background:${C.bg};opacity:0;z-index:99999;overflow:hidden}
#jf .in{position:absolute;left:60px;top:300px;width:780px;color:${C.ink}}
#jf .mk{display:flex;align-items:center;gap:12px;font-family:A;font-weight:900;font-size:30px;letter-spacing:.2em;height:34px;margin-bottom:34px}
#jf .ramp{display:flex;gap:4px;align-items:flex-end}#jf .ramp i{width:9px;height:26px;border-radius:2px}
#jf .lab{display:inline-block;background:#F07F2A;color:${C.tabInk};font-family:A;font-weight:900;font-stretch:76%;font-size:64px;letter-spacing:.05em;text-transform:uppercase;line-height:1;padding:12px 26px 14px;margin-bottom:44px}
#jf .tag{font-family:A;font-weight:900;font-stretch:80%;font-size:26px;letter-spacing:.22em;color:#F07F2A;text-transform:uppercase;margin:0 0 8px}
#jf .w{font-family:A;font-weight:900;font-stretch:76%;font-size:82px;line-height:.98;text-transform:uppercase;margin:0 0 14px}
#jf .w mark{background:none;color:#F07F2A}
#jf .f{font-family:N;font-weight:500;font-size:50px;line-height:1.14;margin:0 0 12px}
#jf .row{border-top:8px solid ${C.rule};padding-top:22px;margin-top:34px}
#jf .s{display:inline-block;font-family:I;font-weight:600;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:${C.sub};border:2px solid ${C.sub};padding:5px 14px 4px;margin:0}
#jf .bar{position:absolute;left:60px;top:1450px;width:780px;height:10px;background:#F07F2A}`;
    document.head.appendChild(st);
    const el = document.createElement("div"); el.id = "jf";
    const RAMP = ["#C0C9CE", "#B7AE8E", "#C1893C", "#C05A16", "#AD3118"];
    const mk = '<div class=mk><span class=ramp>' + RAMP.map((c, i) => `<i style="background:${c};height:${14 + i * 4}px"></i>`).join("") + '</span><span>LITMUS</span></div>';
    const hl = (w) => { const L = esc(w.line), n = esc(w.name || ""); return n && L.includes(n) ? L.replace(n, `<mark>${n}</mark>`) : L; };
    const chip = (h) => `<div class=s>Source: ${esc(h)}</div>`;
    el.innerHTML = '<div class=in>' + mk + '<div class=lab>Just the facts</div>' +
      J.who.map((w, i) => `<div class=tag>Who</div><div class=w>${hl(w)}</div>${chip(hostsW[i])}`).join("") +
      J.facts.map((f, i) => `<div class=row><div class=tag>Fact ${J.facts.length > 1 ? i + 1 : ""}</div><div class=f>${esc(f.text)}</div>${chip(hostsF[i])}</div>`).join("") + '</div><div class=bar></div>';
    document.body.appendChild(el);
    const inn = el.querySelector(".in"); let k = 1;   // shrink until it ends inside the safe box (y 1500) with room to spare
    while (inn.getBoundingClientRect().bottom > 1400 && k > 0.6) { k -= 0.04; inn.querySelectorAll(".w,.f,.s,.lab,.tag").forEach((e) => { e.style.fontSize = parseFloat(getComputedStyle(e).fontSize) * 0.96 + "px"; }); }
    const hh = inn.getBoundingClientRect().height; inn.style.top = Math.max(300, Math.round(885 - hh / 2)) + "px";   // centred in the safe box (y 270-1500)
  }, [J, J.who.map((w) => host(w.source)), J.facts.map((f) => host(f.source)), STYLE]);
  facts = { start: total, end: Math.round((total + hold) * 1000) / 1000, need, hold, lines };
  total = facts.end;
  await p.evaluate(([t0]) => {
    const f = window.frame; const last = t0 - 0.02;
    window.frame = (t) => { f(Math.min(t, last)); const el = document.getElementById("jf"); const k = Math.max(0, Math.min(1, (t - t0) / 0.2)); el.style.opacity = String(t >= t0 ? k : 0); };
  }, [facts.start]);
}
// GATE: every box stays inside the Shorts safe box once it has landed (profiles.json house_box via safe_box.mjs; check_short.py and precheck.mjs read the same)
const { textOutside } = await import("./safe_box.mjs");
// every text run on the settled last frame: textOutside walks all text, not a selector list
const over = [];
for (const t of [total - 0.05, ...(facts ? [facts.start - 0.05] : [])]) { await p.evaluate((x) => frame(x), t); for (const q of await textOutside(p)) over.push({ t: +t.toFixed(2), ...q }); }
if (over.length) { console.error("intro_render: OUTSIDE SAFE BOX", JSON.stringify(over)); await b.close(); process.exit(1); }
if (flag === "--stills") {
  for (const t of stills) { await p.evaluate((x) => frame(x), +t); await p.screenshot({ path: out.replace(/\.mp4$/, "") + `-${t}.png` }); }
} else {
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", String(Math.round(total * 30) / 30),
    "-vf", "scale=in_range=jpeg:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
  const N = Math.round(total * 30);
  for (let f = 0; f < N; f++) { await p.evaluate((x) => frame(x), f / 30); const buf = await p.screenshot({ type: "jpeg", quality: 92 }); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r)); }
  ff.stdin.end(); const code = await new Promise((r) => ff.on("close", r)); if (code !== 0) { await b.close(); process.exit(1); }
}
await b.close();
writeFileSync(out.replace(/\.mp4$/, "") + "-info.json", JSON.stringify({ format: fmt, secs: Math.round(total * 30) / 30, ...(facts ? { facts } : {}) }));
console.log(JSON.stringify({ out, format: fmt, secs: Math.round(total * 30) / 30 }));
