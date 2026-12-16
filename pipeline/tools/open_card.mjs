// Fill cards/open-template.html, screenshot it at 1080x1920, and check every text box sits inside the Shorts safe box
// (profiles.json house_box via safe_box.mjs, the same box precheck.mjs uses). Exit 1 if any text is outside.
// Usage: node open_card.mjs <card.json> <fontsource-dir> <out.png>
//   card.json = {"photo": "<abs path to jpg>", "quote_html": "&ldquo;...<u>word</u>...&rdquo;", "attribution": "...", "turn_line": "..."}
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const [cardPath, fonts, out] = process.argv.slice(2);
if (!cardPath || !fonts || !out) { console.error("usage: node open_card.mjs <card.json> <fontsource-dir> <out.png>"); process.exit(2); }
const card = JSON.parse(readFileSync(cardPath, "utf8"));
for (const k of ["photo", "quote_html", "attribution", "turn_line"]) if (!card[k]) { console.error(`card.json is missing ${k}`); process.exit(2); }
if ((card.quote_html.match(/<u>/g) || []).length !== 1) { console.error("quote_html must highlight exactly one word with <u></u>"); process.exit(2); }

const tpl = readFileSync(new URL("../cards/open-template.html", import.meta.url), "utf8");
const html = tpl.replaceAll("{{FONTS}}", "file://" + resolve(fonts)).replaceAll("{{PHOTO}}", "file://" + resolve(card.photo))
  .replaceAll("{{QUOTE_HTML}}", card.quote_html).replaceAll("{{ATTRIBUTION}}", card.attribution).replaceAll("{{TURN_LINE}}", card.turn_line);
const page = join(mkdtempSync(join(tmpdir(), "opencard-")), "card.html");
writeFileSync(page, html);

const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("file://" + page);
await p.evaluate(() => document.fonts.ready);
const boxes = await p.evaluate(() => [...document.querySelectorAll(".mark,.q,.att,.nx")].map((e) => {
  const q = e.getBoundingClientRect(); return [e.className, q.left | 0, q.top | 0, q.right | 0, q.bottom | 0];
}));
await p.screenshot({ path: out });
await b.close();
const { outside } = await import("./safe_box.mjs");
const bad = boxes.filter(([, x0, y0, x1, y1]) => outside(x0, y0, x1, y1, 0));
console.log(JSON.stringify(boxes));
if (bad.length) { console.error("OUTSIDE the safe box: " + JSON.stringify(bad)); process.exit(1); }
console.log("all text inside the safe box");
