import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Manu Raju"; A="Mike Johnson"
WQ="<b>Manu Raju</b> CNN"; WA="<b>Mike Johnson</b> Speaker of the U.S. House"
ASKED_SHORT="“Is that the message you want to send?”"
q=[["In the final days here in the 119th Congress, is this really the message you want the president to be sending here,",0.0,5.99],
   ["to veto a bill that just four Republicans voted against, that passed unanimously in the Senate, that is supported by Epstein's survivors?",5.99,12.88],
   ["Is that the message you want to send?",12.88,14.28]]
t=[[14.28,18.12],[18.12,21.68],[21.68,26.36],[26.36,30.07],[30.07,31.28]]
short=["The media will spin it","The message of this Congress","Historic levels of productivity","“It can go on and on and on”","We'll continue doing that"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
lines=[dict(speaker=Q,text=a,at=b,until=c,who=WQ) for a,b,c in q]
for i,(txt,(a,b)) in enumerate(zip(plan,t)):
    l=dict(speaker=A,text=txt,at=a,until=b,who=WA,chips=[],short=short[i],id=f"message-c{i+1}")
    if f"message-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    lines.append(l)
nd=len(ducked)
s=dict(template="template-meter66.html",speaker=A,occasion="CNN · Capitol hallway · Dec. 17, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.0,end=31.68,fade_out=0.04,
  cut_note="clip.mp4 = CNN's own video 'Johnson says Trump has very valid concerns on Epstein bill' (cnn.com/2026/12/17/politics/video/speaker-mike-johnson-epstein-files-trump-veto-digvid, published Dec. 17, 2026; hls-8203 video plus hls-128 audio, 1920x1080), source seconds 0.0 to 31.28 (clip second t = source t). Sound untouched. The source opens on the first word of Manu Raju's question (no silence before it exists in CNN's cut); footage out 31.28, in the 5 ms RMS dip (-50 dB, 31.25 to 31.31) after Johnson's 'through.' and before the next reporter's 'Mr. Speaker' (onset about 31.33), audio fade-out 0.04 s. No internal cut by LITMUS: one continuous take of the question and the whole first answer. Dropped after: the second reporter's question about a flip-flop and Johnson's reply."),
 source_line="Video and audio: CNN, December 17, 2026. Scored by the LITMUS meter on December 18.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Speaker of the U.S. House",answers=dict(ducked=nd,asked=5))],
  verdict={A:dict(c="d",stamp="Played it down",line="3 of 5 played it down.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="the president's veto of the Epstein files bill",bigger="his Congress's productivity record",
  source="calls-3run.json: lines 2 to 4 read as made smaller in at least two of three runs, shrinks_what word for word 'the president's veto of the Epstein files bill'; video-readings.json inflates_what for message-3: 'his Congress's productivity record'.",
  scope="line",from_at=t[1][0]),
 endcard=dict(ref["endcard"],url="litmusreport.com"),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run johnson-epstein-veto-20261218).",
 clips=[dict(speaker=Q,at=0.0,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=t[0][0],label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the spotlight end screen replaces it)"
dev["clips"]="v63 clips array: one question clip (Raju's question) and one answer clip; no cut"
dev["answer_row"]=f"D1 duck reading (duck-read.mjs on duck-plan.json): {nd} Ducked of 5 lines"
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
