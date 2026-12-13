// Long-form thumbnails v1 (2026-12-07), 1280x720, for "The week's top 5 non-answers", the whole exchanges.
// Type and colors reused from the Short's make-thumbs-v2.mjs (funniest-week-2026-12-07/package): Archivo heavy condensed,
// ink rules, JetBrains Mono number badge, square stamps; call colors up #C05A16, down #2F7F86, ducked ink.
// Real frames only: frames/*-v1.jpg (frames/FRAMES-v1.md). Headless Chromium, closed at the end.
// Every call on a thumbnail is the meter's call for that segment: 1 Ducked, 2 Played it down, 5 Played it up.
// A echoes the Short's thumbnail C (Max: "c for sure") so the pair reads as a set.
// Run: node make-thumbs-long-v1.mjs   (from this folder). Writes thumb-long-{A,B,C}-v1.{html,png,jpg} and thumbs-long-contact-v1.png.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('/Users/maxsheahan/Code/ff/ff-assistant/node_modules/playwright');
import fs from 'node:fs';
import path from 'node:path';

const DIR = path.dirname(new URL(import.meta.url).pathname);          // sources (frames, fonts)
const OUT = process.env.OUT_DIR || DIR;                                // drafts go to a scratch folder; the final run writes here
const VER = 'v1';
for (const n of ['A', 'B', 'C']) for (const ext of ['png', 'jpg', 'html']) {
  if (fs.existsSync(`${OUT}/thumb-long-${n}-${VER}.${ext}`)) throw new Error(`thumb-long-${n}-${VER}.${ext} exists; bump VER, never overwrite`);
}
if (fs.existsSync(`${OUT}/thumbs-long-contact-${VER}.png`)) throw new Error(`thumbs-long-contact-${VER}.png exists; bump VER`);

const F = `file://${path.resolve(DIR, '../build/fonts')}`;
const IMG = n => `file://${DIR}/frames/${n}`;
const INK = '#1E1F22', PAPER = '#F1F0ED', DOWN = '#2F7F86', UP = '#C05A16';
const W = 1280, H = 720;
const SAFE = { left: 40, right: 1240, top: 24, bottom: 696 };
const NO_TEXT = { x: W - 200, y: H - 60 };           // bottom-right 200x60: YouTube's time stamp sits here
const MIN_CAP_320 = 7;                                // px: smallest cap height allowed at 320 px wide (secondary lines)

const css = `
@font-face{font-family:A;src:url(${F}/archivo/files/archivo-latin-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:M;font-weight:800;src:url(${F}/jetbrains-mono/files/jetbrains-mono-latin-800-normal.woff2)}
*{margin:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:${PAPER};color:${INK};font-family:A;position:relative;overflow:hidden}
.mark{display:flex;align-items:center;gap:10px}
.ramp{display:flex;gap:4px}.ramp i{width:11px;height:30px}
.mark b{font-weight:900;font-stretch:90%;font-size:34px;letter-spacing:.2em;line-height:1}
.head{font-weight:900;font-stretch:76%;text-transform:uppercase;line-height:.92;letter-spacing:-.005em}
.num{background:${INK};color:#fff;font-family:M;font-weight:800;display:flex;align-items:center;justify-content:center;line-height:1}
.stamp{display:inline-block;background:${INK};color:#fff;font-weight:900;font-stretch:76%;text-transform:uppercase;line-height:1;letter-spacing:.01em;white-space:nowrap}
.stamp.u{background:${UP}}.stamp.d{background:${DOWN}}
.kick{font-weight:800;font-stretch:80%;text-transform:uppercase;letter-spacing:.08em;line-height:1;white-space:nowrap}
.abs{position:absolute}
`;
const ramp = '<span class=ramp><i style="background:#C0C9CE"></i><i style="background:#B7AE8E"></i><i style="background:#C1893C"></i><i style="background:#C05A16"></i><i style="background:#AD3118"></i></span>';
const mark = `<div class=mark>${ramp}<b>LITMUS</b></div>`;
const PANEL = 680;                                    // paper panel width; the frame fills the rest
const header = `
<div class=abs style="left:44px;top:36px">${mark}</div>
<div class="abs head t" style="left:44px;top:88px;width:${PANEL - 72}px;border-top:8px solid ${INK};padding-top:14px;font-size:40px;white-space:nowrap">The week&rsquo;s top 5 non-answers</div>`;
const photo = (img, pos) => `<div class=abs style="left:${PANEL}px;top:0;width:${W - PANEL}px;height:${H}px;background:url(${IMG(img)}) ${pos}/cover"></div>`;
const badge = n => `<div class="abs num" style="left:${PANEL + 28}px;top:28px;width:104px;height:126px;font-size:104px">${n}</div>`;

