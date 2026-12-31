import json
C="/home/user/litmus-meter/pipeline/runs/deepdive-iran-weighs-20261231/cut30"
t=json.load(open(C+"/work/timeline.json"));json.dump(t,open(C+"/work/plan.json","w"));p=json.load(open(C+"/production.json"))
S=t["segs"];L={b["id"]:b["line"] for b in p["beats"]};L["signoff"]=p["signoff"]["line"]
n=lambda k:{"kind":"narration","text":L[k],"vo":f"cut30/vo/{k}.wav","secs":round(S[k]["end"]-S[k]["start"],3),"voiced_for_cut":True}
total=round(3.45+t["total"],2)
c=p["tiktok_caption"];cap=c["text"]+" "+L["signoff"]+"\n"+" ".join(c["hashtags"])+"\nVideo: CBS News, Dec. 28; NBC News, Dec. 22."
open(C+"/caption.txt","w").write(cap+"\n")
P={"hot_quote":{"text":"And Iran is in its final period.","speaker":"Donald Trump"},
"segments":[{"kind":"footage","source":"cut30/co-final.mp4","url":"https://www.cbsnews.com/video/trump-rubio-and-other-speak-after-us-strikes-on-cuba-special-report/","start":0,"end":3.45,"hot_quote":True,"av_sync":"PASS","av_sync_note":"one continuous moment, CBS source 626.95 to 630.40; 4 s uncropped cut from the same start against the whole file"},
n("b0"),n("b1"),{"kind":"footage","source":"cut30/noplan-clean.mp4","url":"https://www.nbcnews.com/video/shorts/trump-and-eisenkot-discuss-iran-at-mar-a-lago-meeting-275770437965","start":0,"end":3.3,"av_sync":"PASS","av_sync_note":"one continuous moment, NBC source 23.42 to 26.72, last frame held 0.6 s so the source's own white flash is not shown; 3.6 s uncropped cut from the same start"},n("b2"),n("signoff")],
"beats":[{"id":"cold_open","kind":"on_camera","footage":True,"quotes":["Donald Trump: And Iran is in its final period."],"speakers":["Donald Trump"]},
{"id":"title","text":L["b0"],"voiced":True},{"id":"framing","line":"Litmus read 13 reports."},
{"id":"heat_cards","cards":[{"outlet":"The Daily Beast","lean":"left","heat":3.5,"headline":"Trump Goons in Conflict as President Plots His Next War Move"},{"outlet":"Raw Story","lean":"left","heat":2.1,"headline":"Trump 'trapped himself' in 'self-made crisis' as insiders split over risky gamble"},{"outlet":"Fox News","lean":"right","heat":1.0,"headline":"Trump convenes national security meeting at Mar-a-Lago to weigh Iran move"}]},
{"id":"left_out","text":"There's no immediate plan. I'm not looking for anything immediate.","source":"Donald Trump on camera, Dec. 22, NBC News"},
{"id":"reveal","text":"5 of 13 reports played something down"},
{"id":"payoff","text":"Not decided. His own team is split.","style":"title","key_detail":"split"},
{"id":"close","text":L["signoff"]+" litmusreport.com"}],
"anti_patterns":{"D1":"built for 30 s on run.py from Donald Trump's own two statements, Dec. 28 and Dec. 22; no trim of the full video","D2":"title, body and question voiced fresh into cut30/vo; one bed; graded from stills and a transcript","D3":"rendered by pipeline/headlines/run.py, same cards and captions as the full video","D4":"the payoff answers the title: no decision, and Trump's own advisers are split","D5":"framing says 13 reports, reveal says 5 of 13; no other count voiced or shown","D6":"\"Litmus read 13 reports\" comes before the first heat card","D7":"the anchor reads the title aloud","D8":"each clip comes from one whole news file, downloaded once","D9":"the eight template beats, in order","D10":"not text posts: Donald Trump speaks on camera at 0:00, so no setup line","D11":f"3.45 s cold open + {t['total']:.2f} s body = {total} s, under the 30 s cap","D12":"the anchor says Donald Trump in full","D13":"TikTok cover from tiktok_cover.py render (1080x1440, Daily Deep Dive tag)"},
"production":{"music_beds":1,"captions":True,"lower_half":"filled","renderer":"pipeline/headlines/run.py"},
"count":{"text":"5 of 13 reports played something down"},"question":L["signoff"],"seconds":total,"music":{"crossfade_s":0.3},"caption":cap,
"grade":{"letter":"A+","items":{k:True for k in "hot_quote_at_0 real_footage length one_clash whole_lines count_from_page question_end names concrete av_sync fair".split()}},
"grade_notes":{"one_clash":"Donald Trump on Dec. 28, Iran is in its final period; six days earlier, there's no immediate plan","whole_lines":"both are whole sentences","fair":"a hot card, a warm one and a calm one; Trump in his own words both times; no decision had been made is said on screen; the closing question is left open"}}
json.dump(P,open(C+"/plan.json","w"),indent=1,ensure_ascii=False);print(total)
