import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Steve Holland"; A="Donald Trump"
WQ="<b>Steve Holland</b> Reuters"; WA="<b>Donald Trump</b> President"
ASKED_SHORT="Do you take this [offer to step down] seriously?"
q=json.load(open('qtimes.json')); t=json.load(open('atimes.json'))
short=["He should do it","Let him do an election","Elections through wars","Didn't delay the election","President for forever","Started with a whole country","A lot of sea, a lot of ocean","25% less of a country","Maybe a million dead","No legs, no arms","Over a million of that category","About 25% less land","He'd have the whole country","No deal needed","Wouldn't have had to","Now 25% less of a country","A million injured or dead","People have fled","Should have never happened","What angers me"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked' and not l.get('voided')}
def ql(x): a,b,c=x; return dict(speaker=Q,text=a,at=b,until=c,who=WQ)
def al(i):
    a,b=t[i]; l=dict(speaker=A,text=plan[i],at=a,until=b,who=WA,chips=[],short=short[i],id=f"stepdown-c{i+1}")
    if f"stepdown-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    return l
lines=[ql(q[0]),ql(q[1]),ql(q[2]),al(0),ql(q[3])]+[al(i) for i in range(1,20)]
nd=len(ducked)
s=dict(template="template-meter66.html",speaker=A,occasion="G20 press conference · Dec. 15, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.30,end=111.86,fade_out=0.04,
  cut_note="clip.mp4 = CBS News's own stream of the press conference ('Watch: Trump holds press conference after most consequential G20 summit', on cbsnews.com/live-updates/trump-g20-press-conference-miami/, the page's own HLS stream, 1920x1080), stream seconds 2996.60 to 3108.53 (only stream 2985 to 3130 was downloaded, as src.mp4; clip second t = stream 2996.60 + t). Sound untouched. Picture conformed from CBS's 29.97 fps to a constant 30 fps. Footage in clip 0.30 (5 ms RMS: room tone about -40 dB from stream 2996.3 to 2996.94; Holland's 'Thank you' onset at stream 2996.95, clip 0.35). Footage out clip 111.86 (Trump's 'so much.' ends about clip 111.46; under -45 dB from stream 3108.07 to 3108.86; his next sentence, 'The one bad thing', starts at stream 3108.88 and is outside), audio fade-out 0.04 s. No internal cut by LITMUS: one continuous take of the question, the follow-up and the whole answer on Ukraine. Dropped before the in point: earlier questions. Dropped after: the rest of the answer (immigration, Washington D.C.) and the rest of the press conference."),
 source_line="Video and audio: CBS News, December 15, 2026. Scored by the LITMUS meter on December 16.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="President",answers=dict(ducked=nd,asked=len(plan)))],
  verdict={A:dict(c="u",stamp="Played it up",line="4 of 20 played it up.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="his own power to have prevented the war",
  source="calls-3run.json: no line reads as made smaller in any of the three runs, so there is no 'made smaller' text. What got bigger, word for word from video-readings.json inflates_what for stepdown-14 ('I wouldn't have even had to make a deal.').",
  scope="line",from_at=t[13][0]),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run trump-zelensky-stepdown-20261216).",
 clips=[dict(speaker=Q,at=0.30,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=t[0][0],label=Q,who=WA,asked=ASKED_SHORT),
        dict(speaker=Q,at=q[3][1],question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=t[1][0],label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the spotlight end screen replaces it)"
dev["clips"]="v63 clips array: Holland's question, Trump's first line (he cuts in), Holland's follow-up, then the answer, so every caption sits under its own speaker's name; no cut by LITMUS"
dev["answer_row"]="D1 duck reading (duck-read.mjs on duck-plan.json, which adds line ids and said_before): %d Ducked of 20 lines (lines 1, 6 and 13 read 'ducks'; the others carry)"%nd
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
dev["focus"]="spec.focus written by pick_focus.py --write (producer.md step 7c); the reference predates it"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
