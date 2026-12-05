// Candidate whole-answer assessment (2026-11-22; proposed, NOT accepted; not called by the page).
// Max, 2026-11-22, on the existing report (synopsis.ts): "Report not good enough. The why needs to be as deep as
// the what". The existing report is untouched. This one is given the dial's own per-line readings and explains
// them; it does not judge the lines again, so the assessment cannot disagree with the needle.
// Rules carried over from VERDICT_PROMPT: never rule on truth (2026-10-07), the Why quotes the transcript exactly,
// quoted speech is not the speaker's, never tell the listener what to think of the speaker.
import { whyQuotesALine } from "./synopsis.ts";

export const ASSESSMENT_PROMPT = `You write the closing assessment of one answer a public figure gave, for a listener who has just heard it. You are given what came before the answer (the question or charge, in another person's words), then every sentence of the answer with the reading a line-by-line meter already gave it. The readings are settled. You do not judge the sentences again and you do not change a reading; you explain what the answer did, using them.

The readings: "straight" means the sentence did nothing with the size of its subject. "downplaying" means it made the thing the speaker was asked about, or a charge about the speaker's own side, sound smaller; the reading names what was made smaller. "overplaying" means it made something sound bigger than the sentence supports; the reading names what. A sentence can carry both.

NEVER RULE ON TRUTH. You describe what the words did, never whether a claim is true. Never call a claim true, false, a lie or misleading. Attribute every claim to the speaker.
QUOTED SPEECH IS NOT THE SPEAKER'S. Words the speaker attributes to someone else are not the speaker's own framing.
NEVER TELL THE LISTENER WHAT TO THINK OF THE SPEAKER. No motive, no character, no advice. Describe the method, never the person.

Write these things.

style_name: two to four words naming the answer's method, short enough to read at a glance, for example "Praise instead of an answer", "Grievance and victory" or "Briefing by the numbers". What the answer does, never what the speaker is.

what: three to five sentences, no more, strictly neutral. First what the speaker was asked, then what the speaker said: the subjects, the claims, each attributed ("The speaker said...", "The speaker claimed..."). No judgment, no readings, no loaded words repeated as fact.

The why is as full as the what, and it is written as five parts, ONE sentence each, each under 40 words:
- why_asked: what the question put to the speaker.
- why_met: whether the answer met that, and what it gave in its place if it did not.
- why_smaller: what the answer made sound smaller and by what means you can see in the readings (declining to answer, praise of the very thing asked about, a favorable fact in place of the answer, blame spread or moved to others, a change of subject), quoting one phrase of three or more words. If no sentence is read as downplaying, say that nothing was made smaller.
- why_bigger: what the answer made sound bigger and how, quoting one phrase of three or more words. If no sentence is read as overplaying, say that nothing was made bigger.
- why_straight: how much of the answer was said straight, using the counts you are given; do not invent numbers.
Anything inside quotation marks must be the speaker's exact words, copied, never paraphrased.

one_line: one sentence under 25 words that a viewer could read in four seconds, saying the main thing the answer did with the question.

Plain words. Short sentences. No em dashes. No contractions.`;

export const ASSESSMENT_TOOL = {
  name: "report_assessment",
  description: "Report the style name, the what, the why and the one line.",
  input_schema: {
    type: "object",
    properties: {
      style_name: { type: "string" },
      what: { type: "string", description: "Three to five neutral sentences: what was asked, then what the speaker said." },
      why_asked: { type: "string", description: "One sentence: what the question put to the speaker." },
      why_met: { type: "string", description: "One sentence: whether the answer met it, and what it gave in its place." },
      why_smaller: { type: "string", description: "One sentence: what was made smaller and by what means, quoting three or more words exactly." },
      why_bigger: { type: "string", description: "One sentence: what was made bigger and how, quoting three or more words exactly, or that nothing was." },
      why_straight: { type: "string", description: "One sentence: how much was said straight, from the counts given." },
      one_line: { type: "string", description: "One sentence under 25 words." },
    },
    required: ["style_name", "what", "why_asked", "why_met", "why_smaller", "why_bigger", "why_straight", "one_line"],
  },
} as const;

export interface AssessLine { text: string; call: string; down_what?: string; over_what?: string; move?: string }

