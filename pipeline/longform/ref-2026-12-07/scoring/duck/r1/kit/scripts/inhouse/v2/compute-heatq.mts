// LQ (article heat as yes/no questions): check every reading in a folder and compute its level in code.
// Usage: compute-heatq.mts <dir> [--table <json> | --check]
//   dir/texts/<id>.txt + dir/out/<id>.heatq.json -> dir/out/<id>.heatq.scored.json
//   --table overrides the level table (fitting only; readers never pass it): {"fiveMinHot": 3, "threeFromDramaSpread": false}
//   --check is the readers' command: it reports problems only, writes nothing and never shows a level, so a reader
//           cannot see what an answer does to the level. (The 2026-12-06 spent-material reads ran before this flag and
//           did see the levels the pre-fit table made; see scoring-trials/phase3/heatq/FROZEN.md.)
// Exit 0: every reading clean. Exit 1: a reading is missing or has a problem (its level is null; the file is still written).
// Exit 2: usage. Exit 3: the tool could not run; every output of this run is removed first, so a stale file is never read.
import { existsSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { checkHeatq, levelOf, TABLE, type HeatqReading, type LevelTable } from "../../../litmus-server/src/scoring/v2/heatq.ts";
import { parseSaved } from "../../../litmus-server/src/scoring/v2/text.ts";

const [dir, flag, tableJson] = process.argv.slice(2);
const check = flag === "--check";
if (!dir || (flag !== undefined && !check && (flag !== "--table" || !tableJson))) { console.log("usage: compute-heatq.mts <dir> [--table <json> | --check]"); process.exit(2); }
const table: LevelTable = flag === "--table" ? { ...TABLE, ...JSON.parse(tableJson!) } : TABLE;
let bad = 0;
try {
  if (!check && existsSync(`${dir}/out`)) for (const f of readdirSync(`${dir}/out`)) if (f.endsWith(".heatq.scored.json")) rmSync(`${dir}/out/${f}`);
  for (const t of readdirSync(`${dir}/texts`).filter((x) => x.endsWith(".txt")).sort()) {
    const id = t.replace(/\.txt$/, ""), rp = `${dir}/out/${id}.heatq.json`;
    if (!existsSync(rp)) { bad++; console.log("MISSING reading", id); continue; }
    const r: HeatqReading = JSON.parse(readFileSync(rp, "utf8"));
    const res = checkHeatq(parseSaved(readFileSync(`${dir}/texts/${t}`, "utf8")), r);
    const level = res.problems.length || !res.answers ? null : levelOf(res.answers, table);
    for (const p of res.problems) { bad++; console.log("PROBLEM", id, "-", p); }
    if (check) { console.log(id, res.problems.length ? "has problems" : "clean"); continue; }
    writeFileSync(`${dir}/out/${id}.heatq.scored.json`, JSON.stringify({ article: id, kind: r.kind, level, answers: res.answers, problems: res.problems }, null, 1));
    console.log(id, "level", level);
  }
} catch (e) {
  if (existsSync(`${dir}/out`)) for (const f of readdirSync(`${dir}/out`)) if (f.endsWith(".heatq.scored.json")) rmSync(`${dir}/out/${f}`);
  console.log("could not run:", (e as Error).message);
  process.exit(3);
}
process.exit(bad ? 1 : 0);
