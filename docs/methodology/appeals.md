# LEANED ON (appeals)

States: reasoning, emotion, trust, mixed, none, insufficient_context. Each with a 2-4 word neutral descriptor.

**Dominance rule** (code, cumulative over the answer so far): weight each unit's appeal by confidence (high 1.0, medium 0.7,
low 0.4; a mixed unit spreads its weight over three). If one appeal has >= 60% of the weight it is shown with its latest
descriptor; otherwise MIXED with every appeal >= 25%.

Display comparison: the default shows the dominant headline. `spec.appeal_style = "three"` adds three indicator chips
(Reason / Emotion / Trust) lit by the same rule. Recommendation: headline only on Shorts (fewer things to read), chips on long form.
