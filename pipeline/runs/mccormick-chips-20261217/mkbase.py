import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
Q="Martha MacCallum"; A="Dave McCormick"
WQ="<b>Martha MacCallum</b> Fox News"; WA="<b>Dave McCormick</b> Senator, R-Pa."
ASKED_SHORT="Reporting from Chinese media that President Trump promised more chips to China. Do you think it's true?"
q=[["There's reporting from Chinese media that President Trump in their meetings at the G20 promised more chips to China.",0.18,7.80],
   ["That has not been substantiated on the White House side.",8.10,10.99],
   ["You know, do you have anything to share with us on that? What do you think about that report? Do you think it's true?",11.38,16.30]]
t=[[16.82,19.23],[19.33,21.32],[21.64,26.59],[27.29,37.10],[37.53,45.75],[45.85,48.30]]
json.dump(q,open('qtimes.json','w')); json.dump(t,open('atimes.json','w'))
short=["Two things to win the AI race","Keep innovation at home","Keep advanced chips from China","Lagging chips can be shared","Advanced chips: must win","Won't respond to unverified reports"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked' and not l.get('voided')}
def ql(x): a,b,c=x; return dict(speaker=Q,text=a,at=b,until=c,who=WQ)
def al(i):
    a,b=t[i]; l=dict(speaker=A,text=plan[i],at=a,until=b,who=WA,chips=[],short=short[i],id=f"chips-c{i+1}")
    if f"chips-{i+1}" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    return l
lines=[ql(x) for x in q]+[al(i) for i in range(6)]
nd=len(ducked)
VS,VE=0.0,48.78
s=dict(template="template-meter66.html",speaker=A,occasion="Fox News, The Story · Dec. 16, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=VS,end=VE,fade_out=0.04,
  cut_note="clip.mp4 = Fox News's own video page '$200M in Nvidia chips found in stolen trucks' (The Story with Martha MacCallum, foxnews.com/video/6409810908112, the page's own HLS stream, 1280x720), video seconds 235.2 to 284.5 (only 120 to 300 was downloaded, as src.mp4; clip second t = video 235.2 + t). Footage in at clip 0.00 (video 235.2), inside the 0.15 s silence (5 ms RMS, under -50 dB) between MacCallum's remark and her question; 'There's' starts at clip 0.18. Footage out: render23 closes the footage 0.4 s before voice.end, at clip 48.38 (video 283.58), inside the 0.1 s silence after 'unverified reports'; McCormick's next word ('but') starts at clip 48.42 and is outside. The clip's sound is faded to silence over clip 48.33 to 48.37 and is silent after it, so no part of 'but' is heard. No cut inside: one continuous take of the whole question and the answer up to that point. Caption times start on 10 ms RMS speech onsets in clip.wav, not on Whisper's rounded segment times. Dropped before the in point: MacCallum's remark comparing the rivalry to the nuclear and space races. Dropped after: the rest of his sentence ('but I do think the President's made clear that those most advanced chips cannot fall in the hands of the Chinese, and I think from the reports we're seeing, it looks like somehow through smuggling or through remote access, those Blackwell chips have gotten into the hands of the Chinese, and in many cases'); the download ends there (video 300 s)."),
 source_line="Video and audio: Fox News, December 16, 2026. Scored by the LITMUS meter on December 17.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker=A,name=A,role="Senator, R-Pa.",answers=dict(ducked=nd,asked=len(plan)))],
  verdict={A:dict(c="d",stamp="Played it down",line="1 of 6 played it down.")},
  receipts={A:[]},header=dict(label=Q,text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="the report that Trump promised China more chips",bigger="",
  source="video-readings.json shrinks_what for chips-4 ('And the president's been very clear, and I think wisely, that lagging chips ... are chips that we can share more broadly.'), the one line all three runs read as made smaller (calls-3run.json, strict rule). No line reads as made bigger.",
  scope="line",from_at=t[3][0]),
 endcard=dict(lead=ref["endcard"]["lead"],url="litmusreport.com"),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run mccormick-chips-20261217).",
 clips=[dict(speaker=Q,at=VS,question=True,label=Q,who=WQ,answerer=A,asked=ASKED_SHORT),
        dict(speaker=A,at=16.60,label=Q,who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=nd,answered=[]))
dev=dict(ref.get("deviations") or {})
S="template-meter63+ structure: required by the v63+ dashboard and report card; the v10c reference predates it"
for k in ("card.answers_page","card.columns","card.header","card.parts","card.receipts","card.verdict","lines[].chips","lines[].short","lines[].who","lines[].id","report.speakers"): dev[k]=S
dev["card.pages"]="v63+ card pages; at = seconds after close (the card is not in final.mp4: the spotlight end screen replaces it)"
dev["clips"]="v63 clips array: MacCallum's question and McCormick's reply, so every caption sits under its own speaker's name; no cut by LITMUS"
dev["answer_row"]="D1 duck reading (duck-read.mjs on video-plan.json): %d Ducked of 6 lines"%nd
dev["template"]="template-meter66.html, the template producer.md names; the reference file still says 65"
dev["lines[].marks"]="the underlines, written by add_marks.py from picks.json and whisper word times (producer.md step 5a; the reference predates it)"
dev["hold.secs"]="build_spec.py --hold-still 12 sets the hold from the card pages; the old report card is not in final.mp4 (the spotlight end screen replaces it)"
dev["endcard"]="litmusreport.com (Max 2026-12-15: videos point people to litmusreport.com; producer.md step 5; the reference file still carries the older domain)"
dev["endcard.url"]=dev["endcard"]
dev["endcard.note"]=dev["endcard"]
dev["focus"]="spec.focus written by pick_focus.py --write (producer.md step 7c); the reference predates it"
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
print('ducked',nd)
