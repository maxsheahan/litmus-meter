import json,sys
p=sys.argv[1];g=json.load(open(p))
E={1:"0:00 Donald Trump on camera, 'We'll probably make a deal with Canada', 3.0 s; the title card is the thumbnail and names Trump and Canada; Just the facts follows",
2:"Asks 'a cut or a raise?' at the title; the answer beat says it is a raise, 25 to 35 percent; the close repeats it in title type",
3:"'Read only The Hill's headline, and you'd think the tariff on Canadian cars is coming down', with that headline on screen",
4:"The turn is a number from the page: the tariff in force is 25 percent, quoted from the proclamation fact, so 35 is a raise",
5:"The Daily Beast 3.5, NBC News 2.5, Fox Business 1.2 on one screen, spread 2.3; hot, warm and calm all said",
6:"6 of 12 played something down and 9 of 12 warn of harm, both printed on the page, both voiced and shown",
7:"plan.py dwell check passed for every quote, strip and echo",
8:"Theme leads the title; thumb_open ok on the final file",
9:"Payoff in title type with the page's own words under it, voiced sign-off over a moving end card",
10:"checks.json: no sparse screen over the limit",11:"1080x1920, render PASS with every timeline point in the safe box; 88.3 s, under 90",
12:"checks.json: no still stretch over the limit, no blank frame",
13:"Sentences about who did what; Trump, Carney and Ford named. The heat line is short labels with outlet and hot word. Whisper transcript matches the script",
14:"check_production PASS against the page (12 reports, 12 outlets); the nine unread outlets are in the description",
15:"It says the rate is less than Trump threatened as well as a raise; Carney's and Ford's answers and Canada's own tariffs on American goods are all said; The Hill's headline is shown whole, including the 50 percent threat",
16:"Ends on 'there's no start date yet' and then only the sign-off",17:"checks.json: loudness in range; bed untouched; av_sync PASS on the sound clip",
18:"Both cards word for word with heat; hook 'One story. 12 reports.'; punch_text ok",
19:"The contradiction is the punch: he raises the tariff, then says they will probably make a deal",
20:"cold_open: loops to the opener's first frame",21:"polish: crisp check clean",22:"polish: facts card check clean; dark card, orange tab, faces",
23:"polish: flash check clean; dwell check passed",24:"polish: hook gap check clean",25:"polish: one theme onset",
26:"Trump, Carney and Ford each have a photo and name card; Trump and Carney are on camera with name labels",
27:"tiktok_cover check ok; split layout, 'Tariff: cut or raise?'; pair check ok",
28:"Carney as Carney is named, the Detroit-Windsor bridge under the cross-border rule, new cars under the tariff line, Trump as Trump signs, both flags at the close; no private person's face; the deal line is one people would repeat",
29:"Half the headlines say lowers and half say raises, so a stranger would ask it; the answer comes after 55%",
30:"Judged from stills, transcript and timeline, not by ear: eight shots, cuts on the theme's beat"}
for k,r in g["rows"].items(): r["score"]=2;r["evidence"]=E[int(k)]
json.dump(g,open(p,"w"),indent=1,ensure_ascii=False)
