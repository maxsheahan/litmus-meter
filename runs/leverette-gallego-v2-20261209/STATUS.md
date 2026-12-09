# Leverette-Gallego v2 (New Stack Rebuild)

**Status: STOPPED AT STILLS GATE**

Rebuilt from leverette-gallego-20261209 onto template-meter63. Same 3 template-level stills failures as Carter.

## Stills gate failures (template-level)

- **Item 7**: Badge cycling between 11 claims
- **Item 9**: Needle jitter without settle (non-SEGS Short)
- **Item 17**: "Reasoning", "Played it down", and long org name ("Nat'l Congress of American Indians") overflow safe box

## Scoring

- 11 claims: 1 downplaying (selective_answer), 10 straight, 0 overplaying
- Heat 1.1 Proportionate
- Duck reading: not yet run (stopped at stills gate)

## Re-run 2026-12-09 on the fixed template (main PR #10, commit 957c202)

**Status: STILL STOPPED AT STILLS GATE.** No render, no upload, no ElevenLabs spend.

`check_short.py --stills` on template-meter63.html (from main, fixes for 7/9/17): exit 1, **STILLS FAIL (1 FAIL, 16 NOT-MEASURED)**. Report: `stills-rerun/check-spec-v1-stills.md`.

- Item 7 (badge cycling): no longer fails.
- Item 9 (needle settle): no longer fails.
- **Item 17 FAIL**: `'Nat'l Congress of American Indians' outside the safe box: (369,776)-(919,802), 12.00-126.50 s` (31 px past x=888).

Content flag: that org label sits on Mitchell Leverette's lines (`who`), but the plan brief names him as BLM Eastern States State Director for the Department of the Interior. The label looks wrong as well as too long; check it before the next build.

Template not edited (per the run's instruction).

### Duck reading (run here for the first time)

`duck-read.mjs` expects plan lines as `{id, text}`; the v1 plan has plain strings (a first pass returned 0 readings silently). With ids added (`duck-out/video-plan-ids.json`, `gallego-1..12`): **7 of 12 lines Ducked** (gallego-5 to -10 direct, gallego-11 carried from -10; none voided). The spec's `answer_row` is `{ducked: 0}`, so the spec needs rebuilding with the duck merge before any render.

## Re-run 2 on template-meter64 (2026-12-09, yosemite branch 94d5030/b14aab2)

**Status: STOPPED AT STILLS GATE, item 9.** No render, no upload, no ElevenLabs spend.

`check_short.py --stills --template template-meter64.html`: exit 1, **1 FAIL**:
- **Item 9**: `largest needle step inside a clip 90.0 deg at 28.467 (max 20)`. Cause in the template: v64 computes the needle as sum(call x p) / live.length (main's meter63 divides by all heads). When the first scored claim is the played-down one and it is the only live claim, the needle goes to full swing in one frame. No spec content avoids it without changing the call; the template was not edited.

`spec_diff`: exit 0 (every v63/v64 field listed in `deviations`).

What changed in the spec (all in `spec-v1.json`):
- Template `template-meter64.html`. Fonts: Archivo and JetBrains Mono were missing from setup.sh's install, so every earlier stills run measured fallback fonts; installed `@fontsource-variable/archivo@5.3.0` (linked as @fontsource/archivo) and `@fontsource/jetbrains-mono@5.3.0`.
- Duck merge: 7 of 11 claims ducked (`answer_row`, card answers). On screen, v64 stacks every claim's chips in one clip and the 828 px row holds about one pair, so claim 1 keeps its call and claim 4 (the first duck) shows "Ducked the question"; the rest carry `badge: false` and keep their calls in the graph, count and card.
- Name line "Mitchell Leverette Interior Department" (was "Nat'l Congress of American Indians", wrong; "BLM" fails items 42/48 as initials). Opening card attribution "Mitchell Leverette, Interior Dept. · Senate Energy, Dec. 9" (the longer form wrapped into the turn line).
- `voice.end` back to 125.07 (was 128.0, past Gallego's next question at 125.15).
- package.json title "Interior official on a border bill: ..."; social_text passes.

Tried and dropped: one clip per claim with `call_at` (fails items 5 and 9 on Carter's run: calls land before the last word, the needle re-centers each clip).
