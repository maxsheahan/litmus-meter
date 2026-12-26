#!/usr/bin/env node
// render.mjs <work-dir>: checks every scene against the safe box, saves stills/, then draws every frame to frames/.
// render.mjs <work-dir> --stills: the check and the stills only.
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright');
const work = path.resolve(process.argv[2]), only = process.argv.includes('--stills');
const tl = JSON.parse(fs.readFileSync(path.join(work, 'timeline.json')));
fs.copyFileSync(new URL('stage.html', import.meta.url), path.join(work, 'stage.html'));
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
async function open() {
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(work, 'stage.html'));
  await p.evaluate((t) => setData(t), tl);
  return p;
}
const fresh = (d) => { fs.rmSync(path.join(work, d), { recursive: true, force: true }); fs.mkdirSync(path.join(work, d)); };
fresh('stills');
const first = await open(), bad = [];
for (const [i, l] of tl.lines.entries()) {
  const t = i === tl.lines.length - 1 ? tl.total - 0.4 : l.end - 0.05;
  await first.evaluate((t) => draw(t), t);
  for (const o of await first.evaluate(() => outside())) bad.push(`${t.toFixed(1)} s (${l.scene.type}): ${o}`);
  await first.screenshot({ path: path.join(work, 'stills', `${i}-${l.scene.type}.jpg`), type: 'jpeg', quality: 88 });
}
await first.evaluate(() => draw(0)); await first.screenshot({ path: path.join(work, 'stills', '00-first-frame.jpg'), type: 'jpeg', quality: 88 });
if (bad.length) { console.error('render: text off its place:\n  ' + bad.join('\n  ')); await b.close(); process.exit(1); }
if (!only) {
  fresh('frames');
  const n = Math.round(tl.total * 30); let next = 0;
  await Promise.all([first, 1, 2, 3].map(async (p) => {
    p = p === first ? first : await open();
    while (next < n) { const i = next++; await p.evaluate((t) => draw(t), i / 30); await p.screenshot({ path: path.join(work, 'frames', String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 90 }); }
  }));
  console.log(`render: ${n} frames`);
}
await b.close();
