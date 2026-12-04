# Producer run banks-huang-20261204: REPORT

- **Mode:** FULL. **Pitch:** maxsheahan/litmus-meter#4 (Scout). **Private video:** `lcpCcBF9L9U` (https://youtube.com/shorts/lcpCcBF9L9U), privacy `private`, thumbnail = opening card (set).
- **Source:** U.S. Senate ISVP, https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking120326 (format 712), plus the Senate's own captions (`transcripts/subs.eng.vtt`).
- **Window (hearing seconds, measured, 5 ms RMS):** in 9703.99 (−63 dB gap before Banks's "Mr." at 9704.05); out = Huang's "…build that site there" (decays by 9758.835; Banks's "Not a secret…" starts 9758.96). Footage 54.96 s; Short 85.33 s.
- **One thread: the Mellanox question, and Huang's complete first answer.** I did not take the pitch's suggested end of ~9770. Banks's follow-up ("…that's how you assess it?") gets "That's the way they describe it.", and then a soft fragment that Banks talks over (pitch-separated: Huang's level drops, Banks's F0 jumps to 150–186 Hz at 9770.86). Three machine readings of that fragment disagree: "I don't think it's true" (small.en, p=0.19 on "true"), "I don't think it's the way we describe it" (medium.en), and nothing at all (second small.en pass and the CART captions). Cutting after "describe it" could silently drop a denial. Ending at the first answer is a whole question with its whole answer. The CNBC/Iran thread is not used.
- **Trap 2 honored:** that the general counsel "revealed" the agreement "yesterday" appears only inside Banks's quoted question and in a description line saying it is Banks's statement and this Short does not verify it. The narration, the cards and the "made smaller" text say "the charge". **Trap 3:** every "Mr. Wong" was corrected to Huang.

## Result
- **Count:** 6 of 6 claims played it down (strict three-run rule; 5 unanimous, line 4's readings split 2–1 but the dial said downplaying in all 3 runs). **Heat:** 1.5 Grounded (verdict runs 1.4 / 1.5 / 1.6, median kept). **Style:** "Relabels the term, then explains context". Moves: Selective answer ×4. Hottest line 1.8: "It wasn't a secret, it's a non-public agreement." Made bigger (2 of 3 readings): "the quality of NVIDIA's Israel engineers" on the 7,000-employees line.
- **Attack-only lines counted as made smaller:** none (Huang never points at another party).
- **Narration (vo-v2/lines.md, voiced once):** Jensen Huang relabeled the term, then explained context. / Six claims. All six played it down. / Made smaller: the charge of a secret deal with the Chinese Communist Party. / Four times, he answered a narrower question. / The language stayed cool, one point five out of five. Calm is not the same as straight. / LITMUS. Litmustimes dot com.
- **Billed ElevenLabs characters: 142** (from the API's character-count header; 331 characters of text). One take per line, no regeneration.
- **Scoring cost:** $0 (36 `claude -p` calls on the local meter, plus 3 verdicts).

## Gates (final = v3)
| Gate | Result |
|---|---|
| spec_diff (v1, v2, v3) | exit 0 each. v2/v3 justify one deviation: `card.lean: false` |
| precheck v1 | FAIL: the report card ran 60–190 px under the safe box for the whole hold (4 move chips plus a 2-line made-smaller line); the "Asked" text was clamped mid-sentence and overlapped the eyebrow |
| precheck v2/v3 | exit 1, only "CARD TOO DENSE" (accepted by the rules). Card inside the safe box |
| precheck-worst v2/v3 | exit 1, **tool artifact**: the only findings are "PANEL-TIME TAG TOO BRIEF (−25.9 s)" in the 14-claim variants. With 6 real claims the tool appends 2 padded copies (at 25.4 s) after line 6, so line 6's "next caption" runs backwards. A copy that pads in time order (`gates/precheck-worst-ordered.mjs`) gives exit 0 on v2 and v3. Both auditors accepted this. **Fix the tool.** |
| open_card | exit 0. Attempt 1 passed the gate but its 2-line attribution overlapped the turn line (`open-try1-overlap.png`): the gate checks the safe box only, not overlap. Attribution shortened |
| Loudness (final) | −14.9 LUFS, −2.1 dBTP, 1080x1920, 85.3 s, 12.7 MB. The prescribed limiter (0.80) gave −1.1 dBTP (the AAC encode overshoots), so I used 0.75: −14.9 / −2.1 |
| Audit v2 (independent) | **FAIL** on 1, 2, 4 (`audit-v2.md`): `grew` missing on the 7,000 line; "defended/offended" unresolved; the render clipped the tail of "there" |
| Audit v3 (independent) | **PASS**, all 8 items + package (`audit-v3.md`) |

**v3 fixes:**
1. `combine3.py` builds video-readings.json from run 1 and overrides only `shrinks`, so a 2-of-3 `inflates` was lost. v3 uses `video-readings-3run.json` (majority inflates). Tool not edited. **Fix the tool.**
2. render19 cuts the footage audio up to 95 ms before `voice.end`, and the amount varies. The cause is the two-pass linear loudnorm dropping part of its last block; I measured it by replicating the chain in `gates/vtrack.py` (55.90 → last audible 55.805; 55.98 → 55.965). v3 uses `voice.end` 55.95, which gives last audible 55.905, inside the gap. **Worth fixing in render19** (pad, then trim after loudnorm).
3. The caption reads "who you've just **[defended?]** moments ago", and the description explains the mark.

## Transcript fixes (Whisper small.en machine transcript, not the record)
- "Mr. Wong" → Huang (×1 in the cut). "Navidia/Nvidia" left as Banks's word.
- **"defended" vs "offended" (Banks's aside): unresolved, shown as [defended?].** small.en: offended (src pass, p=0.59), defended (clip pass); medium.en: defended with more context, offended on tight windows. The captions garble it ("HUGH JUST UP AND"). Acoustically, "just d-/just o-" share one release; nothing earlier in the hearing's captions has Huang defending a general counsel.
- **"it's a non-public agreement"** (the card quote): small.en ×2 (the Scout's and the clip pass) say "it's"; small.en src pass, medium.en and the CART captions say "it was". A segment analysis (`gates/f0.py`, voicing + zero-crossing) finds one short nucleus between "secret" (k-closure 9729.01–07, "cret" 9729.09–16) and a voiceless /s/ (9729.26–32), with no room for a "was" syllable. Auditor 2 agreed. Same meaning either way.
- "purchased Mellanox" (all Whisper passes) over the captions' "purchased it". "some 70…" false start (all passes; captions "SOME --"). "The Mellanox" kept (small.en ×2 + captions).

## A human must listen to
1. **final 6.6–8.6 s:** "defended" or "offended". If you can hear it, change caption line 1 and the description (one word).
2. **final 27.4–29.3 s:** "it's" or "it was" (the opening card and the hottest line).
3. final 57.7–58.2 s: whether "site there" sounds complete.
4. Narration line 2 (~62.9 s): Whisper hears "plated down"; confirm "played it down".
5. final 52.8–57.8 s: the panel's "Made bigger" appears when the 7,000 line's score lands and stays under the next caption, so it may read as pinned on the wrong sentence (template behavior).
6. final 3–28 s: the fixed "Jensen Huang · Senate Banking Committee" label sits under the shot of Banks (template behavior, same as the reference).
7. "Four times, he answered a narrower question" uses the 4 tagged chips, while the dial's move is selective_answer on all 6. This is the known mismatch, the same as the published Huang Short.

## Wall-clock minutes per step
setup 1.6 (overlapped the clip pull) · clip pull, cut measurement and disputed-word resolution 6.1 · transcript and caption timing 2.5 · plan + three scoring runs 0.6 · verdicts 0.2 · spec v1→v2 + gates 2.9 · render v2 3.0 (opening card and narration built meanwhile; narration 0.1) · mix + verify v2 1.0 · audit v2 then v3 fixes, cut-point replication and two v3 renders 25.1 · v3 mix + audit v3 10.4 · upload 0.1 · **total 52.5**.

## Network blocks and what I could not do
- `playwright.azureedge.net` was blocked when setup.sh installed Chromium; setup finished anyway because the pinned chromium-1148 is preinstalled at /opt/pw-browsers.
- `download.pytorch.org` was blocked, so I could not force-score "defended" against "offended".
- No label-key tooling in the cloud: the "made smaller" wording comes from the three runs' readings, attributed as the senator's charge.
- I could not verify Banks's claim that the general counsel revealed the agreement (news sites are not reachable here).
- `final.mp4` is 12.7 MB, under 50 MB, so it is committed for the cross-post watcher.
