import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
WQ="<b>Reporter</b> White House press"; WA="<b>Donald Trump</b> President"
ASKED_SHORT="Are there limits to your support of Jensen Huang? Will you talk to lawmakers on that?"
q=[("Are there limits to your support of Jensen Huang?",0.88,3.30),
   ("Will you be speaking with lawmakers on that?",3.36,4.80)]
t=[(4.84,6.25),(6.28,10.30),(10.36,16.10),(16.24,18.40),(18.56,20.20),(20.24,23.80),(23.92,32.40),(32.60,35.15)]
short=["Always limits","Wants him back","Two new chips","His strength is chips","Not salesmanship","Genius of making chips","Nothing more important","Back to work soon"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
plan=list(plan)
# v2 (audit v1 item 2): captions leave out both false starts, the same way; the scored sentences keep line 6's ("It's not, it's the genius...")
plan[5]="It's the genius of making chips."
lines=[dict(speaker="Reporter",text=a,at=b,until=c,who=WQ) for a,b,c in q]
for i,(txt,(a,b)) in enumerate(zip(plan,t)):
    l=dict(speaker="Donald Trump",text=txt,at=a,until=b,who=WA,chips=[],short=short[i],id=f"limits-c{i+1}")
    if f"limits-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    lines.append(l)
# call_at (template v27 rule): a claim with no underlined words lands its call at its last word; the last line lands on "get back to work soon"
CALL_AT={"limits-c1":6.25,"limits-c2":10.30,"limits-c5":20.20,"limits-c8":34.20}
for l in lines:
    if l.get("id") in CALL_AT: l["call_at"]=CALL_AT[l["id"]]
nd=len(ducked)
s=dict(template="template-meter66.html",speaker="Donald Trump",occasion="White House South Lawn · Dec. 10, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.5,end=35.95,fade_out=0.04,
  cut_note="clip.mp4 = NBC News' own player, Meet the Press NOW of Dec. 10, 2026, segment 'Trump says there are always limits to his support for Jensen Huang' (nbcnews.com/meet-the-press/video/...-275059781897, 1920x1080), segment seconds 116.9-152.9 (yt-dlp section pull *100-175 saved as src.mp4, then ffmpeg -ss 16.9 -to 52.9 with the framerate filter, 29.97 to 30 fps; clip time 0 = segment 116.9). NBC's picture cuts from the studio to the South Lawn at clip 0.433 (frame 13, frame-difference measure). Footage in clip 0.50 (5 ms RMS: -62 to -75 dB from clip 0.0 to 0.88, the reporter's onset at clip 0.90). Footage out clip 35.95 (Trump's 'soon' ends at clip 35.13; -65 to -80 dB from 35.15 to 36.0, so the last call can be read before the fade; the host's next line starts at src 53.06 = clip 36.16, outside clip.mp4), audio fade-out 0.04 s. No internal cut by LITMUS; the exchange is NBC's own cut of a longer press gaggle. Dropped before the in point: the host's set-up line. Dropped after the out point: the host's next story."),
 source_line="Video and audio: NBC News, Meet the Press NOW, December 10, 2026. Scored by the LITMUS meter on December 11.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker="Donald Trump",name="Donald Trump",role="President",answers=dict(ducked=nd,asked=8))],
  verdict={"Donald Trump":dict(c="d",stamp="Played it down",line="3 of 8 played it down.")},
  receipts={"Donald Trump":[]},header=dict(label="Reporter",text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="the concerns about Jensen Huang behind the question",
  source="calls-3run.json shrinks_what for limits-3, limits-4 and limits-6, the three lines counted as made smaller (strict rule): 'concerns over Huang raised by lawmakers', 'the concerns about Huang his support was questioned over', 'the concerns about Huang behind the question'. Wording by the Producer from the third, with Huang's first name added (no label-key tooling in the cloud).",
  scope="line",from_at=10.36),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run trump-huang-limits-20261211, v2 after the audit).",
 clips=[dict(speaker="Reporter",at=0.5,question=True,label="Reporter",who=WQ,answerer="Donald Trump",asked=ASKED_SHORT),
        dict(speaker="Donald Trump",at=4.84,label="Reporter",who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations",{}))
T63="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=T63
dev["card.pages"]="v63+ card pages; at = seconds after close, ordered and paced to the narration (style+count / made smaller+move / heat)"
dev["clips"]="v63 clips array: one question clip (the reporter) and one answer clip"
dev["answer_row"]=f"D1 duck reading (duck-read.mjs, line ids added): {nd} of 8 claims ducked"
dev["template"]="template-meter66.html: the current dashboard named by producer.md (the reference predates it)"
dev["lines[].call_at"]="template call_at (v27): the four claims with no underlined words land their call at their last word (the default), stated so check_short item 9 counts the needle from them; the last claim lands 0.95 s early, on 'get back to work soon', so its call is readable before the close fade (check_short items 25 and 33)"
dev["lines[].text"]="v2 after audit v1: the caption of limits-c6 leaves out the repeated \"It's not,\" that the scored sentence carries (Whisper medium.en and large-v3-turbo give the sentence without it; small.en and NBC's captions hear a repeat); the reading is of the sentence with those two words"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
s["deviations"]["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
json.dump(s,open('base-spec.json','w'),indent=1)
