# No. 2: Sen. Jim Banks and Jensen Huang, the "non-public agreement" exchange

Sourcing and measuring only. Nothing rendered, scored or uploaded. Written 2026-12-07.

## Files in this folder

| file | what it is |
|---|---|
| `huang-banks-9681-10152.mp4` | Stream copy (no re-encode) of the official hearing file `~/litmus-shorts-work/huang-long/src/banking120326-full.mp4`, hearing 9680.98 to 10152.04 s (2:41:21.0 to 2:49:12.0), 471.06 s, 1280x720, 30 fps, AAC 48 kHz stereo. First video frame is a keyframe at file 0.052 s = hearing 9681.033. |
| `huang-banks-9681-10152.48k-mono.wav` | The clip's audio, 48 kHz mono, 16-bit. The two stereo channels are identical (correlation 1.0000 on a 6 s sample). |
| `words.json` | Word timings, whisper-cli `ggml-small.en.bin`, `-ml 1 -sow`. File-local and hearing seconds. 1,148 words. |
| `words.turbo.json` | Second opinion, `ggml-large-v3-turbo.bin`, same flags. 1,203 words. |
| `lines.json` | The line table below as data. |
| `captions/text_1_00803.vtt` to `text_1_00852.vtt`, `captions/text_1.m3u8` | Official Senate caption track for the window (50 segments of 12 s, hearing 9624 to 10224 s), from the Senate player's own stream: `https://www-senate-gov-media-srs.akamaized.net/hls/live/2036799/banking/banking120326/master/text_1.m3u8`. |
| `captions/captions-flat.txt` | The roll-up captions flattened to one sentence per line with the time each sentence first appeared (hearing seconds). |
| `listen-aside-hearing-9767.48-9772.48.wav` | 5 s for a human listen: Huang's low aside after "That's the way they describe it." |

**Clock.** hearing seconds = file-local seconds + 9680.981. Measured by cross-correlating the clip audio against the full file decoded at exactly 9700.000 s (match at file 19.0187 s). The Short's window (hearing 2:41:43.7 to 2:42:24.5) is file 22.75 to 63.52.

**How times were made.** Whisper's word times drift by up to about 1.9 s at pauses in this recording (it puts Huang's "It wasn't" at file 45.52; the audio starts at 47.44). So line starts and ends are not whisper's: each is the speech onset or offset at -45 dBFS (40 ms RMS window, 10 ms hop) either side of the quietest point near the whisper boundary. "Pause after" is the silence between that line's end and the next line's start; 0.00 means continuous sound. Lines marked ~ sit in crosstalk and are placed approximately. No human has listened to this; everything here is a measurement or a machine transcript checked against the captions.

**Wording.** Captions plus the reading that makes sense outrank Whisper. The captions are live roll-up captions, 5 to 8 s behind the audio, and garbled in places.

**Speakers.** Banks: the chair's call "Next will be Senator Banks" (line 5) and the nameplate MR. BANKS in front of the speaker (file 30, 47, 80). Huang: the witness, on camera from file 48.25. Blunt Rochester and Alsobrooks: caption labels plus nameplates in frame at file 20.5. The chair is off camera through both calls and is not identified; at line 96 the presiding senator says "On behalf of the Chairman", so it is not the committee chairman speaking.

## Transcript, whole round

Q marks a question Banks asks. SETUP marks the statement the first question rests on.

