#!/usr/bin/env node
// discover.mjs: the TikToks on TikTok's own public topic pages (tiktok.com/discover/<words>), signed out.
//
//   node discover.mjs <slug> [<slug> ...]   -> {"<slug>": {"links": [...]} | {"links": [], "error": "..."}}
//
// Measured from the cloud 2026-12-26: search and tag pages show nothing signed out, but these topic pages list up to
// 60 videos each. For the 12-23 Trump Accounts count, five of them held 7 of the 11 most-viewed videos, creators
// included; accounts.txt covers the rest. A slug TikTok has no page for returns 0 links, which is not an error.
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');

const slugs = process.argv.slice(2), out = {};
const exe = process.env.CHROMIUM_PATH;
const browser = await chromium.launch(exe ? { executablePath: exe } : {});
const links = (p) => p.$$eval('a[href*="/video/"]', (a) => [...new Set(a.map((x) => x.href.split('?')[0]))]);
let next = 0;
await Promise.all([0, 1, 2].map(async () => {
  while (next < slugs.length) {
    const s = slugs[next++], p = await browser.newPage({ viewport: { width: 1280, height: 1600 } });
    try {
      await p.goto('https://www.tiktok.com/discover/' + encodeURIComponent(s), { timeout: 40000, waitUntil: 'domcontentloaded' });
      await p.waitForSelector('a[href*="/video/"]', { timeout: 9000 }).catch(() => {});
      let found = await links(p);
      for (let k = 0; k < 5 && found.length; k++) {
        await p.evaluate(() => { const a = document.querySelectorAll('a[href*="/video/"]'); a[a.length - 1].scrollIntoView(); scrollTo(0, document.body.scrollHeight); });
        await p.waitForTimeout(1300);
        const more = await links(p);
        if (more.length === found.length && k > 1) break;
        found = more;
      }
      out[s] = { links: found };
    } catch (e) {
      out[s] = { links: [], error: String(e.message || e).slice(0, 160) };
    }
    await p.close();
  }
}));
await browser.close();
console.log(JSON.stringify(out));
