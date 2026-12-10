import json,sys
ref=json.load(open(sys.argv[1]))
plan=json.load(open('video-plan.json'))[0]['lines']
WQ="<b>Chris Rugaber</b> Associated Press"; WA="<b>Kevin Warsh</b> Fed chairman"
ASKED_SHORT="Does the president's email undercut you?"
q=[("Thank you. Chris Rugaber, Associated Press.",1.24,4.16),
   ("So I just have to ask about the president's email to governors over the weekend.",4.58,9.16),
   ("Can you speak to this, confirm it, and are you worried it undercuts your authority as chairman?",10.10,14.14),
   ("And also, are you worried about the focus on the Board of Governors and what that might mean for his next steps,",14.60,19.68),
   ("such as potential future efforts to remove governors?",20.30,23.92),
   ("Thank you.",24.58,25.10)]
t=[(25.42,27.75),(27.84,32.36),(32.80,41.40),(42.24,45.18),(45.90,48.24),(48.92,52.50),(52.68,54.36),(55.18,66.48),(67.10,72.16),(72.82,78.38),(78.82,85.50),(85.90,89.40)]
short=[None,"Did not receive one","Talks with the president","A good relationship","Happy to engage","His remit is broader","Interested in his views","Quite secure","Heard from governors","They told me","Said publicly before","Not that consequential"]
ducked={l['id'] for l in json.load(open('duck-out/ducked.json')) if l.get('label')=='Ducked'}
plan=list(plan); plan[8]='As to emails that he sent to my fellow governors, I will say I heard about it from them.'
lines=[dict(speaker="Chris Rugaber",text=a,at=b,until=c,who=WQ) for a,b,c in q]
ci=0
for i,(txt,(a,b)) in enumerate(zip(plan,t)):
    l=dict(speaker="Kevin Warsh",text=txt,at=a,until=b,who=WA)
    if i>0:
        ci+=1; l["chips"]=[]; l["short"]=short[i]; l["id"]=f"rugaber-c{ci}"
        if f"rugaber-{i+1}" in ducked: l["_duck"]=True
    lines.append(l)
# badges: first claim shows its call; first duck shows its chip; rest badge false
first_duck=True
for l in lines:
    if "id" not in l: continue
    d=l.pop("_duck",False)
    if l["id"]=="rugaber-c1": continue
    if d and first_duck:
        l["chips"]=[{"kind":"duck","label":"Ducked the question","source":"D1 duck reading"}]; first_duck=False
    else: l["badge"]=False
s=dict(template="template-meter65.html",speaker="Kevin Warsh",occasion="Federal Reserve news conference · Dec. 9, 2026",
 voice=dict(file="clip.mp4",video="clip.mp4",start=1.0,end=89.70,fade_out=0.04,
  cut_note="clip.mp4 = the Federal Reserve's own video of the Dec. 9, 2026 FOMC press conference (federalreserve.gov/monetarypolicy/fomcpresconf20261209.htm, Brightcove video 6409483368112, 1280x720) video seconds 792.0-882.2 (yt-dlp section pull *770-910 saved as src.mp4, then ffmpeg -ss 22.0 -to 112.2; clip time 0 = video 792.0). Footage in clip 1.00 (50 ms RMS on src48.wav: silence src 21.55-23.15 at -55 to -65 dB, Rugaber's 'Thank you' onset src 23.20 = clip 1.20). Footage out clip 89.70 (Warsh's 'news' decays by src 111.40 = clip 89.40; silence src 111.40-113.05 at -55 to -63 dB; the moderator's next call starts about src 113.1), audio fade-out 0.04 s. No internal cut. Dropped before the in point: the moderator's 'Chris'. Dropped after the out point: the next question (ABC News)."),
 source_line="Video and audio: Federal Reserve Board, news conference of December 9, 2026. Scored by the LITMUS meter on December 10.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0},{"id":"used","title":"What he used","at":10.0},{"id":"how","title":"How he spoke","at":18.0}],
  columns=[dict(speaker="Kevin Warsh",name="Kevin Warsh",role="Fed chairman",answers=dict(ducked=6,asked=11))],
  verdict={"Kevin Warsh":dict(c="d",stamp="Played it down",line="7 of 11 played it down.")},
  receipts={"Kevin Warsh":[]},header=dict(label="Chris Rugaber",text=ASKED_SHORT),
  answers_page="how",parts=False,moves=True,lean=True,noUse=True,gap=28),
 target=dict(smaller="the concern that the president's email undercuts his authority",
  source="calls-3run.json shrinks_what for rugaber-4 to rugaber-8 (readings-1..3.json), five of the seven lines counted as made smaller: 'concern that White House pressure undercuts his authority', 'concern the White House email undercuts his authority', 'the concern that the president's email undercuts his authority'. Wording by the Producer in the asker's terms (no label-key tooling in the cloud).",
  scope="line",from_at=42.24),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built from pipeline/reference/spec-reference-v1.json (Producer run warsh-email-20261210, v2 after the audit).",
 clips=[dict(speaker="Chris Rugaber",at=1.0,question=True,label="Chris Rugaber",who=WQ,answerer="Kevin Warsh",asked=ASKED_SHORT),
        dict(speaker="Kevin Warsh",at=25.42,label="Chris Rugaber",who=WA,asked=ASKED_SHORT)],
 answer_row=dict(ducked=6,answered=[]))
dev=dict(ref["deviations"])
dev["clips"]="v63 clips array: one question clip (the reporter) and one answer clip"
dev["answer_row"]="D1 duck reading (duck-read.mjs, line ids added): 6 of 11 claims ducked"
dev["lines[].badge"]="one call pair for the single answer clip: v64/v65 hold every claim's chips through a clip and the 828 px row holds about one pair; the first claim shows its call and the first ducked claim its duck chip, the rest keep their calls in the graph, count and card (Ducked: 6 of 11)"
dev.pop("narration",None); dev.pop("hold.secs",None)
s["deviations"]=dev
json.dump(s,open('base-spec.json','w'),indent=1)
