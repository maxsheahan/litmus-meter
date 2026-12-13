// The arithmetic and the evidence checks for spoken loudness. The reader writes marks; this writes every line's number.
// Usage (from the kit or repo root, with tsx):
//   compute-spoken.mts <dir>         LS1, marks:  dir/lines.json + dir/out/spoken.json  -> dir/out/spoken.scored.json
//   compute-spoken.mts <dir> calls   LS2, calls:  dir/lines.json + dir/out/spoken2.json -> dir/out/spoken2.scored.json
// Exit 0: clean. Exit 1: something was dropped, missing or failed a check (the output is still written).
// Exit 4: the reader file is REJECTED by a Phase 4 gate (a quoted span not in its line word for word, or a number the
// reader typed that differs from the one code makes); nothing is written.
// Exit 3: the tool could not run (bad JSON, missing file); the output of this run is removed first, so a stale file is never read as current.
import { existsSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { computeCalls, computeSpoken, type CallReading, type SpokenLine, type SpokenReading } from "../../../litmus-server/src/scoring/v2/spoken.ts";
const [dir, mode] = process.argv.slice(2);
const CALLS = mode === "calls";
const J = (p: string) => JSON.parse(readFileSync(p, "utf8"));
let bad = 0;
const say = (...a: unknown[]) => { bad++; console.log(...a); };
const OUT = CALLS ? `${dir}/out/spoken2.scored.json` : `${dir}/out/spoken.scored.json`;
const clear = () => { if (dir && existsSync(OUT)) rmSync(OUT); };
if (!dir || (mode !== undefined && !CALLS)) { console.log("usage: compute-spoken.mts <dir> [calls]"); process.exit(2); }
try {
  clear();
  const groups: Array<{ group: string; lines: SpokenLine[] }> = J(`${dir}/lines.json`).groups;
  const lines = groups.flatMap((g) => g.lines.map((l) => ({ id: l.id, text: l.text })));
  const groupOf = new Map(groups.flatMap((g) => g.lines.map((l) => [l.id, g.group] as const)));
  const seen = new Set<string>();
  for (const l of lines) { if (seen.has(l.id)) throw new Error(`line id ${l.id} appears twice in lines.json`); seen.add(l.id); }
  if (CALLS) {
    const c: CallReading = J(`${dir}/out/spoken2.json`);
    if (!Array.isArray(c.calls)) throw new Error('out/spoken2.json has no "calls" list');
    const res = computeCalls(lines, c);
    if (res.rejected.length) { for (const x of res.rejected) console.log("REJECTED", x); console.log("REJECTED: no output written"); process.exit(4); }
    for (const p of res.problems) say("PROBLEM", p);
    writeFileSync(OUT, JSON.stringify({ lines: res.lines.map((l) => ({ ...l, group: groupOf.get(l.id) })), problems: res.problems }, null, 1));
    const n = (v: number) => res.lines.filter((l) => l.score === v).length;
    console.log(`calls: lines ${res.lines.length}, ` + [1, 2, 3, 4, 5].map((v) => `${v}s ${n(v)}`).join(", ") + `, fell for want of words ${res.lines.filter((l) => l.fell).length}`);
    console.log("problems:", bad);
    process.exit(bad ? 1 : 0);
  }
  const r: SpokenReading = J(`${dir}/out/spoken.json`);
  if (!Array.isArray(r.marks)) throw new Error('out/spoken.json has no "marks" list');
  const res = computeSpoken(lines, r);
  if (res.rejected.length) { for (const x of res.rejected) console.log("REJECTED", x); console.log("REJECTED: no output written"); process.exit(4); }
  for (const d of res.dropped) say("DROPPED", d.mark?.line, JSON.stringify(d.mark?.span), "-", d.why);
  for (const p of res.problems) say("PROBLEM", p);
  const out = {
    lines: res.lines.map((l) => ({ id: l.id, group: groupOf.get(l.id), peak: l.peak, lift: l.lift, kept: l.kept, quoted: l.quoted })),
    dropped: res.dropped, problems: res.problems,
  };
  writeFileSync(OUT, JSON.stringify(out, null, 1));
  const n = (k: "peak" | "lift", v: number) => res.lines.filter((l) => l[k] === v).length;
  for (const k of ["peak", "lift"] as const) console.log(`${k}: lines ${res.lines.length}, ` + [1, 2, 3, 4, 5].map((v) => `${v}s ${n(k, v)}`).join(", "));
} catch (e: any) {
  clear();
  console.log("COULD NOT RUN:", String(e?.message ?? e).slice(0, 300));
  process.exit(3);
}
console.log("dropped or problems:", bad);
process.exit(bad ? 1 : 0);
