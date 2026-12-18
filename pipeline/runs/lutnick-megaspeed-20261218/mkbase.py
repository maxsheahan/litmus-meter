import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Elizabeth Warren"; A="Howard Lutnick"
WQ="<b>Elizabeth Warren</b> Senator, D-Mass."; WA="<b>Howard Lutnick</b> Commerce Secretary"
ASKED_SHORT="Was Secretary Bessent telling the truth that you refused to put Megaspeed on the export control blacklist for months?"
q=[["For over a year, the administration knew that Megaspeed might be diverting massive amounts of chips to China.",0.14,7.10],
   ["And as I said, you didn't put Megaspeed on the blacklist until three weeks ago, until it was all a big public blowup.",7.26,14.40],
   ["On November 13th, Secretary of the Treasury Bessent said in an interview that the Department of Treasury, the Department of Defense, the Department of State, and the U.S. Trade Representative, all four of them were, quote, \"in favor of putting Megaspeed on the entity list for months, but Commerce has the pen,\" which is the fancy D.C. way of saying it was your job and you refused to do it.",14.64,41.80],
   ["So, yes or no, was Secretary Bessent telling the truth that you refused to put Megaspeed on the export control blacklist for months?",41.96,50.40]]
t=[[50.48,56.90],[57.02,60.25],[60.32,62.00]]
json.dump(q,open('qtimes.json','w')); json.dump(t,open('atimes.json','w'))
short=["Bessent was wrong, he says","Tired of fake news","The CBS report was wrong"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked' and not l.get('voided')}
def ql(x): a,b,c=x; return dict(speaker=Q,text=a,at=b,until=c,who=WQ)
def al(i):
    a,b=t[i]; l=dict(speaker=A,text=plan[i],at=a,until=b,who=WA,chips=[],short=short[i],id=f"megaspeed-c{i+1}")
    if f"megaspeed-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    return l
lines=[ql(x) for x in q]+[al(i) for i in range(3)]
nd=len(ducked)
VS,VE=0.0,62.4
s=dict(template="template-meter66.html",speaker=A,occasion="Senate Banking Committee · Dec. 17, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=VS,end=VE,fade_out=0.04,
  cut_note="clip.mp4 = U.S. Senate Banking Committee's own archive video of 'Oversight of U.S. Export Controls' (senate.gov ISVP banking121726, format 712, 720p), hearing seconds 2949.9 to 3012.3 (downloaded 2890 to 3125 as win.mp4; clip second t = hearing 2949.9 + t). Footage in at clip 0.00 inside the silence between Warren's 'So I want to ask about a specific case.' and 'For over a year' (5 ms RMS, 59.43 to 60.04 of the download). Footage out: render23 closes the footage 0.4 s before voice.end, at clip 62.0, inside the 0.44 s silence (62.005 to 62.445) after Lutnick's 'The CBS report was wrong.' His next words ('We know from October of 2025...') start after it. No cut inside: one continuous take. Dropped before: Warren's 'So I want to ask about a specific case.' Dropped after: the rest of his answer ('We know from October of 2025, there was public reporting by the New York Times that Nvidia had put Megaspeed on its no-sale list, which is the same outcome as the entity list') and Warren's follow-up about whether Bessent is lying, which overlaps Lutnick's speech and cannot be captioned reliably."),
 source_line="Video and audio: U.S. Senate Banking Committee, December 17, 2026. Scored by the LITMUS meter on December 18.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Secretary of Commerce",answers=dict(ducked=nd,asked=len(plan)))],
  verdict={A:dict(c="d",stamp="Straight",line="0 of 3 played it down.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="",
  source="calls-3run.json: no line reads as made smaller or bigger (strict rule, 3 of 3 lines straight).",
  scope="line",from_at=t[0][0]),
 endcard=dict(lead=ref["endcard"]["lead"],url="litmusreport.com"),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run lutnick-megaspeed-20261218).",
 clips=[dict(speaker=Q,at=VS,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=50.3,label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the spotlight end screen replaces it)"
dev["clips"]="v63 clips array: Warren's question and Lutnick's reply, so every caption sits under its own speaker's name; no cut by LITMUS"
dev["answer_row"]="D1 duck reading (duck-read.mjs): %d Ducked of 3 lines"%nd
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
dev["hold.secs"]="build_spec.py --hold-still 12 sets the hold from the card pages; the old report card is not in final.mp4"
dev["endcard"]="litmusreport.com (Max 2026-12-15; producer.md step 5)"
dev["endcard.url"]=dev["endcard"]; dev["endcard.note"]=dev["endcard"]
dev["focus"]="spec.focus written by pick_focus.py --write (producer.md step 7c); the reference predates it"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
print('ducked',nd)
