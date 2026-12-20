// The punchline gate for thumbnails and TikTok covers (Max 2026-12-18: "Punchlines in the thumbnails and covers"; "Making the
// President look bad" is a summary, "Biden ate your homework" is a punchline, and the punchline beat the summary on engagement).
// thumb_card.mjs calls this from validate(), so a thumbnail with a summary on it is never drawn, stamped, covered or uploaded.
//
// The one line of words a layout puts on the card is its PUNCH TEXT:  deepdive "words", lineup "headline", stack "band",
// solo "kicker", headlines "hook" (optional). seven is exempt (its noun is a label, not a line). It passes in one of two ways:
//   QUOTE (the default)  every piece of the text, split on an ellipsis (… or ...), appears word for word, in order, in the
//                        speaker's own words: thumb.json "transcript" = a text/JSON file of what the people SAID (captions, the
//                        exchange lines, lines.json), never the anchor's narration or our summary. Case, quote marks, *accent*
//                        markers and punctuation are ignored. Fewer than 3 quoted words is a fragment, not a line.
//   HOOK                 thumb.json "punch": {"kind": "hook", "why": "<why this is a sharp line and not a description, 10+ chars>"}
//                        a sharp line of our own. It still may not read as a summary: no "X tells Y", "making the...", "how/why/
//                        what...", "...look(s) bad", an opening verb-ing, or a bare outlet/person + reporting verb.
// Any panel "quote" is also checked against the transcript when one is given: a quote is verbatim or it is not a quote.
import { readFileSync, existsSync } from "node:fs";
import { resolve } from "node:path";

export const PUNCH_FIELD = { deepdive: "words", lineup: "headline", stack: "band", solo: "kicker", headlines: "hook" };
export const MIN_QUOTE_WORDS = 3;

