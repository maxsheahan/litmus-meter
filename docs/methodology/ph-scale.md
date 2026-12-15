# LITMUS p/H (Practical to Hyperbolic)

- **Stored scale:** 1.0 to 5.0, one decimal, scored by the meter rubric (`server/rubric.ts`). All history is on this scale.
- **Display scale:** 0 to 14, midpoint 7: `display = (raw - 1) * 3.5`. Invertible (`ph.to_display`, `ph.from_display`).
- **Bands** (cut points equal to rubric.ts, tested): <1.5 Calm, <2.5 Grounded, <3.5 Mixed Signals, <4.5 Running Hot, else Hyperbolic.
- **Endpoints on the strip:** PRACTICAL and HYPERBOLIC.
- **On screen:** a marker position and a band word. Never a decimal (repeatability does not support one).
- **Unit of reading:** one guest unit (statement). The meter's line score is canonical where it exists; the exchange
  analysis gives a second reading, and a gap over 1.0 is flagged for review.
- **Held readings:** while the guest is partway through a later line, the previous line's reading is dimmed and labelled
  "Last line" (regression: 12-14 Sunday roundup, where a reading showed one line late).

Naming (settled 12-15): the strip's ends read PRACTICAL and HYPERBOLIC in small type (it is the LITMUS p/H scale); the reading is one band word under the marker, in the site's names (litmus-private phBand.ts): Calm, Grounded, Mixed Signals, Running Hot, Hyperbolic. The meter's server/rubric.ts still labels the low band "Proportionate"; cut points are identical (tested).