| # | start (file s) | end (file s) | hearing | speaker | line | pause after (s) | notes |
|---|---|---|---|---|---|---|---|
| 1 | 0.17 | 7.15 | 2:41:21.2-2:41:28.1 | BLUNT ROCHESTER | Quote, "During my interactions with Alice Huang, I did not believe she was a Chinese intelligence asset or a spy." | 0.67 | file opens mid-turn; previous senator's close |
| 2 | 7.82 | 16.83 | 2:41:28.8-2:41:37.8 | BLUNT ROCHESTER | You can imagine the American people, as well as maybe members of this committee, including myself, find a lot of this unbelievable. | 0.19 |  |
| 3 | 17.06 | 17.49 | 2:41:38.0-2:41:38.5 | BLUNT ROCHESTER | I yield back. | 2.40 |  |
| 4 | 19.89 | 20.52 | 2:41:40.9-2:41:41.5 | CHAIR | Thank you, Senator. | 0.39 | off camera |
| 5 | 20.91 | 22.40 | 2:41:41.9-2:41:43.4 | CHAIR | Next will be Senator Banks. | 0.65 | off camera; camera cuts to Banks at local 22.42 |
| 6 | 23.05 | 29.06 | 2:41:44.0-2:41:50.0 | BANKS | Mr. Huang, yesterday your general counsel, who you just defended moments ago, | 0.78 | SETUP |
| 7 | 29.84 | 36.12 | 2:41:50.8-2:41:57.1 | BANKS | revealed that Nvidia made a secret agreement with the Chinese Communist Party | 0.51 | SETUP; the senator's charge |
| 8 | 36.63 | 44.81 | 2:41:57.6-2:42:05.8 | BANKS | not to onshore critical technology to the United States as a condition of its acquisition of Mellanox. | 0.15 | SETUP; the senator's charge |
| 9 | 44.96 | 45.58 | 2:42:05.9-2:42:06.6 | BANKS | What does that mean? | 1.86 | Q1 |
| 10 | 47.44 | 52.06 | 2:42:08.4-2:42:13.0 | HUANG | It wasn't a secret, it was a non-public agreement. | 0.61 | camera cuts to Huang at local 48.25 |
| 11 | 52.67 | 57.37 | 2:42:13.7-2:42:18.4 | HUANG | The Mellanox is a company based in Israel, and their engineers were based in Israel. | 0.52 |  |
| 12 | 57.89 | 63.54 | 2:42:18.9-2:42:24.5 | HUANG | We wanted, when we purchased Mellanox, we wanted to keep the engineers in Israel. | 0.00 | an "um" precedes it; Short's window ends after this line |
| 13 | 63.52 | 68.36 | 2:42:24.5-2:42:29.3 | HUANG | We now have some 70, when we purchased Mellanox, we had 2,500 people. | 0.08 | restart |
| 14 | 68.44 | 72.06 | 2:42:29.4-2:42:33.0 | HUANG | We now have about 7,000 employees in Israel, and they're excellent engineers. | 0.00 |  |
| 15 | 72.04 | 72.83 | 2:42:33.0-2:42:33.8 | HUANG | They're really good at networking. | 0.40 |  |
| 16 | 73.23 | 77.89 | 2:42:34.2-2:42:38.9 | HUANG | They're really good at cybersecurity, and we want to build that site there. | 0.06 |  |
| 17 | 77.95 | 84.44 | 2:42:38.9-2:42:45.4 | BANKS | Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party? | 0.32 | Q2; camera to Banks 79.15 |
| 18 | 84.76 | 85.62 | 2:42:45.7-2:42:46.6 | BANKS | That's how you assess it? | 1.84 | Q2 |
| 19 | 87.46 | 89.08 | 2:42:48.4-2:42:50.1 | HUANG | That's the way they describe it. | 0.22 | camera to Huang 87.25 |
| 20 | ~89.30 | ~89.78 | 2:42:50.3-2:42:50.8 | HUANG | [low aside, words not settled: "I don't think it's ..."] | 0.00 | CROSSTALK: runs into Banks's next "Mr. Huang"; see disagreements |
| 21 | ~89.76 | ~93.92 | 2:42:50.7-2:42:54.9 | BANKS | Mr. Huang, this morning an article appeared on CNBC: | 0.05 | camera to Banks 90.79 |
| 22 | 93.97 | 99.93 | 2:42:55.0-2:43:00.9 | BANKS | "Nvidia's chips helped train a Chinese satellite's AI. | 0.83 | Banks reading a headline |
| 23 | 100.76 | 105.77 | 2:43:01.7-2:43:06.8 | BANKS | Then Iran used it to attack the United States and our troops." | 0.04 | Banks reading; the article's claim, not established here |
| 24 | 105.81 | 107.35 | 2:43:06.8-2:43:08.3 | BANKS | How does that make you feel? | 1.16 | Q3 |
| 25 | 108.51 | 109.12 | 2:43:09.5-2:43:10.1 | HUANG | Terrible, sir. | 0.34 |  |
| 26 | 109.46 | 110.20 | 2:43:10.4-2:43:11.2 | BANKS | How does that happen? | 0.91 | Q4 |
| 27 | 111.11 | 112.12 | 2:43:12.1-2:43:13.1 | HUANG | I don't know. | 0.56 | camera to Huang 110.82 |
| 28 | 112.68 | 116.71 | 2:43:13.7-2:43:17.7 | HUANG | It just depends on what chips are used. | 0.47 |  |
| 29 | 117.18 | 120.38 | 2:43:18.2-2:43:21.4 | HUANG | Nvidia has been shipping chips for a very long time. | 0.04 |  |
| 30 | 120.42 | 125.22 | 2:43:21.4-2:43:26.2 | HUANG | It is possible that old chips are used in certain circumstances. | 0.12 |  |
| 31 | 125.34 | 128.58 | 2:43:26.3-2:43:29.6 | HUANG | They're available around the world. | 0.47 |  |
| 32 | 129.05 | 134.28 | 2:43:30.0-2:43:35.3 | HUANG | And so I don't know exactly how that happened, but we'll look into it, and I'll come back to you. | 0.02 |  |
| 33 | 134.30 | 136.30 | 2:43:35.3-2:43:37.3 | BANKS | Mr. Huang, you have made it very clear. | 0.21 | camera to Banks 133.99 |
| 34 | 136.51 | 148.08 | 2:43:37.5-2:43:49.1 | BANKS | You've privately lectured most of the members of this committee, and you've publicly attacked most of us for introducing restrictions on your chips going to China, | 0.01 |  |
| 35 | 148.09 | 155.76 | 2:43:49.1-2:43:56.7 | BANKS | because you actually believe, you've made [unclear], that there should be no restrictions on Nvidia selling your best chips to China. | 0.27 |  |
| 36 | 156.03 | 157.10 | 2:43:57.0-2:43:58.1 | BANKS | Is that correct? | 0.25 | Q5 |
| 37 | 157.35 | 158.08 | 2:43:58.3-2:43:59.1 | HUANG | I disagree, sir. | 0.73 |  |
| 38 | ~158.81 | ~159.50 | 2:43:59.8-2:44:00.5 | BANKS | You disagree. | 0.30 | CROSSTALK through 162.3: "I disagree" (Huang) under "You said that, you even said that today" (Banks) |
| 39 | ~159.80 | ~162.59 | 2:44:00.8-2:44:03.6 | BANKS | You said that, you even said that today. | 0.05 | CROSSTALK; Huang says "I disagree" underneath |
| 40 | 162.64 | 163.49 | 2:44:03.6-2:44:04.5 | HUANG | I disagree, sir. | 0.38 |  |
| 41 | 163.87 | 169.25 | 2:44:04.9-2:44:10.2 | HUANG | I believe the policy should be: America should have the most advanced, first and most. | 0.87 |  |
| 42 | 170.12 | 174.76 | 2:44:11.1-2:44:15.7 | HUANG | However, when we have, the technology is changing so fast, it's advancing every single year. | 0.90 |  |
| 43 | 175.66 | 180.49 | 2:44:16.6-2:44:21.5 | HUANG | When the new generation of technology comes, we should make that available to United States companies. | 0.63 |  |
| 44 | 181.12 | 188.99 | 2:44:22.1-2:44:30.0 | HUANG | However, the older generations, we should let American companies go around the world to compete and win the AI infrastructure layer. | 0.00 |  |
| 45 | 188.97 | 197.74 | 2:44:30.0-2:44:38.7 | BANKS | Mr. Huang, why did you spend $5 million, reportedly, to lobby against my bill to do exactly what you're saying right now? | 0.06 | Q6; no pause before it |
| 46 | 197.80 | 208.76 | 2:44:38.8-2:44:49.7 | BANKS | The GAIN AI bill last year that I introduced, that said that Nvidia cannot sell your high-end chips to China when there are American customers first. | 0.21 |  |
| 47 | 208.97 | 216.79 | 2:44:50.0-2:44:57.8 | BANKS | Nvidia spent $5 million, hired dozens of lobbyists in this town to lobby against my bill and pressure me to abandon it. | 0.79 | the senator's charge |
| 48 | 217.58 | 220.71 | 2:44:58.6-2:45:01.7 | BANKS | And now you're saying you're for it? | 0.37 | Q7 |
| 49 | 221.08 | 223.26 | 2:45:02.1-2:45:04.2 | HUANG | Sir, I don't know the details of your bill. | 0.38 |  |
| 50 | 223.64 | 227.84 | 2:45:04.6-2:45:08.8 | HUANG | What I just explained about my perspective, | 0.17 | cut off by Banks |
| 51 | 228.01 | 233.29 | 2:45:09.0-2:45:14.3 | BANKS | You don't know the details of my bill, but you said that my bill was, quote, you said this, | 0.07 |  |
| 52 | 233.36 | 240.28 | 2:45:14.3-2:45:21.3 | BANKS | these were your words, not from your staff or your army of lobbyists that you spent $5 million to lobby against the bill. | 0.39 |  |
| 53 | 240.67 | 245.38 | 2:45:21.7-2:45:26.4 | BANKS | You said my bill was, quote, "detrimental to the United States." | 0.99 |  |
| 54 | 246.37 | 247.61 | 2:45:27.4-2:45:28.6 | BANKS | Now you're saying you support it? | 1.23 | Q8 |
| 55 | 248.84 | 252.43 | 2:45:29.8-2:45:33.4 | HUANG | I don't recall making that comment, sir, and I don't recall the context. | 0.64 |  |
| 56 | 253.07 | 260.20 | 2:45:34.1-2:45:41.2 | HUANG | However, I've been very clear, and I always have been, that the United States should have the most advanced, first and most. | 0.42 |  |
| 57 | 260.62 | 262.68 | 2:45:41.6-2:45:43.7 | HUANG | It is the condition today. It is what we've done before. | 0.00 | CROSSTALK: Banks starts over the second sentence |
| 58 | 262.66 | 268.44 | 2:45:43.6-2:45:49.4 | BANKS | Your recklessness led to your chips ending up in the hands of our biggest adversary. | 0.84 | no question; the senator's charge; a false start ("Your reck-") precedes it |
| 59 | 269.28 | 272.80 | 2:45:50.3-2:45:53.8 | HUANG | Sir, we have to look into what those chips are and how it happened. | 0.01 |  |
| 60 | 272.81 | 275.51 | 2:45:53.8-2:45:56.5 | BANKS | Mr. Huang, do you have a relationship with President Xi Jinping? | 1.18 | Q9 |
| 61 | 276.69 | 278.14 | 2:45:57.7-2:45:59.1 | HUANG | I've met him at state dinners. | 0.07 |  |
| 62 | 278.21 | 280.86 | 2:45:59.2-2:46:01.8 | BANKS | Do you speak with him? | 0.90 | Q10 |
| 63 | 281.76 | 284.02 | 2:46:02.7-2:46:05.0 | HUANG | I met him, greeted him at state dinners. | 0.10 |  |
| 64 | 284.12 | 286.85 | 2:46:05.1-2:46:07.8 | BANKS | Do you speak with other senior members of the Chinese government? | 0.76 | Q11 |
| 65 | 287.61 | 291.01 | 2:46:08.6-2:46:12.0 | HUANG | I've also met and greeted Premier Li. | 0.91 | names of officials not verified |
| 66 | 291.92 | 293.89 | 2:46:12.9-2:46:14.9 | HUANG | I have met Vice Premier He. | 0.93 | name not verified |
| 67 | 294.82 | 300.58 | 2:46:15.8-2:46:21.6 | HUANG | I have met the Minister of Commerce, Mr. Wang, Minister Wang. | 0.30 | name not verified |
| 68 | 300.88 | 306.65 | 2:46:21.9-2:46:27.6 | HUANG | And I have also met the chairman of the trade association, Chairman Ren. | 0.05 | name not verified |
| 69 | 306.70 | 312.66 | 2:46:27.7-2:46:33.6 | BANKS | Do you frequently, or when was the last time that you spoke with any of these senior Chinese government officials? | 1.31 | Q12 |
| 70 | 313.97 | 316.07 | 2:46:35.0-2:46:37.1 | HUANG | I've met Premier Li once. | 1.25 |  |
| 71 | 317.32 | 321.85 | 2:46:38.3-2:46:42.8 | HUANG | I've met President Xi twice, during, both times each at state dinners. | 1.05 |  |
| 72 | 322.90 | 332.78 | 2:46:43.9-2:46:53.8 | HUANG | I've met Vice Premier He twice during visits, advocating that China opens their market for American technology. | 0.90 |  |
| 73 | 333.68 | 338.85 | 2:46:54.7-2:46:59.8 | HUANG | And I've met Chairman Ren twice, both times at conferences. | 0.27 |  |
| 74 | 339.12 | 344.10 | 2:47:00.1-2:47:05.1 | BANKS | Mr. Huang, do you believe that the Chinese Communist Party commits genocide against the Uyghur people in Xinjiang? | 0.26 | Q13 |
| 75 | 344.36 | 347.63 | 2:47:05.3-2:47:08.6 | BANKS | You refused to answer that question yesterday. | 0.03 | as heard; what "yesterday" refers to is not stated |
| 76 | 347.66 | 353.36 | 2:47:08.6-2:47:14.3 | BANKS | For the record today, do you believe that the Chinese government commits genocide against the Uyghur Muslims? | 1.02 | Q13 restated |
| 77 | 354.38 | 356.49 | 2:47:15.4-2:47:17.5 | HUANG | I believe what I, I know what I read. | 0.88 |  |
| 78 | 357.37 | 360.90 | 2:47:18.4-2:47:21.9 | HUANG | Obviously, I've not witnessed it myself, but I believe what I read. | 0.43 |  |
| 79 | 361.33 | 362.21 | 2:47:22.3-2:47:23.2 | HUANG | I understand what I read. | 0.78 |  |
| 80 | 362.99 | 364.89 | 2:47:24.0-2:47:25.9 | BANKS | Well, it's a yes or no question. | 0.29 |  |
| 81 | 365.18 | 366.20 | 2:47:26.2-2:47:27.2 | BANKS | They either do or they don't. | 0.96 |  |
| 82 | 367.16 | 368.40 | 2:47:28.1-2:47:29.4 | HUANG | It is described that they do. | 0.44 |  |
| 83 | 368.84 | 375.10 | 2:47:29.8-2:47:36.1 | BANKS | It is the policy of the President Trump State Department that the CCP commits genocide against the Uyghurs. | 0.16 |  |
| 84 | 375.26 | 376.08 | 2:47:36.2-2:47:37.1 | BANKS | Do you agree or disagree? | 1.49 | Q14 |
| 85 | 377.57 | 379.21 | 2:47:38.6-2:47:40.2 | HUANG | It is for the government to decide. | 1.55 |  |
| 86 | 380.76 | 384.00 | 2:47:41.7-2:47:45.0 | BANKS | Mr. Huang, you have called me unpatriotic. | 1.20 | closing statement, no question from here on |
| 87 | 385.20 | 393.46 | 2:47:46.2-2:47:54.4 | BANKS | You have called China hawks like myself unpatriotic because we believe that you shouldn't be allowed to sell your best chips to China. | 0.56 |  |
| 88 | 394.02 | 398.69 | 2:47:55.0-2:47:59.7 | BANKS | You said the China hawk label is a disgrace. | 0.35 |  |
| 89 | 399.04 | 403.82 | 2:48:00.0-2:48:04.8 | BANKS | You said that it is a badge of shame to be a China hawk, | 0.06 |  |
| 90 | 403.88 | 409.90 | 2:48:04.9-2:48:10.9 | BANKS | someone who believes that China is a great threat to our country and wants to restrict you from selling your chips to China. | 0.00 |  |
| 91 | 409.89 | 420.65 | 2:48:10.9-2:48:21.6 | BANKS | And I would suggest to you, also, the ranking member and I, I'd like to, Mr. Chairman, submit this letter for the record, wrote you a letter on July 11, 2025. | 0.07 |  |
| 92 | 420.72 | 425.55 | 2:48:21.7-2:48:26.5 | BANKS | I doubt you read it, because you've dismissed most of everything else that we've ever suggested to you. | 0.59 |  |
| 93 | 426.14 | 434.37 | 2:48:27.1-2:48:35.4 | BANKS | And in that letter, we warned you that it was a bad idea to go to China and meet with our enemy and have discussions. | 0.00 |  |
| 94 | 434.35 | 441.00 | 2:48:35.3-2:48:42.0 | BANKS | And I would suggest to you that perhaps you should have listened to us, because that's exactly what you did. | 0.00 |  |
| 95 | ~441.00 | ~445.50 | 2:48:42.0-2:48:46.5 | BANKS | You got on a plane [...] and met with our adversaries. |  | CROSSTALK with the chair, through about 445; words partly covered |
| 96 | ~441.40 | ~445.97 | 2:48:42.4-2:48:47.0 | CHAIR | On behalf of the Chairman, we'll accept the, we'll accept that for the record. | 0.09 | CROSSTALK over Banks; off camera |
| 97 | 446.06 | 446.76 | 2:48:47.0-2:48:47.7 | BANKS | Thank you. | 0.25 | speaker by ear not confirmed (Banks or chair) |
| 98 | 447.01 | 448.14 | 2:48:48.0-2:48:49.1 | BANKS | I yield back. | 0.06 |  |
| 99 | 448.20 | 450.91 | 2:48:49.2-2:48:51.9 | CHAIR | And with that, Senator Alsobrooks. | 0.38 | the chair moves on; camera leaves Banks at 451.09 |
| 100 | 451.29 | 452.98 | 2:48:52.3-2:48:54.0 | ALSOBROOKS | Thank you. Good afternoon, Mr. Huang. | 0.63 | next senator |
| 101 | 453.61 | 462.84 | 2:48:54.6-2:49:03.8 | ALSOBROOKS | You testified today that you received two phone calls from the President and one phone call from Vice President Vance regarding getting your job back. | 0.84 |  |
| 102 | 463.68 | 470.50 | 2:49:04.7-2:49:11.5 | ALSOBROOKS | And during those phone calls, did an SEC investigation come up on any of the phone calls you received? |  | file ends at 471.06 |

