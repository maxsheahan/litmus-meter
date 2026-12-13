import json,sys
ref=json.load(open('/home/user/litmus-meter/pipeline/reference/spec-reference-v1.json'))
SEG={
 "patel":dict(A="Kash Patel",role="FBI Director",key="agent",
   occ="FBI National Academy graduation, Quantico · Dec. 10, 2026",
   label="FBI Academy graduation",asked="Patel introduces President Trump",
   start=0.0,end=13.6,
   lines=[(0.04,9.58,"s-greatest"),(9.60,13.36,None)],
   short=["“The greatest president in U.S. history”","“Special agent, President Donald J. Trump”"],
   cut="clip.mp4 = Fox News's own video of the FBI National Academy graduation remarks (foxnews.com/video/6409519102112, 1280x720, the page's HLS stream), source seconds 110.0 to 124.2, clip t = source 110.0 + t. Starts after six seconds of applause; Patel's 'Furthermore' begins clip 0.04. Out at clip 13.6, after 'Trump.' (ends 13.36), before the crowd. No internal cut. Dropped before: Patel certifying the president met the course requirements. Dropped after: applause and Trump's reply.",
   src="Fox News, FBI National Academy graduation, December 10, 2026"),
 "hannity":dict(A="Sean Hannity",role="Fox News host",key="patriot",
   occ="Fox Nation Patriot Awards · aired Dec. 10, 2026",
   label="Fox Nation Patriot Awards",asked="Hannity introduces his Patriot of the Year, Marco Rubio",
   start=0.0,end=11.1,
   lines=[(0.0,6.62,None),(6.64,10.58,None)],
   short=["“Living proof”","“Fled tyranny in search of freedom”"],
   cut="clip.mp4 = Fox News's own vertical clip of the Fox Nation Patriot Awards (foxnews.com/video/6409544581112, 404x720, the only form Fox published), source seconds 24.7 to 41.95, clip t = source 24.7 + t; the clip used is clip-clean.mp4, the same frames with Fox's burned-in word captions removed (ffmpeg delogo x=50 y=512 w=310 h=50); picture otherwise untouched. One internal cut, in crowd cheering only: after 'Patriot of the Year' the crowd cheers for about 5 s; clip 2.6 to 6.7 (source 27.3 to 31.4, whisper of it: [CHEERING], (audience cheers and applauds), [APPLAUSE]) is removed with a 0.04 s audio crossfade, no word dropped. After the cut, clip t = source 28.8 + t for t >= 2.6. In at clip 0.0 (RMS silence at source 24.6-24.9 before 'And tonight's'). Out at clip 11.1 after 'freedom.' (ends about 10.58).",
   src="Fox Nation, Patriot Awards, aired December 10, 2026"),
 "dolan":dict(A="James Dolan",role="New York Knicks owner",key="ring",
   occ="White House Oval Office · Dec. 7, 2026",
   label="Oval Office, Dec. 7",asked="Dolan gives Trump a Knicks championship ring",
   start=0.0,end=16.05,
   lines=[(0.0,11.5,None),(11.6,15.95,None)],
   short=["A genuine player championship ring","“First time ever”"],
   cut="clip.mp4 = Fox News's own vertical clip of the Knicks' White House visit (foxnews.com/video/6409432957112, 324x576, the only form found), source seconds 9.0 to 25.05, clip t = source 9.0 + t; the clip used is clip-clean.mp4, the same frames with Fox's burned-in word captions removed (ffmpeg delogo x=40 y=360 w=250 h=42). In at clip 0.0, after Trump's 'long time.' Out at clip 16.05 in the dip before Trump's 'That's pretty impressive' (source 25.05-25.10 at -41 dB; a whisper of the tail from 25.05 starts 'That's pretty impressive'). The visit was Monday Dec. 7 (Fox's page is dated Dec. 8). No internal cut.",
   src="Fox News, White House, December 7, 2026"),
}
s0=sys.argv[1]; g=SEG[s0]
plan=json.load(open('video-plan.json'))[0]
who=f"<b>{g['A']}</b> {g['role']}"
lines=[]
for i,(t,(a,b,_)) in enumerate(zip(plan['lines'],g['lines'])):
    lines.append(dict(speaker=g['A'],text=t,at=a,until=b,who=who,chips=[],short=g['short'][i],id=f"{g['key']}-c{i+1}"))
s=dict(template="template-meter66.html",speaker=g['A'],occasion=g['occ'],
 voice=dict(file="clip-clean.mp4" if s0!="patel" else "clip.mp4",video="clip-clean.mp4" if s0!="patel" else "clip.mp4",start=g['start'],end=g['end'],fade_out=0.04,cut_note=g['cut']),
 source_line=f"Video and audio: {g['src']}. Scored by the LITMUS meter on December 13.",
 tagDelay=ref["tagDelay"],lines=lines,
 card=dict(pages=[{"id":"lines","title":"Line by line","at":0.0}],columns=[dict(speaker=g['A'],name=g['A'],role=g['role'],answers=dict(ducked=0,asked=0))],
   verdict={},receipts={g['A']:[]},header=dict(label=g['label'],text=g['asked']),parts=False,moves=True,lean=True,noUse=True,gap=28),
 endcard=dict(ref["endcard"]),hold=dict(ref["hold"]),
 reference_note="Built for the Kiss the Ring countdown (kiss-the-ring-20261213); kind A segment, no question was asked.",
 clips=[dict(speaker=g['A'],at=g['lines'][0][0],label=g['label'],who=who,asked=g['asked'])],
 answer_row=dict(ducked=0,answered=[]),
 deviations={"clips":"one clip, no question: a prepared remark, not an exchange","card":"kind C segments show no report card","answer_row":"no question asked, so no duck reading (D1 not applicable)","template":"template-meter66.html"})
json.dump(s,open('base-spec.json','w'),indent=1,ensure_ascii=False)
mean=sum(json.load(open('video-dial.json'))['lines'][k]['score'] for k in json.load(open('video-dial.json'))['lines'] if json.load(open('video-dial.json'))['lines'][k]['status']=='scored')
sc=[v['score'] for v in json.load(open('video-dial.json'))['lines'].values() if v['status']=='scored']
m=round(sum(sc)/len(sc),1)
json.dump({"verdict":{"score":m,"band":"Proportionate","dims":[[d,m] for d in ("framing","language","sourcing","fallacies","structure")],"raised":[],"fallacies":[]},"style_name":"not scored",
 "note":"STAND-IN, not a meter verdict: kind C segments show no report card and verdict3 returns nothing under 3 claims, so the whole-excerpt verdict was not run. Score = mean of the claim heats from video-dial.json. Nothing from this file reaches the screen."},open('verdict.json','w'),indent=1)
print(s0,'ok',m)
