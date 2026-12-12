import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Trevor Phillips"; A="Mike Huckabee"
WQ="<b>Trevor Phillips</b> CBS News"; WA="<b>Mike Huckabee</b> U.S. ambassador to Israel"
ASKED_SHORT="“If you had a message for him [Netanyahu], what would it be?”"
q=json.load(open('qtimes.json'))
t=json.load(open('atimes.json'))
short=["No message for him","Knows how the game is played","How he has been dealt with","The lawfare he has experienced","Of course there are",
 "Trump experienced the same","Court cases, dismissed as ridiculous","Extraordinary pressure","Trump derangement syndrome",
 "“President Trump can't swim”","The world we live in","Hope for a stronger Israel","An undistorted picture of Israel"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
lines=[dict(speaker=Q,text=a,at=b,until=c,who=WQ) for a,b,c in q]
for i,(txt,(a,b)) in enumerate(zip(plan,t)):
    l=dict(speaker=A,text=txt,at=a,until=b,who=WA,chips=[],short=short[i],id=f"message-c{i+1}")
    if f"message-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    lines.append(l)
nd=len(ducked)
s=dict(template="template-meter66.html",speaker=A,occasion="CBS News interview · Dec. 11, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.30,end=105.60,fade_out=0.04,
  cut_note="clip.mp4 = CBS News's own video, 'Extended interview: Mike Huckabee on Eisenkot's call with Trump, what's next for Netanyahu' (cbsnews.com/video/extended-interview-mike-huckabee-on-gadi-eisenkots-call-with-trump-whats-next-for-netanyahu/, published Dec. 11, 2026; the page's own HLS stream, 1920x1080), source seconds 295.0 to 400.72 (only source 275 to 420 was downloaded, as src.mp4; clip second t = source 295.0 + t). Sound untouched. Picture: conformed from CBS's 29.97 fps to a constant 30 fps (one repeated frame about every 33 s), and from clip 105.167 the last frame of Huckabee is HELD by LITMUS: CBS cuts the camera to Phillips at clip 105.20, 0.02 s after Huckabee's last word, and the hold keeps Phillips's face from sitting under Huckabee's name for the last frames (audit v1 item 4). Footage in clip 0.30 (5 ms RMS: under -45 dB from source 294.5 to 295.6; Phillips's 'The' onset about clip 0.65). Footage out clip 105.60 (the template closes 0.4 s earlier, at clip 105.20, 0.02 s after his last word) (Huckabee's 'people.' ends about clip 105.18; under -55 dB from 105.18 to 105.70; Phillips's next question, 'You sound almost sympathetic to Mr. Netanyahu', starts about clip 105.75 and is outside), audio fade-out 0.04 s. No internal cut by LITMUS: one continuous take of the question and the whole answer. Dropped before the in point: the earlier part of the interview (the Trump-Eisenkot call). Dropped after: the rest of the interview."),
 source_line="Video and audio: CBS News, December 11, 2026. Scored by the LITMUS meter on December 12.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="U.S. ambassador to Israel",answers=dict(ducked=nd,asked=1))],
  verdict={A:dict(c="u",stamp="Played it up",line="5 of 13 played it up.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="",bigger="critics as irrationally hostile to Trump",
  source="calls-3run.json: no line reads as made smaller in any of the three runs, so there is no 'made smaller' text. What got bigger, word for word from video-readings.json inflates_what for message-9 ('what we call in America Trump derangement syndrome, where people can't see anything good that President Trump does, no matter what it is.'), the hottest played-up line.",
  scope="line",from_at=t[8][0]),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run huckabee-netanyahu-20261212).",
 clips=[dict(speaker=Q,at=0.30,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=t[0][0],label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the spotlight end screen replaces it)"
dev["clips"]="v63 clips array: one question clip (Phillips's question) and one answer clip; no cut"
dev["answer_row"]="D1 duck reading (duck-read.mjs on duck-plan.json, which adds line ids and said_before): 0 Ducked of 13 lines; line 1 reads 'answers' (he says he has no message), the rest read 'aside'"
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