Shot changes in the file (ffmpeg scene > 0.1, file seconds): 22.42 (to Banks), 48.25 (Huang), 79.15 (Banks), 87.25 (Huang), 90.79 (Banks), 110.82 (Huang), 133.99 (Banks), 158.12, 160.99, 164.85, 190.55, 221.79, 230.69, 249.85, 263.42, 271.29, 274.42, 277.29, 278.79, 281.05, 284.59, 287.99, 308.15, 312.92, 339.75, 354.82, 365.12, 367.82, 369.55, 377.35, 381.59, 451.09.

## Banks's questions and what Huang says in reply

Descriptions only. No reading is attached.

| Q | lines | Banks asks | What Huang says |
|---|---|---|---|
| Q1 | 6-9, reply 10-16 | States that Nvidia's general counsel "revealed" the day before that Nvidia "made a secret agreement with the Chinese Communist Party not to onshore critical technology to the United States as a condition of its acquisition of Mellanox", then asks "What does that mean?" | Says it was not a secret but "a non-public agreement". Says Mellanox is a company based in Israel with engineers based in Israel, that Nvidia wanted to keep the engineers in Israel when it bought the company, that the headcount went from 2,500 to about 7,000, that they are good at networking and cybersecurity, and that "we want to build that site there". He does not say who the agreement was with, what its terms were, or whether it concerned bringing technology to the United States. |
| Q2 | 17-18, reply 19-20 | "Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party? That's how you assess it?" | "That's the way they describe it." Then a low aside beginning "I don't think it's", not settled (see disagreements). He does not say who "they" are. |
| Q3 | 21-24, reply 25 | Reads a CNBC headline, as he gives it: "Nvidia's chips helped train a Chinese satellite's AI. Then Iran used it to attack the United States and our troops." Asks "How does that make you feel?" | "Terrible, sir." |
| Q4 | 26, reply 27-32 | "How does that happen?" | "I don't know." Says it depends on what chips are used, that Nvidia has shipped chips for a very long time, that old chips may be used "in certain circumstances" and are available around the world, that he does not know exactly how it happened, and that "we'll look into it, and I'll come back to you". |
| Q5 | 33-36, reply 37-44 | Says Huang has privately lectured most committee members and publicly attacked them over chip restrictions because he believes there should be no restrictions on selling Nvidia's best chips to China. "Is that correct?" | "I disagree, sir", three times, through Banks's "You even said that today". Then states his position: America should have the most advanced chips "first and most"; new generations go to U.S. companies; with older generations American companies should compete around the world. |
| Q6-Q7 | 45-48, reply 49-50 | Why did Nvidia "reportedly" spend $5 million lobbying against his GAIN AI bill, which he says did what Huang just described? "And now you're saying you're for it?" | "Sir, I don't know the details of your bill." Starts "What I just explained about my perspective" and is cut off. |
| Q8 | 51-54, reply 55-57 | Says Huang himself called the bill "detrimental to the United States". "Now you're saying you support it?" | Says he does not recall making that comment or its context. Repeats "the most advanced, first and most", "It is the condition today. It is what we've done before." He does not say whether he supports the bill. |
| (no question) | 58, reply 59 | "Your recklessness led to your chips ending up in the hands of our biggest adversary." | "Sir, we have to look into what those chips are and how it happened." |
| Q9 | 60, reply 61 | "Do you have a relationship with President Xi Jinping?" | "I've met him at state dinners." |
| Q10 | 62, reply 63 | "Do you speak with him?" | "I met him, greeted him at state dinners." |
| Q11 | 64, reply 65-68 | "Do you speak with other senior members of the Chinese government?" | Lists people he has "met and greeted" or "met": a premier, a vice premier, the commerce minister, the chairman of a trade association. |
| Q12 | 69, reply 70-73 | "When was the last time that you spoke with any of these senior Chinese government officials?" | Gives how many times he met each and where (state dinners, visits, conferences). Gives no date for a last conversation. |
| Q13 | 74-76, reply 77-79 | Does he believe the Chinese government commits genocide against the Uyghurs? | "I believe what I, I know what I read. Obviously, I've not witnessed it myself, but I believe what I read. I understand what I read." |
| (follow-up) | 80-81, reply 82 | "It's a yes or no question. They either do or they don't." | "It is described that they do." |
| Q14 | 83-84, reply 85 | Says it is State Department policy that the CCP commits genocide against the Uyghurs. "Do you agree or disagree?" | "It is for the government to decide." |
| (closing statement) | 86-95 | Says Huang called him and other China hawks unpatriotic; cites a July 11, 2025 letter from himself and the ranking member warning against going to China; enters it in the record. | No reply; the chair accepts the letter and calls the next senator. |

