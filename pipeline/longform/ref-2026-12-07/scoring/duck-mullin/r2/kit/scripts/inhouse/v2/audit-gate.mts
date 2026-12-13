// The audit ledger for a v2 reading (Phase 4, gates 4 and 5). Every step appends one line to <audit dir>/ledger.jsonl.
// Usage (tsx):
//   audit-gate.mts seal <audit dir>                      the auditor's own scores, <audit dir>/blind.json ({"scores": [...]},
//                                                        at least one), are hashed into the ledger. Refused once anything
//                                                        has been released.
//   audit-gate.mts release <audit dir> <reader file>...  refused until the blind scores are sealed and unchanged; copies the
//                                                        reader's files into <audit dir>/reader/ and records their hash
//                                                        and their real paths. Files inside the audit folder are refused.
//   audit-gate.mts file <audit dir>                      records <audit dir>/audit.md (its hash and its last "VERDICT:"
//                                                        line) against the reader files released last. One audit per
//                                                        release: a re-audit needs the changed files released again.
//   audit-gate.mts final <audit dir>                     writes <audit dir>/final.json only when the gate passes on the
//                                                        reader files the last release names, as they are on disk now.
//   audit-gate.mts check <audit dir>                     the gate alone; also checks a final.json already there.
// Exit 0 passed; 1 refused (each reason printed); 2 usage.
// What this cannot prove: that the auditor never saw the reader's files some other way before sealing. The auditor's
// session must be given only the audit folder; that stays a rule of how sessions are run.
import { createHash } from "node:crypto";
import { appendFileSync, copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { basename, join, relative, resolve } from "node:path";
import { auditProblems, verdictOf, type AuditEvent } from "../../../litmus-server/src/scoring/v2/audit.ts";

const [cmd, dir, ...files] = process.argv.slice(2);
const sha = (b: Buffer | string) => createHash("sha256").update(b).digest("hex");
const shaFile = (p: string) => (existsSync(p) ? sha(readFileSync(p)) : null);
// One hash for a set of reader files: each file's name and hash, in name order.
const readerSha = (ps: string[]) => (ps.every(existsSync) ? sha(JSON.stringify(ps.map((p) => [basename(p), shaFile(p)]).sort())) : null);
const refuse = (why: string[]) => { for (const w of why) console.log("REFUSED", w); process.exit(1); };
// final and check take no file paths: the reader files are the ones the ledger's last release names.
if (!dir || !["seal", "release", "file", "final", "check"].includes(cmd ?? "") || (cmd === "release") !== files.length > 0) {
  console.log("usage: audit-gate.mts seal|file|final|check <audit dir> | release <audit dir> <reader file>..."); process.exit(2);
}
const LEDGER = join(dir, "ledger.jsonl"), BLIND = join(dir, "blind.json"), AUDIT = join(dir, "audit.md"), FINAL = join(dir, "final.json");
const ledger: AuditEvent[] = existsSync(LEDGER) ? readFileSync(LEDGER, "utf8").split("\n").filter(Boolean).map((l) => JSON.parse(l)) : [];
const add = (e: AuditEvent) => appendFileSync(LEDGER, JSON.stringify(e) + "\n");
const now = () => new Date().toISOString();
const sealed = ledger.find((e) => e.event === "blind-sealed");

if (cmd === "seal") {
  if (sealed) refuse(["the blind scores are already sealed"]);
  if (ledger.some((e) => e.event === "reader-released")) refuse(["a reader file was already released; blind scores can no longer be sealed"]);
  if (existsSync(join(dir, "reader"))) refuse(["the audit folder already holds reader files"]);
  let scores: unknown;
  try { scores = JSON.parse(readFileSync(BLIND, "utf8")).scores; } catch (e) { refuse([`blind.json could not be read: ${String((e as Error).message).slice(0, 120)}`]); }
  if (!Array.isArray(scores) || !scores.length) refuse(['blind.json has no "scores" list with at least one entry']);
  add({ event: "blind-sealed", at: now(), sha256: shaFile(BLIND)! });
  console.log("sealed blind.json");
} else if (cmd === "release") {
  if (!sealed) refuse(["the auditor's blind scores are not sealed yet"]);
  if (shaFile(BLIND) !== sealed!.sha256) refuse(["blind.json changed after it was sealed"]);
  const real = files.map((f) => resolve(f)), inside = real.filter((f) => !relative(resolve(dir), f).startsWith(".."));
  if (inside.length) refuse(inside.map((f) => `${f} is inside the audit folder; release the reader's own file`));
  const missing = real.filter((f) => !existsSync(f));
  if (missing.length) refuse(missing.map((f) => `no reader file ${f}`));
  mkdirSync(join(dir, "reader"), { recursive: true });
  for (const f of real) copyFileSync(f, join(dir, "reader", basename(f)));
  add({ event: "reader-released", at: now(), sha256: readerSha(real)!, files: real });
  console.log(`released ${files.length} reader file(s)`);
} else if (cmd === "file") {
  const rel = [...ledger].reverse().find((e) => e.event === "reader-released");
  if (!rel) refuse(["nothing was released to the auditor"]);
  const last = ledger[ledger.length - 1];
  if (last?.event === "audit-filed") refuse(["an audit is already filed for the files released last; a re-audit needs the changed files released again"]);
  if (!existsSync(AUDIT)) refuse(["no audit.md"]);
  const verdict = verdictOf(readFileSync(AUDIT, "utf8"));
  if (!verdict) refuse(['audit.md has no "VERDICT:" line naming PUBLISHABLE AS IS, PUBLISHABLE AFTER or NOT PUBLISHABLE']);
  add({ event: "audit-filed", at: now(), sha256: shaFile(AUDIT)!, verdict: verdict!, reader_sha256: rel!.sha256 });
  console.log(`filed audit: ${verdict}`);
} else {
  const rel = [...ledger].reverse().find((e): e is Extract<AuditEvent, { event: "reader-released" }> => e.event === "reader-released");
  const named = Array.isArray(rel?.files) ? rel.files : [];
  const disk = { blind: shaFile(BLIND), reader: named.length ? readerSha(named) : null, audit: shaFile(AUDIT) };
  const problems = auditProblems(ledger, disk);
  if (cmd === "check" && existsSync(FINAL)) {
    const f = JSON.parse(readFileSync(FINAL, "utf8"));
    if (f.auditSha256 !== disk.audit || f.readerSha256 !== disk.reader || f.blindSha256 !== disk.blind) problems.push("final.json does not name the files on disk");
  }
  if (problems.length) refuse(problems);
  if (cmd === "final") writeFileSync(FINAL, JSON.stringify({ auditSha256: disk.audit, readerSha256: disk.reader, blindSha256: disk.blind }, null, 1));
  console.log(cmd === "final" ? "final.json written" : "audit gate passed");
}
