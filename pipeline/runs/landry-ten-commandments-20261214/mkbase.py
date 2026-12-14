import json,sys
ref=json.load(open(sys.argv[1]))
Q="Sandra Smith"; A="Jeff Landry"
WQ="<b>Sandra Smith</b> Fox News"; WA="<b>Jeff Landry</b> Louisiana Governor"
ASKED_SHORT="“How do you respond to the rabbi... pushing religious beliefs on kids in a public school classroom?”"
host=[("…This went into a law back in 2024, right?",0.05,2.70),
 ("First up, I want to get your reaction to the Supreme Court.",10.36,12.45),
 ("Interesting.",28.12,28.85),
 ("This is one of the plaintiffs, Rabbi Mara Nathan, who's against the Ten Commandments in school.",28.99,34.10),
 ("“…The government has no business usurping the right of parents, families and faith communities to instill religious beliefs and values in our children as we see fit.”",34.20,43.05),
 ("How do you respond to the rabbi there saying that you are unfairly and unconstitutionally pushing religious beliefs on kids in a public school classroom?",43.20,52.40),
 ("That's really interesting.",64.80,65.33)]
ans=[("law-1","That's correct.",2.92,3.70,""),
 ("law-2","Yes, so now... So we're gonna talk about the Ten Commandments.",3.76,5.65,""),
 ("law-3","Yeah. Not about LSU's victory over Houston yesterday.",5.68,9.45,""),
 ("law-4","Go Tigers.",9.52,10.20,""),
 ("reaction-1","And guess what? We're not, we're not, we're not birthing any religious zealots out here in Louisiana.",12.52,18.00,"“No religious zealots”"),
 ("reaction-2","What we're trying to do is establish order because I've always said that children who either read the Ten Commandments or, unfortunately, they'll end up reading the criminal code.",18.16,28.05,"Ten Commandments or the criminal code"),
 ("rabbi-1","Well, again, I think he needs to read the Louisiana law.",52.52,54.80,"“Read the Louisiana law”"),
 ("rabbi-2","We're not pushing anything on anyone.",54.86,56.45,"“Not pushing anything”"),
 ("rabbi-3","We're just displaying it out there.",56.50,57.80,"“Just displaying it”"),
 ("rabbi-4","I find it very interesting that a rabbi of all people would be against displaying the Ten Commandments.",57.87,64.70,"“A rabbi of all people”")]
lines=[]
for t,a,b in host: lines.append(dict(speaker=Q,text=t,at=a,until=b,who=WQ))
for i,(gid,t,a,b,sh) in enumerate(ans):
    d=dict(speaker=A,text=t,at=a,until=b,who=WA,chips=[],id=gid)
    if sh: d["short"]=sh
    lines.append(d)
lines.sort(key=lambda l:l["at"])
cuts="clip.mp4 = nine pieces of Fox News's own video 'Supreme Court rules in favor of allowing Ten Commandments in schools' (foxnews.com/video/6409696738112, posted Dec. 14, 2026, America Reports; HLS 1280x720), joined with hard cuts. Source seconds per piece (segs.txt): 26.05-28.45, 29.95-37.62, 47.98-50.25, 98.45-114.05, 114.80-115.45, 306.62-311.80, 317.05-335.10, 336.55-349.10, 408.25-409.15. Dropped: Landry's first 45 s of his reaction answer (cases he took up as AG, the law being upheld), the host's donation-funding question, the Dallas residents segment, the opening of the rabbi's quote ('if how and when children receive religious instruction is deeply personal,'), and the rest of Landry's rabbi answer (Moses at the Supreme Court and the House, generations taught the Bible) before the host's closing 'That's really interesting.'"
s=dict(template="template-meter66.html",speaker=A,occasion="Fox News, America Reports · Dec. 14, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.03,end=65.33,fade_out=0.04,cut_note=cuts),
 source_line="Video and audio: Fox News, America Reports, December 14, 2026. Edited: 9 cuts. Scored by the LITMUS meter on December 14.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Louisiana Governor",answers=dict(ducked=1,asked=3))],
  verdict={A:dict(c="u",stamp="Played it up",line="2 of 6 played it up. 1 played it down.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="the charge of pushing religion on kids",bigger="Ten Commandments or the criminal code",source="g-all/calls-3run.json and g-all/video-readings.json (landry-9 shrinks_what, landry-6 inflates_what)",scope="line",from_at=18.16),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (landry-ten-commandments-20261214, friendly format, three exchanges).",
 clips=[dict(speaker=Q,at=0.03,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=2.92,label=Q,who=WA,asked=ASKED_SHORT),
        dict(speaker=Q,at=10.36,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=12.52,label=Q,who=WA,asked=ASKED_SHORT),
        dict(speaker=Q,at=28.12,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=52.52,label=Q,who=WA,asked=ASKED_SHORT),
        dict(speaker=Q,at=64.80,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT)],
 answer_row=dict(ducked=1,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["clips"]="three question clips and three answer clips plus the host's closing line, from nine pieces joined with hard cuts (Max 2026-12-14 picked the moments and order)"
dev["answer_row"]="D1 duck reading: reaction answer Ducked (answers a different question), carried to its second line; rabbi-4 'changes the subject' read as aside"
dev["template"]="template-meter66.html"
dev["lines[].marks"]="add_marks.py from picks.json"
dev["standing"]="F1 left-standing reading (standing.json): 1 claim, 1 left standing, over 3 runs"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1,ensure_ascii=False)
