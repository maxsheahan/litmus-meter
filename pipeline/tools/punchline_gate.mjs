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