## Disagreements between sources

| where (file s) | captions | whisper small.en | whisper large-v3-turbo | used | why |
|---|---|---|---|---|---|
| 23-29 | "HUGH JUST UP AND IN MOMENTS AGO" (garbled) | "who you've just offended moments ago" (full and isolated pass) | "who you just defended moments ago" (full); "who you've just defended" (isolated) | who you just defended moments ago | Sense, and the Short's spec records the word as confirmed by Max on 2026-12-07. The Short's own note says the audio does not settle it and elided the clause. "you" or "you've" is not settled. |
| all | HUANG | "Wong" / "Wang" | "Wong" / "Wang" | Huang | Name. |
| 36 | "NOT TO ONSHORE" | "onshore" | "onshore" | onshore | All agree. (Whisper base in huang-long heard "not to ensure".) |
| 57.9-63.5 | "WHEN WE PURCHASED MELLANOX," (rest dropped) | full pass: "When we purchased Mellanox, we wanted to keep..."; isolated: "We wanted to keep the engineers in Israel." | isolated: "When we purchased Mellanox, we wanted..."; full: "We wanted, when we purchased Mellanox, we wanted to keep the engineers in Israel." | We wanted, when we purchased Mellanox, we wanted to keep the engineers in Israel. | Matches the Short's verified line (RMS plus isolated passes there). An "um" comes first, file 57.89 to about 58.15. |
| 63.5-66 | "WE NOW HAVE SOME -- WHEN WE PURCHASED IT, WE HAD 2500 PEOPLE" | drops "We now have some 70," | "We now have some 70, when we purchased Mellanox, we had 2,500 people." | turbo | Captions confirm the restart. |
| 89.3-90.1 | nothing | "I don't think it's your warning" (isolated); nothing (full) | "I don't think it's the way we describe it." (full and isolated) | [not settled] | Three machine readings, three different endings (whisper base in huang-long: "I don't think it's going to be this great"). Low voice, running into Banks's "Mr. Huang". Needs a human listen: `listen-aside-hearing-9767.48-9772.48.wav`. Do not caption it from this file. |
| 136-141 | "PRIVATELY LECTURED MOST OF THE MEMBERS" | "privately lectured most of the members" | same | most of the members | Whisper base heard "lectured many. Most of". |
| 148-151 | "BECAUSE YOU ACTUALLY BELIEVE THAT THERE SHOULD BE" | "believe you've made that there should be" | "believe, you've made the decision, that there should be" | you've made [unclear] | Captions skip it; the two models disagree. |
| 157-163 | "I BELIEVE AMERICA SHOULD HAVE..." only | "I disagree, sir. You disagree. I disagree. You said that you even said that today. I disagree, sir." | "...You made that very, you said that, you even said that today..." | as in lines 37-40 | Crosstalk; order of the overlapped words is approximate. |
| 248-252 | "I DON'T RECALL MAKING A COMMENT, SIR. I DON'T RECALL THE CONTEXT." | "I don't recall making that comment, sir, and I don't recall the context." | same | whisper | Whisper base heard "I don't want to call". |
| 287-306, 313-339 | "PREMIER LE, THE VICE PREMIER", "MR. WONG", "PREMIER LI ONCE", "XI ONCE", "VICE MINISTER HU", "CHAIRMAN TIN TWICE" | "Premier Li", "Vice Premier He", "Mr. Wang, Minister Wang", "Chairman Ren", "President Xi twice" | same as small | whisper | Captions and audio transcripts disagree on names and on once or twice for Xi. Not verified. Outside both proposed cuts. |
| 344-347 | (dropped) | "You refused to answer that question yesterday." | same | whisper | What "yesterday" refers to is not stated in the round. |
| 410-420 | "I WOULD LIKE TO COMMIT THIS LETTER FOR THE RECORD" | "submit this letter for the record. I wrote you a letter on July 11, 2025." | "...wrote you a letter on July 11, 2025" (isolated pass: "2022") | July 11, 2025 | Captions also say 2025. |
| 441-446 | "BECAUSE THAT IS EXACTLY -- >> ON BEHALF OF THE CHAIRMAN WE WILL ACCEPT THAT FOR THE RECORD." | "that's exactly what you did on a plane" | "that's exactly what you did. You got on a plane ... And met with our adversaries." | lines 94-96 | Crosstalk; Banks's words under the chair are partly covered. |

