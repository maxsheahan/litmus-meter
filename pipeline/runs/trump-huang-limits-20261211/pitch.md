# Pitch (paper): Donald Trump on the limits of his support for Jensen Huang (2026-12-10)

**Tied to the paper's LEAD (2026-12-11):** "Nvidia chief Jensen Huang tells the House Intelligence Committee behind closed doors that he showed poor judgment on security, and lawmakers of both parties say they are not satisfied". The testimony itself was classified and not filmed, so this is the filmed exchange about it from the same day: the President, who backed Huang's return as CEO, asked on the day of the hearing whether that support has limits.

**Format:** `pivot`. Asked whether there are limits to his support, he concedes in five words ("There are always limits, certainly") and turns at "but" to Nvidia's two new chips and Huang's "genius". `pivot_s` = segment 123.2 s (clip about 6.7 s after the question starts). The second half of the question (will he speak with lawmakers) gets no answer.

**Heat guess:** `cool`. The lines that carry what heat there is: "there's nothing more important in terms of our country right now than a very simple, although actually very complex chip" and "it's the genius of making chips". No attack, no epithet. The last pitches carry no heat_guess, so a hotter candidate was looked for first: Rep. Pat Fallon's hallway remarks after the hearing ("sick to your stomach", "I don't think he should be the CEO") are hot, but the networks' own players carry them only as a 28-second cut with no question (NBC) or inside edited packages (ABC, NBC Nightly), so the question and the full answer are not on camera. Not pitched.

## 1. Story and why it is news today
On Dec. 10 Jensen Huang spent nearly three hours in a classified House Intelligence Committee hearing, said in prepared remarks that his affair with Alice Huang "reflected poor judgment about security", and left members of both parties unsatisfied (Himes: "a counterintelligence catastrophe"; Fallon and Crow said he should not remain CEO). The same day, on the South Lawn, President Trump, who has said he pressed Nvidia's board to reinstate Huang, was asked whether his support has limits. NBC led Meet the Press NOW with the answer ("signaling for the first time his support for Jensen Huang isn't set in stone"); NBC Nightly News, The Independent, the Washington Times and ANI carried it on Dec. 10. Filmed Dec. 10, inside the last 24 hours.

## 2. Official source and window
- **Source:** NBC News' own page and player, Meet the Press NOW, Dec. 10, 2026, segment "Trump says there are 'always limits' to his support for Jensen Huang" (18:35): `https://www.nbcnews.com/meet-the-press/video/trump-says-there-are-always-limits-to-his-support-for-jensen-huang-275059781897`. Source type: the network's own stream. **Network footage, owned by NBC News (NBCUniversal); not public domain.**
- **Tested from this cloud box:** `yt-dlp -F "<source url>"` lists formats up to 1920x1080 (M3U-4557); `yt-dlp -f M3U-4557 --download-sections "*100-175" --force-keyframes-at-cuts --merge-output-format mp4` pulled 75 s (1920x1080, 29.97 fps, AAC). `python3 pipeline/tools/source_check.py` on this body prints `"ok": true`.
- **Window (segment seconds, measured from the audio of that pull with Whisper word times; approximate, the Producer measures silence):** question 116.50 to 121.72, answer 121.72 to 153.04. In 116.4, out 153.2. Handles: 100 to 175. The host's line before it ends at 116.50 ("...isn't set in stone.") and her next line starts at 153.04 ("Meanwhile..."), so the cut points are tight: under 0.2 s of air on each side.
- **Lead-in:** none inside the footage; the reporter's question starts cold. Host Kristen Welker's set-up line (108.7 to 116.5: "And at the White House, President Trump is signaling for the first time his support for Jensen Huang isn't set in stone.") is NBC's framing, not part of the exchange; do not put it on screen as the question.

## 3. The question, in full (machine transcript, Whisper small.en; NBC's own captions read the same)
A reporter on the South Lawn, off camera: "Are there limits to your support of Jensen Huang? Will you be speaking with lawmakers on that?"

