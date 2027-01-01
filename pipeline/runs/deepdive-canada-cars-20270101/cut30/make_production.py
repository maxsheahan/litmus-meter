import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','make_production.py')).read().replace("os.path.abspath(__file__)","os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','x')"))
R=os.path.abspath(R);C=R+'/cut30'
c={"id":"deepdive-canada-cars-dd30-2027-01-01","date":"2027-01-01","played_down":P["played_down"],
"title":{"lines":["Trump's Canada","tariff: cut,","or raise?"]},
"event":{"terms":["Canada tariff"],"why":"up from 25"},"page":P["page"],"graphics":{k:P["graphics"][k] for k in ("beast","nbc","fox")},
"beats":[{"id":"b0","line":"Trump's Canada tariff: cut, or raise?"},
 {"id":"b1","line":"Litmus read 12 reports: hot Daily Beast, calm Fox Business.","show":[
  {"stat":"12 reports","label":"read","in":"start","out":"hot-0.1"},
  g("beast","hot-0.1","end",[("Revenge","beast"),("Unhinged","beast")]),g("nbc","beast+0.4","end"),g("fox","calm-0.1","end")]},
 {"id":"v1","bite":"deal","line":"We'll probably make a deal with Canada."},
 {"id":"b2","line":f"{PW} of 12 played something down. It's a raise: up from 25.","show":[
  {"strip":f"{PD} of 12 reports played something down","in":"start","out":"it's-0.1"},
  {"stat":f"{PD} of 12","label":"played something down","in":"start","out":"it's-0.1"}]}],
"footage":{"deal":P["footage"]["deal"]},
"closing":{"beat":"b2","payoff":{"lines":["It's a raise:","35%, up","from 25%."],"hot":2,"in":"it's-0.1"},
 "echo":{"text":"Less than threatened, more than before","cite":"Litmus Deep Dive, Jan. 1","in":"raise"}},
"signoff":{"line":"Should Mark Carney make a deal with Donald Trump?"},
"tiktok_caption":{"text":f"Mark Carney, Dec. 15: \"We're not going to sign a bad deal.\" Donald Trump, Dec. 31, after raising the tariff on Canadian cars to 35% from 25%: \"We'll probably make a deal with Canada.\" {PD} of 12 reports played something down. Full story: litmusreport.com","hashtags":["#Carney","#Trump","#Canada","#News"]},
"thumbnail":P["thumbnail"],
"cold_open":{"clip":C+"/co-baddeal.mp4","start":0,"secs":3.0,"label":"Mark Carney, Dec. 15","source":"CBC News","caption":"Look, we're not going to sign a bad deal."},
"people":P["people"][:2],"format":"dd30"}
c["tiktok_cover"]=json.load(open(C+"/cover.json"))
json.dump(c,open(C+'/production.json','w'),indent=1,ensure_ascii=False)