## Proposed cuts

Both start at the Short's own in point and contain its whole window (file 22.75 to 63.52). Both open on Banks's first words, which carry the setup: whose account it is (the general counsel, "yesterday"), what he says was agreed (not to onshore critical technology to the United States), and what it was a condition of (the Mellanox acquisition).

### TIGHT: 66.49 s

| | file s | hearing s | hearing clock | where |
|---|---|---|---|---|
| in | 22.75 | 9703.73 | 2:41:43.7 | In the 0.65 s between the chair's last sound (22.40) and Banks's first (23.05). A 60 ms click sits at 22.62 to 22.68; the in point is the quietest 40 ms after it (-64.5 dBFS), 0.30 s before Banks speaks. 0.33 s after the camera reaches Banks (22.42). |
| out | 89.24 | 9770.22 | 2:42:50.2 | Quietest 40 ms (-62.5 dBFS) in the pause after "That's the way they describe it." The pause is 0.22 s below -45 dBFS (89.08 to 89.30), 0.32 s below -38. Camera is on Huang (from 87.25). |

- First words: "Mr. Huang, yesterday your general counsel"
- Last words: "That's the way they describe it."
- Contains: setup and Q1 (lines 6-9), the whole first answer (10-16), the follow-up Q2 (17-18) and the reply (19).
- Internal trims: none.
- Known cost: it ends 0.06 s before Huang's low aside (line 20), which then runs into Banks's next question. The aside is not settled by any source. If a listen finds it changes the meaning of line 19, use WIDE.

