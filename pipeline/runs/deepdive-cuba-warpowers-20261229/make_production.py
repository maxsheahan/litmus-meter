import json,sys
R='/home/user/litmus-meter/pipeline/runs/deepdive-cuba-warpowers-20261229/'
D=json.load(open('/home/user/litmus-private/litmus-client/src/components/deepdive/data/2026-12-29.json'))
jf=D['justFacts']; W=[w['line'] for w in jf['who']]; F=[f['text'] for f in jf['facts']]
CBSW='https://www.cbsnews.com/video/trump-says-cuba-will-be-free-and-us-may-go-all-the-way-after-limited-strike-on-island/'
CBSL='https://www.cbsnews.com/live-updates/cuba-trump-us-military-strikes-havana/'
NB='https://www.nbcnews.com/politics/donald-trump'
DV='https://www.dvidshub.net/video/1006234/f-35-b-lightning-ii-take-off-puerto-rico'
JX='https://x.com/RepJeffries/status/2137631723227857311'
def q(t,a,b): return {"quote":t,"in":a,"out":b}
def v(n,a,b,band=False):
    d={"v":n,"in":a,"out":b}
    if band:d["band"]=True
    return d
SX="marco-2.6"; SY="marco+9.05"
S1,S2,S3,S4="start","start+9.3","start+17.4","start+26.0"
prod={
"id":"deepdive-cuba-warpowers-2026-12-29","date":"2026-12-29","played_down":{"n":26,"of":84},
"title":{"lines":["Did Trump see","an attack from","Cuba coming?"]},
"event":{"terms":["Havana","war powers"],"why":"did not seek authorization from Congress"},
"page":{"html":"/tmp/dd/dd.html"},
"graphics":{
 "tnr":{"section":"belief","width":340,"card":{"outlet":"The New Republic","heat":4.1,"headline":"Trump *Blew Up* His Cuba *Excuse* Before He Even Struck"}},
 "blz":{"section":"belief","width":340,"card":{"outlet":"The Blaze","heat":3.5,"headline":"'Trump war machine': Democrats *rage* over Cuba strike, vow to rein in president"}},
 "hil":{"section":"belief","width":340,"card":{"outlet":"The Hill","heat":1.0,"headline":"Trump on Cuba: ‘We may go all the way’"}}},
"beats":[
 {"id":"b0","line":"Did Trump see an attack from Cuba coming?"},
 {"id":"facts","who":5,"line":"Monday, US jets struck Havana. Donald Trump says: we're not finished. Hakeem Jeffries plans a war powers resolution in the House, Chuck Schumer in the Senate. Republican Mike Lee asks: why no declaration of war? Marco Rubio calls Cuba's drones simply intolerable. On December 24, Trump did not know if Cuba was making weapons. The administration did not seek authorization from Congress. Democrats take over both chambers January 3.",
  "show":[q(w,"start",SX) for w in W]+[v("jband","start","start+3.4",True),v("jet","start+3.4","start+4.7"),v("jband3","start+4.7","start+9.7",True),v("jeff","hakeem-0.1","hakeem+1.2"),v("doors","chuck-0.1","chuck+1.2"),v("rubio","marco+1.1","marco+2.4")]+
   [q(F[i],SX,SY) for i in (0,2)]+[q(F[i],SY,"end+0.3") for i in (3,4)]+[v("drone","marco+7.75",SY),v("jeff3","democrats-0.1","democrats+1.2")]},
 {"id":"cards","line":"Hot: The New Republic, Blew Up. The Blaze: rage. Calm: The Hill.",
  "show":[{"strip":"How hot it ran","in":"start","out":"end"},
   {"g":"tnr","in":"start","out":"end","hl":[{"p":"Blew Up","on":"blew","kind":"u"}]},
   {"g":"blz","in":"blaze-0.3","out":"end","hl":[{"p":"rage","on":"rage","kind":"u"}]},
   {"g":"hil","in":"hill-0.3","out":"end"}]},
 {"id":"turn","line":"Read only Fox News's headline, and you'd miss how Trump explained it.",
  "show":[v("jband2","start","end+0.3",True),{"strip":"From Fox News’s headline alone, you’d think","in":"start","out":"end+0.3"},
   q("The operation went perfectly, and Cuba has been warned.","start","end+0.3")]},
 {"id":"v1","bite":"threat","line":"It was a direct threat to our homeland."},
 {"id":"answer","line":"Trump said the US had found no statement that Cuba would attack. But, he said, something would have happened at some point.",
  "show":[q(F[1].split(". He")[0]+".","start","start+5.8"),q("He"+F[1].split(". He")[1],"start+5.8","end+0.3")]},
 {"id":"count","line":"Only twenty-three of eighty-four reports carry that. Twenty-six played something down.",
  "show":[{"stat":"23 of 84","label":"No plan to attack found","in":"start","out":"twenty-six-0.2"},
          {"strip":"26 of 84 reports played something down","in":"twenty-six-0.2","out":"end"},{"stat":"26 of 84","label":"played something down","in":"twenty-six-0.2","out":"end"}]},
 {"id":"close","line":"Next week, Hakeem Jeffries acts in the House. Donald Trump calls Cuba a direct threat. But no plan to attack found.",
  "show":[v("jeff2","start","donald-0.15"),v("press","donald-0.15","donald+1.9")]}],
"loop":{"question":"b0","answer":"answer","holds":["found no statement"],"held_fact":F[1]},
"footage":{
 "jband":{"clip":"/tmp/ft/f35.mp4","url":DV,"source":"US Marine Corps","start":5.5,"secs":6.0,"label":"F-35 jet, April 2026","focus":0.5,"band":True,"crop":[3840,960,0,600]},
 "jband3":{"clip":"/tmp/ft/f35.mp4","url":DV,"source":"US Marine Corps","start":21.3,"secs":6.2,"label":"F-35 jets, April 2026","focus":0.5,"band":True,"crop":[3840,960,0,600]},
 "jband2":{"clip":"/tmp/ft/f35.mp4","url":DV,"source":"US Marine Corps","start":5.5,"secs":6.8,"label":"F-35 jet, April 2026","focus":0.5,"band":True,"crop":[3840,960,0,600]},
 "jet":{"clip":"/tmp/ft/f35.mp4","url":DV,"source":"US Marine Corps","start":10.6,"secs":3.0,"label":"F-35 jet, April 2026","crop":[1214,2158,1380,0]},
 "jeff":{"clip":"/tmp/ft/x-2137631723227857311.mp4","url":JX,"source":"Hakeem Jeffries on X","start":25.5,"secs":3,"label":"Hakeem Jeffries, Dec. 28","crop":[606,1080,565,0]},
 "jeff3":{"clip":"/tmp/ft/x-2137631723227857311.mp4","url":JX,"source":"Hakeem Jeffries on X","start":28.5,"secs":2.5,"label":"Hakeem Jeffries, Dec. 28","crop":[606,1080,565,0]},
 "jeff2":{"clip":"/tmp/ft/x-2137631723227857311.mp4","url":JX,"source":"Hakeem Jeffries on X","start":19.2,"secs":6,"label":"Hakeem Jeffries, Dec. 28","crop":[606,1080,565,0]},
 "rubio":{"clip":"/tmp/ft/cbs-way.mp4","url":CBSW,"source":"CBS News","start":60.0,"secs":3,"label":"Marco Rubio, Dec. 28","crop":[446,794,480,0]},
 "drone":{"clip":"/tmp/ft/cbs-a.mp4","url":CBSL,"source":"CBS News","start":82.0,"secs":1.8,"label":"White House photo of a drone","crop":[446,794,850,0]},
 "doors":{"clip":"/tmp/ft/nbc-nn_ggu_politcal_fallou.mp4","url":NB,"source":"NBC News","start":19.4,"secs":1.6,"label":"Chuck Schumer","crop":[504,896,740,0]},
 "press":{"clip":"/tmp/ft/cbs-a.mp4","url":CBSL,"source":"CBS News","start":143.2,"secs":2.4,"label":"Mar-a-Lago, Dec. 28","crop":[446,794,560,0]},
 "threat":{"clip":"/tmp/ft/nbc-nbc_spec_trump_cuba_st.mp4","url":NB,"source":"NBC News","start":308.22,"secs":2.42,"label":"Donald Trump, Dec. 28","crop":[478,850,722,0],"caption":"It was a direct threat to our homeland."}},
"closing":{"beat":"close","payoff":{"lines":["“A direct","threat.”","No plan to","attack found."],"hot":3,"in":"donald+1.9"},
 "echo":{"text":"something would have happened at some point","cite":"Trump on Cuba, Dec. 28","in":"donald+2.7"}},
"signoff":{"line":"litmus report dot com. Follow for the facts."},
"tiktok_caption":{"text":"Donald Trump on Cuba: \"We may go all the way.\" He called the weapons there \"a direct threat to our homeland.\" He also said the US had found no statement that Cuba would attack. 26 of 84 reports played something down. Hakeem Jeffries plans a war powers resolution next week. Full story: litmusreport.com","hashtags":["#Cuba","#Trump","#Jeffries","#News"]},
"thumbnail":{"cards":[{"outlet":"The New Republic","heat":4.1,"headline":"Trump *Blew Up* His Cuba *Excuse* Before He Even Struck"},{"outlet":"The Blaze","heat":3.5,"headline":"'Trump war machine': Democrats *rage* over Cuba strike, vow to rein in president"}],
 "hook":"One story. 84 reports.","punch":{"kind":"hook","why":"the franchise line Max asked for (12-18): one story, many reports; 84 reports on the page"},"theme":"blue","faces":[{"photo":R+"donald-trump.jpg","name":"Donald Trump"},{"photo":R+"J000294.jpg","name":"Hakeem Jeffries"}]},
"cold_open":{"clip":R+"co-way.mp4","start":0.5,"secs":4.65,"label":"Trump on Cuba, Dec. 28","source":"CBS News","caption":"Well, we may go all the way, you know? We may go\u200b\u200b\u200b all the way."},
"people":[{"name":n,"photo":R+p,"name_card":True} for n,p in [("Donald Trump","donald-trump.jpg"),("Hakeem Jeffries","J000294.jpg"),("Chuck Schumer","S000148.jpg"),("Mike Lee","L000577.jpg"),("Marco Rubio","R000595.jpg")]]}
json.dump(prod,open(R+'production.json','w'),ensure_ascii=False,indent=1)
c=dict(prod); c['id']="deepdive-cuba-warpowers-dd30-2026-12-29"; c['format']="dd30"
c['title']={"lines":["Can Congress","stop Donald","Trump on Cuba?"]}
c['event']={"terms":["Cuba","war powers"],"why":"war powers"}
c['beats']=[
 {"id":"b0","line":"Can Congress stop Donald Trump on Cuba?"},
 {"id":"b1","line":"Litmus read 84 reports: hot Blaze, calm Hill.","show":[
  {"stat":"84 reports","label":"read","in":"start","out":"hot-0.1"},
  {"g":"blz","in":"hot-0.1","out":"end","hl":[{"p":"rage","on":"blaze","kind":"u"}]},
  {"g":"tnr","in":"blaze+0.4","out":"end"},
  {"g":"hil","in":"calm-0.1","out":"end"}]},
 {"id":"v1","bite":"free","line":"But we are prepared to go. Cuba will be free."},
 {"id":"b2","line":"Twenty-six of 84 played something down. Jeffries moves next week.","show":[
  {"strip":"26 of 84 reports played something down","in":"start","out":"jeffries-0.2"},
  {"stat":"26 of 84","label":"played something down","in":"start","out":"jeffries-0.2"}]}]
