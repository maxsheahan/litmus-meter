#!/usr/bin/env node
// tiktok_tag.mjs: how many TikTok videos carry a hashtag, and the TikTok Creative Center's top US hashtags.
// Used by trend_scout.py (Max 2026-12-21: "see what's trending and see what's underserved").
//
//   node pipeline/tools/tiktok_tag.mjs tag <name> [<name> ...]   -> {"<name>": {"videos": N, "views": N} | {"error": "..."}}
//   node pipeline/tools/tiktok_tag.mjs cc                         -> {"hashtags": [{"tag", "industry", "posts", "views"}]}
//
// Measured from the cloud box 2026-12-21: tiktok.com/api/challenge/detail answers only inside a real page load (a bare
// curl returns nothing: the request is signed by the page), so this loads tiktok.com/tag/<name> in Chromium and reads
// the statsV2 counts from that response. The Creative Center shows only its top 3 US hashtags without a login, and its
// list API answers 40101 "no permission" to curl; the page text is read instead. Counts are all-time for the tag.
import { createRequire } from 'module';
// require() resolves the box's preinstalled Playwright through NODE_PATH; an ESM import would not.
const { chromium } = createRequire(import.meta.url)('playwright');

const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';

async function tagStats(page, name) {
  const tag = name.replace(/^#/, '').replace(/[^\p{L}\p{N}_]/gu, '').toLowerCase();
  if (!tag) return { error: 'empty tag' };
  let stats = null;
  const onResp = async (r) => {
    if (!r.url().includes('/api/challenge/detail')) return;
    try {
      const j = JSON.parse(await r.text());
      const s = j?.challengeInfo?.statsV2 || j?.challengeInfo?.stats;
      if (s) stats = { videos: Number(s.videoCount), views: Number(s.viewCount) };
      else stats = { videos: 0, views: 0, note: 'no such tag' };
    } catch (e) { /* empty body: keep waiting */ }
  };
  page.on('response', onResp);
  try {
    await page.goto(`https://www.tiktok.com/tag/${encodeURIComponent(tag)}`, { waitUntil: 'domcontentloaded', timeout: 40000 });
    for (let i = 0; i < 20 && !stats; i++) await page.waitForTimeout(500);
  } catch (e) {
    return { tag, error: String(e.message || e).slice(0, 200) };
  } finally {
    page.off('response', onResp);
  }
  return stats ? { tag, ...stats } : { tag, error: 'no challenge/detail response' };
}

async function creativeCenter(page) {
  await page.goto('https://ads.tiktok.com/business/creativecenter/inspiration/popular/hashtag/pc/en?period=7&region=US',
    { waitUntil: 'networkidle', timeout: 45000 }).catch(() => {});
  await page.waitForTimeout(3000);
  const text = await page.evaluate(() => document.body.innerText);
  // Rows read: rank, "#tag", industry, "103.2K", "Posts", "75.8M", "Views"
  const lines = text.split('\n').map((s) => s.trim()).filter(Boolean);
  const out = [];
  for (let i = 0; i < lines.length; i++) {
    if (/^#\S+$/.test(lines[i]) && lines[i + 3] === 'Posts' && lines[i + 5] === 'Views')
      out.push({ tag: lines[i].slice(1), industry: lines[i + 1], posts: lines[i + 2], views: lines[i + 4] });
  }
  return { hashtags: out };
}

const [cmd, ...args] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage({ userAgent: UA });
let result;
try {
  if (cmd === 'tag') {
    result = {};
    for (const a of args) result[a] = await tagStats(page, a);
  } else if (cmd === 'cc') {
    result = await creativeCenter(page);
  } else {
    result = { error: 'usage: tiktok_tag.mjs tag <name>... | cc' };
  }
} catch (e) {
  result = { error: String(e.message || e).slice(0, 300) };
}
await browser.close();
process.stdout.write(JSON.stringify(result) + '\n');
