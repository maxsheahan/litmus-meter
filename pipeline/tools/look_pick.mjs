// Pick the background "look" (0-4, cards/thumb-template.html LOOKS) for a thumbnail so that videos published back to back
// never share one (Max 2026-12-17: Shorts put out as the news breaks look identical, and TikTok throttled a fresh account).
// Rule: a key already in the ledger keeps its look (a re-render must not change it); otherwise the look used longest ago
// wins, and never the look of the most recent entry. Never-used looks come first, lowest number first. The ledger is
// pipeline/thumbnails/look-ledger.json (override with LOOK_LEDGER), newest last, capped at 40 entries; commit it with the run.
// Usage: node look_pick.mjs <key> [--dry]      prints the look number; --dry does not write the ledger.
import { readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

export const LOOK_COUNT = 5;
const here = dirname(fileURLToPath(import.meta.url));
export const ledgerPath = () => resolve(process.env.LOOK_LEDGER || join(here, "../thumbnails/look-ledger.json"));

export function pick(entries, key, count = LOOK_COUNT) {
  const seen = entries.find((e) => e.key === key);
  if (seen) return seen.look;
  const last = new Map(); entries.forEach((e, i) => last.set(e.look, i));
  const prev = entries.length ? entries[entries.length - 1].look : -1;
  const order = [...Array(count).keys()].filter((k) => k !== prev).sort((a, b) => (last.get(a) ?? -1) - (last.get(b) ?? -1) || a - b);
  return order[0];
}

export function load(path = ledgerPath()) { return existsSync(path) ? JSON.parse(readFileSync(path, "utf8")) : []; }

export function choose(key, { dry = false, path = ledgerPath() } = {}) {
  const entries = load(path), look = pick(entries, key);
  if (!dry && !entries.some((e) => e.key === key)) {
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, JSON.stringify([...entries, { key, look, at: new Date().toISOString() }].slice(-40), null, 1) + "\n");
  }
  return look;
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [key] = process.argv.slice(2).filter((a) => !a.startsWith("--"));
  if (!key) { console.error("usage: node look_pick.mjs <key> [--dry]"); process.exit(2); }
  console.log(choose(key, { dry: process.argv.includes("--dry") }));
}
