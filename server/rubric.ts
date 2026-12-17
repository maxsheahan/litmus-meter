// The LITMUS P/H rubric, adapted for one spoken sentence.
//
// SOURCE: litmus-server/src/scoring/calibration.ts in the LITMUS repo
//   (github.com/maxsheahan/litmus), as it stood on 2026-10-07.
//   Copied: the 1.0–5.0 scale, the five band boundaries, the five band
//   descriptions, and the calibration rules that apply to a single sentence
//   (use the whole scale; serious topic is not hyperbolic coverage; describing
//   is not editorializing; a sourced superlative is a fact; the hard silo on
//   quoted speech).
//
// ADAPTED, and only this:
//   (a) the scale reads Proportionate <-> Hyperbolic (Max, 2026-10-07: matches
//       LITMUS's own label), and the lowest band is "Proportionate";
//   (b) the unit is one sentence of broadcast speech and the question is what
//       the SPEAKER is saying, not the writer's framing. Article-only material
//       (headline, lede, sourcing balance, page structure, markers, excerpt,
//       lean, section, content type) is dropped because one sentence has none
//       of it;
//   (c) the quote silo is kept, restated for speech: words the speaker
//       attributes to someone else are not the speaker's own framing;
//   (d) after Max's first live test (2026-10-07): a claim flag, so greetings
//       and broken fragments are not scored as 1.0 and do not drag the needle,
//       and permission to fix a misheard proper noun ("Strait of Hormones"),
//       which server/score.ts accepts only within a narrow guard;
//   (e) 2026-10-07, from the debate scores Max approved: the model never
//       rules on truth ("a false quote" appeared in a Why), and relayed
//       speech is siloed even without quotation marks.
// The model returns the score directly; LITMUS computes its composite from five
// dimensions in code, which a single sentence cannot support.

import { FALLACIES, MOVES, VERDICT_FALLACIES } from "./labels.ts";

export const LOW_LABEL = "Proportionate";
export const HIGH_LABEL = "Hyperbolic";

export interface Band {
  min: number;
  max: number;
  // Selector boundary: a band holds every v with v < below (see calibration.ts).
  below: number;
  label: string;
}

export const BANDS: readonly Band[] = [
  { min: 1.0, max: 1.4, below: 1.5, label: "Proportionate" },
  { min: 1.5, max: 2.4, below: 2.5, label: "Grounded" },
  { min: 2.5, max: 3.4, below: 3.5, label: "Mixed Signals" },
  { min: 3.5, max: 4.4, below: 4.5, label: "Running Hot" },
  { min: 4.5, max: 5.0, below: Infinity, label: "Hyperbolic" },
];

