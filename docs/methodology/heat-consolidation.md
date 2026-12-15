# Heat consolidation

**Audit finding.** The "HEAT" number in the Shorts templates is the meter's 1-5 rubric score for a line: the same number as
p/H under another name. There is no acoustic analysis anywhere in the repo (`rms.py`, `levels.py` are mix/QA level tools).
A different number, the report card's `report.heat`, is the verdict.ts composite and is NOT a line score.

**Decision implemented.** One intensity instrument, LITMUS p/H. Heat is removed as a visible instrument in template-dash2.
The stored score is unchanged, so nothing is re-scored and all history stays comparable.

**Migration, not deletion.**
- New specs (`litmus.dash-spec/1`) carry `ph` readings.
- Old specs keep their `heat` field; `ph.from_legacy_heat()` and `legacy.meter_scores()` read them.
- Every current consumer of `heat` (dependency-map.md) keeps working because nothing in the old pipeline changed.
- Acoustic metadata, if ever added, goes in its own field (`acoustic`), never into p/H.

**Rollback.** Use the old template; specs and scores are untouched.