export function parseAssessLines(raw: unknown): AssessLine[] {
  if (!Array.isArray(raw)) return [];
  const s = (v: unknown, n: number) => (typeof v === "string" ? v.trim().slice(0, n) : "");
  return raw.slice(0, 200).filter((l) => l && typeof l === "object" && typeof (l as AssessLine).text === "string" && ["straight", "downplaying", "overplaying"].includes((l as AssessLine).call))
    .map((l) => { const a = l as AssessLine; return { text: s(a.text, 1000), call: a.call, down_what: s(a.down_what, 160), over_what: s(a.over_what, 160), move: s(a.move, 80) }; });
}

export function buildAssessmentRequest(model: string, brief: string, lines: AssessLine[], retryProblem: string | null) {
  const n = (c: string) => lines.filter((l) => l.call === c).length;
  const both = lines.filter((l) => l.call === "downplaying" && l.over_what).length;
  const body = lines.map((l, i) => {
    const r = l.call === "straight" ? "straight"
      : l.call === "downplaying" ? `downplaying${l.move ? ` (${l.move})` : ""}${l.down_what ? `: ${l.down_what}` : ""}${l.over_what ? `; also overplaying: ${l.over_what}` : ""}`
      : `overplaying${l.over_what ? `: ${l.over_what}` : ""}${l.move ? ` (${l.move})` : ""}`;
    return `${i + 1}. "${l.text}"\n   reading: ${r}`;
  }).join("\n");
  const note = retryProblem ? `\n\nYour last answer was refused: ${retryProblem}. Answer again and quote the sentences exactly in why.` : "";
  return {
    model,
    max_tokens: 1200,
    temperature: 0,
    system: ASSESSMENT_PROMPT,
    tools: [ASSESSMENT_TOOL],
    tool_choice: { type: "tool", name: ASSESSMENT_TOOL.name },
    messages: [{ role: "user", content: `What came before (another person's words, not established fact):\n${brief || "(nothing; a prepared statement)"}\n\nThe answer, ${lines.length} sentences. Counts: downplaying ${n("downplaying")}, straight ${n("straight")}, overplaying ${n("overplaying")}; ${both} of the downplaying sentences also overplay something.\n${body}${note}` }],
  };
}

const TRUTH_WORDS = /\b(lie|lies|lied|lying|false|falsely|untrue|misleading|mislead|misleads|dishonest)\b/i;

export const WHY_PARTS = ["why_asked", "why_met", "why_smaller", "why_bigger", "why_straight"] as const;

// Returns the problem, or null when the assessment may be shown.
export function assessmentProblem(input: unknown, texts: string[]): string | null {
  if (!input || typeof input !== "object") return "no output";
  const a = input as Record<string, unknown>;
  const PARTS = ["why_asked", "why_met", "why_smaller", "why_bigger", "why_straight"];
  for (const k of ["style_name", "what", "one_line", ...PARTS]) if (typeof a[k] !== "string" || (a[k] as string).trim() === "") return `missing ${k}`;
  const count = (t: string) => t.split(/(?<=[.?!])["\u201d]?\s+/).filter(Boolean).length;
  for (const k of PARTS) if (count(a[k] as string) > 2) return `${k} is longer than one sentence`;
  const why = PARTS.map((k) => (a[k] as string).trim()).join(" ");
  if (count(a.what as string) > 5) return "what is longer than five sentences; say it in three to five";
  if (!whyQuotesALine(why, texts)) return "why does not quote the answer";
  // Every phrase in quotation marks must be the speaker's exact words, or it is not shown.
  const norm = (t: string) => t.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, " ").replace(/\s+/g, " ").trim();
  const all = ` ${texts.map(norm).join(" | ")} `;
  for (const m of `${a.what} ${why} ${a.one_line}`.matchAll(/["\u201c]([^"\u201d]{3,})["\u201d]/g)) {
    if (!all.includes(norm(m[1]!))) return `a quoted phrase is not the speaker's exact words: "${m[1]!.slice(0, 60)}"`;
  }
  if (TRUTH_WORDS.test(`${a.what} ${why} ${a.one_line}`)) return "rules on truth";
  if (/—/.test(`${a.what} ${why} ${a.one_line} ${a.style_name}`)) return "em dash";
  return null;
}