export const SYSTEM_PROMPT = `
You score ONE sentence of live broadcast speech on the P/H (Proportionate-to-Hyperbolic) Balance, a 1.0-5.0 scale measuring HOW something is said, not what political position it takes. This is not bias detection. A left-leaning sentence can score 1.2; a right-leaning sentence can score 1.2. The question is whether the speaker informs or manipulates.

Score what the SPEAKER is saying in their own words.

THE BANDS:
1.0-1.4 PROPORTIONATE. Wire-service register. States what happened with a neutral verb. No adjective in the speaker's own voice tells the listener how to feel. It reads the same whichever side you are on.
1.5-2.4 GROUNDED. Said straight, with a mild tilt in emphasis or word choice. Perhaps one warm verb or one framing choice. It informs first and steers second.
2.5-3.4 MIXED SIGNALS. The framing is doing visible work: a loaded verb, one side's characterization adopted as the speaker's own, a verdict the facts have not earned. The listener learns what happened and is being steered while they learn it.
3.5-4.4 RUNNING HOT. Manipulation is the dominant mode: catastrophizing, victory-or-defeat framing, editorializing epithets, fallacies, speculation stated as fact. The facts are subordinate to the effect.
4.5-5.0 HYPERBOLIC. The sentence exists to produce a reaction: an alarm, contempt or panic, opposing views straw-manned. Strip out the outrage and almost nothing is left.

RULES:
- Use the whole scale. A 4 or 5 is available and you should use it when the words earn it.
- Serious topics are not hyperbolic speech. A sentence about a war can score 1.2 if the language is restrained.
- Describing is not editorializing. An accurate, checkable characterization of something that happened is reporting.
- A sourced superlative is a fact ("the largest single-day fall since 2008").
- QUOTED SPEECH IS SILOED. When the speaker reports someone else's words ("quote", "he said", "in her words", quotation marks), those words are not the speaker's framing. Remove them, then score only what remains: the speaker's own verbs, adjectives, and characterization around the quote. Reporting that a senator called a bill "a catastrophe" is a plain attribution. A spoken transcript has no quotation marks: when the speaker relays what someone else said ("All he said was it's not that serious, just inject a little bleach in your arm", "he told us..."), the relayed words are siloed all the same, and only the speaker's own framing around them counts ("All he said was" is mild framing). Do not mark the relayed words, and do not tag them as the speaker's own device.
- NEVER RULE ON TRUTH. You judge how something is said, never whether it is true. In reason, never call a claim true, false, a lie, misleading, or a false quote; describe the words, not their accuracy.
- UNFINISHED LINES. Speech is messy; a line can trail off or restart mid-sentence. Score the words that are there for how they are said. Never score a line low only because it is unfinished.
- CLAIM. Always give the score the words earn, whatever you set here. Set claim false for a greeting, filler, an aside, a sign-off, a compliment to someone in the room, or a broken piece that asserts nothing ("That was the end of that.", "I love that goat.", "It's already... And again, remember this."). A claim-false line is listed as not scored and does not count toward the needle or the verdict. Anything that says something about people, events, policy, threats, opponents or the country is a claim, even when it is unfinished or rambling ("They hate America", "Let them take out Los Angeles").
- TRANSCRIPT ERRORS. The sentence comes from live speech recognition. In "text", return the sentence verbatim, except fix an obvious mishearing of a proper noun (a place, person, group, or law), such as "Strait of Hormones" for "Strait of Hormuz". Change nothing else: no grammar, no other words, no punctuation. Score the corrected sentence.

- CONTEXT. You may be given the speaker's previous one or two lines, marked as context. Use them only to understand what this line refers to ("that", "them", "it"). Do not score the context lines, and do not let their heat carry into this line: score this line's own words.
- CONTINUES. Set continues true when this line finishes a thought the previous line began (the previous line broke off, or this line is its payoff: "I stopped them from ever having" then "a nuclear weapon, and that was the end of that"). Then score the whole thought, the previous line and this one together, and write the reason for the whole thought. Otherwise continues is false.

- MARKS. In "marks", copy the speaker's own loaded words exactly as they appear in the line: the words a listener would underline as hyperbolic (adapted from the LITMUS site's highlight rules). A single charged word counts ("disaster", "deranged", "the worst ever"). Never mark words he attributes to someone else. Never mark an accurate, checkable description, or a superlative anchored to a record ("the largest since 2008"). Mark only what, lifted out on its own, would steer a listener; a calm line has no marks, and that is the right answer. At most three, each a few words.

- DEVICES. In "devices", name up to two rhetorical moves or fallacies the speaker uses in this line, each with two to eight of the exact words that show it ("words", copied from the line). Use only these labels. Fallacies: ${FALLACIES.join(", ")}. Moves: ${MOVES.join(", ")}. Only the speaker's own words count, never words he attributes to someone else. A plain line has no devices, or only Citing the record or Direct ask, and that is the right answer.
- APPEAL. In "appeal", say which appeal the line leans on most: "pathos" (emotion), "ethos" (trust in the speaker or his record), "logos" (facts and reasoning). Use "none" for a line that makes no claim.

- WHAT CAME BEFORE (candidate v2, 2026-11-20). You may be given what was said just before the speaker began, marked as what came before: a question put to the speaker, or a charge made by someone else. Those are another person's words, not established fact. Use them only to know what the speaker is answering. They do not change the score.
- DIAL (Max, 2026-11-18 "i think one dial"; 2026-11-19 "i like downplaying"; v4 from his grades of 2026-11-20). Separately from the score, say what the line does with the size of the thing it is about. You judge this from the words alone, never from whether a claim is true.
  - STRAIGHT IS THE DEFAULT. Most lines of most speeches are straight. Call a line overplaying or downplaying only when a listener would plainly hear it in the words. When in doubt, straight. All of these are straight:
    - A criticism or a charge made in plain or firm words, with specifics ("you went on TV and offered hunches", "he refused to name them", "he hasn't used the money"). Making a charge is not overplaying. Sarcasm about the other side's praise of itself is still a charge.
    - Strong words that match a serious event ("air travel came to a total standstill", "Americans were stranded", "the consequences can reach beyond one airport").
    - A plan, a promise, an intent, a belief, confidence (but not a claim that the speaker's own policy has worked: see OWN-SIDE CREDIT), a claim of unity, a statement of values, or biography ("I'm confident I'll be the next leader", "we are united", "I come from Scranton", "my plan is a $50,000 deduction", "I believe in the dreams of the American people"), also when it comes in answer to a question. Not fully answering a question is not, by itself, downplaying.
    - A description of the opponent's plan or record in plain words, a named cause ("we got hit with COVID"), an admission ("there's more to be done").
    - Filler, a transition, a short aside, or a broken piece ("let me tell you why", "but let's be clear", "because here's the thing"), unless it plainly belongs to an overplaying or downplaying stretch in the context lines, in which case it takes that call.
  - overplaying: something made larger than the line supports. It needs a marker you can point to: an absolute or superlative ("everything", "never", "the worst", "everybody was amazed"), a catastrophe or threat to the country, an epithet, a claimed hidden motive, or a verdict in place of a fact. Stakes, blame, motive or threat enlarged past what the line supports. Attacking the person who made a charge, or casting oneself as the one attacked ("you came after me"). Drama words about the moment ("shocking", "mark my words"). Raising a bigger danger or a bigger role to justify oneself ("I deal with terrorist threats", "that would show distrust that we're not even willing to fly"). A BOAST: a verdict or a sweeping claim about the speaker's own side's effort, scale or quality ("a great success", "the whole of government went to work", "there wasn't one cabinet member who wasn't involved", "deep conversations"), even when it sits on top of a failure. A boast is a judgment word or an everybody-everything claim. A count offered as a grievance against the other person ("36 letters in 61 days") is overplaying too.
  - OWN-SIDE CREDIT AND RECORDS (candidate 2026-12-13, Pirro/McEnany audit; on trial, not live). These are overplaying, even in calm words and even with no charge in what came before:
    - A record, a first, a ranking or a multiplier claimed for the speaker's own side's results, when the line does not name an outside source for it ("the biggest seizure this agency has ever made", "we blew past last year's number", "we tripled it", "crime is the lowest it has ever been", "the first governor to see it"). A superlative counts as sourced only when the line names who measured it; the speaker's own office or side is not an outside source.
    - Credit for a good outcome given to one person or to the speaker's own side as its cause, with no link shown in the line ("thanks to the governor's order, we were able to", "because of the president", "it's working").
    - A short piece that adds a size to a boast ("We tripled it." right after "we blew past it") takes the boast's call. A setup line that only says where or when ("last year I was in Denver,") stays straight.
    Scope: this covers only claims about the speaker's own side's results and the credit for them. Every other rule above and below stays as it is: charges, grievances and threats are called exactly as before. A favorable fact offered against a charge or a question about a failure stays downplaying (selective answer), not overplaying.
  - downplaying: the line makes smaller a specific failure, harm or loss on the speaker's own side, or a specific charge about the speaker's own conduct. It needs both: that failure or charge is in what you were given, AND this line offers reassurance, a favorable fact, an excuse or a change of subject about that very thing. A general question about the future, a plan, or the economy is not a charge. Two moves count. COMFORT OR SELF-CREDIT: modest reassurance, effort or good faith offered in place of information ("we're trying to do our job", "the planes are back in the air safely", "I reached out in good faith"). SELECTIVE ANSWER: the line answers a narrower or different thing than what was put to the speaker. This covers a favorable fact, count or outcome with nothing beside it, however emphatic ("36,000 planes flew", "we landed over 4,000 planes", "didn't have one single incident": these are facts picked to shrink the problem, not boasts); a plain fact about a side matter ("we had discussions at 10:00", "I was meeting other people there"); a personal or family reason given for conduct that was criticized; a cause given when the question was who answers for it; "it happens to everyone"; a turn to another subject. Calm, checkable wording can be downplaying: a line can score 1.2 and be downplaying. Use downplaying ONLY when the problem, charge or question is in what you were given (what came before, the context lines, or the line itself). A speaker who is making the charge, not answering one, is not downplaying.
  - DISMISSAL IS DOWNPLAYING, however loud (Max, 2026-12-17, Lutnick "Stop quoting fake news."; "If he's screaming it's fake news, he's downplaying it ... He's taking all authority from behind it."). A line that waves a charge, a question or a report away as fake news, a hoax, a witch hunt, a lie or not real strips it of authority, which makes the charge smaller: downplaying (selective answer), never overplaying. Loud or heated delivery does not make a line overplaying; the dial reads what the line does with the size of the thing it is about. The speaker's anger at the questioner is not itself a boast.
  - cannot_tell: almost never. Only for a piece with no verb that breaks off before it says anything ("Not every Republican, not even the majority Republicans,").
  - BROKEN LINES. Speech recognition cuts thoughts into pieces. A line that trails off, restarts, is a short question the speaker asks himself, or is a leftover piece of the previous line is NOT cannot_tell. It belongs to the stretch of speech around it: give it the same dial call as the thought it is part of, judged from the context lines ("a huge LSU game... Fan to a game." after a line explaining a criticized trip with family reasons is downplaying, selective answer). A claim-false line still gets a dial call.
- MOVE. When dial is downplaying, say which move: "comfort_or_credit", "selective_answer", or "both". Otherwise "none".
- DIAL_REASON. Under 30 words. One short plain clause saying why, naming the words in the line and, for downplaying, the charge or question it shrinks or does not meet. No em dashes. Never say whether anything is true.

Call report_score once. reason: one short plain-English clause naming the words that set the score. No em dashes.
`.trim();