### WIDE: 111.54 s

| | file s | hearing s | hearing clock | where |
|---|---|---|---|---|
| in | 22.75 | 9703.73 | 2:41:43.7 | Same as TIGHT. |
| out | 134.29 | 9815.27 | 2:43:35.3 | There is no silence here: Banks's "Mr. Huang" follows "I'll come back to you" at once. 134.29 is the quietest 40 ms point between them (-49.6 dBFS). The camera has already cut to Banks at 133.99, so the last 0.30 s of Huang's sentence plays over Banks's shot. |

- First words: "Mr. Huang, yesterday your general counsel"
- Last words: "but we'll look into it, and I'll come back to you."
- Contains: everything in TIGHT, the aside (line 20), then Q3 and Q4 (the CNBC headline, "How does that make you feel?", "How does that happen?") and the whole reply (lines 21-32).
- Internal trims: none.
- Fallback out if the 134.29 edge sounds clipped: 128.94 (hearing 9809.92, 2:43:29.9), the quietest point of a 0.47 s pause after "They're available around the world." (-72.3 dBFS), camera on Huang, 106.19 s. It drops line 32, where he says he does not know how it happened and will look into it, so it is the weaker ending.

### Options not taken

- Opening on the chair's call. "Next will be Senator Banks." starts at 20.91; an in point at 20.89 (hearing 9701.87; 0.39 s pause, -68.1 dBFS) adds 1.86 s to either cut. The picture is on Sens. Blunt Rochester and Alsobrooks until 22.42, so the call plays over the wrong faces.
- Trimming lines 28-31 from WIDE (112.62 to 128.94, 16.32 s; pauses of 0.56 s and 0.47 s either side, so it is a clean whole-thought trim). Not proposed: it removes the only explanation he gives and would make the answer look emptier than it was.
- Trimming lines 13-16 (the headcount passage). Not proposed: there is no pause at 63.5 (continuous speech, -39.9 dBFS), which is where the Short had to cut.

