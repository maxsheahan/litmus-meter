# Measurement philosophy

1. **The model classifies; code decides.** The model returns labels with verbatim words. Code verifies every quote against the
   transcript (`analyze.Ctx.span`), decides display times, counts, denominators and the strongest finding. A label whose words
   are not in the transcript is downgraded or rejected and logged in `rejected` (Landry: 0 rejected).
2. **Verbatim or nothing.** Every highlight, fallacy and claim points at words the speaker said.
3. **No future leakage in live fields.** A live reading appears only after the words it rests on have been heard (temporal-schema.md). The one exception is the host's rating of the question being asked, shown from the moment she starts asking it (dashboard-spec.md), decided by Max 12-16; it is about the question in progress only.
4. **Every count has a population.** "0 of 11 challenged" names what the 11 are and the rule that admitted them.
5. **Independent instruments.** Intensity (p/H), emphasis direction, appeals, fallacies, answer responsiveness and evidence
   are separate fields with separate inputs. Emphasis never encodes whether the question was answered.
6. **Symmetry.** Each call must survive a swap test: same words from the other party, same call.
7. **Indicators are candidates.** Lexicon hits (absolutes, superlatives, minimizers...) are hints passed to the model, never verdicts.
8. **The whole segment, not only our cut.** Analysis runs on the full source; the clip shows where our edit cut something the
   analysis relies on (the Landry "ducked" finding: his reaction was in the cut).
9. **Machine analysis is labelled as such** until a person adjudicates it.