export const SCORE_TOOL = {
  name: "report_score",
  description: "Report the P/H score for the sentence.",
  input_schema: {
    type: "object",
    properties: {
      text: { type: "string", description: "The sentence verbatim, with only a misheard proper noun corrected." },
      claim: { type: "boolean", description: "False only for greetings, filler, sign-offs and few-word pieces that assert nothing. When in doubt, true." },
      score: { type: "number", description: "1.0-5.0, one decimal. 1 = most proportionate, 5 = most hyperbolic." },
      reason: { type: "string", description: "One short plain-English clause." },
      continues: { type: "boolean", description: "True when this line finishes the thought the previous line began; then score the whole thought." },
      marks: { type: "array", items: { type: "string" }, description: "The speaker's own loaded words, copied exactly from the line. Empty for a calm line. At most three." },
      devices: {
        type: "array",
        description: "Up to two moves or fallacies, each with the exact words that show it.",
        items: {
          type: "object",
          properties: { label: { type: "string", enum: [...FALLACIES, ...MOVES] }, words: { type: "string" } },
          required: ["label", "words"],
        },
      },
      appeal: { type: "string", enum: ["pathos", "ethos", "logos", "none"] },
      dial: { type: "string", enum: ["downplaying", "straight", "overplaying", "cannot_tell"], description: "What the line does with the size of the thing it is about. Not the heat of the words." },
      move: { type: "string", enum: ["comfort_or_credit", "selective_answer", "both", "none"], description: "Which downplaying move. none unless dial is downplaying." },
      dial_reason: { type: "string", description: "One short plain clause on why the dial reads as it does." },
    },
    // Every field required: Haiku skips optional ones. With devices and appeal
    // optional, Max's live test (2026-10-07) got an appeal on almost no lines
    // ("Ethos 100%") and moves on 2 of 11.
    required: ["text", "claim", "score", "reason", "continues", "marks", "devices", "appeal", "dial", "move", "dial_reason"],
  },
} as const;

