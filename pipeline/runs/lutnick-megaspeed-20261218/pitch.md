**Paper story (about: lead / brief 1 used):** The paper's lead (Epstein veto override) has no filmed exchange on a downloadable own-player source: Blanche's DOJ remarks were a roundtable with no posted video found, Massie spoke to reporters in hallways with only network/aggregator clips, and the Senate floor is on C-SPAN (refused). So this is **brief 1**: "Commerce Secretary Howard Lutnick grilled by the Senate Banking Committee over Nvidia chips sold to China, and his prediction of an Alice Huang indictment."

**Story and why today:** Lutnick testified under oath at the Senate Banking Committee hearing "Oversight of U.S. Export Controls" on 2026-12-17 (the same day as the Epstein override). The hearing is on the paper's brief list and on today's front pages.

**Source (U.S. government footage, official Senate Banking archive):** `https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking121726` (page: banking.senate.gov/hearings/oversight-of-u-s-export-controls, dated December 17, 2026). Tested from this cloud box: `yt-dlp -F` lists format 712 (1280x720 m3u8); a 20 s `--download-sections "*2960-2980"` pull succeeded (20.07 s mp4); I also pulled the 2890-3125 window at format 712 and transcribed it with whisper.cpp small.en. Senate English captions (`--write-subs --sub-langs eng`) downloaded as the second reading; they agree with whisper to within about a second here.

**Format:** did-they-answer. **Resembles:** G2 (Huang, Senate Banking, yes-or-no from a hearing). **Checked against:** scout-bad B1 (own player, no re-upload), B10 (the charge is stated inside the window), B5-style cherry-pick (the lead-in is included).

**Window (whisper small.en, hearing seconds):** in 2970.0 (Warren: "On November 13, Secretary of the Treasury Bessent said..."), out about 3040. Lead-in for context 2915 to 2970 ("You didn't put Megaspeed on the export control blacklist until three weeks ago... cases died inside Commerce on your watch... I want to ask about a specific case"). Length about 70 s plus lead-in as needed; under 180 s.

**Asker's full question (Sen. Elizabeth Warren, D-MA, ranking member):** "On November 13, Secretary of the Treasury Bessent said in an interview that the Department of Treasury, the Department of Defense, the Department of State, and the U.S. Trade Representative, all four of them were, quote, 'in favor of putting Megaspeed on the entity list for months.' But Commerce has the pen, which is the fancy D.C. way of saying it was your job and you refused to do it. So yes or no, was Secretary Bessent telling the truth that you refused to put Megaspeed on the export control blacklist for months?"

**Answer (Commerce Secretary Howard Lutnick, whisper small.en):** "No. He was wrong when he said that on television. And you quoted all sorts of fake news. I'm tired of listening to fake news, unsourced. The CBS report was wrong." Warren: "you have said that Secretary Bessent is lying. Is that correct?" Lutnick: "No. I said he was wrong in that statement." (Warren: "He just made a mistake here?" Lutnick: "It was a mistake.") Then, asked if the State Department's account is "more fake news": "This is so fantastic for BIS... they were distributing a BIS report... It led to indictments."

**Most damning line / punchline:** "He was wrong when he said that on television." (and "I'm tired of listening to fake news").

**Charge in the asker's terms:** Commerce, under Lutnick, refused for months to blacklist Megaspeed, a suspected chip diverter, though four other departments wanted it done. The charge is stated inside the window.

**Humor scoring (`humor-guide.md`):**
```
candidate: Lutnick, asked by Sen. Warren, Senate Banking, 2026-12-17
asked_plain: Was Secretary Bessent telling the truth that you refused?
punchline: "He was wrong when he said that on television."
asked_vs_answered: Asked yes or no on Bessent. Says Bessent was wrong, not lying, "a mistake", and the rest is fake news.
kind: callout
scores: question_clear 2, gap 2, deadpan 1, build 2, ends_clean 1
humor_total: 8
flags: none
why_it_may_not_land: It is a cabinet member contradicting a colleague, which reads as news first and comedy second.
```
Runner-up: Lutnick on Alice Huang (Chair Scott/Sen. Banks, "I think very soon indicted", 2339 s and 9743 s); humor_total 5, `needs-background`.

**Heat guess: hot.** Lutnick: "I'm tired of listening to fake news", "bunk, bunk, bunk, wrong, fake news" (2883 s, just before the window); attacking the asker's sources; Warren: "did absolutely nothing", "industrial-scale diversion".

**Topic strength:** (1) brief on the paper and a hearing the front pages carry; (2) household-name speaker (a cabinet secretary) and Warren; (3) a plain yes-or-no with a counter-claim the meter can pin; (4) no Lutnick or Warren Short in the last three days (past pitches: Huang #4, Rubio #12, Trump #19, McCormick #82, Garcia/Huang #83; nothing on Lutnick). Same hearing family as pitch #4 (Dec 3 Huang), different witness and a different charge.

**Rights:** U.S. government footage (Senate Banking Committee). **Known traps:** whisper hears "Bessent" as "Besant"; Lutnick says "$1.2 trillion" for the "$1.2 billion" BIS figure later in the segment (cut before it); Warren talks over Lutnick at 2901 s; Lutnick says Bessent "was wrong", NOT that he lied (the title must not say liar). Bessent's quote is from a Nov 13 interview. Names/titles: Warren (D-MA) per senate.gov; Lutnick, Secretary of Commerce, per hearing notice on banking.senate.gov.

```json
{"format":"did-they-answer","heat_guess":"hot","humor_total":8,"humor_kind":"callout","asked_vs_answered":"Asked yes or no on Bessent. Says Bessent was wrong, not lying.","source_url":"https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking121726","start_s":2970.0,"end_s":3040.0,"leadin_start_s":2915.0,"leadin_end_s":2970.0,"speaker":"Howard Lutnick","speaker_title":"Secretary of Commerce","asker":"Elizabeth Warren","asker_title":"U.S. Senator (D-MA), Senate Banking Committee","question":"Was Secretary Bessent telling the truth that you refused to put Megaspeed on the export control blacklist for months?","damning_line":"He was wrong when he said that on television.","charge":"Commerce refused for months to blacklist Megaspeed though Treasury, Defense, State and USTR wanted it.","est_length_s":70,"resembles":"G2","checked_against":"B1, B5, B10"}
```