c.pop('loop',None)
c["footage"]={"free":{"clip":"/tmp/ft/cbs-way.mp4","url":CBSW,"source":"CBS News","start":162.62,"secs":2.62,"label":"Donald Trump, Dec. 28","crop":[446,794,690,0],"caption":"But we are prepared to go. Cuba will be free."}}
c['closing']={"beat":"b2","payoff":{"lines":["The House","moves","next week."],"hot":3,"in":"jeffries-0.2"},
 "echo":{"text":"we’re not finished","cite":"Trump on Cuba, Dec. 28","in":"jeffries+0.5"}}
c['signoff']={"line":"Should Congress stop Donald Trump?"}
c['tiktok_caption']={"text":"Donald Trump: \"We may go all the way.\" And: \"Cuba will be free.\" Hakeem Jeffries plans a war powers resolution next week. 26 of 84 reports played something down. Full story: litmusreport.com","hashtags":["#Cuba","#Trump","#Jeffries","#News"]}
c['thumbnail']=dict(prod['thumbnail'],theme="teal")
c['cold_open']=dict(prod['cold_open'])
json.dump(c,open(R+'cut30/production.json','w'),ensure_ascii=False,indent=1)
for p,cv in (('production.json','cover.json'),('cut30/production.json','cut30/cover.json')):
    d=json.load(open(R+p)); d['tiktok_cover']=json.load(open(R+cv)); json.dump(d,open(R+p,'w'),ensure_ascii=False,indent=1)
