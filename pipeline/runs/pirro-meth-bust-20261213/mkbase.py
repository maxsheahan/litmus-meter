import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Kayleigh McEnany"; A="Jeanine Pirro"
WQ="<b>Kayleigh McEnany</b> Fox News"; WA="<b>Jeanine Pirro</b> U.S. Attorney for D.C."
ASKED_SHORT="“How did you do it?” [the record meth bust]"
q=json.load(open('qtimes.json')); t=json.load(open('atimes.json')); h=json.load(open('htimes.json'))
short=["A year ago in Houston","Largest bust in history","“We went back and shattered it”","“We doubled it”","An indication of two things",
 "Cartels are relentless","Poison into our neighborhoods","Trump's cartel designation","The ability to seize","468,000 kilograms",
 "Two and a half billion doses","Cartels: murder, torture, kidnap","“We are on top of it”","Trump the first to recognize it",
 "Before they reach our shores","The opportunity to stop it","Fentanyl deaths lower than ever","Meth deaths lower than ever","“It's working”"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
lines=[dict(speaker=Q,text=a,at=b,until=c,who=WQ) for a,b,c in q]
for i,(txt,(a,b)) in enumerate(zip(plan,t)):
    l=dict(speaker=A,text=txt,at=a,until=b,who=WA,chips=[],short=short[i],id=f"bust-c{i+1}")
    if f"bust-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    lines.append(l)
nd=len(ducked)
s=dict(template="template-meter66.html",speaker=A,occasion="Fox News, Saturday in America · Dec. 12, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.30,end=102.40,fade_out=0.04,
  cut_note="clip.mp4 = Fox News's own video, 'Cartels are relentless in their efforts to get drugs into US, Jeanine Pirro says' (foxnews.com/video/6409620324112, published Dec. 12, 2026; the page's own HLS stream, 1280x720, 30 fps), source seconds about 73.58 to 181.98 (only source 45 to 200 was downloaded, as src.mp4; clip second t = src.mp4 second 28.58 + t, and src.mp4 starts at about source 45). Sound untouched up to clip 101.975. Footage in clip 0.30 (5 ms RMS dips under -40 dB at src 28.865 to 28.895, between Pirro's 'Thank you for having me' and McEnany's 'You have been quite busy lately'; the two speak back to back, so the in-point is a short dip, not a full silence). From clip 101.98 the last frame is HELD by LITMUS and the sound is silence (0.025 s fade from 101.975): Pirro's 'Kayleigh.' ends about clip 101.97 (under -55 dB from 101.975 to 102.04) and McEnany's reply, 'It is, and that FTO designation ... It's an incredible accomplishment', starts at clip 102.045 and is outside; the end screen quotes it. Footage out clip 102.40 (the template closes 0.4 s earlier, at 102.00). No internal cut by LITMUS: one continuous take of the question and the whole answer. Dropped before the in point: McEnany's report on the seizure and her welcome. Dropped after: McEnany's reply and the rest of the interview (scam centers, the Jacky Liang case)."),
 source_line="Video and audio: Fox News, Saturday in America, December 12, 2026. Scored by the LITMUS meter on December 13.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What she used","at":10.0},{"id":"how","title":"How she spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="U.S. Attorney for D.C.",answers=dict(ducked=nd,asked=1))],
  verdict={A:dict(c="u",stamp="Played it up",line="7 of 18 played it up.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="the cartel drug threat to American homes and schools",
  source="calls-3run.json: no line reads as made smaller by the strict rule, so there is no 'made smaller' text. What got bigger, word for word from video-readings.json inflates_what for bust-7 ('to get the poison into our neighborhoods, our families, our schools.'), the hottest played-up line (3.0).",
  scope="line",from_at=t[6][0]),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run pirro-meth-bust-20261213, friendly-interview format).",
 clips=[dict(speaker=Q,at=0.30,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=t[0][0],label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the friendly end screen replaces it)"
dev["clips"]="v63 clips array: one question clip (McEnany's question) and one answer clip; no cut"
dev["answer_row"]="D1 duck reading (duck-read.mjs on duck-plan.json, which adds line ids and said_before): %d Ducked of 19 lines" % nd
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
dev["standing"]="F1 left-standing reading for the friendly-interview end screen (reference/method-F1.md); the reference predates the format"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1,ensure_ascii=False)
