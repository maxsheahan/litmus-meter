import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
WQ="<b>Andrea Mitchell</b> NBC News"; WA="<b>Marco Rubio</b> Secretary of State"
ASKED_SHORT="\u201cThe failure is that China has those chips.\u201d"
q=[("It's been judged a failure by the CIA director,",0.90,5.60),
   ("and there's a failure. The failure is that China has those chips.",5.84,9.16),
   ("We now know China has those chips.",9.40,10.72)]
t=[(10.78,18.00),(18.42,24.26),(24.80,30.12)]
short=["Protecting access is an ongoing challenge","Companies and individuals work hard to evade it","A constant challenge to enforce the rules"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
lines=[dict(speaker="Andrea Mitchell",text=a,at=b,until=c,who=WQ) for a,b,c in q]
for i,(txt,(a,b)) in enumerate(zip(plan,t)):
    l=dict(speaker="Marco Rubio",text=txt,at=a,until=b,who=WA,chips=[],short=short[i],id=f"mitchell-c{i+1}")
    if i==0 and "mitchell-1" in ducked: l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]
    if i>0: l["badge"]=False
    lines.append(l)
s=dict(template="template-meter65.html",speaker="Marco Rubio",occasion="State Department news conference \u00b7 Dec. 9, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=0.83,end=30.55,fade_out=0.04,
  cut_note="clip.mp4 = NBC News, Meet the Press NOW, Dec. 9, 2026 (nbcnews.com/meet-the-press/video/...-274980933903, NBC's own player, 1920x1080, 29.97 fps re-timed to 30 with ffmpeg framerate) clip seconds 45.0-76.0 (yt-dlp section pull *10-110 saved as src.mp4, then ffmpeg -ss 35.0 -to 66.0; clip time 0 = NBC clip 45.0). Footage in clip 0.83: NBC's own edit sits just before it (a dip to white, clip 0.47-0.80, where NBC joined Rubio's earlier statement to this exchange), so the in point is the first clean frame after it and inside the silence 0.785-0.880 before Mitchell's first word at 0.90 (5 ms RMS on clip.wav). Footage out clip 30.55 (Rubio's 'them.' ends 30.12; digital silence 30.120-30.995; the anchor resumes about 31.1), audio fade-out 0.04 s. No internal cut by LITMUS; NBC chose where its excerpt of the news conference starts and stops. Dropped before the in point: the statement of Rubio's that NBC aired before its edit ('So I am 100 percent confident ... I'm very confident about that.'); it is not shown and may not be adjacent in the news conference. Dropped after the out point: the anchor's next question to Mitchell."),
 source_line="Video and audio: NBC News, Meet the Press NOW, December 9, 2026. Scored by the LITMUS meter on December 10.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker="Marco Rubio",name="Marco Rubio",role="Secretary of State",answers=dict(ducked=0,asked=0))],
  verdict={"Marco Rubio":dict(c="d",stamp="Played it down",line="3 of 3 played it down.")},
  receipts={"Marco Rubio":[]},header=dict(label="Andrea Mitchell",text=ASKED_SHORT),
  answers_page="none",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="the charge that China having the chips is a failure",
  source="calls-3run.json shrinks_what for mitchell-1 to mitchell-3 (readings-1..3.json): 'the failure that China obtained the chips', 'the failure of chips reaching China'. Wording by the Producer as the asker's charge, not as fact (Mitchell: 'It's been judged a failure by the CIA director ... The failure is that China has those chips').",
  scope="line",from_at=10.78),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run rubio-chips-20261210).",
 clips=[dict(speaker="Andrea Mitchell",at=0.83,question=True,label="Andrea Mitchell",who=WQ,answerer="Marco Rubio",asked=ASKED_SHORT),
        dict(speaker="Marco Rubio",at=10.76,label="Andrea Mitchell",who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=0,answered=[]))
dev=dict(ref["deviations"])
dev["clips"]="v63 clips array: one question clip (the reporter) and one answer clip"
dev["answer_row"]="D1 duck reading (duck-read.mjs, line ids added), three runs: every line read 'not asked' (Mitchell made a statement, not a question), so 0 Ducked and no duck chip"
dev["card.answers_page"]="'none': the duck reading is 'not asked' on every line (3 of 3 runs), so the card draws no Ducked row; a 'Ducked: 0 of 0' row would say nothing"
dev["lines[].badge"]="one call pair for the single answer clip: v64/v65 hold every claim's chips through a clip and the 828 px row holds about one pair; the first claim shows its call, the rest keep their calls in the graph, count and card (no duck chip: not asked)"
for k in ("narration","hold.secs","lines[].full_text","lines[].text","lines[].cont"): dev.pop(k,None)
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
