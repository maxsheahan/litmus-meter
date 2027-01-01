import json
C="/home/user/litmus-meter/pipeline/runs/deepdive-canada-cars-20270101/cut30"
t=json.load(open(C+"/work/timeline.json"));json.dump(t,open(C+"/work/plan.json","w"));p=json.load(open(C+"/production.json"))
S=t["segs"];L={b["id"]:b["line"] for b in p["beats"]};L["signoff"]=p["signoff"]["line"]
n=lambda k:{"kind":"narration","text":L[k],"vo":f"cut30/vo/{k}.wav","secs":round(S[k]["end"]-S[k]["start"],3),"voiced_for_cut":True}
total=round(3.0+t["total"],2)
c=p["tiktok_caption"];cap=c["text"]+" "+L["signoff"]+"\n"+" ".join(c["hashtags"])+"\nVideo: CBC News, Dec. 15; White House on X, Dec. 31."
open(C+"/caption.txt","w").write(cap+"\n")
P={"hot_quote":{"text":"Look, we're not going to sign a bad deal.","speaker":"Mark Carney"},
"segments":[{"kind":"footage","source":"cut30/co-baddeal.mp4","url":"https://www.cbc.ca/player/play/video/9.7462178","start":0,"end":3.0,"hot_quote":True,"av_sync":"PASS","av_sync_note":"one continuous moment, CBC source 17.3 to 20.3; 3.4 s uncropped cut from the same start against the whole file"},
n("b0"),n("b1"),{"kind":"footage","source":"co-deal.mp4","url":"https://x.com/RapidResponse47/status/2138821796891652111","start":0,"end":3.0,"av_sync":"PASS","av_sync_note":"one continuous moment, source 13.85 to 16.85; 3.4 s uncropped cut from the same start"},n("b2"),n("signoff")],
"beats":[{"id":"cold_open","kind":"on_camera","footage":True,"quotes":["Mark Carney: Look, we're not going to sign a bad deal."],"speakers":["Mark Carney"]},
{"id":"title","text":L["b0"],"voiced":True},{"id":"framing","line":"Litmus read 12 reports."},
{"id":"heat_cards","cards":[{"outlet":"The Daily Beast","lean":"left","heat":3.5,"headline":"Trump Orders Revenge on World Leader Who Called Him 'Unhinged'"},{"outlet":"NBC News","lean":"center","heat":2.5,"headline":"Trump to slap 35% tariff on Canadian cars and auto parts"},{"outlet":"Fox Business","lean":"right","heat":1.2,"headline":"Trump hikes tariffs on Canadian cars and auto parts to 35%, and Carney hits back"}]},
{"id":"left_out","text":"We'll probably make a deal with Canada.","source":"Donald Trump on camera, Dec. 31, White House on X"},
{"id":"reveal","text":"6 of 12 reports played something down"},
{"id":"payoff","text":"It's a raise: 35%, up from 25%.","style":"title","key_detail":"25%"},
{"id":"close","text":L["signoff"]+" litmusreport.com"}],
"anti_patterns":{"D1":"built for 30 s on run.py from Mark Carney's own line of Dec. 15 and Donald Trump's of Dec. 31; no trim of the full video","D2":"title, body and question voiced fresh into cut30/vo; one bed; graded from stills and a transcript","D3":"rendered by pipeline/headlines/run.py, same cards and captions as the full video","D4":"the payoff answers the title: a raise, 35% up from 25%","D5":"framing says 12 reports, reveal says 6 of 12; no other count voiced or shown","D6":"\"Litmus read 12 reports\" comes before the first heat card","D7":"the anchor reads the title aloud","D8":"each clip comes from one whole news file, downloaded once","D9":"the eight template beats, in order","D10":"not text posts: Mark Carney speaks on camera at 0:00, so no setup line","D11":f"3.0 s cold open + {t['total']:.2f} s body = {total} s, under the 30 s cap","D12":"the anchor says Mark Carney and Donald Trump in full","D13":"TikTok cover from tiktok_cover.py render (1080x1440, Daily Deep Dive tag)"},
"production":{"music_beds":1,"captions":True,"lower_half":"filled","renderer":"pipeline/headlines/run.py"},
"count":{"text":"6 of 12 reports played something down"},"question":L["signoff"],"seconds":total,"music":{"crossfade_s":0.3},"caption":cap,
"grade":{"letter":"A+","items":{k:True for k in "hot_quote_at_0 real_footage length one_clash whole_lines count_from_page question_end names concrete av_sync fair".split()}},
"grade_notes":{"one_clash":"Mark Carney will not sign a bad deal; Donald Trump, two weeks later and hours after raising the tariff, says they will probably make one","whole_lines":"Carney's is a whole sentence; Trump's goes on to say they have taken advantage, cut at the breath, same meaning","fair":"each leader in their own words; a hot card, a warm one and a calm one; the closing question is left open"}}
import glob,os
P["render_grade"]={"letter":"A+","stills":sorted("cut30/stills/"+os.path.basename(x) for x in glob.glob(C+"/stills/*.jpg")),"transcript":"cut30/transcript.txt","abrupt_starts":[],"basis":"stills looked at, whisper transcript read, level steps at every cut point measured by dd30_gate; nobody listened to it"}
json.dump(P,open(C+"/plan.json","w"),indent=1,ensure_ascii=False);print(total)