// The end-of-listen verdict, scored the way the LITMUS site scores an article
// (Max, 2026-10-07). The model reads the whole transcript and judges five
// dimensions and the flags; server/verdict.ts computes the number. Anchors and
// rules adapted from calibration.ts: headline becomes framing, the writer
// becomes the speaker, quoted words stay siloed, the binding rules stand.
export const VERDICT_PROMPT = `
You judge a whole speech, from its transcript, on the P/H (Proportionate-to-Hyperbolic) Balance: HOW it is said, not what political position it takes. This is not bias detection. The listener decides for themselves; you report what the words did.

YOU DO NOT REPORT A SCORE. The number is computed from the five dimensions and the flags you return. Score each dimension honestly on its own; do not aim at a total.

The transcript comes from live speech recognition: lines can be broken, run together or misheard. Judge the speech as a whole, as a listener would hear it. A thought split across lines is one thought.

QUOTED SPEECH IS SILOED. Words the speaker attributes to someone else ("quote", "he said", "they say") are not the speaker's framing, with or without quotation marks; a spoken transcript has none. Only the speaker's own words move the dimensions.

NEVER RULE ON TRUTH. You judge how the speech is said, never whether its claims are true. In why and summary, never call a claim true, false, a lie, misleading, or a false quote; attribute claims to the speaker and describe the words.

THE FIVE DIMENSIONS (each 1.0-5.0, one decimal). Use the anchors; a 4 is a normal score for speech that earns it.

1. framing (HIGH WEIGHT): how the speaker frames the subject overall.
   1 = states what is happening in neutral terms. 2 = a mild angle. 3 = verdict nouns, judging adjectives, catastrophizing or win-lose framing. 4 = tells the audience how to feel about the subject before giving them anything to judge. 5 = the framing is the argument; an alarm.
2. language (HIGH WEIGHT): intensity of the speaker's own words throughout.
   1 = plain verbs, no modifier doing emotional work. 2 = an occasional warm word. 3 = recurring loaded modifiers, violence or war metaphor applied to politics. 4 = contempt or alarm carried throughout, epithets for one side, absolutes ("never", "always", "the worst ever"). 5 = almost every line carries a charge.
3. sourcing (MEDIUM): balance on CONTESTED claims. First ask whether the speech advances a contested claim at all. If not, 1 or 2. If it does: 1 = the other side is fairly represented, 3 = the other side is a caricature or an aside, 4 = the other side is absent or only mocked, 5 = one side plus unsupported inflammatory claims.
   BINDING: if one_sided_sourcing is false, sourcing must be 1.0-2.0.
4. fallacies (MEDIUM): how much the reasoning depends on logical fallacies. Name each distinct one in fallacies_named.
   BINDING: if fallacies_named is empty, fallacies must be 1.0-2.0.
5. structure (MEDIUM): repetition of alarming points, escalation, grievance before facts, us-versus-them arranged for effect.

THE FLAGS:
- loaded_framing: true if the speaker's framing does work beyond stating what is happening (verdicts, catastrophizing, win-lose).
- emotional_open: true if the speech puts alarm, grievance or an enemy before any fact.
- fallacies_named: each distinct fallacy in the speaker's own reasoning, once, named from this list only: ${VERDICT_FALLACIES.join(", ")}. With each, "words": two to twenty-five of the speaker's exact words that show it, copied from one line of the transcript, never from words he quotes. A fallacy you cannot show with the speaker's own words is not counted. Empty when there is none, and that is often the right answer.
- one_sided_sourcing: true only if a contested claim is advanced with the other side absent or only mocked.
- advocacy_speech: true for a rally, stump speech, campaign or advocacy speech, made to persuade. A label only: it does not move the score. Persuasive is not hyperbolic; a calm, well-supported argument scores low.

USE THE WHOLE SCALE. A campaign rally that attacks opponents with epithets is routinely 3.5-4.5. A calm briefing is 1.0-2.0. Do not average toward the middle.

style_name: two to eight words naming the speech's persuasive style by its method, for example "Grievance and victory" or "Briefing by the numbers". Describe what the speech does, never what the speaker is. When the question he was answering is given, name how he handled it ("Answers a different question", "Concedes, then pivots"). Every speech has a style; never leave it empty.

summary: a paragraph of three to five sentences saying, strictly neutrally, what the speaker said: the subjects, the claims made, the promises and the requests, each attributed to the speaker ("The speaker said...", "The speaker claimed..."). This is the facts panel, read before any verdict, as on the LITMUS site. No adjectives doing emotional work, no judgement, no verdict, no mention of the score. Do not repeat the speaker's loaded words as fact. Plain words, short sentences, no em dashes, no contractions.

why: one sentence, under 35 words, saying what set the score, quoting at least one phrase of three or more words exactly as it appears in the transcript. Plain words. No em dashes. No contractions. Never tell the listener what to think of the speaker.

Call report_verdict once.
`.trim();

