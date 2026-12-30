exec(open('/home/user/litmus-meter/pipeline/runs/deepdive-waltz-imminent-20261230/make_production.py').read())
full=p
C=R+'/cut30'
c={"id":"deepdive-waltz-imminent-dd30-2026-12-30","date":"2026-12-30","played_down":{"n":10,"of":59},
"title":{"lines":["Did Cuba pose","an imminent","threat, Waltz?"]},
"event":full["event"],"page":full["page"],"graphics":full["graphics"],
"beats":[{"id":"b0","line":"Did Cuba pose an imminent threat, Waltz?"},
 {"id":"b1","line":"Kristen Welker asked. Litmus read 59 reports: hot Jezebel, calm NewsNation.","show":[
  {"stat":"59 reports","label":"read","in":"start","out":"hot-0.1"},
  {"g":"jez","in":"hot-0.1","out":"end","hl":[{"p":"$100 Hobbyist","on":"jezebel","kind":"u"}]},
  {"g":"dw","in":"jezebel+0.3","out":"end"},
  {"g":"nn","in":"calm-0.1","out":"end"}]},
 {"id":"v1","bite":"build","line":"The threat was building."},
 {"id":"b2","line":"Ten of 59 played something down. Mike Waltz never said yes.","show":[
  {"strip":"10 of 59 reports played something down","in":"start","out":"mike-0.2"},
  {"stat":"10 of 59","label":"played something down","in":"start","out":"mike-0.2"}]}],
"footage":{"build":full["footage"]["build"]},
"closing":{"beat":"b2","payoff":{"lines":["He said","“building.”","Not yes."],"hot":2,"in":"mike-0.2"},
 "echo":{"text":"the threat was building","cite":"Waltz on NBC, Dec. 29","in":"mike+0.1"}},
"signoff":{"line":"Was Donald Trump right to hit Cuba?"},
"tiktok_caption":{"text":"Kristen Welker to Mike Waltz: \"So yes or no, was the threat imminent?\" Waltz: \"The threat was building.\" 10 of 59 reports played something down. Full story: litmusreport.com","hashtags":["#Cuba","#Trump","#MikeWaltz","#News"]},
"thumbnail":full["thumbnail"],
"cold_open":{"clip":"/tmp/ft/qstack.mp4","start":1.5,"secs":4.0,"label":"Welker asks Waltz, Dec. 29","source":"NBC News","caption":"So yes or no, was the threat imminent?"},
"people":full["people"],"format":"dd30",
"tiktok_cover":{"tag":"Daily Deep Dive","layout":"split","question":"Yes or no, Waltz?","sides":[
 {"photo":C+"/welker.jpg","face":{"cx":429,"top":300,"chin":644},"name":"Welker","quote":"was the threat imminent?","said":"So yes or no, was the threat imminent?"},
 {"photo":C+"/waltz.jpg","face":{"cx":472,"top":320,"chin":751},"name":"Waltz","quote":"The threat was building","said":"The threat was building."}]}}
json.dump(c,open(C+'/production.json','w'),indent=1,ensure_ascii=False)
json.dump(c["tiktok_cover"],open(C+'/cover.json','w'),indent=1,ensure_ascii=False)
c["tiktok_cover"]=json.load(open("/tmp/qWteal.json")); json.dump(c,open(C+"/production.json","w"),indent=1,ensure_ascii=False)
