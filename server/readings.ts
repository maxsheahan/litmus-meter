// Two readings per line (2026-11-21; wired into the page 2026-11-30 on Max's "Yes, wire it in", where only SHRINKS feeds the meter). The dial (rubric.ts) is left
// untouched; this is a separate call that reports two independent things about one line: what it makes smaller
// and what it makes larger. Max, 2026-11-21, on lines that do both at once: "I feel like the meter needs nuance
// to capture all of these things." The definitions repeat the accepted dial's (v5), so a reading means what the
// dial's word means.
export const READINGS_PROMPT = `You read one line of a public figure's speech and report two separate things about it. You are given what came before (a question or a charge in another person's words, when there is one), the speaker's previous lines, and the line. Judge from the words alone, never from whether a claim is true. Judge THIS line, not the whole answer.

SHRINKS. Does this line make smaller a specific failure, harm or loss on the speaker's own side, or a specific charge about the speaker's own conduct, friends or side? Both must hold: that failure or charge is in what you were given, AND this line itself offers reassurance, a favorable fact, praise, an excuse, shared blame, a refusal to answer, or a change of subject about that very thing. A general question about the future, a plan or the economy is not a charge. Not fully answering a question is not, by itself, shrinking. Hitting back is not shrinking: attacking the person who made the charge, complaining of being attacked, or disputing the charge with a counter-charge does not count unless the line also does one of the things above.

INFLATES. Does this line make something larger than the line supports? It needs a marker you can point to in the line: an absolute or superlative ("everything", "never", "the worst", "not one"), a catastrophe or a threat to the country, an epithet, a claimed hidden motive, a verdict in place of a fact, drama words about the moment ("shocking", "mark my words"), attacking the person who made a charge or casting oneself as the one attacked ("you came after me"), raising a bigger danger or a bigger role to justify oneself ("I deal with terrorist threats"), or a boast (a verdict or sweeping claim about the speaker's own side's effort, scale or quality: "a great success", "the whole of government went to work"). Decide this on its own, whatever you decided about shrinking.

The two are independent. A line can do both: a boast given in answer to a criticism inflates the speaker's own record and shrinks the criticism. Most lines do neither. All of these do neither:
- A criticism or charge made in plain or firm words, with specifics. Making a charge is not inflating.
- A plain statement of fact, a number, or the speaker's own role or duty.
- A plan, a promise, an intent, a belief, confidence, a statement of values, or biography.
- Filler, a transition, a short aside or a broken piece, unless it plainly continues a shrinking or inflating thought in the previous lines, in which case it takes that reading.
When in doubt, no.

When a reading is yes, name its target in a few plain words: the thing made smaller ("the death toll he was asked about") or the thing made larger ("his own response"). When it is no, write none. Never say whether anything is true.`;

export const READINGS_TOOL = {
  name: "report_readings",
  description: "Report what the line makes smaller and what it makes larger.",
  input_schema: {
    type: "object",
    properties: {
      shrinks: { type: "boolean" },
      shrinks_what: { type: "string", description: "The thing made smaller, in a few plain words. none when shrinks is false." },
      inflates: { type: "boolean" },
      inflates_what: { type: "string", description: "The thing made larger, in a few plain words. none when inflates is false." },
    },
    required: ["shrinks", "shrinks_what", "inflates", "inflates_what"],
  },
} as const;

export function buildReadingsRequest(model: string, sentence: string, context: string[], brief: string) {
  const head = brief ? `What came before (another person's words, not established fact):\n${brief}\n\n` : "";
  const ctx = context.length ? `The speaker's previous lines:\n${context.map((c) => `- ${c}`).join("\n")}\n\n` : "";
  return {
    model,
    max_tokens: 200,
    temperature: 0,
    // The cache marker only takes effect once the prompt passes the model's minimum cacheable length.
    system: [{ type: "text", text: READINGS_PROMPT, cache_control: { type: "ephemeral" } }],
    tools: [READINGS_TOOL],
    tool_choice: { type: "tool", name: READINGS_TOOL.name },
    messages: [{ role: "user", content: `${head}${ctx}Line to read:\n${sentence}` }],
  };
}

export interface Readings { shrinks: boolean; shrinks_what: string; inflates: boolean; inflates_what: string }

export function parseReadings(input: unknown): Readings | null {
  if (!input || typeof input !== "object") return null;
  const r = input as Record<string, unknown>;
  if (typeof r.shrinks !== "boolean" || typeof r.inflates !== "boolean") return null;
  const what = (on: boolean, v: unknown) => (on && typeof v === "string" && v.trim() !== "" && v.trim().toLowerCase() !== "none" ? v.replace(/\s*—\s*/g, ", ").trim().slice(0, 120) : "");
  return { shrinks: r.shrinks, shrinks_what: what(r.shrinks, r.shrinks_what), inflates: r.inflates, inflates_what: what(r.inflates, r.inflates_what) };
}
