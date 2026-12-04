// Second look for the dial (candidate, 2026-11-21). The first pass (rubric.ts) is left untouched; this narrow
// yes-or-no check runs only on lines it did not call downplaying, when the questioner's words are known.
// A yes moves the line to downplaying. Max's rulings of 2026-11-21: praise of the very thing criticized, given in
// answer to the criticism, is downplaying; so is a flat refusal to answer; so is "both sides" for one party's act.
export const REVIEW_PROMPT = `You check one line of a public figure's answer. You are given what the questioner said, the speaker's previous lines, and one line to check.

Decide ONE thing. Is there a specific criticism or charge about the speaker's own conduct, friends or side in what the questioner said, AND does THIS line make that criticism smaller in one of exactly these three ways?

- praises_the_criticized_thing: the criticism is about something the SPEAKER or the speaker's own side did, and this line is itself a word of praise or a claim of success about that same thing. Asked whether his friendship with a hostile leader is good for the country: "I have fantastic relationships with him." Asked why the death toll is so high: "our response saved hundreds of thousands of lives." It must be praise, not a plain fact, not a quote of someone else, not a remark about being present. If the criticism in the question is aimed at an opponent's record, nothing the speaker says about his own record counts.
- refuses: the line says in so many words that the speaker cannot or will not answer the question put: "I can't speak to that", "I can't speak to America", "I'm not going to get into that", "no comment". Turning to another subject, answering briefly, or answering another question first is NOT refusing.
- spreads_blame: the questioner laid a harm on one named party, and this line says in so many words that it is two-sided or shared: "on both sides", "everybody does it", "they both". Blaming an opponent, naming a cause, or criticizing someone else is NOT this.

Answer shrinks=false for everything else: set-up, plain facts, a story, a list of who was called, a counter-charge or insult aimed at opponents, a boast about some other thing, a plan, an admission, a direct answer, a short or partial answer. A line that only continues an earlier line does not count unless it does one of the three things itself. When unsure, false.`;

export const REVIEW_TOOL = {
  name: "report_review",
  description: "Report whether the line shrinks the criticism.",
  input_schema: {
    type: "object",
    properties: {
      criticism: { type: "string", description: "The criticism of the speaker's own conduct or side in the questioner's words, in a few words. none if there is none." },
      how: { type: "string", enum: ["praises_the_criticized_thing", "refuses", "spreads_blame", "none"] },
      shrinks: { type: "boolean" },
    },
    required: ["criticism", "how", "shrinks"],
  },
} as const;

export function buildReviewRequest(model: string, sentence: string, context: string[], brief: string) {
  const ctx = context.length ? `The speaker's previous lines:\n${context.map((c) => `- ${c}`).join("\n")}\n\n` : "";
  return {
    model,
    max_tokens: 200,
    temperature: 0,
    system: REVIEW_PROMPT,
    tools: [REVIEW_TOOL],
    tool_choice: { type: "tool", name: REVIEW_TOOL.name },
    messages: [{ role: "user", content: `What the questioner said:\n${brief}\n\n${ctx}Line to check:\n${sentence}` }],
  };
}