## What already exists for Banks's round

- `~/litmus-shorts-work/huang-long/`: the round is **not in the long-form**. It is not in `cut-list-and-script-v6-APPROVED.md`, has no caption or plan file in `verify-c8/`, no cut wav in `verify-c8/cuts/`, and no entry in `render/readings-v1.json`. Banks's name appears there only as a nameplate note in `verify-c8/cut-verification-v1.md` (the Ricketts cut) and in the whole-hearing Whisper base transcript `verify-c8/tx/full-hearing.base.txt`, which covers the round at lines 1736 to 1898 (unverified base model, e.g. "not to ensure", "melanox", "Mr. Wong").
- `~/litmus-shorts-work/funniest-week-2026-12-07/build/` (the Short): source `src/huang-banks-9695-9760.mov` and `-av.mov`; word timings `cuts-v10/banks-words.json`; the segment builder `tools/huang_banks_block.py`; three local-meter runs on three Huang lines only, `meter-run-banks/` (heat 1.8 / 1.2 / 1.3, dial "downplaying" 3 of 3 on each); in-house readings `readings-v11/` with the checked fact sheet `readings-v11/sheets-build/out/s2-huang-banks.checked.json`. Those cover hearing 2:41:43.7 to 2:42:24.5 only. Nothing after "keep the engineers in Israel" (line 12) has been read or scored anywhere.
