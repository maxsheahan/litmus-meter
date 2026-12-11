import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
WQ="<b>Roger Wicker</b> R-Miss., chairman"; WA="<b>Patrick Frank</b> Army lieutenant general"
ASKED_SHORT="“You've dodged it now three times. It's unusual.”"
Q="Roger Wicker"; A="Patrick Frank"
seq=[(Q,"I just, I think you should answer the question because you've dodged it now three times.",33.72,38.60),
 (Q,"It's unusual.",38.64,39.40),
 (A,0,39.99,45.76),(A,1,46.20,55.16),(A,2,55.20,59.32)]
short=["Generals were in combat operations","A very seasoned operational officer","I directed this officer"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
lines=[]
for sp,t,a,b in seq:
    if sp==Q: lines.append(dict(speaker=Q,text=t,at=a,until=b,who=WQ)); continue
    l=dict(speaker=A,text=plan[t],at=a,until=b,who=WA,chips=[],short=short[t],id=f"wicker-c{t+1}")
    if f"wicker-{t+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    lines.append(l)
s=dict(template="template-meter66.html",speaker=A,occasion="Senate Armed Services Committee · Dec. 10, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=33.56,end=61.6,fade_out=0.04,
  cut_note="clip.mp4 = the Senate's own archive video of the Senate Armed Services Committee hearing of Dec. 10, 2026 (senate.gov ISVP, comm=armed, filename armedA121026, format 712, 1280x720, 30 fps) hearing seconds 5531.0-5593.0 (yt-dlp section pull *5445-5610 saved as src.mp4, then ffmpeg -ss 86.0 -to 148.0; clip time 0 = hearing 5531.0). Footage in clip 33.56, inside the silence 33.41-33.72 (5 ms RMS under -38 dB) in the chairman's third ask, after his broken-off 'How typical is it for it to be someone of...' and before 'I just, I think you should answer the question'; the chairman is on camera from clip 31.2. Footage out clip 61.60: Frank's 'officer.' ends 59.32, silence 59.32-62.0 (he stays on camera; the 2.3 s lets the last call stand before the card, check item 33), the chairman's 'Senator Moody.' starts about clip 64.6, outside the clip; audio fade-out 0.04 s. No internal cut. Dropped before the in point: Sen. Kaine's question, the chairman's first two asks and Frank's replies to them (hearing 5458-5564.5), all described in the scoring brief; rebuild 1 after audit v1 (call chips sat under the chairman's follow-ups, and a close-up of Sen. Kaine sat under other speakers' labels). Dropped after the out point: the next senator's questions."),
 source_line="Video and audio: U.S. Senate Committee on Armed Services, December 10, 2026. Scored by the LITMUS meter on December 11.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Army lieutenant general",answers=dict(ducked=3,asked=3))],
  verdict={A:dict(c="d",stamp="Played it down",line="2 of 3 played it down.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="the charge that appointing a colonel to investigate was unusual",
  source="calls-3run.json shrinks_what for wicker-1, word for word (readings-1..3.json); wicker-2 reads 'the charge that appointing a colonel investigator was unusual'. The charge is the chairman's, stated in the clip ('It's unusual.').",
  scope="line",from_at=39.99),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run frank-colonel-20261211, rebuild 1).",
 clips=[dict(speaker=Q,at=33.56,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=39.99,label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=3,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close, paced to the narration (style+count / made smaller+move / heat)"
dev["clips"]="v63 clips array: one question clip (the chairman's third ask) and one answer clip; no cut"
dev["answer_row"]="D1 duck reading (duck-read.mjs, line ids added): 3 of 3 claims Ducked (wicker-1 direct; -2 and -3 carried from -1; none voided)"
dev["lines[].chips"]="every line the duck reading marks Ducked carries its duck chip (producer.md step 5); the template draws a repeated label once"
dev["template"]="template-meter66.html, the template producer.md names (2026-12-10); the reference file still says 65"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
