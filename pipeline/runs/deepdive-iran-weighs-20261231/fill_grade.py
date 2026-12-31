import json,sys
p=sys.argv[1];g=json.load(open(p))
E={1:"0:00 Donald Trump on camera, 'There's no immediate plan', 3.3 s; the title card is the thumbnail and names Trump and Iran; Just the facts follows",
2:"Asks 'Would it work?' at 0:06; the close answers: the aim is talks, no report says how",
3:"'Read only Breitbart's report on Israel's high alert, and you'd miss the doubts inside Trump's own team', with the Breitbart quote on screen",
4:"The omitted fact is quoted in full: some officials say there is no reason to believe more bombing would bring Iran to talks; then 0 of 13 reports give both",
5:"The Daily Beast 3.5, Raw Story 2.1, Fox News 1.0 on one screen, spread 2.5; hot and calm both said",
6:"0 of 13 (give both the aim and the doubt) and 5 of 13 (played something down), both printed on the page",
7:"plan.py dwell check passed for every quote, strip and echo; the four-person facts card is dense but was read at full size",
8:"Theme leads the title; thumb_open ok on the final file",
9:"Payoff in title type with the page's own sentence under it, voiced sign-off over a moving end card",
10:"checks.json: longest sparse screen 0.13 s",11:"1080x1920, render PASS with every timeline point in the safe box; 89.9 s, under 90",
12:"checks.json: longest still stretch 1.87 s, no blank frame",
13:"Sentences about who did what; Trump, Vance, Bessent and Araghchi named. The card lines are short labels with outlet and hot words. Whisper transcript matches the script",
14:"check_production PASS against the page (13 reports, 8 outlets); the ten unread outlets are in the description",
15:"The aim is given in the official's own words before the doubt; Araghchi's readiness for war and wish to end it are both said; Trump speaks for himself twice. No report from the right ran above 1.8 today, so the hot card is from the left",
16:"Ends on 'No report we read explains how' and then only the sign-off",17:"-14.6 LUFS, peak -2.5; bed untouched; mix checks pass; av_sync PASS on both sound clips",
18:"Both cards word for word with heat; hook 'One story. 13 reports.'; punch_text ok",
19:"A serious story: the contradiction is the punch, 'no immediate plan' then 'its final period' six days later",
20:"cold_open: loops to the opener's first frame",21:"polish: crisp check clean",22:"polish: facts card check clean; dark card, orange tab, faces",
23:"polish: flash check clean; dwell check passed; the source's own white flash after the opener was cut before it shows",24:"polish: hook gap check clean",25:"polish: one theme onset",
26:"Trump, Vance, Bessent and Araghchi each have a photo beside their line; Trump and Araghchi are on camera with name labels",
27:"tiktok_cover check ok; house layout, 'There's no immediate plan'; pair check ok; clears the 14-day variety gate",
28:"A US carrier under the war line, Araghchi as his words are read, Trump at Mar-a-Lago, a Tomahawk launch under the doubts, jets under the strikes line; 'Iran is in its final period' is a line people would repeat",
29:"A stranger would ask it on hearing of new strikes; the answer comes after 55% and is that some of Trump's own officials doubt it",
30:"Judged from stills, transcript and timeline, not by ear: eight shots, no still over 1.9 s, cuts on the theme's beat"}
for k,r in g["rows"].items(): r["score"]=2;r["evidence"]=E[int(k)]
json.dump(g,open(p,"w"),indent=1,ensure_ascii=False)
