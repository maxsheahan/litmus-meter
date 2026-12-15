# Validation

`cd pipeline/analysis && python3 -m unittest discover -s tests` : 24 tests, no model or network (cached answers).
Covers band parity with rubric.ts, display map, lexicon overlap, verbatim rejection, segmentation, rebuild determinism,
denominators, no-leak checks for questions / answers / p/H / open questions, the one-line-late regression, cut flags,
independence of emphasis from answering, closed fallacy states, attributed premises.

**Blind audit (2026-12-15).** A separate agent got only the transcript and the rubric. Record:
`fixtures/landry-smith-20261214/audit/blind-2026-12-15.json`.

| Item | Engine | Blind |
|---|---|---|
| Exchanges | 5 (yes/no confirmation counted) | 4 (confirmation folded into set-up) |
| Reaction question | answered | answered |
| Historical context | partial | partial |
| Texas question | partial | indirectly answered |
| Rabbi question | partial (premise rejected first) | challenged premise, parental point unaddressed |
| Eligible claims challenged | 0 of 11 | 0 of 12 |
| Fallacies | 0 identified, 6 possible of 11 | 0 identified, 5 possible of 11 |
| Criminal-code line | possible false dichotomy | possible false dilemma |
| Rabbi paraphrase | adds terms beyond quote | adds "unfairly and unconstitutionally" |

No disagreement changes a headline finding. Differences come from method gaps, listed in rubric-v1.1-pending.md.
