import json
R='/home/user/litmus-meter/pipeline/runs/deepdive-waltz-imminent-20261230'
q=lambda s:s
d=json.load(open('/home/user/litmus-private/litmus-client/src/components/deepdive/data/2026-12-30.json'))
W=[w['line'] for w in d['justFacts']['who']]; F=[f['text'] for f in d['justFacts']['facts']]
NBCI="https://www.nbcnews.com/politics/trump-administration/mike-waltz-declines-say-cuba-posed-imminent-threat-us-rcna616970"
NBCN="https://www.nbcnews.com/nightly-news/video/showdown-at-the-un-over-cuba-strikes-276059205939"
NBCU="https://www.nbcnews.com/video/u-n-ambassador-mike-waltz-addresses-cuba-strike-in-remarks-to-united-nations-276038725991"
CBS="https://www.cbsnews.com/video/un-ambassador-mike-waltz-doubles-down-on-trumps-decision-to-strike-cuba/"
DV="https://www.dvidshub.net/video/1006234/f-35-b-lightning-ii-take-off-puerto-rico"
card=lambda o,h,t:{"section":"belief","width":340,"card":{"outlet":o,"heat":h,"headline":t}}
jez=card("Jezebel",5.0,"It Sure Looks like We Bombed Cuba over *$100 Hobbyist* Drones")
dw=card("The Daily Wire",3.5,"Mike Waltz Goes *Scorched Earth* On Cuba’s Defenders At UN")
nn=card("NewsNation",1.0,"Do the alleged Cuban drones pose a true security threat to US?")
p={"id":"deepdive-waltz-imminent-2026-12-30","date":"2026-12-30","played_down":{"n":10,"of":59},
"title":{"lines":["Trump hit Cuba.","Was a threat","imminent?"]},
"event":{"terms":["Havana","strikes"],"why":"no statement that Cuba would attack"},
"page":{"html":"/tmp/dd/dd.html"},
"graphics":{"jez":jez,"dw":dw,"nn":nn},
"beats":[
 {"id":"b0","line":"Trump hit Cuba. Was a threat imminent?"},
 {"id":"facts","who":3,"line":"On Monday, US jets bombed Havana. Ambassador Mike Waltz defended it at the United Nations. Its chief, António Guterres, condemned the strikes as a violation of international law. Trump says the US found no statement that Cuba would attack, but something would have happened. Experts told NBC News the photos signal no critical threat. Drone maker Palmer Luckey says they could easily reach the US. Most Americans polled opposed the strikes.",
  "show":[*[{"quote":w,"in":"start","out":"trump-0.45"} for w in W],
   {"v":"jet","in":"start+2.0","out":"start+3.3"},
   {"v":"gut","in":"antónio-0.2","out":"antónio+1.2"},
   *[{"quote":f,"in":"trump-0.45","out":"experts-0.05"} for f in F[:2]],
   {"v":"jband","in":"trump-0.45","out":"experts-0.05","band":True},
   *[{"quote":f,"in":"experts-0.05","out":"end+0.3"} for f in F[3:]],
   {"v":"orange","in":"palmer+0.9","out":"palmer+2.3"},{"v":"luckey","in":"palmer-0.2","out":"palmer+0.9"}]},
 {"id":"cards","line":"Hot: Jezebel, hobbyist drones. The Daily Wire: scorched earth. Calm: NewsNation.",
  "show":[{"strip":"How hot it ran","in":"start","out":"end"},
   {"g":"jez","in":"start","out":"end","hl":[{"p":"$100 Hobbyist","on":"hobbyist","kind":"u"}]},
   {"g":"dw","in":"daily-0.4","out":"end","hl":[{"p":"Scorched Earth","on":"scorched","kind":"u"}]},
   {"g":"nn","in":"calm-0.2","out":"end"}]},
 {"id":"turn","line":"Read only Breitbart's report on Palmer Luckey, and you'd miss what Waltz was asked on NBC.",
  "show":[{"strip":"From Breitbart’s report alone, you’d think","in":"start","out":"miss-0.2"},
   {"quote":"The drones Trump showed could “easily” reach the United States","in":"start","out":"miss-0.2"},
   {"v":"poster","in":"miss-0.2","out":"end"}]},
 {"id":"v1","bite":"ask","line":"So yes or no, was the threat imminent?"},
 {"id":"count","line":"Only nine of fifty-nine reports say Trump acknowledged no sign of an attack. Ten played something down.",
  "show":[{"stat":"9 of 59","label":"No sign of an attack","in":"start","out":"ten-0.2"},
   {"strip":"10 of 59 reports played something down","in":"ten-0.2","out":"end"},
   {"stat":"10 of 59","label":"played something down","in":"ten-0.2","out":"end"}]},
 {"id":"answer","line":"Waltz said the threat was building. There was no immediate letter, he said.",
  "show":[{"quote":"Waltz said “the threat was building.”","in":"start","out":"end+0.3"},
   {"quote":"He said there was no “immediate letter” saying something would happen","in":"start+0.6","out":"end+0.3"}]},
 {"id":"v2","bite":"build","line":"The threat was building."},
 {"id":"close","line":"At the United Nations, Mike Waltz said damn right. Asked about an imminent threat, he would not say yes.",
  "show":[{"v":"room","in":"start","out":"mike-0.1"},{"v":"cbs","in":"mike-0.1","out":"asked+0.7"}]}],
"loop":{"question":"b0","answer":"answer","holds":["threat was building"],"held_fact":F[2]},
"footage":{
 "gut":{"clip":"/tmp/ft/nn-276059205939.mp4","url":NBCN,"source":"NBC News","start":22.9,"secs":2.0,"label":"António Guterres, Dec. 29","crop":[506,900,690,0]},
 "jband":{"clip":"/tmp/ft/f35.mp4","url":DV,"source":"US Marine Corps","start":5.5,"secs":8,"label":"F-35 jet, April 2026","focus":0.5,"band":True,"crop":[3840,960,0,600]},
 "jet":{"clip":"/tmp/ft/f35.mp4","url":DV,"source":"US Marine Corps","start":10.6,"secs":3.0,"label":"F-35 jet, April 2026","crop":[1214,2158,1380,0]},
 "orange":{"clip":"/tmp/ft/nn-276059205939.mp4","url":NBCN,"source":"NBC News","start":109.6,"secs":2.4,"label":"Photo Trump posted","crop":[962,900,40,0]},
 "luckey":{"clip":R+"/palmer-luckey.jpg","url":"https://commons.wikimedia.org/wiki/File:CES_2026_-_Palmer_Luckey_01_(cropped).jpg","source":"Xuthoria, CC BY-SA 4.0","secs":2,"label":"Palmer Luckey","crop":[866,1540,170,0]},
 "poster":{"clip":"/tmp/ft/cbsw.mp4","url":CBS,"source":"CBS News","start":20.0,"secs":4,"label":"Mike Waltz, Dec. 29","crop":[1010,818,560,0]},
 "ask":{"clip":"/tmp/ft/qstack.mp4","url":NBCI,"source":"NBC News","start":1.5,"secs":3.2,"label":"Welker and Waltz, Dec. 29","caption":"So yes or no, was the threat imminent?"},
 "build":{"clip":"/tmp/ft/astack.mp4","url":NBCI,"source":"NBC News","start":0.93,"secs":1.65,"label":"Mike Waltz, Dec. 29","caption":"The threat was building."},
 "room":{"clip":"/tmp/ft/nn-276059205939.mp4","url":NBCN,"source":"NBC News","start":16.2,"secs":2,"label":"U.N. Security Council, Dec. 29","crop":[962,900,480,0]},
 "cbs":{"clip":"/tmp/ft/cbsw.mp4","url":CBS,"source":"CBS News","start":53.5,"secs":4,"label":"Mike Waltz, Dec. 29","crop":[460,818,715,0]}},
"closing":{"beat":"close","payoff":{"lines":["“Damn right.”","Didn’t say","“imminent.”"],"hot":2,"in":"imminent"},
 "echo":{"text":"was damn right to give that order","cite":"Waltz at the U.N., Dec. 29","in":"threat"}},
"signoff":{"line":"litmus report dot com. Follow for the facts."},
"tiktok_caption":{"text":"Mike Waltz on Trump's Cuba strike: \"He was damn right to give that order.\" Was the threat imminent? \"The threat was building.\" Only 9 of 59 reports say Trump acknowledged no sign of an attack. 10 of 59 played something down. Full story: litmusreport.com","hashtags":["#Cuba","#Trump","#MikeWaltz","#News"]},
"thumbnail":{"cards":[jez["card"],dw["card"]],"hook":"One story. 59 reports.","punch":{"kind":"hook","why":"the franchise line Max asked for (12-18): one story, many reports; 59 reports on the page"},"theme":"teal",
 "faces":[{"photo":R+"/W000823.jpg","name":"Mike Waltz"},{"photo":R+"/donald-trump.jpg","name":"Donald Trump"}]},
"cold_open":{"clip":R+"/co-right.mp4","start":0.6,"secs":3.0,"label":"Mike Waltz, Dec. 29","source":"NBC News","caption":"Colleagues, he was damn right to give that order."},
"people":[{"name":n,"photo":R+"/"+f,"name_card":True} for n,f in (("Mike Waltz","W000823.jpg"),("Donald Trump","donald-trump.jpg"),("António Guterres","Ant-nio-Guterres.jpg"),("Palmer Luckey","palmer-luckey.jpg"))]}
json.dump(p,open(R+'/production.json','w'),indent=1,ensure_ascii=False)
p["tiktok_cover"]={"tag":"Daily Deep Dive","layout":"house","photo":R+"/waltz-un.jpg","name":"Mike Waltz","source":"U.N., Dec. 29","quote":"He was damn right to give that order","said":"Colleagues, he was damn right to give that order.","question":"Was a threat from Cuba imminent?"}
json.dump(p,open(R+'/production.json','w'),indent=1,ensure_ascii=False)
