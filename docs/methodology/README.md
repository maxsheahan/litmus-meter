# LITMUS measurement methodology (dashboard v2 and interviewer analysis)

Status: built 2026-12-15 on branch `claude/project-thread-1a2mkm`. Not wired to any scheduled recipe. The current Shorts
(template-meter66/67, `producer.md`) are unchanged.

What the system answers, in order:
1. How did the speaker communicate? (p/H, emphasis, appeals)
2. Does the argument hold up? (fallacy verification, evidence)
3. Did the journalism hold up? (question analysis, follow-through, claim accountability)

| Doc | What it covers |
|---|---|
| [measurement-philosophy.md](measurement-philosophy.md) | Principles: verbatim, no future leakage, populations, symmetry |
| [ph-scale.md](ph-scale.md) | The one intensity instrument: LITMUS p/H |
| [heat-consolidation.md](heat-consolidation.md) | Heat audit, why it is the same score, migration, rollback |
| [emphasis.md](emphasis.md) | Downplay/Overplay needle |
| [appeals.md](appeals.md) | LEANED ON (reasoning, emotion, trust) and the dominance rule |
| [fallacies.md](fallacies.md) | 8-step verification, six states, display rules |
| [responsiveness.md](responsiveness.md) | ANSWER SO FAR |
| [evidence.md](evidence.md) | Claim-level evidence |
| [interviewer-analysis.md](interviewer-analysis.md) | Questions, framing, follow-through, ledger, missed opportunities, fairness |
| [temporal-schema.md](temporal-schema.md) | Conversation model, display times, cuts |
| [dashboard-spec.md](dashboard-spec.md) | Layout at 1080x1920, two panes, motion |
| [safe-areas.md](safe-areas.md) | Platform overlay zones, QA tool |
| [rendering-sync.md](rendering-sync.md) | How a state reaches a frame |
| [validation.md](validation.md) | Tests, blind audit, results |
| [limitations.md](limitations.md) | What this cannot do |
| [adoption-rollback.md](adoption-rollback.md) | How to switch on, how to switch off |
| [dependency-map.md](dependency-map.md) | Who reads `heat` today |
| [cost.md](cost.md) | Model calls and cost per interview |
| [rubric-v1.1-pending.md](rubric-v1.1-pending.md) | Method gaps found by the blind audit |

Code: `pipeline/analysis/` (README there). Template: `scripts/shorts/template-dash2.html`. Layout QA: `scripts/shorts/dash-qa.mjs`.