// A: No. 1, the Short's thumbnail C laid out wide. Same line, same stamp, same frame moment.
const A = `${photo('lawn-hero-v1.jpg', '4% 0')}${badge(1)}${header}
<div class="abs head t" style="left:44px;top:206px;width:${PANEL - 60}px;font-size:98px;white-space:nowrap">Asked about<br>Ukraine.<br><span style="color:${DOWN}">Talks lawn.</span></div>
<div class="abs stamp t" style="left:44px;top:556px;font-size:54px;padding:12px 18px 14px">Ducked the question</div>`;

// B: No. 2. Huang's own words (tape line 10), the meter's call Played it down.
const B = `${photo('huang-hero-v1.jpg', '58% 0')}${badge(2)}${header}
<div class="abs head t" style="left:44px;top:196px;width:${PANEL - 60}px;font-size:65px;white-space:nowrap">&ldquo;It wasn&rsquo;t a secret.<br>It was a<br><span style="color:${DOWN}">non-public</span><br>agreement.&rdquo;</div>
<div class="abs kick t" style="left:44px;top:480px;font-size:40px">Jensen Huang &middot; Nvidia CEO</div>
<div class="abs stamp d t" style="left:44px;top:556px;font-size:54px;padding:12px 18px 14px">Played it down</div>`;

// C: No. 5. Trump's own words, the jobs report line as the Short ruled it (Max: "That morning's jobs report: 6,000 jobs lost."), call Played it up.
const C = `${photo('best-hero-v2.jpg', '50% 0')}${badge(5)}${header}
<div class="abs head t" style="left:44px;top:200px;width:${PANEL - 60}px;font-size:106px;white-space:nowrap;color:${UP}">&ldquo;Best ever,<br>best ever.&rdquo;</div>
<div class="abs head t" style="left:44px;top:420px;width:${PANEL - 60}px;font-size:44px;white-space:nowrap">That morning&rsquo;s jobs report:<br>6,000 jobs lost.</div>
<div class="abs stamp u t" style="left:44px;top:556px;font-size:54px;padding:12px 18px 14px">Played it up</div>`;

