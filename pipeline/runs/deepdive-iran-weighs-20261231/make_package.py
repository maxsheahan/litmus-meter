import json,hashlib
R="/home/user/litmus-meter/pipeline/runs/deepdive-iran-weighs-20261231"
PG="/home/user/litmus-private/litmus-client/src/components/deepdive/data/2026-12-31.json"
T='Daily Deep Dive: Trump said "There\'s no immediate plan" on Iran. Now he weighs strikes'
cr={c["name"]:c["credit"] for c in json.load(open(R+"/credits.json"))}
D=f"""https://litmusreport.com/

Donald Trump on Iran, Dec. 22: "There's no immediate plan. I'm not looking for anything immediate." By Dec. 30 two U.S. officials said he was weighing a return to major combat within days; no decision had been made. A U.S. official told Axios the aim is to get Iran back to the negotiating table. Some officials say there is no reason to believe more bombing would do that. JD Vance wrote after the midterms, "The reason we lost is the war." Scott Bessent leads the effort to isolate Iran's economy. Abbas Araghchi says Iran is "ready for war" and serious about a diplomatic end to it. LITMUS scored how 13 reports from 8 outlets told it: 5 of 13 reports played something down, and 0 of 13 give both the aim and the doubt.

LITMUS scores the language, whatever the side.
Narrated by the LITMUS anchor (synthetic voice).
Video: NBC News, Dec. 22; CBS News, Dec. 28; Al Jazeera, Doha Forum, Dec. 5; US Central Command, Feb. 28, and US Navy, March 2026 (file).

Photos: Donald Trump and JD Vance: White House official portraits; Scott Bessent: {cr["Scott Bessent"]}; Abbas Araghchi: {cr["Abbas Araghchi"]}.

Not in our 13: The Washington Post, NewsNation, The Guardian, CNN, CBS News, ABC News, BBC News, NBC News, Politico, National Public Radio."""
json.dump({"title":T,"description":D,"tags":["LITMUS","news","Donald Trump","JD Vance","Scott Bessent","Abbas Araghchi","Iran","Mar-a-Lago","Strait of Hormuz"],"category_id":"25","story":"trump-weighs-new-iran-strikes-h4k9mz","seconds":90,"rubric":"deep-dive","transcript":"transcript.json","social_text":T+"\n5 of 13 reports played something down. Heat 1.0 to 3.5.\nhttps://litmusreport.com/","page":{"file":PG,"sha256":hashlib.sha256(open(PG,"rb").read()).hexdigest()},"alarms":[]},open(R+"/package.json","w"),indent=1,ensure_ascii=False)
print(len(T))
