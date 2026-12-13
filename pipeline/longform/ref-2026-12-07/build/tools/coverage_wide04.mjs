// coverage_wide04.mjs: share of the frame the page's overlays cover (alpha > 0 in a transparent-background shot) at body times. Read only.
// Usage: NODE_PATH=<playwright dir> node coverage_wide04.mjs <spec.json> <template.html> <fonts-dir> <outdir> <tb>...
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
const [specPath, tpl, fonts, outdir, ...times] = process.argv.slice(2);
const spec = JSON.parse(readFileSync(specPath, "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "cv4-")); const html = join(tmp, "page.html");
writeFileSync(html, readFileSync(tpl, "utf8").replaceAll("FONTS", "file://" + resolve(fonts)));
const browser = await chromium.launch();
try { const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto("file://" + html); await page.evaluate(async () => { await document.fonts.ready; });
  await page.evaluate((s) => setup(s), spec);
  for (const tb of times) { await page.evaluate((t) => frame(t), +tb); await page.screenshot({ path: join(outdir, `alpha-tb${tb}.png`), omitBackground: true }); }
} finally { await browser.close(); }
