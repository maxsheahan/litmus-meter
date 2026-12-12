import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Jake Tapper"; A="Mark Kelly"
WQ="<b>Jake Tapper</b> CNN anchor"; WA="<b>Mark Kelly</b> D-Ariz., senator"
ASKED_SHORT="“Hegseth just announced that they are going to appeal it. ‘See you in the Supreme Court,’ he said.”"
q=[("Secretary Hegseth just announced that they are going to appeal it.",0.20,2.24),
   ("“See you in the Supreme Court,” he said.",2.30,3.62)]
# at = the line's first word, until = its last word's end (Whisper small.en word times on clip.wav, words.json; the first two
# starts moved to the 5 ms RMS onsets: "Yeah" 3.795, "So" 5.14)
t=[(3.80,4.96),(5.14,12.30),(12.30,18.20),(18.20,22.64),(22.64,25.84),(25.84,32.16),(32.16,35.76),(35.76,39.22),(39.22,41.30),
   (41.30,46.57),(46.57,49.60),(49.60,52.64),(52.64,56.18),(56.18,61.12),(61.12,68.38),(68.38,70.99),(70.99,77.05),(77.05,81.17),
   (81.17,84.32),(84.50,87.00),(87.00,93.92),(93.92,104.24),(104.29,112.67),(112.67,116.08)]
short=["Five minutes ago","First Amendment is the foundation","Service members in public discourse","Military and security issues",
 "On Armed Services. It's my job","Elected to be accountability","They don't like speaking out","He said I should be hanged",
 "Tried to indict us","Why they could go after me","Long service, retired","My pension and my rank","Not backing down",
 "Rights of 2 million on the line","Not going away on this","It's not about me","2 million other service members",
 "It does work to some extent","Admirals and generals changed","Scares them away","Fighting this to the end",
 "Defend the Constitution from them","Swore an oath at 22","Defend it from the Secretary"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
lines=[dict(speaker=Q,text=a,at=b,until=c,who=WQ) for a,b,c in q]
for i,(txt,(a,b)) in enumerate(zip(plan,t)):
    l=dict(speaker=A,text=txt,at=a,until=b,who=WA,chips=[],short=short[i],id=f"appeal-c{i+1}")
    if f"appeal-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    lines.append(l)
nd=len(ducked)
s=dict(template="template-meter66.html",speaker=A,occasion="CNN, The Lead · Dec. 11, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.12,end=116.30,fade_out=0.04,
  cut_note="clip.mp4 = CNN's own clip of The Lead with Jake Tapper, Dec. 11, 2026, 'Dem Sen. Kelly on Trump admin: They don't like people speaking out against them' (edition.cnn.com/2026/12/11/us/video/dem-sen-kelly-on-trump-admin-they-dont-like-people-speaking-out-against-them-the-lead-jake-tapper; the page's own 1920x1080 mp4, 116.35 s, saved whole as src.mp4), all 116.33 s of it, 29.97 to 30 fps. PICTURE CROPPED by LITMUS: CNN aired the interview in a box (x 1146-1868, y 247-653 of 1920x1080) beside live pictures of a different story over a banner about that story ('ONE KILLED, ONE INJURED IN MILWAUKEE ISLAMIC CENTER ATTACK'); clip.mp4 keeps only the interview box (ffmpeg crop=722:406:1146:247, scaled to 1280x720), so the unrelated banner and pictures are not shown. Sound untouched. Footage in clip 0.12 (5 ms RMS: digital silence to 0.05, under -38 dB 0.075-0.19, Tapper's 'Secretary' onset about 0.20). Footage out clip 116.30 (Kelly's 'Defense.' ends about 116.17; under -44 dB from 116.19 to the end of CNN's clip at 116.33), audio fade-out 0.04 s. No internal cut by LITMUS; CNN's clip opens on Tapper's line and ends on Kelly's last word. CNN's camera: Kelly is on screen for the first 1.77 s of Tapper's line, and Tapper from 1.77 to 6.43 s, over Kelly's first words (frame-difference measure). At about clip 83.8-84.6 Tapper is heard under Kelly ('Sure, it scares people'); it is not captioned. Dropped before the in point: nothing in CNN's clip. Dropped after: nothing."),
 source_line="Video and audio: CNN, The Lead with Jake Tapper, December 11, 2026. Scored by the LITMUS meter on December 12.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="D-Ariz., senator",answers=dict(ducked=nd,asked=0))],
  verdict={A:dict(c="u",stamp="Played it up",line="6 of 23 played it up.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="the stakes of his own case, cast as millions of people's free-speech rights",
  source="calls-3run.json: no line reads as made smaller in any of the three runs (readings-1..3.json), so there is no 'made smaller' text. What got bigger, word for word from video-readings.json inflates_what for appeal-14 ('because the First Amendment rights of 2 million people are on the line.').",
  scope="line",from_at=56.18),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run kelly-appeal-20261212).",
 clips=[dict(speaker=Q,at=0.12,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=3.80,label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the spotlight end screen replaces it)"
dev["clips"]="v63 clips array: one question clip (Tapper's line) and one answer clip; no cut"
dev["answer_row"]="D1 duck reading (duck-read.mjs, line ids and said_before added in duck-plan.json): 0 Ducked of 24 lines; every line read 'not asked' because Tapper's line reports Hegseth's announcement and asks nothing"
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