const T = [['A', A], ['B', B], ['C', C]];
const b = await chromium.launch();
let allOk = true;
try {
  const p = await b.newPage({ viewport: { width: W, height: H } });
  for (const [id, body] of T) {
    const name = `thumb-long-${id}-${VER}`;
    const html = `<!doctype html><meta charset=utf-8><title>${name}</title><style>${css}</style>${body}`;
    fs.writeFileSync(`${OUT}/${name}.html`, html);
    await p.goto(`file://${OUT}/${name}.html`);
    await p.evaluate(() => document.fonts.ready);
    const m = await p.evaluate(async () => {
      const fonts = [...document.fonts].map(f => `${f.family}:${f.status}`);
      const bgs = await Promise.all([...document.querySelectorAll('[style*="url("]')].map(e => new Promise(r => {
        const u = /url\(["']?(.*?)["']?\)/.exec(e.getAttribute('style'))[1]; const im = new Image(); im.onload = () => r(true); im.onerror = () => r(false); im.src = u; })));
      const texts = [...document.querySelectorAll('.t')].map(e => {
        const r = document.createRange(); r.selectNodeContents(e);
        const rc = [...r.getClientRects()].filter(x => x.width > 0);
        const box = e.getBoundingClientRect();
        const fs = parseFloat(getComputedStyle(e).fontSize);
        return { text: e.textContent.trim().replace(/\s+/g, ' ').slice(0, 40),
                 left: Math.round(Math.min(box.left, ...rc.map(x => x.left))), right: Math.round(Math.max(e.classList.contains('stamp') ? box.right : 0, ...rc.map(x => x.right))),
                 top: Math.round(Math.min(...rc.map(x => x.top))), bottom: Math.round(Math.max(e.classList.contains('stamp') ? box.bottom : 0, ...rc.map(x => x.bottom))),
                 fontPx: fs, cap320: +(fs * 0.7 * 320 / 1280).toFixed(1) };
      });
      return { fonts, bgs, texts };
    });
    const fails = [];
    if (!m.fonts.every(f => f.endsWith('loaded'))) fails.push('font not loaded: ' + m.fonts.filter(f => !f.endsWith('loaded')).join(','));
    if (!m.bgs.every(Boolean)) fails.push('frame image missing');
    for (const t of m.texts) {
      if (t.left < SAFE.left || t.right > SAFE.right || t.top < SAFE.top || t.bottom > SAFE.bottom) fails.push(`"${t.text}" outside the safe box (${t.left},${t.top})-(${t.right},${t.bottom})`);
      if (t.right > PANEL - 16) fails.push(`"${t.text}" runs into the frame (right ${t.right} > ${PANEL - 16})`);
      if (t.right > NO_TEXT.x && t.bottom > NO_TEXT.y) fails.push(`"${t.text}" enters the bottom-right 200x60`);
      if (t.cap320 < MIN_CAP_320) fails.push(`"${t.text}" cap height ${t.cap320} px at 320 wide < ${MIN_CAP_320}`);
    }
    console.log(name, JSON.stringify(m.texts), fails.length ? 'BOX FAIL: ' + fails.join('; ') : 'BOX PASS');
    allOk &&= !fails.length;
    await p.screenshot({ path: `${OUT}/${name}.png`, type: 'png' });
    await p.screenshot({ path: `${OUT}/${name}.jpg`, type: 'jpeg', quality: 90 });
    for (const ext of ['png', 'jpg']) {
      const sz = fs.statSync(`${OUT}/${name}.${ext}`).size;
      console.log(`  ${name}.${ext} ${(sz / 1048576).toFixed(2)} MB${sz > 2 * 1048576 ? ' OVER 2 MB' : ''}`);
    }
  }
  // contact sheet: each at 640 wide, then each at 320 wide (the size YouTube shows beside a video), then the Short's C beside A
  const short = `file://${path.resolve(DIR, '../../funniest-week-2026-12-07/package/thumb-C-v2.png')}`;
  const sheet = `<!doctype html><meta charset=utf-8><style>*{margin:0;box-sizing:border-box}body{width:2100px;background:#fff;font:600 26px/1.2 -apple-system,Helvetica,sans-serif;color:#1E1F22;padding:40px}
  .r{display:flex;gap:40px;align-items:flex-start;margin-top:14px}h2{font-size:26px;margin-top:8px}figure{margin:0}figcaption{margin-top:8px;font-weight:400;font-size:22px}img{display:block;border:1px solid #bbb}</style>
  <h2>The week's top 5 non-answers, long-form: thumbnails ${VER} (1280x720 each), shown at 640 px wide</h2>
  <div class=r>${T.map(([id]) => `<figure><img src="file://${OUT}/thumb-long-${id}-${VER}.png" width=640><figcaption>thumb-long-${id}-${VER}.png</figcaption></figure>`).join('')}</div>
  <h2 style="margin-top:40px">The same at 320 px wide (YouTube's suggested-video size)</h2>
  <div class=r>${T.map(([id]) => `<figure><img src="file://${OUT}/thumb-long-${id}-${VER}.png" width=320><figcaption>${id} at 320</figcaption></figure>`).join('')}</div>
  <h2 style="margin-top:40px">The pair: today's Short (thumb-C-v2, Max's pick) beside long-form A</h2>
  <div class=r><figure><img src="${short}" height=360><figcaption>Short, thumb-C-v2</figcaption></figure><figure><img src="file://${OUT}/thumb-long-A-${VER}.png" width=640><figcaption>Long-form A</figcaption></figure></div>`;
  fs.writeFileSync(`${OUT}/thumbs-long-contact-${VER}.html`, sheet);
  const s = await b.newPage({ viewport: { width: 2100, height: 1000 } });
  await s.goto(`file://${OUT}/thumbs-long-contact-${VER}.html`);
  await s.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
  await s.screenshot({ path: `${OUT}/thumbs-long-contact-${VER}.png`, fullPage: true });
} finally {
  await b.close();
}
process.exitCode = allOk ? 0 : 1;
