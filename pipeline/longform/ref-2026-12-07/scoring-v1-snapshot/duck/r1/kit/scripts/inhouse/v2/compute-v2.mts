// The arithmetic and the evidence checks for METHOD-v2. The reader writes marks and findings; this writes every number and label.
// Usage (from the kit or repo root, with tsx):
//   compute-v2.mts loud <dir>    dir/texts/<id>.txt + dir/out/<id>.loud.json  -> dir/out/<id>.loud.scored.json
//   compute-v2.mts size <dir>    dir/lines.json + dir/sheets/<group>.json + dir/out/calls.json -> dir/out/judged.json
//   compute-v2.mts print <dir>   dir/reports/<id>.txt + dir/sheet.json + dir/out/calls.json -> dir/out/judged.json
//   compute-v2.mts size2 <dir>   S4: dir/lines.json + dir/sheets/<group>.json + dir/out/calls.json (step A, the caller)
//                                + dir/out/facts.json (step B, the fact finder) -> dir/out/judged.json
//   compute-v2.mts duck <dir>    D1: dir/lines.json (groups carry the question as said_before) + dir/out/ducks.json -> dir/out/ducked.json
//                                A duck is carried to the later lines of its answer until a line read "answers" (carried_from).
// Add "nofact" after <dir> for the no-sheet control arm and for S4 step A (size only).
// size2: a call step B found no fact for falls to Straight and is counted as "fell for want of a fact"; that is a
// correct answer, so it does not change the exit code. A step-B entry that changes a direction, names a line step A
// called same or cannot tell, or is missing for a smaller or bigger call is refused and does.
// Exit 0: clean. Exit 1: something was dropped, voided, missing or failed a check (outputs are still written).
// Exit 3: the tool could not run (bad JSON, missing file); every output of this run is removed first, so a stale file is never read as current.
// Exit 4 (size, print, size2, duck): the reader file is REJECTED by a Phase 4 gate and this mode writes no output:
//   gate 1, the file carries a number or label code makes (label, carried_from, plays_down, plays_up, down, up) that
//   differs from what code made; gate 3, a quoted span (words, asked, answer_words) is not in its source word for word.
//   Gate 1 also refuses any number the method does not ask the reader for (gates.ts ALLOWED_NUMBERS).
// In loud mode the same gates (and gate 2, the reason must cite a marked span) leave the article with no number.
// LOUD_REASON_CITE=flag (loud only) keeps the number when the reason cites no mark and lists it under "flags";
// unset or "void" voids it (the owner has not ruled which).
import { existsSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { computeLoudness, FORMULAS, variantName, type CiteRule, type LoudReading } from "../../../litmus-server/src/scoring/v2/loudness.ts";
import { judgeSize, judgeTwoStep, type SizeFinding, type StepB } from "../../../litmus-server/src/scoring/v2/size.ts";
import { carryDucks, duckCopyProblems, judgeDuck, type AnswerLine, type DuckJudged, type DuckReading } from "../../../litmus-server/src/scoring/v2/duck.ts";
import { copied, given, norm, NOT_VERBATIM, parseSaved } from "../../../litmus-server/src/scoring/v2/text.ts";
import { ALLOWED_NUMBERS, strayNumbers, typedProblems, verbatimProblems } from "../../../litmus-server/src/scoring/v2/gates.ts";
const [mode, dir, flag] = process.argv.slice(2);
const J = (p: string) => JSON.parse(readFileSync(p, "utf8"));
let bad = 0;
const say = (...a: unknown[]) => { bad++; console.log(...a); };
const rejected: string[] = [];
const DIRECTIONS = ["smaller", "same", "bigger", "no fact", "cannot tell"];
// A claims-first finding ({claim, direction, sheet_size}) is turned into the common shape here, so the label is made in code.
// A direction with no claim behind it is not quietly dropped: it is passed on with no evidence, so it is voided and counted.
const common = (f: any): SizeFinding => {
  if (f.direction === undefined) return f;
  const moved = f.direction === "smaller" || f.direction === "bigger";
  if (!DIRECTIONS.includes(f.direction)) return { id: f.id, call: f.direction };
  if (moved && !f.claim) return { id: f.id, call: f.direction, words: "", loud: f.loud };
  return { id: f.id, words: f.words, facts: f.facts, real_size: f.sheet_size, loud: f.loud, why: f.why, call: f.direction === "no fact" ? "same" : f.direction };
};
// Each mode removes only its own outputs, so a duck run beside a size run in one folder never deletes the size result.
const ownOutput = (f: string) => mode === "loud" ? f.endsWith(".loud.scored.json") : mode === "duck" ? f === "ducked.json" : f === "judged.json";
const clear = () => {
  if (!dir || !existsSync(`${dir}/out`)) return;
  for (const f of readdirSync(`${dir}/out`)) if (ownOutput(f)) rmSync(`${dir}/out/${f}`);
};
// A list file with one entry per id: duplicates and ids no line has are reported. A line id that appears twice in
// lines.json (in two groups) is reported too: an entry for it could not say which line it means.
const byIdOf = (list: any[], what: string, groups: any[]) => {
  const all = groups.flatMap((g: any) => g.lines.map((l: any) => l.id)), twice = new Set(all.filter((id: string, i: number) => all.indexOf(id) !== i));
  for (const id of twice) say("DUPLICATE id in lines.json", id);
  const m = new Map<string, any>();
  for (const c of list) { if (m.has(c.id)) say(`DUPLICATE ${what} id`, c.id); m.set(c.id, c); }
  for (const id of m.keys()) if (!groups.some((g: any) => g.lines.some((l: any) => l.id === id))) say(`UNKNOWN ${what} id`, id);
  return m;
};
const sheetOf = (g: any) => {
  const sp = `${dir}/sheets/${g.group}.json`, sheet = existsSync(sp) ? J(sp) : { facts: [] };
  return { facts: new Set<string>(sheet.facts.map((x: any) => x.id)), noRecordIds: new Set<string>((sheet.no_record ?? []).map((x: any) => x.id)) };
};
// The mode, folder and flag are checked before anything is removed: a mistyped mode must never delete a result.
const USAGE = "usage: compute-v2.mts loud|size|print|size2|duck <dir> [nofact]   (nofact: size only; LOUD_REASON_CITE=void|flag)";
const CITE = (process.env.LOUD_REASON_CITE ?? "void") as CiteRule;
if (!["void", "flag"].includes(CITE) || !["loud", "size", "print", "size2", "duck"].includes(mode ?? "") || !dir || (flag !== undefined && !(flag === "nofact" && mode === "size"))) {
  console.log(USAGE); process.exit(2);
}
try {
  clear();
  if (mode === "loud") {
    for (const t of readdirSync(`${dir}/texts`).filter((x) => x.endsWith(".txt")).sort()) {
      const id = t.replace(/\.txt$/, ""), rp = `${dir}/out/${id}.loud.json`;
      if (!existsSync(rp)) { say("MISSING reading", id); continue; }
      const text = parseSaved(readFileSync(`${dir}/texts/${t}`, "utf8")), r: LoudReading = J(rp);
      const out: any = { article: id, kind: r.kind, variants: {}, problems: [] };
      for (const f of Object.values(FORMULAS)) for (const hq of [true, false]) {
        const res = computeLoudness(text, r, f, { countHeadlineQuote: hq, cite: CITE });
        out.variants[variantName(f, { countHeadlineQuote: hq })] = { score: res.score, band: res.band, marks: res.kept.length, peak: +res.peak.toFixed(3), load: +res.load.toFixed(3) };
        if (f.name === "peak" && hq) { out.words = res.words; out.dropped = res.dropped; out.kept = res.kept; if (CITE === "flag") out.flags = res.flags; }
        for (const p of res.problems) if (!out.problems.includes(p)) out.problems.push(p);
      }
      for (const fl of out.flags ?? []) console.log("FLAG", id, fl);
      for (const d of out.dropped) say("DROPPED", id, `[${d.mark.para}]`, JSON.stringify(d.mark.span), "-", d.why);
      for (const p of out.problems) say("PROBLEM", id, p);
      writeFileSync(`${dir}/out/${id}.loud.scored.json`, JSON.stringify(out, null, 1));
      console.log(id, r.kind, Object.entries(out.variants).map(([k, v]: any) => `${k}: ${v.score}`).join("  "));
    }
  } else if (mode === "size") {
    const groups = J(`${dir}/lines.json`).groups, calls: any[] = J(`${dir}/out/calls.json`), judged: any[] = [];
    const byId = new Map<string, any>();
    for (const c of calls) { if (byId.has(c.id)) say("DUPLICATE line id", c.id); byId.set(c.id, c); }
    for (const g of groups) {
      const sp = `${dir}/sheets/${g.group}.json`, sheet = existsSync(sp) ? J(sp) : { facts: [] };
      const facts = new Set<string>(sheet.facts.map((x: any) => x.id)), noRecordIds = new Set<string>((sheet.no_record ?? []).map((x: any) => x.id));
      for (const l of g.lines) {
        const c = byId.get(l.id);
        if (!c) { say("MISSING line", l.id); continue; }
        const j = judgeSize(common(c), l.text, facts, { needFact: flag !== "nofact", noRecordIds });
        if (j.voided) say("VOIDED", l.id, c.call ?? c.direction, "-", j.voided);
        rejected.push(...verbatimProblems(`line ${l.id}`, [j.voided]), ...typedProblems(`line ${l.id}`, c, { label: j.label }), ...strayNumbers(`line ${l.id}`, c, ALLOWED_NUMBERS.sizeCall));
        judged.push({ ...j, loud: c.loud ?? null, facts: c.facts ?? [] });
      }
    }
    for (const c of calls) if (!groups.some((g: any) => g.lines.some((l: any) => l.id === c.id))) say("UNKNOWN line id", c.id);
    writeFileSync(`${dir}/out/judged.json`, JSON.stringify(judged, null, 1));
    const n = (k: string) => judged.filter((x) => x.label === k).length;
    console.log(`lines ${judged.length}: Downplaying ${n("Downplaying")}, Straight ${n("Straight")}, Overplaying ${n("Overplaying")}`);
  } else if (mode === "size2") {
    const groups = J(`${dir}/lines.json`).groups, judged: any[] = [];
    const calls = byIdOf(J(`${dir}/out/calls.json`), "step-A", groups), facts = byIdOf(J(`${dir}/out/facts.json`), "step-B", groups);
    let fell = 0;
    for (const g of groups) {
      const { facts: factIds, noRecordIds } = sheetOf(g);
      for (const l of g.lines) {
        const a = calls.get(l.id);
        if (!a) { say("MISSING line", l.id); continue; }
        const j = judgeTwoStep(a as SizeFinding, facts.get(l.id) as StepB | undefined, l.text, factIds, noRecordIds);
        if (j.problem) say("REFUSED step B", l.id, "-", j.problem);
        if (j.voided && !j.problem) say("VOIDED", l.id, a.call, "-", j.voided);
        rejected.push(...verbatimProblems(`line ${l.id}`, [j.voided]), ...typedProblems(`line ${l.id}`, a, { label: j.label }), ...strayNumbers(`line ${l.id}`, a, ALLOWED_NUMBERS.sizeCall), ...strayNumbers(`step B line ${l.id}`, facts.get(l.id), ALLOWED_NUMBERS.stepB), ...typedProblems(`step B line ${l.id}`, facts.get(l.id), { label: j.label }));
        if (j.fell) fell++;
        judged.push({ ...j, loud: a.loud ?? null });
      }
    }
    writeFileSync(`${dir}/out/judged.json`, JSON.stringify(judged, null, 1));
    const n = (k: string) => judged.filter((x) => x.label === k).length;
    console.log(`lines ${judged.length}: Downplaying ${n("Downplaying")}, Straight ${n("Straight")}, Overplaying ${n("Overplaying")}; fell for want of a fact ${fell}`);
  } else if (mode === "duck") {
    const groups = J(`${dir}/lines.json`).groups, judged: any[] = [];
    const ducks = byIdOf(J(`${dir}/out/ducks.json`), "line", groups);
    for (const g of groups) {
      const question = g.said_before?.trim() ? g.said_before : (g.heard_before ?? null), answer = new Map<string, AnswerLine>(g.lines.map((l: any) => [l.id, { text: l.text, reading: ducks.get(l.id)?.reading }]));
      const own: DuckJudged[] = [];
      for (const l of g.lines) {
        const r = ducks.get(l.id);
        if (!r) { say("MISSING line", l.id); continue; }
        // gate 3 first, on every reading whatever it says (judgeDuck's own checks reach only "ducks" readings)
        rejected.push(...duckCopyProblems(r as DuckReading, l.text, question, answer).map((w) => `line ${l.id}: ${w}`), ...strayNumbers(`line ${l.id}`, r, ALLOWED_NUMBERS.duck));
        const j = judgeDuck(r as DuckReading, l.text, question, answer);
        if (j.voided) say("VOIDED", l.id, r.reading, "-", j.voided);
        if (j.answer_problem) say("ANSWER", l.id, "-", j.answer_problem);
        for (const w of verbatimProblems(`line ${l.id}`, [j.voided, j.answer_problem])) if (!rejected.includes(w)) rejected.push(w);
        own.push(j);
      }
      const carried = carryDucks(own); // one answer at a time, in line order: a duck is never carried into another answer
      for (const j of carried) rejected.push(...typedProblems(`line ${j.id}`, ducks.get(j.id), { label: j.label, carried_from: j.carried_from }));
      judged.push(...carried);
    }
    // A "not asked" after a question is the reader's call (said_before may be a statement); it is shown, not counted as an error.
    const passed = judged.filter((x) => x.asked && x.said === "not asked").length;
    if (passed) console.log(`reader said "not asked" on ${passed} line(s) whose answer carries said_before; check that it holds no question`);
    writeFileSync(`${dir}/out/ducked.json`, JSON.stringify(judged, null, 1));
    const n = (f: (x: any) => boolean) => judged.filter(f).length;
    console.log(`lines ${judged.length}: Ducked ${n((x) => x.label === "Ducked")} (carried ${n((x) => !!x.carried_from)}), answered elsewhere ${n((x) => !!x.answered_at)}, not asked ${n((x) => !x.asked)}, voided ${n((x) => !!x.voided)}`);
  } else if (mode === "print") {
    const facts = new Set<string>(J(`${dir}/sheet.json`).facts.map((x: any) => x.id)), calls: any[] = J(`${dir}/out/calls.json`), judged: any[] = [];
    const have = readdirSync(`${dir}/reports`).filter((x) => x.endsWith(".txt")).map((x) => x.replace(/\.txt$/, "")), seen = new Set<string>();
    for (const rep of calls) {
      const id = String(rep.report);
      if (!have.includes(id)) { say("UNKNOWN report", id); continue; }
      if (seen.has(id)) { say("DUPLICATE report", id); continue; }
      seen.add(id);
      const text = parseSaved(readFileSync(`${dir}/reports/${id}.txt`, "utf8")), kept: any[] = [];
      const paraOf = (n: unknown) => (n === 0 ? text.headline : Number.isInteger(n) ? text.paras.get(n as number) : undefined);
      for (const f of rep.findings ?? []) {
        const para = paraOf(f.para), at = `report ${id} [${f.para}]`;
        // gate 3 first, before any other check on the finding: its words and its answer_words must be found word for
        // word in the paragraphs they name
        if (given(f.words) && !copied(para, f.words)) rejected.push(`${at}: ${para === undefined ? NOT_VERBATIM.noSuchLine : NOT_VERBATIM.printWords}`);
        if (given(f.answer_words) && f.answered_at !== null && f.answered_at !== undefined) {
          const ap = paraOf(f.answered_at);
          if (!copied(ap, f.answer_words)) rejected.push(`${at}: ${ap === undefined ? NOT_VERBATIM.noSuchLine : NOT_VERBATIM.printAnswer}`);
        }
        rejected.push(...strayNumbers(at, f, ALLOWED_NUMBERS.printFinding));
        if (para === undefined) { say("VOIDED", id, `[${f.para}]`, "-", "no such paragraph"); rejected.push(...typedProblems(at, f, { label: null })); continue; }
        const j = judgeSize({ ...common(f), id: `${id}:${f.para}` }, para, facts);
        rejected.push(...typedProblems(at, f, { label: j.label }));
        if (j.voided) { say("VOIDED", id, `[${f.para}]`, "-", j.voided); continue; }
        // "Unanswered in that same report": an answer counts only when the reader names the paragraph AND copies the
        // answering words from it, and those words are found there. A claimed answer that fails the check is reported
        // and the finding stands as unanswered.
        let answered = false;
        if (f.answered_at !== null && f.answered_at !== undefined) {
          const ap = paraOf(f.answered_at), aw = norm(f.answer_words ?? "");
          if (ap === undefined) say("ANSWER", id, `[${f.para}]`, "-", `answered_at ${JSON.stringify(f.answered_at)} is not a paragraph of this report`);
          else if (aw.replace(/[^a-z0-9]/g, "").length < 3) say("ANSWER", id, `[${f.para}]`, "-", "answered_at given with no answer_words");
          else if (!copied(ap, aw)) say("ANSWER", id, `[${f.para}]`, "-", NOT_VERBATIM.printAnswer); // rejected above
          else if (aw === norm(f.words ?? "")) say("ANSWER", id, `[${f.para}]`, "-", "answer_words are the finding's own words");
          else answered = true;
        }
        kept.push({ ...j, para: f.para, answered });
      }
      const down = kept.filter((k) => k.label === "Downplaying" && !k.answered).length, up = kept.filter((k) => k.label === "Overplaying" && !k.answered).length;
      const made = { plays_down: down > 0, plays_up: up > 0, down, up };
      rejected.push(...typedProblems(`report ${id}`, rep, made), ...strayNumbers(`report ${id}`, rep, ALLOWED_NUMBERS.printReport, ["down", "up"]));
      judged.push({ report: id, ...made, findings: kept });
      console.log(id, "plays down:", down > 0, "plays up:", up > 0);
    }
    for (const id of have) if (!seen.has(id)) say("MISSING report", id);
    writeFileSync(`${dir}/out/judged.json`, JSON.stringify(judged, null, 1));
  }
} catch (e: any) {
  clear();
  console.log("COULD NOT RUN:", String(e?.message ?? e).slice(0, 300));
  process.exit(3);
}
if (rejected.length) {
  clear();
  for (const r of rejected) console.log("REJECTED", r);
  console.log(`REJECTED: ${rejected.length} gate failure(s); no output written`);
  process.exit(4);
}
console.log("dropped, voided or missing:", bad);
process.exit(bad ? 1 : 0);
