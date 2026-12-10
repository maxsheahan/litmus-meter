# Builds seg1/base-spec.json and seg2/base-spec.json (kind A, answer-only clips: both are speech passages, no question asked).
import json
ref=json.load(open('../../reference/spec-reference-v1.json'))
WHO="<b>Donald Trump</b> President"
SEGS={
 "seg1":dict(group="sotu2020",occasion="State of the Union address · Feb. 4, 2020",
  start=1.0,end=26.7,fade=0.3,
  cut="clip.mp4 = PBS NewsHour's own video of its 2020 State of the Union special (pbs.org/video/2020-state-of-the-union-special-nhlpkd, PBS partner player 3037988229, 1280x720) video seconds 1233.9-1261.0 (yt-dlp section pull *1222-1275 saved as sotu-hd.mp4, then ffmpeg -ss 11.9 -to 39.0; clip 0 = sotu-hd 11.9). Footage in clip 1.00 (10 ms RMS: silence sotu-hd 11.18-13.33 at -54 dB after 'Thank you, Tony.'; 'Our' onset 13.33 = clip 1.43). Footage out clip 26.70 (sotu-hd 38.6): chamber applause starts on 'done.' (37.80) with no silence, so the out point sits 0.8 s into the applause with a 0.3 s fade. Dropped before: the Tony Rankins introduction. Dropped after: applause and the next passage (regulation).",
  source="Video and audio: PBS NewsHour, 2020 State of the Union special (Feb. 4, 2020). Scored by the LITMUS meter on December 10, 2026.",
  lines=[("Our roaring economy has, for the first time ever, given many former prisoners the ability to get a great job and a fresh start.",1.43,9.78,"A fresh start"),
         ("This second chance at life is made possible because we passed landmark criminal justice reform into law.",11.05,17.28,"Second chance at life"),
         ("Everybody said that criminal justice reform couldn't be done, but I got it done, and the people in this room got it done.",17.99,25.90,"I got it done")]),
 "seg2":dict(group="quantico",occasion="FBI National Academy graduation · Dec. 10, 2026",
  start=1.0,end=25.1,fade=0.04,
  cut="clip.mp4 = Fox News's own video 6409519565112 ('Trump says juvenile suspect in NYC subway beating of Jacky Liang is a sick kid', foxnews.com/video/6409519565112, 1280x720) video seconds 74.9-99.0 (yt-dlp full pull saved as fox-sickkid.mp4, then ffmpeg -ss 73.9 -to 100.0; clip 0 = video 73.9). Footage in clip 1.00 (10 ms RMS: silence 74.58-75.40 at -76 dB after 'when he was unconscious.'; 'I'll' onset 75.40 = clip 1.50). Footage out clip 25.10 (silence 98.92-99.11 at -59 dB after 'right room.'; 'You want to know the truth' starts 99.11), fade 0.04. Dropped before: Trump's account of the attack. Dropped after: 'You want to know the truth. Get the hell out of here if you think he's --' and the room's laughter.",
  source="Video and audio: Fox News, President Trump at the FBI National Academy graduation (Dec. 10, 2026). Scored by the LITMUS meter on December 10, 2026.",
  lines=[("I'll tell you what, this law is, because of his age, he's going to go to a school for a year and be out.",1.50,10.46,"A year and out"),
         ("He's a bad guy, bad guy.",11.84,13.47,"A bad guy"),
         ("I don't care if he's 12 years old or if he's 100 years old.",13.71,16.26,"12 or 100"),
         ("He's a sick, sick kid.",16.76,18.54,"A sick kid"),
         ("And then he's not going to change either.",19.50,20.95,"Won't change"),
         ("You think he's going to change?",21.22,22.37,"Going to change?"),
         ("You're probably not in the right room.",22.87,25.02,"Wrong room")])}
for d,S in SEGS.items():
    plan=json.load(open(f'{d}/video-plan.json'))[0]['lines']
    assert [t for t,*_ in S['lines']]==plan, d
    lines=[]
    for i,(t,a,b,sh) in enumerate(S['lines']):
        l=dict(speaker="Donald Trump",text=t,at=a,until=b,who=WHO,short=sh,id=f"{S['group']}-c{i+1}",chips=[])
        if i: l["badge"]=False
        lines.append(l)
    s=dict(template="template-meter67.html",speaker="Donald Trump",occasion=S['occasion'],
      voice=dict(file="clip.mp4",video="clip.mp4",start=S['start'],end=S['end'],fade_out=S['fade'],cut_note=S['cut']),
      source_line=S['source'],tagDelay=ref["tagDelay"],lines=lines,
      card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0}],columns=[dict(speaker="Donald Trump",name="Donald Trump",role="President")],
        verdict={},receipts={"Donald Trump":[]},header=dict(label="Donald Trump",text="Second chances"),parts=False,moves=True,lean=True,noUse=True,gap=28),
      endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
      reference_note="Built from pipeline/reference/spec-reference-v1.json for a then-vs-now compilation segment (no question clip: a speech passage).",
      clips=[dict(speaker="Donald Trump",at=S['start'],label="Donald Trump",who=WHO,asked="Second chances")],
      answer_row=dict(ducked=0,answered=[]),
      deviations={"clips":"one answer-only clip: a speech passage, nobody asked a question; the compilation header carries the shared topic",
                  "answer_row":"no question, so no duck reading counts"})
    json.dump(s,open(f'{d}/base-spec.json','w'),indent=1)
print("ok")
