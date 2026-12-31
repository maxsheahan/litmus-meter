import json,os
R="/home/user/litmus-meter/pipeline/runs/deepdive-iran-weighs-20261231"
AJ="https://www.aljazeera.com/video/newsfeed/2026/12/5/iran-cant-hit-us-soil-but-it-can-bomb-us-bases-araghchi-at-doha-forum"
CBS="https://www.cbsnews.com/video/trump-rubio-and-other-speak-after-us-strikes-on-cuba-special-report/"
W=["Donald Trump is the president. He said on Dec. 22 that he would decide on Iran if it did not “virtually surrender,” and that there was “no immediate plan.”",
"JD Vance is the vice president. He co-wrote a letter this month urging Iran to resume talks. After the midterm elections he wrote, “The reason we lost is the war.”",
"Scott Bessent is the Treasury secretary and leads the effort to isolate Iran’s economy. He is among those asking if new strikes would raise energy prices.",
"Abbas Araghchi is Iran’s foreign minister. He said on Dec. 31 that Iran was “ready for war” and that it was serious about a diplomatic end to the war."]
F=["On Dec. 22 Trump said there was “no immediate plan” to strike Iran. On Dec. 30 senior officials met at his Mar-a-Lago home to discuss what a return to major combat might look like.",
"Two U.S. officials said on Dec. 30 that Trump was weighing a return to major combat against Iran within days. No decision had been made, a U.S. official said.",
"A U.S. official told Axios that the aim of new strikes would be to “try and get the Iranians back to the negotiating table.”",
"Trump’s advisers are divided. Some officials say there is no reason to believe more bombing would bring Iran to talks or stop its attacks on ships near the Strait of Hormuz.",
"Brent crude, the main world oil price, rose more than 6 percent on Thursday, Dec. 31, to around $90 a barrel, on reports that Trump was considering new strikes."]
q=lambda t,i,o:{"quote":t,"in":i,"out":o}
v=lambda n,i,o,**k:{"v":n,"in":i,"out":o,**k}
g=lambda n,i,o,p=None,on=None:{"g":n,"in":i,"out":o,**({"hl":[{"p":a,"on":b,"kind":"u"} for a,b in p]} if p else {})}
def clip(f,url,src,start,secs,label,crop,**k): return {"clip":f if f[0]=="/" else "/tmp/ft/"+f,"url":url,"source":src,"start":start,"secs":secs,"label":label,"crop":crop,**k}
BEAST={"outlet":"The Daily Beast","heat":3.5,"headline":"Trump *Goons* in Conflict as President *Plots* His Next War Move"}
BB={"outlet":"Raw Story","heat":2.1,"headline":"Trump 'trapped himself' in 'self-made crisis' as insiders split over risky gamble"}
FOX={"outlet":"Fox News","heat":1.0,"headline":"Trump convenes national security meeting at Mar-a-Lago to weigh Iran move"}
card=lambda c:{"section":"belief","width":340,"card":c}
P={"id":"deepdive-iran-weighs-2026-12-31","date":"2026-12-31","played_down":{"n":5,"of":13},
"title":{"lines":["Trump may hit","Iran again.","Would it work?"]},
"event":{"terms":["Iran","Mar-a-Lago"],"why":"get Iran back to the negotiating table"},
"page":{"html":"/tmp/dd/dd-filled.html"},
"graphics":{"beast":card(BEAST),"bb":card(BB),"fox":card(FOX)},
"beats":[
{"id":"b0","line":"Trump may hit Iran again. Would it work?"},
{"id":"facts","who":4,"line":"Last week, President Trump said there was no immediate plan. Vice President Vance says the war cost them the midterms. Scott Bessent leads the push to isolate Iran's economy. Iran's foreign minister, Abbas Araghchi, says Iran is ready for war, and serious about ending it. On Wednesday, officials met at Trump's home, Mar-a-Lago. He was weighing major combat within days. Nothing was decided. One US official says the aim is to get Iran back to the negotiating table.",
"show":[q(W[0],"start","foreign-0.6"),q(W[1],"start","foreign-0.6"),q(W[2],"start","foreign-0.6"),v("lincoln","war-0.1","war+1.3"),
q(W[3],"foreign-0.6","weighing-0.5"),q(F[0],"foreign-0.6","weighing-0.5"),v("doha","serious-0.6","serious+0.6"),
q(F[1],"weighing-0.5","end+0.3"),q(F[2],"weighing-0.5","end+0.3"),q(F[4],"weighing-0.5","end+0.3"),v("podium","aim-0.1","aim+1.1")]},
{"id":"cards","line":"Hot: The Daily Beast, goons and plots. Warm: Raw Story. Calm: Fox News.",
"show":[{"strip":"How hot it ran","in":"start","out":"end"},g("beast","start","end",[("Goons","goons"),("Plots","plots")]),g("bb","warm-0.2","end"),g("fox","calm-0.2","end")]},
{"id":"turn","line":"Read only Breitbart's report on Israel's high alert, and you'd miss the doubts inside Trump's own team.",
"show":[{"strip":"From Breitbart’s report alone, you’d think","in":"start","out":"miss-0.2"},q("try and get the Iranians back to the negotiating table","start","miss-0.2"),v("launch","miss-0.2","end")]},
{"id":"v1","bite":"final","line":"And Iran is in its final period."},
{"id":"answer","line":"But some of Trump's own officials say there is no reason to believe more bombing would bring Iran to talks. And not one of the reports we read gives both the aim and that doubt.",
"show":[q(F[3],"start","both+0.5"),v("smoke","bombing-0.1","bombing+0.8"),{"stat":"0 of 13","label":"reports give both","in":"both+0.5","out":"end"}]},
{"id":"count","line":"Five of thirteen played something down.",
"show":[{"strip":"5 of 13 reports played something down","in":"start","out":"end"},{"stat":"5 of 13","label":"played something down","in":"start","out":"end"}]},
{"id":"close","line":"So the strikes are meant to restart talks. No report we read explains how.",
"show":[v("jets","start","no-0.15")]}],
"loop":{"question":"b0","answer":"answer","holds":["no reason to believe"],"held_fact":F[3]},
"footage":{
"doha":clip("aj-doha.mp4",AJ,"Al Jazeera",24.0,2.0,"Abbas Araghchi, Dec. 5",[456,810,62,0]),
"podium":clip("presser28.mp4",CBS,"CBS News",613.7,2.0,"Mar-a-Lago, Dec. 28",[458,814,720,0]),
"lincoln":clip("lincoln.mp4","https://www.dvidshub.net/video/1000075","US Navy",2,2,"US carrier, March 2026",[608,1080,60,0]),
"smoke":clip("epic1.mp4","https://www.dvidshub.net/video/997733/us-forces-launch-operation-epic-fury","US Central Command",13.0,2,"Missile launch, Feb. 28",[608,1080,700,0]),
"launch":clip("tlam.mp4","https://www.dvidshub.net/video/997765","US Navy",30,4,"Tomahawk launch, March 2026",[810,1440,420,0]),
"final":clip("presser28.mp4",CBS,"CBS News",626.95,3.45,"Donald Trump, Dec. 28",[458,814,720,0],caption="And Iran is in its final period."),
"jets":clip("epic1.mp4","https://www.dvidshub.net/video/997733/us-forces-launch-operation-epic-fury","US Central Command",0.4,4,"US carrier, Feb. 28",[608,1080,600,0])},
"closing":{"beat":"close","payoff":{"lines":["The aim: talks.","No report","says how."],"hot":2,"in":"how"},
"echo":{"text":"No report we read explains how new strikes would bring Iran to talks.","cite":"Litmus Deep Dive, Dec. 31","in":"restart"}},
"signoff":{"line":"litmus report dot com. Follow for the facts."},
"tiktok_caption":{"text":"Trump on Iran, Dec. 22: \"There's no immediate plan.\" Eight days later he was weighing major strikes. A U.S. official says the aim is talks. Some of Trump's own officials see no reason to believe it would work. 0 of 13 reports give both the aim and the doubt. Full story: litmusreport.com","hashtags":["#Trump","#Iran","#Araghchi","#News"]},
"thumbnail":{"cards":[BEAST,FOX],"hook":"One story. 13 reports.","punch":{"kind":"hook","why":"the franchise line Max asked for (12-18): one story, many reports; 13 reports on the page"},"theme":"teal",
"faces":[{"photo":R+"/donald-trump.jpg","name":"Donald Trump"},{"photo":R+"/Abbas-Araghchi.jpg","name":"Abbas Araghchi"}]},
"cold_open":{"clip":R+"/co-noplan.mp4","start":0,"secs":3.3,"label":"Donald Trump, Dec. 22","source":"NBC News","caption":"There's no immediate plan. I'm not looking for anything immediate."},
"people":[{"name":n,"photo":R+"/"+f,"name_card":True} for n,f in [("Donald Trump","donald-trump.jpg"),("JD Vance","jd-vance.jpg"),("Scott Bessent","Scott-Bessent.jpg"),("Abbas Araghchi","Abbas-Araghchi.jpg")]],
"tiktok_cover":{"tag":"Daily Deep Dive","layout":"house","photo":R+"/trump-dec22-wide.jpg","name":"Donald Trump","source":"Dec. 22, on Iran","quote":"There's no immediate plan","said":"There's no immediate plan. I'm not looking for anything immediate.","question":"Would new strikes on Iran work?"}}
json.dump(P,open(R+"/production.json","w"),indent=1,ensure_ascii=False)
