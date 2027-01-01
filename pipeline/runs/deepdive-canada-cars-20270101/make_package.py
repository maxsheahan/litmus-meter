import json,hashlib
R="/home/user/litmus-meter/pipeline/runs/deepdive-canada-cars-20270101"
PG="/home/user/litmus-private/litmus-client/src/components/deepdive/data/2027-01-01.json"
T='Daily Deep Dive: Trump raises Canada car tariff. "We\'ll probably make a deal with Canada"'
cr={c["name"]:c["credit"] for c in json.load(open(R+"/credits.json"))}
D=f"""https://litmusreport.com/

Donald Trump, Dec. 31, after raising the tariff on Canadian cars: "We'll probably make a deal with Canada." He had threatened 50%. He set 35%. The tariff in force is 25%, so it is less than he threatened and still a raise. Mark Carney called the new tariffs unjustified and said Canada would act. Doug Ford called on Canada to match the 35%. No start date is set. LITMUS scored how 12 reports from 12 outlets told it: 6 of 12 reports played something down, and 9 of 12 pass on a warning of harm to the auto industry.

LITMUS scores the language, whatever the side.
Narrated by the LITMUS anchor (synthetic voice).
Video: White House on X, Dec. 31; CBC News, Dec. 15; Global News; ABC News (file).

Photos: Donald Trump: White House official portrait; Mark Carney: {cr["Mark Carney"]}; Doug Ford: {cr["Doug Ford"]}.

Not in our 12: The New York Times, The Washington Post, The Wall Street Journal, The Guardian, CNN, Fox News, National Public Radio, Politico, Washington Times."""
json.dump({"title":T,"description":D,"tags":["LITMUS","news","Donald Trump","Mark Carney","Doug Ford","Canada","tariffs","Canadian cars"],"category_id":"25","story":"trump-raises-canadian-auto-tariffs-35-k5w2mn","seconds":88,"rubric":"deep-dive","transcript":"transcript.json","social_text":T+"\n6 of 12 reports played something down. Heat 1.0 to 3.5.\nhttps://litmusreport.com/","page":{"file":PG,"sha256":hashlib.sha256(open(PG,"rb").read()).hexdigest()},"alarms":[]},open(R+"/package.json","w"),indent=1,ensure_ascii=False)
print(len(T))
