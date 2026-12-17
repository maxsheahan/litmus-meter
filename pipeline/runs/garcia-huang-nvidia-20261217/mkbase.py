import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']; CAPS=json.load(open('captions-answer.json'))
Q="Erin Burnett"; A="Robert Garcia"
WQ="<b>Erin Burnett</b> CNN"; WA="<b>Robert Garcia</b> Representative, D-Calif."
ASKED_SHORT="At this point, can he keep running that company effectively?"
q=json.load(open('qtimes.json')); t=json.load(open('atimes.json'))
short=["Absolutely not","Should not run the company","A national security crisis","Implications for U.S. and allies","Let's be clear","Affair with a possible spy","Multiple affairs, other countries","Not disclosed","Had a security clearance","Should have disclosed it","Questions are important","Investigations will continue","The president is invested","His family is invested in Nvidia","The president defends him","Vance called the board","Should have been gone","Investigate his actions","Who is Ms. Huang?","What did she take?","Questions to be answered"]
assert len(short)==len(plan)==len(t)
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked' and not l.get('voided')}
def ql(x): a,b,c=x; return dict(speaker=Q,text=a,at=b,until=c,who=WQ)
def al(i):
    a,b=t[i]; l=dict(speaker=A,text=CAPS[i],at=a,until=b,who=WA,chips=[],short=short[i],id=f"nvidia-c{i+1}")
    if f"nvidia-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    return l
lines=[ql(x) for x in q]+[al(i) for i in range(len(plan))]
nd=len(ducked)
VS,VE=0.0,114.05
s=dict(template="template-meter66.html",speaker=A,occasion="CNN, Erin Burnett OutFront · Dec. 16, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=VS,end=VE,fade_out=0.04,
  cut_note="clip.mp4 = CNN's own video page 'Top Dem on Oversight Cmte: Huang should not be running Nvidia' (Erin Burnett OutFront, cnn.com/2026/12/16/politics/video/ebof-top-dem-huang-should-not-be-running-nvidia, the page's own HLS stream, 1920x1080), video seconds 4.95 to 119.45 (only 0 to 150 was downloaded, as src.mp4; clip second t = video 4.95 + t). Footage in at clip 0.00 (video 4.95), inside the 0.6 s silence (5 ms RMS under -38 dB) between Burnett's introduction ('...soon to be the chairman.') and 'Congressman Garcia', which starts at clip 0.57. Footage out: render23 closes the footage 0.4 s before voice.end, at clip 113.65 (video 118.60), inside the 0.59 s silence after 'to be answered.'; Burnett's next word ('Yeah') starts at clip 113.91 and is outside. The clip's sound is faded to silence over clip 113.56 to 113.60. No cut inside: one continuous take of the whole question and the whole answer. Caption line starts are on 10 ms RMS speech onsets in clip.wav where a silence precedes them, otherwise on Whisper word times. Dropped before the in point: Burnett's hand-off from Will Ripley's report and her introduction of Garcia. Dropped after: Burnett's reply (quoted on the end screen) and the rest of the interview."),
 source_line="Video and audio: CNN, December 16, 2026. Scored by the LITMUS meter on December 17.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Representative, D-Calif.",answers=dict(ducked=nd,asked=1))],
  verdict={A:dict(c="u",stamp="Played it up",line="2 of 20 played it up.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="the Huang affair as a national security crisis",
  source="video-readings.json inflates_what for nvidia-3 ('This is a national security crisis.': 'Huang situation as a national security crisis'), one of the two lines read as made bigger (calls-3run.json, strict rule); the other is nvidia-13 ('the president's personal investment'). No line reads as made smaller.",
  scope="line",from_at=t[2][0]),
 endcard=dict(lead=ref["endcard"]["lead"],url="litmusreport.com"),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run garcia-huang-nvidia-20261217).",
 clips=[dict(speaker=Q,at=VS,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=34.9,label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the friendly end screen replaces it)"
dev["clips"]="v63 clips array: Burnett's question and Garcia's reply, so every caption sits under its own speaker's name; no cut by LITMUS"
dev["answer_row"]="D1 duck reading (duck-read.mjs on duck-plan.json): %d Ducked of 21 lines"%nd
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and word times (producer.md step 5a; the reference predates it)"
dev["hold.secs"]="build_spec.py --hold-still 12 sets the hold from the card pages; the old report card is not in final.mp4"
dev["endcard"]="litmusreport.com (Max 2026-12-15: videos point people to litmusreport.com; producer.md step 5; the reference file still carries the older domain)"
dev["endcard.url"]=dev["endcard"]; dev["endcard.note"]=dev["endcard"]
dev["lines[].text"]="rebuild 2 (audit v1 item 2): the caption of line 10 reads 'he should have just been disclosing'; the scored text in video-plan.json lacks 'just' (a filler word; CNN's captions drop it, three Whisper passes and the audio at clip 66.16 carry it)"
dev["standing"]="spec.standing: the F1 left-standing reading (standing.json), friendly format, producer.md step 4c"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1,ensure_ascii=False)
print('ducked',nd)
