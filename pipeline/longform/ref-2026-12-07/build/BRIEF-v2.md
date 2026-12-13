# BRIEF v2: weekly long-form, render cycle 1 (supersedes BRIEF-v1 where they differ)

Written by the lead, session df2e0780, 2026-12-07. Everything in BRIEF-v1 still holds except what this file changes.

1. LOOK: Max picked "Use this look (Recommended)" on template-wide04 (full-frame footage, 191 px band at y 889-1080, call box and chips top-right, caption above the band). Renderer: build/tools/render23w3.mjs (the layout builder's; its full-render path was proven only on a 1 s synthetic test, so run its --stills path and a one-segment test before the render). Copy to a versioned name before any change.
2. Allowed fixes, no further word needed (Max approved them with the look): on No. 1 the header moves off Trump's face (the layout builder tagged the page with the segment number for this; keep it); on No. 5 the longest note moves or wraps so it does not cover his hair. Also check No. 1's text box over the man to the right of Trump: if it covers a face, move it; say where in STATUS. Band labels 24 px from the bottom edge: leave as is unless a gate fails on it.
3. No. 2: Max picked "Keep Played it down (Recommended)" (RULINGS): key call Played it down, count shown, no Ducked chip or gray gauge; the duck reading stays in the spec as provenance only.
4. End slate: 20 s after the report card for YouTube's end-screen elements (a video tile left of center, a subscribe circle right of center); the tagline and litmustimes.com placed clear of them; the report card is not under it.
5. Narration: vo-v1/12.wav stays (Max listened: "Sounds fine, keep it"). 12b/12c unused.
6. The paired Short is 43KQipUa_Cc.
7. STILL STOP BEFORE THE RENDER. The render go is not given yet; it comes as BRIEF-v3.md after Max sees your gates verdict and stills of the real content.
8. Plugin paths: litmus-video 0.1.12 is being installed by another session; the 0.1.11 cache path disappears. Read skills from the vault sources ("~/Second Brain V2/Skills/litmus-short/", "short-check/", "short-audit/") and use only your copies in build/tools/. Nothing may import from ~/.claude/plugins/cache/.
9. Item 18 (Max, 2026-12-07 ~16:56): "Enlarge to 32 px (Recommended)": the band's speaker-name label over the heat bar and CALM / HOT go to at least 32 px drawn; only those labels change; keep them in the band's existing row so the picture loses as little as possible (say how many px in STATUS). No exception to item 18.
10. Item 18, widened (Max, 2026-12-07 ~17:00, after the builder found ALL band text drawn at 27.2 px): "Enlarge all to 33 px (Recommended)". Every text run in the band at >= 33 px drawn (scale the band ~0.735 -> ~0.89, about 231 px tall); keep the caption panel and text box clear of it; checker G8 reads every band run at drawn size. Item 9 superseded by this. No exception to item 18.