const VERBS = "tells|told|says|said|warns|slams|blasts|claims|defends|admits|responds|reacts|urges|calls|accuses|denies|reveals|explains|discusses|addresses|answers|dodges|ducks|pushes|hits|rips|weighs|talks|speaks|comments";
export const SUMMARY_PATTERNS = [
  [new RegExp(`^(\\S+\\s+){0,3}(${VERBS})\\b`), 'a reporting verb after the speaker ("X tells Y...") describes who said what'],
  [/^(making|makes|made|how|why|what|when|where|inside|about|on|regarding|the story|the truth|a look|breaking|update|latest)\b/, 'opens like a description ("making the...", "how...", "inside...")'],
  [/^[a-z]+ing\b/, "opens with a verb-ing, which is a description of what happened"],
  [/\blook(s|ed|ing)?\s+(bad|good|weak|foolish)\b/, '"look bad" / "look good" is a summary of the effect, not a line anyone said'],
  [/\b(in the news|latest on|here'?s what|what to know|explained)\b/, "headline filler"],
];

export const norm = (s) => String(s ?? "").toLowerCase().replace(/[“”„‟"]/g, " ").replace(/[’‘`]/g, "'").replace(/[*_]/g, "").replace(/[^a-z0-9' ]+/g, " ").replace(/\s+/g, " ").trim();

function strings(v, out = []) { // every string anywhere in a JSON transcript
  if (typeof v === "string") out.push(v);
  else if (Array.isArray(v)) v.forEach((x) => strings(x, out));
  else if (v && typeof v === "object") Object.values(v).forEach((x) => strings(x, out));
  return out;
}

export function loadTranscript(path) {
  const raw = readFileSync(path, "utf8");
  let text = raw;
  try { text = strings(JSON.parse(raw)).join(" "); } catch { /* plain text */ }
  return norm(text);
}

export const pieces = (text) => String(text ?? "").split(/…|\.{3}/).map(norm).filter(Boolean);

// true when the pieces appear in the transcript in order, each contiguous
export function inTranscript(text, transcript) {
  const T = ` ${transcript} `; let at = 0;
  for (const p of pieces(text)) { const i = T.indexOf(` ${p} `, at); if (i < 0) return false; at = i + p.length; }
  return pieces(text).length > 0;
}

export function summaryReasons(text) {
  const n = norm(text);
  return SUMMARY_PATTERNS.filter(([re]) => re.test(n)).map(([, why]) => why);
}

// Speaker attribution (Massie Short lesson 15, 2026-12-19: Theo Von's words were set under MASSIE). A transcript with "Name: words" labels lets the
// gate prove WHO said a line. A cover line on a single-panel layout, and every panel "quote", must be said by the speaker the panel names, unless
// the card's "series" line names the person who did say it. A transcript without labels is not judged here.
const LABEL = /(?:^|\n)\s*([A-Z][A-Za-z.'\- ]{0,30}):\s*/g;
export function labelledSegments(raw) {
  const out = []; const marks = [...raw.matchAll(LABEL)];
  marks.forEach((m, i) => out.push({ who: m[1].trim().toLowerCase(), text: norm(raw.slice(m.index + m[0].length, i + 1 < marks.length ? marks[i + 1].index : raw.length)) }));
  return out;
}
export function speakerErrors(d, base = ".") {
  const errs = [];
  if (d.transcript === undefined) return errs;
  const p = resolve(base, d.transcript);
  if (!existsSync(p)) return errs;
  const raw = readFileSync(p, "utf8");
  try { JSON.parse(raw); return errs; } catch { /* plain text */ }
  const segs = labelledSegments(raw);
  if (segs.length < 2) return errs;
  const series = norm(d.series || "");
  const check = (what, text, name) => {
    if (!text || !name) return;
    const who = segs.filter((s) => pieces(text).every((pc) => ` ${s.text} `.includes(` ${pc} `)));
    if (!who.length) return;                                   // not found in one segment: the quote gate handles it
    const n = String(name).toLowerCase().replace(/[^a-z' ]/g, "").trim();
    if (who.some((s) => s.who.includes(n) || n.includes(s.who.split(" ").pop()))) return;
    if (who.some((s) => series.includes(s.who.split(" ").pop()))) return;
    errs.push(`speaker: ${what} "${String(text).replace(/[*_]/g, "").slice(0, 60)}" was said by ${who[0].who}, but the panel names ${name}. Cover words are attributed to the speaker who said them (name them in "series" if the card is about both)`);
  };
  (d.panels || []).forEach((pn, i) => pn.quote && check(`panel ${i} quote`, pn.quote, pn.name));
  const field = PUNCH_FIELD[d.layout];
  if (field && (d.panels || []).length === 1 && (d.punch?.kind || "quote") === "quote") check(field, d[field], d.panels[0].name);
  return errs;
}

// d = thumb.json, base = its folder. Returns the refusals (empty = a punchline).
export function punchErrors(d, base = ".") {
  const errs = [], field = PUNCH_FIELD[d.layout];
  if (!field) return errs; // seven
  const text = d[field];
  const hasText = String(text ?? "").replace(/[*_]/g, "").trim() !== "";
  let transcript = null;
  if (d.transcript !== undefined) {
    const p = resolve(base, d.transcript);
    if (!existsSync(p)) errs.push(`punchline: transcript ${d.transcript} not found`);
    else transcript = loadTranscript(p);
  }
  if (transcript) (d.panels || []).forEach((p, i) => {
    if (p.quote && !inTranscript(p.quote, transcript)) errs.push(`panel ${i}: the quote is not word for word in the transcript: "${String(p.quote).slice(0, 60)}"`);
  });
  errs.push(...speakerErrors(d, base));
  if (!hasText) return errs; // required-ness of the field belongs to each layout's own check
  const kind = d.punch?.kind || "quote";
  if (kind !== "quote" && kind !== "hook") { errs.push('punch.kind must be "quote" or "hook"'); return errs; }
  const shown = `${field} "${String(text).replace(/[*_]/g, "")}"`;
  if (kind === "hook") {
    if (String(d.punch?.why || "").trim().length < 10) errs.push(`punchline: a hook needs punch.why (10+ characters: what makes it a sharp line, not a description); ${shown}`);
    for (const why of summaryReasons(text)) errs.push(`punchline: ${shown} reads as a summary: ${why}. Use the speaker's own memorable line, or a sharper hook`);
    return errs;
  }
  if (!transcript) { errs.push(`punchline: ${shown} must be the speaker's own words, and thumb.json has no "transcript" to prove it (or flag "punch": {"kind": "hook", "why": "..."})`); return errs; }
  const words = pieces(text).join(" ").split(" ").filter(Boolean).length;
  if (words < MIN_QUOTE_WORDS) errs.push(`punchline: ${shown} is ${words} word(s); a quoted punchline is at least ${MIN_QUOTE_WORDS}`);
  else if (!inTranscript(text, transcript)) errs.push(`punchline: ${shown} is not word for word in the transcript. A summary is not a punchline: quote the line (use … for a cut), or flag it a hook with punch.why`);
  return errs;
}

// ---- Words around the video: YouTube title, TikTok/X/Facebook caption line 1, YouTube description line 2 ----
// (Max 2026-12-18: "using the actual language in the titles of the videos ... it's the words and they're written to be engaging";
// "Biden ate your homework", "Trump didn't father this child... but he's got to raise it". Descriptions as well.)
// Same two proofs as the card, same code (norm / pieces / inTranscript / summaryReasons), applied to a line that also names people:
//   QUOTE (default)  the line carries at least one span in double quotes, at least 3 words, word for word in the transcript (… for a cut);
//                    EVERY quoted span must be verbatim (a quote is verbatim or it is not a quote).
//   HOOK             package.json punch.<field> = {"kind": "hook", "why": "<10+ chars>"}: a sharp line of our own, and it still may not
//                    read as a summary. A leading "Name:" is allowed and is checked without it, and the whole line is checked too.
// package.json: "transcript": file of what the people SAID (relative to the package); "punch": {"title": {...}, "social_text": {...},
// "description": {...}} per-field hook flags; "punch_waiver": {"quote": "<Max's words>", "by": "Max"} for one package he waives.
export const TEXT_FIELDS = ["title", "social_text", "description"];
export const quotedSpans = (text) => [...String(text ?? "").matchAll(/[“"]([^”"]{1,200})[”"]/g)].map((m) => m[1]);

// the line the gate judges: title; first line of social_text; the first line of description after the homepage link
export function lineOf(pkg, field) {
  if (field === "title") return String(pkg.title ?? "").trim();
  const lines = String(pkg[field] ?? "").split("\n").map((l) => l.trim()).filter(Boolean);
  if (field === "social_text") return lines[0] ?? "";
  return lines.find((l, i) => !(i === 0 && /^https?:\/\//.test(l)) && !/^https?:\/\/\S+$/.test(l)) ?? "";
}

export function lineErrors(text, field, { transcript, punch }) {
  const t = String(text ?? "").trim(), errs = [], shown = `${field} "${t.slice(0, 90)}"`;
  if (!t) return [`punchline: ${field} has no line to check (a description needs a line of copy after the homepage link)`];
  const kind = punch?.kind || "quote";
  if (kind !== "quote" && kind !== "hook") return [`punchline: punch.${field}.kind must be "quote" or "hook"`];
  if (kind === "hook") {
    if (String(punch?.why || "").trim().length < 10) errs.push(`punchline: ${shown} is a hook and needs punch.${field}.why (10+ characters: what makes it a sharp line, not a description)`);
    const rest = t.replace(/^[^:]{1,40}:\s*/, "");
    const why = new Set([...summaryReasons(t), ...summaryReasons(rest)]);
    for (const w of why) errs.push(`punchline: ${shown} reads as a summary: ${w}. Use the speaker's own memorable line in quotes, or a sharper hook`);
    return errs;
  }
  const spans = quotedSpans(t);
  if (!spans.length) return [`punchline: ${shown} carries no quoted line. Put the speaker's own words in "double quotes" (… for a cut), word for word from the transcript, or flag a hook: punch.${field} = {"kind":"hook","why":"..."}`];
  if (!transcript) return [`punchline: ${shown} quotes the speaker, and package.json has no "transcript" to prove it`];
  let good = 0;
  for (const s of spans) {
    const words = pieces(s).join(" ").split(" ").filter(Boolean).length;
    if (!inTranscript(s, transcript)) errs.push(`punchline: ${field} quotes "${s.slice(0, 70)}" which is not word for word in the transcript. A summary in quote marks is not a quote`);
    else if (words >= MIN_QUOTE_WORDS) good++;
  }
  if (!errs.length && !good) errs.push(`punchline: ${shown} quotes fewer than ${MIN_QUOTE_WORDS} words; a quoted punchline is at least ${MIN_QUOTE_WORDS}`);
  return errs;
}

// pkg = package.json contents, base = its folder. Returns every refusal (empty = punchlines).
export function packageErrors(pkg, base = ".", fields = TEXT_FIELDS) {
  const w = pkg.punch_waiver;
  if (w && String(w.quote || "").trim() && /max/i.test(String(w.by || ""))) return [];
  let transcript = null;
  if (pkg.transcript !== undefined) {
    const p = resolve(base, pkg.transcript);
    if (!existsSync(p)) return [`punchline: transcript ${pkg.transcript} not found`];
    transcript = loadTranscript(p);
  }
  return fields.flatMap((f) => lineErrors(lineOf(pkg, f), f, { transcript, punch: (pkg.punch || {})[f] }));
}

import { fileURLToPath } from "node:url";
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [flag, file, only] = process.argv.slice(2);
  if (flag !== "--package" || !file) { console.error("usage: node punchline_gate.mjs --package package.json [title,social_text,description]"); process.exit(2); }
  const errors = packageErrors(JSON.parse(readFileSync(file, "utf8")), resolve(file, ".."), only ? only.split(",") : TEXT_FIELDS);
  console.log(JSON.stringify({ errors }));
  process.exit(errors.length ? 1 : 0);
}
