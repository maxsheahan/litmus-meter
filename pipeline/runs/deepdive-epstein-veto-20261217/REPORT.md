# deepdive-epstein-veto-20261217: REPORT

**Uploaded UNLISTED (held) at 03:13 Pacific.** Video id `RzunRp2TSF4` (https://youtube.com/shorts/RzunRp2TSF4), 91.5 s, 1080x1920. Story: `epstein-files-transparency-act-ii-becomes-law-e9v4tm` (the paper's lead). Built from the paper's hand-off `Resources/litmus-deep-dive/2026-12-17.json`.

- Heat spread 1.0 (NewsNation) to 3.5 (The Daily Beast), 10 outlets, 6 of 10 played it down: the video applies.
- Photos: Donald Trump (White House official portrait), Tom Cotton, Nancy Mace, Chuck Schumer (Congress bioguide portraits). Nobody left without a photo. No quote clip (the brief had none).
- **Narration trimmed for the voice guard.** The paper's lines were 1,125 characters, over this task's 1,100 guard. Five small cuts brought them to 1,096 (`vo/lines-paper.json` keeps the paper's originals): "NewsNation told it calmest. The Daily Beast ran hottest." became "NewsNation was calmest. The Daily Beast was hottest."; "said he strongly disagrees" became "strongly disagrees"; "The bill passed" became "It passed"; "Trump called the bill unconstitutional" became "Trump called it unconstitutional"; "Fox News wrote that Trump argued" became "Fox News wrote Trump argued". The cards still show the paper's wording. story_vo.py reported 483 billed characters.
- Gates: story_data ok; ruling_lint PASS; script_lint PASS (before and after the trim, and with the screen-equals-voice check); story_video stills exit 0, looked at; story_mix -14.6 LUFS, -1.9 dBTP; end_tail PASS; thumb_card exit 0; social_text exit 0; page_match PASS; thumb_open ok; upload preflight ok; upload.json `"privacy": "unlisted"`, `"thumbnail": "set after processing"`.
- The end card and the sign-off say litmustimes.com (the card's and the paper's line; ruling_lint passes them here). The description's line 1 is litmusreport.com.
- crosspost_record.py: see crosspost.log (exit 2 means the X and Facebook keys are missing in this environment).
- Site step: upload.json carries `site_entry`; the paper task adds it (this box has no access to the site repo).
