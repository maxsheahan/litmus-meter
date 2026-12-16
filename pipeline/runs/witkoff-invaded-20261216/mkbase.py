import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Alayna Treene"; A="Steve Witkoff"
WQ="<b>Alayna Treene</b> CNN"; WA="<b>Steve Witkoff</b> Special envoy"
ASKED_SHORT="Putin argued Russia did not illegally invade Ukraine. Do you agree?"
q=[["What was your reaction, I'm curious, to when President Putin argued that he believes that Russia did not illegally invade Ukraine,",1.06,8.90],
   ["that he argued it was self-determination? What do you make of that? Do you agree?",9.10,12.95],
   ["But you won't say Russia illegally invaded Ukraine at the start of the war?",51.28,54.95],
   ["But what do you personally believe?",61.14,62.60]]
t=[[14.78,16.20],[16.34,25.90],[26.34,31.10],[31.98,35.00],[35.14,37.40],[37.52,43.00],[43.00,50.95],[55.00,60.95],[66.18,70.05]]
json.dump(q,open('qtimes.json','w')); json.dump(t,open('atimes.json','w'))
short=["They each have views","Wasn't here to listen","Each have an explanation","We're mediators","That's our job","Directed by President Trump","Communication helps","Haven't seen it, not commenting","Looking at somebody. Jared?"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked' and not l.get('voided')}
def ql(x): a,b,c=x; return dict(speaker=Q,text=a,at=b,until=c,who=WQ)
def al(i):
    a,b=t[i]; l=dict(speaker=A,text=plan[i],at=a,until=b,who=WA,chips=[],short=short[i],id=f"invade-c{i+1}")
    if f"invade-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    return l
lines=[ql(q[0]),ql(q[1])]+[al(i) for i in range(0,7)]+[ql(q[2]),al(7),ql(q[3]),al(8)]
nd=len(ducked)
s=dict(template="template-meter66.html",speaker=A,occasion="CNN interview, G20 summit · Dec. 15, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=1.00,end=70.55,fade_out=0.04,
  cut_note="clip.mp4 = CNN's own video page 'I think they each have views. Trump's Special Envoys equivocate over whether Russia illegally invaded Ukraine' (Inside Politics, cnn.com/2026/12/15/politics/video/inside-politics-witkoff-kushner-russia-invasion-ukraine-g20, the page's own HLS stream, 1920x1080), stream seconds 32.22 to 102.86 (only stream 18.0 to 150.2 was downloaded, as src.mp4; clip second t = stream 32.22 + t). Sound untouched. Footage in clip 1.00 (5 ms RMS: the studio goes silent, under -50 dB, from stream 31.7 to 32.6; the tape's room tone, about -37 dB, runs to Treene's 'What' onset at stream 33.28, clip 1.06). CNN's own wipe from the studio to the tape is still on the picture for the first 0.3 s of the question. Footage out: voice.end 70.55, and render23 closes the footage 0.4 s before it, at clip 70.15 (Witkoff's 'Jared?' ends about clip 70.05; room tone after it; Kushner's 'Yeah' starts at stream 102.94, clip 70.72, and is outside), audio fade-out 0.04 s. Caption times (v2, after audit v1 item 3): every line starts on its 20 ms RMS speech onset in clip.wav, not on Whisper's rounded segment times. A short utterance at clip 63.90 to 64.18, before 'I'm looking at somebody', is not captioned: the machine passes disagree on it ('I'm sorry', 'No', CNN's captions 'I know'). Treene's 'Okay.' before her last follow-up is not captioned. No internal cut by LITMUS: one continuous take of the question, both follow-ups and all of Witkoff's replies. Dropped before the in point: the anchor's introduction. Dropped after: Jared Kushner's answer (he also did not say) and the studio discussion."),
 source_line="Video and audio: CNN, December 15, 2026. Scored by the LITMUS meter on December 16.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Special envoy",answers=dict(ducked=nd,asked=len(plan)))],
  verdict={A:dict(c="s",stamp="Straight",line="0 of 8 played it down.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="",
  source="calls-3run.json: no line reads as made smaller or made bigger under the strict three-run rule (8 claims, 0 and 0), so there is no target text.",
  scope="line",from_at=t[0][0]),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run witkoff-invaded-20261216).",
 clips=[dict(speaker=Q,at=1.00,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=13.90,label=Q,who=WA,asked=ASKED_SHORT),
        dict(speaker=Q,at=50.95,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=54.97,label=Q,who=WA,asked=ASKED_SHORT),
        dict(speaker=Q,at=60.95,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=62.95,label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the spotlight end screen replaces it)"
dev["clips"]="v63 clips array: Treene's question, Witkoff's reply, her two follow-ups and his two replies, so every caption sits under its own speaker's name; no cut by LITMUS"
dev["answer_row"]="D1 duck reading (duck-read.mjs on duck-plan.json, which adds line ids and said_before): %d Ducked of 9 lines (lines 1 to 4, 8 and 9 read 'ducks'; lines 5 to 7 carry)"%nd
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
dev["focus"]="spec.focus written by pick_focus.py --write (producer.md step 7c); the reference predates it"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