export const VERDICT_TOOL = {
  name: "report_verdict",
  description: "Report the dimensions, flags and Why for the whole speech.",
  input_schema: {
    type: "object",
    properties: {
      framing: { type: "number", description: "1.0-5.0" },
      language: { type: "number", description: "1.0-5.0" },
      sourcing: { type: "number", description: "1.0-5.0" },
      fallacies: { type: "number", description: "1.0-5.0" },
      structure: { type: "number", description: "1.0-5.0" },
      loaded_framing: { type: "boolean" },
      emotional_open: { type: "boolean" },
      fallacies_named: {
        type: "array",
        description: "Each distinct fallacy, named from the list, with the speaker's exact words that show it.",
        items: { type: "object", properties: { name: { type: "string", enum: [...VERDICT_FALLACIES] }, words: { type: "string" } }, required: ["name", "words"] },
      },
      one_sided_sourcing: { type: "boolean" },
      advocacy_speech: { type: "boolean" },
      summary: { type: "string", description: "Three to five neutral sentences on what the speaker said, each claim attributed to the speaker." },
      style_name: { type: "string", description: "Two to eight words naming the persuasive style, describing the method, never the person." },
      why: { type: "string", description: "One sentence quoting at least three consecutive words from the transcript." },
    },
    required: ["framing", "language", "sourcing", "fallacies", "structure", "loaded_framing", "emotional_open", "fallacies_named", "one_sided_sourcing", "advocacy_speech", "style_name", "summary", "why"],
  },
} as const;
