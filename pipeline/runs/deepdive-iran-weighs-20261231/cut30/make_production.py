exec(open('/home/user/litmus-meter/pipeline/runs/deepdive-iran-weighs-20261231/make_production.py').read())
C=R+'/cut30'
c={"id":"deepdive-iran-weighs-dd30-2026-12-31","date":"2026-12-31","played_down":{"n":5,"of":13},
"title":{"lines":["Is Trump about","to strike Iran","again?"]},
"event":P["event"],"page":P["page"],"graphics":P["graphics"],
"beats":[{"id":"b0","line":"Is Trump about to strike Iran again?"},
 {"id":"b1","line":"Litmus read 13 reports: hot Daily Beast, calm Fox News.","show":[
  {"stat":"13 reports","label":"read","in":"start","out":"hot-0.1"},
  g("beast","hot-0.1","end",[("Goons","beast"),("Plots","beast")]),g("bb","beast+0.4","end"),g("fox","calm-0.1","end")]},
 {"id":"v1","bite":"noplan","line":"There's no immediate plan. I'm not looking for anything immediate."},
 {"id":"b2","line":"Five of 13 played something down. Trump's own team is split.","show":[
  {"strip":"5 of 13 reports played something down","in":"start","out":"trump's-0.2"},
  {"stat":"5 of 13","label":"played something down","in":"start","out":"trump's-0.2"}]}],
"footage":{"noplan":clip(C+"/noplan-clean.mp4","https://www.nbcnews.com/video/shorts/trump-and-eisenkot-discuss-iran-at-mar-a-lago-meeting-275770437965","NBC News",0.0,3.3,"Donald Trump, Dec. 22",[1080,1920,0,0],caption="There's no immediate plan. I'm not looking for anything immediate.")},
"closing":{"beat":"b2","payoff":{"lines":["Not decided.","His own team","is split."],"hot":2,"in":"trump's-0.2"},
 "echo":{"text":"Trump’s advisers are divided.","cite":"Litmus Deep Dive, Dec. 31","in":"trump's+0.1"}},
"signoff":{"line":"Should Donald Trump strike Iran again?"},
"tiktok_caption":{"text":"Donald Trump, Dec. 28: \"Iran is in its final period.\" Six days earlier: \"There's no immediate plan.\" 5 of 13 reports played something down. Full story: litmusreport.com","hashtags":["#Iran","#Trump","#News"]},
"thumbnail":P["thumbnail"],
"cold_open":{"clip":C+"/co-final.mp4","start":0,"secs":3.45,"label":"Donald Trump, Dec. 28","source":"CBS News","caption":"And Iran is in its final period."},
"people":P["people"][:1],"format":"dd30"}
c["tiktok_cover"]=json.load(open(C+"/cover.json"))
json.dump(c,open(C+'/production.json','w'),indent=1,ensure_ascii=False)
