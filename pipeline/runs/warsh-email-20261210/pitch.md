# Pitch (paper): Kevin Warsh on the president's email to Fed governors (2026-12-09)

**Tied to the paper's LEAD (2026-12-10):** "The Federal Reserve raises interest rates a quarter point while President Trump demands a cut".

**Format:** `did-they-answer`. A three-part question (confirm the email; does it undercut your authority; are you worried about efforts to remove governors) and whether the answer meets it.

## 1. Story and why it is news today
On Dec. 9 the Fed raised rates a quarter point, 12 to 0, for the second time this year, while President Trump demanded a cut. CNBC reported on Dec. 8 that a Trump aide emailed members of the Board of Governors before the meeting to press for lower rates. At the news conference after the vote, the second question put that email to Chairman Kevin Warsh. His answer ("I did not receive one of those emails") led coverage on CNBC, Yahoo Finance, Fortune and others on Dec. 9. The exchange was filmed Dec. 9, inside the last 24 hours.

## 2. Official source and window
- **Source:** the Federal Reserve's own page for the meeting, `https://www.federalreserve.gov/monetarypolicy/fomcpresconf20261209.htm`, which embeds the Fed's own player (Brightcove account 66043936001, video 6409483368112, "FOMC Press Conference, December 9, 2026", 2301.9 s). Source type: official government archive. **U.S. government footage** (Federal Reserve Board).
- **Tested from this cloud box:** `yt-dlp -F "https://players.brightcove.net/66043936001/default_default/index.html?videoId=6409483368112"` lists formats up to 1280x720; `yt-dlp -f "hls-2337-0+hls-audio-2-en__Main_-0" --download-sections "*770-910" --merge-output-format mp4` pulled 140 s (1280x720, 29.97 fps, 48 kHz) successfully.
- **Window (video seconds, measured from the audio of that pull; approximate, the Producer measures silence):** in 793.4 (reporter's "Thank you."), question ends about 816.4 ("...remove governors?"), answer 817.3 to about 881.7 ("...consequential of news."). Next question (ABC News) starts about 887. Handles: 770 to 910.
- **Lead-in:** the moderator's call "Chris" at about 790.2 to 792.5, inside the handles. The reporter's own lead-in ("So I just have to ask about the President's email to governors over the weekend") is inside the window.
- **Note on locating it:** the Fed's player carries no captions, so the exchange was found with five 3-minute audio-only pulls (about 2 MB each) and one 140 s video pull. That is more than one 3-minute window in total; no single pull exceeded 3 minutes.

## 3. The question, in full (machine transcript, Whisper small.en)
Chris Rugaber, Associated Press: "Thank you. Chris Rugaber, Associated Press. So I just have to ask about the President's email to governors over the weekend. Can you speak to this, confirm it, and are you worried that undercuts your authority as chairman? And also, are you worried about the focus on the board of governors and what that might mean for his next steps, such as potential future efforts to remove governors? Thank you."

## 4. The answer, word for word (machine transcript, Whisper small.en; not the Fed's transcript, which is not yet posted)
Kevin Warsh:
1. "So I'm not going to have a ton for you on that."
2. "You might be disappointed to hear I did not receive one of those emails."
3. "My judgment is that I, for myself, periodically have discussions with the President, have a good relationship with the President, very good one."
4. "I personally am happy to engage with him."
5. "His remit is different, but in some sense broader than ours."
6. "I'm always interested in his views."
7. "And I'm quite secure speaking for myself communicating with the President, communicating with the Treasury Secretary, as I do frequently, and communicating with oversight committees in the Congress."
8. "As to emails that he sent to my fellow governors, I [will say I] heard about it from them."
9. "And they expressed to me what they received in their emails."
10. "Most of what I heard from them is what they said, what the emails said is what the President has said repeatedly publicly."
11. "So none of them took it as that consequential of news."

## 5. Most damning line (opening card)
"None of them took it as that consequential of news." (Alternative, the line the coverage led with: "I did not receive one of those emails.")

## 6. The charge, in the asker's terms
The President emailed Fed governors over the weekend before a rate vote; does that undercut the chairman's authority, and does the focus on the governors point to future efforts to remove them?

## 7. Speakers
- **Kevin Warsh**, Chairman, Board of Governors of the Federal Reserve System (federalreserve.gov/aboutthefed/bios/board/warsh.htm: "Kevin Warsh, Chairman", took office May 22, 2026). No party or state: an appointed official.
- **Chris Rugaber**, Associated Press. Named by the Fed's own on-screen lower third in the video ("Chris Rugaber / Associated Press") and by himself on the audio. apnews.com/author/christopher-rugaber could not be read from here (HTTP 403, a site challenge page), so his AP title beyond "Associated Press" is not checked; use "Associated Press" only.

## 8. Length
Exchange about 88 s; Short estimated about 135 s, under 180 s.

## 9. Known traps
- Whisper wrote "Riegabert" for Rugaber (fixed from the Fed's lower third).
- Two Whisper passes disagree on line 8: "I heard about it from them" vs "I will say I heard about it from them". Resolve from the audio before captioning.
- Who sent the email: CNBC reports an aide (Natalie Harp) sent it; the reporter says "the President's email" and Warsh says "emails that he sent". Quote them; do not assert the sender in LITMUS's voice.
- The question has three parts. He answers the first (confirm) only indirectly and does not say whether he is worried about his authority or about removals. The duck reading should carry all three parts in the brief.
- The camera is on the room and the reporter during the question and on Warsh for the answer; the Fed's lower third is burned into the reporter shot.
- Calm, friendly register: check against scout-bad B1 (calm self-assurance scored as proportionate). The finding here is the unanswered parts, not heat.
- The next question (ABC News, "What message does that send to the president?") follows within 5 s; cut before it.

**Resembles:** G3 (Warren, "was that a lie?": a direct question the speaker does not answer directly, calm register, mixed count likely). **Checked against:** B1 (calm answer the meter may read as proportionate), Part 2 items 1 (lead-in), 5 (misheard names), 10 (charge stated inside the window).

```json
{
  "format": "did-they-answer",
  "source_url": "https://players.brightcove.net/66043936001/default_default/index.html?videoId=6409483368112",
  "source_page": "https://www.federalreserve.gov/monetarypolicy/fomcpresconf20261209.htm",
  "start_s": 793.4,
  "end_s": 882.0,
  "leadin_start_s": 790.2,
  "leadin_end_s": 793.4,
  "speaker": "Kevin Warsh",
  "speaker_title": "Chairman, Board of Governors of the Federal Reserve System",
  "asker": "Chris Rugaber",
  "asker_title": "Associated Press",
  "question": "So I just have to ask about the President's email to governors over the weekend. Can you speak to this, confirm it, and are you worried that undercuts your authority as chairman? And also, are you worried about the focus on the board of governors and what that might mean for his next steps, such as potential future efforts to remove governors?",
  "damning_line": "None of them took it as that consequential of news.",
  "charge": "The President emailed Fed governors before a rate vote; does that undercut the chairman's authority and point to efforts to remove governors?",
  "est_length_s": 135,
  "resembles": "G3",
  "checked_against": "B1",
  "paper_tie": "lead"
}
```
