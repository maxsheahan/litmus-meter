import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Lara Trump"; A="Markwayne Mullin"
WQ="<b>Lara Trump</b> Fox News"; WA="<b>Markwayne Mullin</b> Homeland Security Secretary"
ASKED_SHORT="“…220 tons of meth, which is astronomical. Explain the difference that a bust of this size ultimately will make.”"
q=[["Secretary Mullin, your team has estimated that those chemicals could have produced more than 220 tons of meth, which is astronomical.",0.35,10.50],
   ["Explain the difference that a bust of this size ultimately will make out on our city streets and around towns here in the United States of America.",10.55,18.45]]
t=[[18.55,25.15],[25.16,31.55],[31.60,41.45],[41.46,49.70]]
caps=["Well, you see it already, President Trump's initiative by setting up the Homeland Security Task Force, which is what all of us are a part of right now,",
 "because of that task force, we've been able to see drug overdoses reduce throughout America by 30%.",
 "We're seeing drug overdoses with fentanyl dropping down to by 45%, which that equals 47,000 deaths.",
 "And it's because of President Trump's leadership and the team that he has put together that we're able to use the full force of the United States government."]
short=["“You see it already”","Overdoses down 30%","Fentanyl deaths down 45%: 47,000","Because of Trump's leadership"]
lines=[dict(speaker=Q,text=a,at=b,until=c,who=WQ) for a,b,c in q]
for i,(txt,(a,b)) in enumerate(zip(caps,t)):
    lines.append(dict(speaker=A,text=txt,at=a,until=b,who=WA,chips=[],short=short[i],id=f"overdoses-c{i+1}"))
s=dict(template="template-meter66.html",speaker=A,occasion="Fox News, My View with Lara Trump · Dec. 12, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.30,end=49.74,fade_out=0.04,
  cut_note="clip.mp4 = Fox News's own video 'Jeanine Pirro: We're just empowering juvenile offenders to continue committing crimes' (foxnews.com/video/6409638531112, posted Dec. 12, 2026; the page's own HLS stream, 1280x720), source seconds 62.60 to 112.80, clip t = source 62.60 + t. Footage in clip 0.30 (5 ms RMS under -60 dB at source 62.84-62.92), out clip 49.74 (under -45 dB from source 112.00 to 112.40; Mullin's next sentence 'And then we have a great judge' starts source 112.42 and is outside). No internal cut. Dropped before: Blanche's answer on Operation Hydra. Dropped after: the rest of Mullin's answer (HSI, partners abroad) and the Pirro and Blanche segments."),
 source_line="Video and audio: Fox News, My View with Lara Trump, December 12, 2026. Scored by the LITMUS meter on December 12.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Homeland Security Secretary",answers=dict(ducked=0,asked=1))],
  verdict={A:dict(c="u",stamp="Played it up",line="1 of 4 played it up.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="Trump's leadership",source="calls-3run.json: no line made smaller; what got bigger from video-readings.json inflates_what for overdoses-4",scope="line",from_at=t[3][0]),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (sample run lara-trump-mullin-20261213, friendly-interview format).",
 clips=[dict(speaker=Q,at=0.30,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=t[0][0],label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=0,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["clips"]="one question clip (Lara Trump) and one answer clip; no cut"
dev["answer_row"]="D1 duck reading: 0 Ducked of 4 (lines 2-3 answer, 1 and 4 aside)"
dev["template"]="template-meter66.html"
dev["lines[].marks"]="add_marks.py from picks.json"
dev["standing"]="F1 left-standing reading (standing.json): 3 claims, 3 left standing, unanimous over 3 runs"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1,ensure_ascii=False)
