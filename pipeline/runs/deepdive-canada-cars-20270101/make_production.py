import json,os,sys
R=os.path.dirname(os.path.abspath(__file__))
PD=int(os.environ["PD"]);PW=os.environ["PDW"]
GL="https://globalnews.ca/video/12211647/trump-slaps-35-tariff-on-canadian-autos-adds-new-copper-duties"
CBC="https://www.cbc.ca/player/play/video/9.7462178"
RR="https://x.com/RapidResponse47/status/2138821796891652111"
WP="https://abc7ny.com/story/trump-raises-tariffs-canadian-cars-auto-parts-35/20217220"
D=json.load(open("/home/user/litmus-private/litmus-client/src/components/deepdive/data/2027-01-01.json"))
W=[w["line"] for w in D["justFacts"]["who"]];F=[f["text"] for f in D["justFacts"]["facts"]]
q=lambda t,i,o:{"quote":t,"in":i,"out":o}
v=lambda n,i,o,**k:{"v":n,"in":i,"out":o,**k}
g=lambda n,i,o,p=None:{"g":n,"in":i,"out":o,**({"hl":[{"p":a,"on":b,"kind":"u"} for a,b in p]} if p else {})}
def clip(f,url,src,start,secs,label,crop,**k): return {"clip":f if f[0]=="/" else "/tmp/ft/"+f,"url":url,"source":src,"start":start,"secs":secs,"label":label,"crop":crop,**k}
BEAST={"outlet":"The Daily Beast","heat":3.5,"headline":"Trump Orders *Revenge* on World Leader Who Called Him ‘*Unhinged*’"}
NBC={"outlet":"NBC News","heat":2.5,"headline":"Trump to *slap* 35% tariff on Canadian cars and auto parts"}
FOX={"outlet":"Fox Business","heat":1.2,"headline":"Trump hikes tariffs on Canadian cars and auto parts to 35%, and Carney hits back"}
HILL={"outlet":"The Hill","heat":1.5,"headline":"White House *lowers* Canadian auto tariffs, backing off 50 percent threat"}
card=lambda c:{"section":"belief","width":340,"card":c}
P={"id":"deepdive-canada-cars-2027-01-01","date":"2027-01-01","played_down":{"n":PD,"of":12},
"title":{"lines":["Trump's Canada","tariff: a cut","or a raise?"]},
"event":{"terms":["tariff on Canadian cars"],"why":"Canada will act"},
"page":{"html":"/tmp/dd/dd.html"},
"graphics":{"beast":card(BEAST),"nbc":card(NBC),"fox":card(FOX),"hill":card(HILL)},
"beats":[
{"id":"b0","line":"Trump's Canada tariff: a cut or a raise?"},
{"id":"facts","who":3,"line":"President Trump threatened a fifty percent tariff on Canadian cars. On New Year's Eve, he set thirty-five. Prime Minister Mark Carney calls that unjustified, and says Canada will act. Ontario's premier, Doug Ford, wants to match it. The threat came in August. The new rate waits on a Commerce Department notice. For some cars, it covers only the value not made in America. And Canada has its own tariffs on American goods.",
"show":[q(W[0],"start","wants-0.1"),q(W[1],"start","wants-0.1"),q(W[2],"start","wants-0.1"),v("carney","prime-0.4","calls+0.7"),
q(F[1],"wants-0.1","cars#1-0.1"),q(F[2],"wants-0.1","cars#1-0.1"),
q(F[3],"cars#1-0.1","end+0.3"),q(F[4],"cars#1-0.1","end+0.3"),v("bridge","value-0.1","value+1.05")]},
{"id":"cards","line":"Hot, The Daily Beast: revenge. Warm, NBC: slap. Calm, Fox Business.",
"show":[{"strip":"How hot it ran","in":"start","out":"end"},g("beast","start","end",[("Revenge","revenge"),("Unhinged","revenge+0.3")]),g("nbc","warm-0.2","end",[("slap","slap")]),g("fox","calm-0.2","end")]},
{"id":"turn","line":"Read only The Hill's headline, and you'd think the tariff on Canadian cars is coming down.",
"show":[{"strip":"From The Hill’s headline alone, you’d think","in":"start","out":"canadian-0.2"},g("hill","start","canadian-0.2",[("lowers","headline")]),v("line","canadian-0.2","end")]},
{"id":"answer","line":"It isn't. The tariff in force now is 25 percent. So thirty-five is less than he threatened, and still a raise. Nine of twelve reports warn of harm to the auto industry.",
"show":[q(F[0],"start","nine-0.3"),v("worker","less-0.1","raise-0.2"),{"stat":"9 of 12","label":"Warnings of harm","in":"nine-0.3","out":"end"}]},
{"id":"count","line":PW+" of twelve played something down. Then, after he signed, Trump told reporters this.",
"show":[{"strip":f"{PD} of 12 reports played something down","in":"start","out":"then-0.2"},{"stat":f"{PD} of 12","label":"played something down","in":"start","out":"then-0.2"},v("potus","then-0.2","end")]},
{"id":"v1","bite":"deal","line":"We'll probably make a deal with Canada."},
{"id":"close","line":"Less than threatened, more than before. And there's no start date yet.",
"show":[v("flags","start","before-0.05")]}],
"loop":{"question":"b0","answer":"answer","holds":["25"],"held_fact":F[0]},
"footage":{
"carney":clip("carney.mp4",CBC,"CBC News",9.9,2.8,"Mark Carney, Dec. 15",[1080,1920,0,0]),
"bridge":clip("wpvi.mp4",WP,"ABC News",13.3,2.4,"Detroit-Windsor border, file",[615,575,480,0]),
"line":clip("gl35.mp4",GL,"Global News",53.0,2.5,"Auto plant, file video",[405,720,150,0]),
"worker":clip("gl35.mp4",GL,"Global News",56.0,3.0,"Auto plant, file video",[405,720,380,0]),
"potus":clip("wpvi.mp4",WP,"ABC News",5.1,4.5,"Donald Trump, file",[615,575,282,0]),
"deal":clip("rr47.mp4",RR,"White House, on X",13.85,3.0,"Donald Trump, Dec. 31",[760,711,260,0],caption="We'll probably make a deal with Canada."),
"flags":clip("gl35.mp4",GL,"Global News",140.3,2.0,"File video",[405,720,190,0])},
"closing":{"beat":"close","payoff":{"lines":["Less than 50%.","Still more","than 25%."],"hot":2,"in":"before"},
"echo":{"text":"No notice had appeared as of Thursday evening.","cite":"Litmus Deep Dive, Jan. 1","in":"before"}},
"signoff":{"line":"litmus report dot com. Follow for the facts."},
"tiktok_caption":{"text":f"Trump on Canada, hours after raising its car tariff: \"We'll probably make a deal with Canada.\" He threatened 50%. He set 35%. It was 25%. 9 of 12 reports pass on a warning it will hurt the auto industry. {PD} of 12 played something down. Full story: litmusreport.com","hashtags":["#Trump","#Canada","#Carney","#Tariffs"]},
"thumbnail":{"cards":[BEAST,HILL],"hook":"One story. 12 reports.","punch":{"kind":"hook","why":"the franchise line Max asked for (12-18): one story, many reports; 12 reports on the page"},"theme":"blue",
"faces":[{"photo":R+"/donald-trump.jpg","name":"Donald Trump"},{"photo":R+"/Mark-Carney.jpg","name":"Mark Carney"}]},
"cold_open":{"clip":R+"/co-deal.mp4","start":0,"secs":3.0,"label":"Donald Trump, Dec. 31","source":"White House, on X","caption":"We'll probably make a deal with Canada."},
"people":[{"name":n,"photo":R+"/"+f,"name_card":True} for n,f in [("Donald Trump","donald-trump.jpg"),("Mark Carney","Mark-Carney.jpg"),("Doug Ford","Doug-Ford.jpg")]]}
P["tiktok_cover"]=json.load(open(R+"/cover-split.json"))
json.dump(P,open(R+"/production.json","w"),indent=1,ensure_ascii=False)