## 4. The answer, word for word (machine transcript, Whisper small.en, checked against NBC's captions on the same player)
Donald Trump:
1. "There are always limits, certainly,"
2. "but I'd like to see him get back into the company and come out with the two new chips."
3. "They have two new chips that are superior to Blackwell coming out, and I'd like to see that happen."
4. "Look, his strength is chips."
5. "It's not salesmanship, it's not, it's the genius of making chips,"
6. "and there's nothing more important in terms of our country right now than a very simple, although actually very complex chip."
7. "And hopefully he'll be able to get back to work soon."

## 5. Most damning line (opening card)
"Hopefully he'll be able to get back to work soon." (Alternative, the line the coverage led with: "There are always limits, certainly.")

## 6. The charge, in the asker's terms
The President backed Jensen Huang's return as Nvidia's CEO; on the day Huang answers to the House Intelligence Committee, is there a limit to that support, and will he talk to lawmakers about it?

## 7. Speakers
- **Donald J. Trump**, President of the United States (whitehouse.gov/administration/donald-j-trump/, "President Donald J. Trump"). Republican.
- **Asker: not named.** An off-camera reporter in the South Lawn press gaggle; NBC does not name the reporter on screen, in captions or in the segment description. Caption as "Reporter" only. Never guess a name (scout-bad Part 2 item 7).
- Kristen Welker, moderator of Meet the Press (named by herself at the top of the segment), is heard only outside the window.

## 8. Length
Exchange 37 s; Short estimated about 85 s, under 180 s.

## 9. Known traps
- **Unnamed asker** (above). The question is still on the audio in full.
- **Name spelling:** Whisper and NBC's captions both write "Wong" in places; it is Jensen Huang. Whisper wrote "his strength is chipped"; the audio and NBC's captions say "chips". "Blackwell" is Nvidia's chip line (one word).
- **NBC's edit:** this is NBC's cut of a longer gaggle. NBC Nightly News ran a shorter cut that drops line 3. Nothing shows what Trump said after "back to work soon"; do not say he said nothing more.
- **Burned-in graphics:** NBC's lower third ("BREAKING NEWS: TRUMP SAYS THERE ARE 'ALWAYS LIMITS' TO HIS SUPPORT FOR NVIDIA'S JENSEN HUANG"), the NBC News NOW bug and "THE WHITE HOUSE / EARLIER TODAY" top left are in the picture for the whole window. The camera zooms from a wide gaggle shot to a close shot of Trump over the answer.
- **Two-part question:** he answers part one in five words and never answers part two (speaking with lawmakers). The duck reading should carry both parts.
- **Do not blur the threads:** the question is about Trump's support for Huang, not about the classified testimony, chip exports, or the Vance and Rubio split. LITMUS should not assert that Trump "reinstated" Huang; the board did, and Trump has said he pressed it.
- **Calm register:** check against scout-bad B1 (calm praise scored as proportionate). The finding is the turn at "but", not heat.
- **Perfect count risk (B5):** a short answer where every line after the first plays the question down; check the count, do not trust it.

**Resembles:** G2 (Huang and Scott: a concession, then a pivot; the hook is the speaker's own words). Source route: G1 and pitch #12 (the network's own stream). **Checked against:** B1, B2 (fresh: yesterday), B5, Part 2 items 1 (no lead-in in the footage; the host's set-up is excluded), 3 (handles), 5 (names), 7 (unnamed asker, flagged), 10 (charge stated inside the window).

```json
{
  "format": "pivot",
  "heat_guess": "cool",
  "pivot_s": 123.2,
  "source_url": "https://www.nbcnews.com/meet-the-press/video/trump-says-there-are-always-limits-to-his-support-for-jensen-huang-275059781897",
  "start_s": 116.4,
  "end_s": 153.2,
  "leadin_start_s": null,
  "leadin_end_s": null,
  "speaker": "Donald Trump",
  "speaker_title": "President of the United States",
  "asker": "Reporter (off camera, not named by NBC)",
  "asker_title": "White House press, South Lawn",
  "question": "Are there limits to your support of Jensen Huang? Will you be speaking with lawmakers on that?",
  "damning_line": "Hopefully he'll be able to get back to work soon.",
  "charge": "The President backed Jensen Huang's return as Nvidia's CEO; on the day Huang answers to the House Intelligence Committee, is there a limit to that support, and will he talk to lawmakers about it?",
  "est_length_s": 85,
  "resembles": "G2",
  "checked_against": "B1",
  "paper_tie": "lead"
}
```
