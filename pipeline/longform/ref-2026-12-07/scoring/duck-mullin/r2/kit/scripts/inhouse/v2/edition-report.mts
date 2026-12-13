// Phase 4, gate 6: loudness band counts and reader agreement for one edition (or one trial batch).
// Usage (tsx): edition-report.mts <texts dir> <out file stem> <reader dir>...
//   texts dir:   <id>.txt saved texts (the HEADLINE / [n] format)
//   reader dir:  one per reader, holding <id>.loud.json; the reader's name is the folder's name
//   writes <stem>.json and <stem>.md. Exit 0 written; 2 usage; 3 could not run (nothing written).
import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { basename } from "node:path";
import { editionReport, reportMarkdown } from "../../../litmus-server/src/scoring/v2/report.ts";
import type { LoudReading } from "../../../litmus-server/src/scoring/v2/loudness.ts";
import { parseSaved, type SavedText } from "../../../litmus-server/src/scoring/v2/text.ts";

const [textsDir, stem, ...readerDirs] = process.argv.slice(2);
if (!textsDir || !stem || !readerDirs.length) { console.log("usage: edition-report.mts <texts dir> <out file stem> <reader dir>..."); process.exit(2); }
try {
  const texts = new Map<string, SavedText>();
  for (const t of readdirSync(textsDir).filter((x) => x.endsWith(".txt")).sort()) texts.set(t.replace(/\.txt$/, ""), parseSaved(readFileSync(`${textsDir}/${t}`, "utf8")));
  if (!texts.size) throw new Error(`no .txt texts in ${textsDir}`);
  const readers = new Map<string, Map<string, LoudReading>>();
  for (const d of readerDirs) {
    const name = basename(d.replace(/\/+$/, ""));
    if (readers.has(name)) throw new Error(`two reader folders are named ${name}`);
    const files = new Map<string, LoudReading>();
    for (const id of texts.keys()) { const p = `${d}/${id}.loud.json`; if (existsSync(p)) files.set(id, JSON.parse(readFileSync(p, "utf8"))); }
    readers.set(name, files);
  }
  const rep = editionReport(texts, readers);
  writeFileSync(`${stem}.json`, JSON.stringify(rep, null, 1));
  writeFileSync(`${stem}.md`, reportMarkdown(rep));
  console.log(`wrote ${stem}.json and ${stem}.md: ${texts.size} reports, ${readers.size} reader(s)`);
} catch (e) {
  console.log("COULD NOT RUN:", String((e as Error)?.message ?? e).slice(0, 300));
  process.exit(3);
}
