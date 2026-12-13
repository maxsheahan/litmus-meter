# build_spec_lf5.py (2026-12-07, render 3) = build_spec_lf4.py with the edits marked lf5: lf5_plan (Zandi flash cut), seg-lf5 tape, gate_b_lf5.json,
# hold 0.4 s, take 13 0.4 s into the end slate, report-card row 4 title "Job-discrimination nominee" (audit of render 2).
# build_spec_lf4.py (2026-12-07, render 2: narration v3, the Mullin bonus segment, no placeholder) = build_spec_lf3.py with the edits marked lf4.
# build_spec_lf3.py (2026-12-07, render-2 fix pass, BRIEF-v4/v4b + narration v2) = build_spec_lf2.py on lf3_plan, gate_b_lf3.json, seg-lf3 tape, vo-v2 takes, take 13 on the end slate.
# build_spec_lf2.py:: build_spec_lf1.py on lf2_plan (ledger + BONUS card + bonus placeholder on the tape),
# template-wide04-lf2, gate_b_lf2.json (2,500 people onset), no #hold card. Edits made by a script from build_spec_lf1.py (kept).
# build_spec_lf1.py (2026-12-07, weekly long-form v1, builder = subagent of session df2e0780). Writes build/spec-lf1a.json.
# Copied from the Short's last spec (funniest-week build/spec-v29.json, template 63) per litmus-short step 2 ("copy the last published
# spec of the same kind"), then every content field is rebuilt for the long cut:
#   times   lf1_plan.timeline() (BRIEF-v1 item 4 cuts, item 9 card holds); rows at the audio-measured edges in ../src/*/EXCHANGE.md and
#           ../scoring/LINES.md, split rows at whisper word starts (../src/*/words.json); marks at whisper word times, then re-timed
#           from the --gates onsets (gate_b_lf1.json) when that file exists
#   words   captions plus the reading that makes sense (BRIEF item 5): "I can just say", "I can't comment on that, Senator",
#           "Stewart", "Ms. Good", Huang's aside as Max heard it (RULINGS 15:36)
#   calls   ../scoring/meter/meter-combined.json (heat, dial, appeal, devices); ducks ../scoring/duck/r1, r2 out/ducked.json; one call per
#           segment as the Short (key lines, chips, calltags, slates from spec-v29); No. 2 Played it down (Max 2026-12-07 "Keep Played it
#           down (Recommended)", BRIEF-v2 item 3); duck segments (4, 1) carry "straight" heads as the Short did, so the needle rests at center
#   notes   carried lines keep the Short's notes; new notes restate a reading (a device's own words, or the dial) and name the source
import json, os, re, sys, copy, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf5_plan as P   # lf5: the Zandi flash cut (lf5_plan header)
R0 = P.ROOT; B = P.BUILD
SHORT = json.load(open(os.path.expanduser("~/litmus-shorts-work/funniest-week-2026-12-07/build/spec-v29.json")))
MC = json.load(open(os.path.join(R0, "scoring/meter/meter-combined.json")))["lines"]
MC.update(json.load(open(os.path.join(R0, "scoring/meter-mullin/meter-combined.json")))["lines"])   # lf4: Mullin, 3 runs $0 local meter
# lf4 bonus call (lead 2026-12-07): both D1 reads Ducked -> the box shows Ducked as No. 4 / No. 1; split or answered -> no call at all
def _dk(r):
    f = os.path.join(R0, "scoring/duck-mullin", r, "out/ducked.json")
    return {x["id"]: x for x in json.load(open(f))} if os.path.exists(f) else None
DM1, DM2 = _dk("r1"), _dk("r2")
BONUS_CALL = "ducked"   # lf4, the LEAD's call on Max's direction (2026-12-07 ~18:30, Max: "you can make a call on dodged or not dodged. This is one thing."):
# asked whether the arrested drivers were all immigrants or not, he answers "Yes" (answers neither half) and moves to the licenses being issued
# illegally; immigration status is never answered. The lead called off the D1 reads; both had finished and stay as provenance
# (r2: m1-2 Ducked, answers a different question, exit 0; r1: m1-1 read as answering, compute kept m1-2 Ducked on its two-word floor, exit 1).
D1 = {x["id"]: x for x in json.load(open(os.path.join(R0, "scoring/duck/r1/out/ducked.json")))}
D2 = {x["id"]: x for x in json.load(open(os.path.join(R0, "scoring/duck/r2/out/ducked.json")))}
LT = {r["meter key"] if "meter key" in r else r.get("key"): r for r in []}
# ---- words on each segment's own source clock ----
def load_words(seg):
    if seg == "mullin":   # lf4: whisper-cli tokens, file clock; source = file + 2280.000 (EXCHANGE.md, measured)
        T_ = json.load(open(os.path.join(R0, "src/6-mullin-bonus/whisper-words-v1.json")))["transcription"]
        return [(x["text"].strip(), x["offsets"]["from"] / 1000 + 2280.0, x["offsets"]["to"] / 1000 + 2280.0) for x in T_]
    f = {"best": "5-trump-best-ever", "zandi": "4-sanders-zandi", "johnson": "3-johnson", "banks": "2-huang-banks", "lawn": "1-trump-lawn"}[seg]
    d = json.load(open(os.path.join(R0, "src", f, "words.json")))["words"]; out = []
    for w in d:
        if seg == "best": out.append((w["word"], w["start_source"], w["end_source"]))
        elif seg == "zandi": out.append((w["word"], w["hearing_start"], w["hearing_end"]))
        elif seg == "johnson": out.append((w["w"], w["start"], w["end"]))
        elif seg == "banks": out.append((w["w"], w["h_start"], w["h_end"]))
        else: out.append((w["word"], w["source_start"], w["source_end"]))
    return out
WORDS = {s["key"]: load_words(s["key"]) for s in P.SEGS}
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "'"))
# caption words whisper heard differently (EXCHANGE.md tables): find them by whisper's spelling
ALIAS = {"my purview": "my preview", "that's not something": "that's not something", "Stewart": "Stuart", "Scotts": "scuts"}
ALIASW = {"CDL": "CDO", "Scotts": "scuts", "Stewart": "Stuart", "purview": "preview", "Haney": "Haney", "Good's": "Goodes"}
def find(seg, words, near, span=4.0):
    """(start of first word, end of last word) of the phrase nearest `near` (source s); fuzzy on 4-letter prefixes."""
    ws = [norm(ALIASW.get(x.strip(".,?!“”"), x)) for x in ALIAS.get(words, words).split()]; W = WORDS[seg]; best = None
    for i in range(len(W)):
        if abs(W[i][1] - near) > span: continue
        ok = True
        for k, x in enumerate(ws):
            if i + k >= len(W): ok = False; break
            y = norm(W[i + k][0])
            if not (y == x or (len(x) >= 3 and y[:4] == x[:4]) or (len(x) < 3 and y.startswith(x))): ok = False; break
        if ok and (best is None or abs(W[i][1] - near) < abs(best[0] - near)): best = (W[i][1], W[i + len(ws) - 1][2])
    if best is None: raise SystemExit("words not found: %s '%s' near %.2f" % (seg, words, near))
    return best
def rowshift(seg, text, a):
    """whisper start of the row's first words minus the row's measured start (0 if whisper cannot place them)."""
    try: return find(seg, " ".join(text.split()[:3]), a, span=3.0)[0] - a
    except SystemExit: return 0.0
GB = json.load(open(os.path.join(B, "gate_b_lf5d.json"))) if os.path.exists(os.path.join(B, "gate_b_lf5d.json")) else {}
# ---- people, name lines, headers ----
WHO = dict(best="<b>Donald Trump</b> · Reagan Foundation · Dec. 4", S="<b>Sen. Bernie Sanders</b> · I-Vt. · Senate hearing · Dec. 2",
           Z="<b>Matthew Zandi</b> · Nominee, job-discrimination agency · Dec. 2", J="<b>Speaker Mike Johnson</b> · R-La. · The Hill · Dec. 2",
           BK="<b>Sen. Jim Banks</b> · R-Ind. · Senate Banking · Dec. 3", H="<b>Jensen Huang</b> · Nvidia CEO · Senate Banking · Dec. 3",
           RP="<b>Reporter</b> · White House · Dec. 2", MM="<b>Markwayne Mullin</b> · Homeland Security Secretary · Dec. 3", RPA="<b>Reporter</b> · Associated Press · Dec. 3", T1="<b>Donald Trump</b> · White House · Dec. 2", M="<b>Stewart McLaurin</b> · Host · Dec. 2")
NAME = dict(MM="Markwayne Mullin", RPA="Reporter", best="Donald Trump", S="Bernie Sanders", Z="Matthew Zandi", J="Mike Johnson", BK="Jim Banks", H="Jensen Huang", RP="Reporter", T1="Donald Trump", M="Stewart McLaurin")
SRC = dict(best="Reagan Foundation YouTube -jn6VTOXm2Q (Reagan National Defense Forum), source 3299.667-3353.667",
           zandi="Senate HELP ISVP help120226, hearing 2025.515-2148.360", johnson="The Hill YouTube 7LesgV41Omo, file t 58.695-103.46 and 129.06-150.82 (upload = t + 1360)",
           banks="Senate Banking archive banking120326 (official), hearing 9703.73-9771.48", lawn="Factba.se Vimeo 1252185305 (White House museum tour), source 1164.22-1238.15", mullin="U.S. Department of Homeland Security YouTube WheCXZQFY2s (press conference, Dec. 3), source 2463.52-2478.40")
Q4a = "Was Ms. Good a “professional agitator”?"; Q4b = "Is investigating her widow appropriate?"; Q4c = "Should officers who shoot unarmed citizens be investigated?"
Q2a = "What was the China deal a senator called secret?"; Q2b = "“That's how you assess it?”"; Q1 = "Can you give us an update on Russia and Ukraine?"
# ---- rows: (who, text, a, b, meter key or None, extras); a/b source s on the segment's clock; a string "w:<words>@<near>" = that phrase's start / end
def R(who, text, a, b, key=None, **kw): return dict(who=who, text=text, a=a, b=b, key=key, **kw)
def C(at, label, asked, who, **kw): return dict(at=at, label=label, asked=asked, who=who, **kw)
SEG = {}
SEG["best"] = dict(clips=[C(3299.667, "No. 5 · In a speech", "", "best"), C("w:And North@3319.3", "No. 5 · In a speech", "", "best", note_break=True),
                          C("w:Our country's@3339.4", "No. 5 · In a speech", "", "best", note_break=True, break_pad=2.31)], rows=[
    R("best", "If you take a look at one industry, the furniture business,", 3299.72, "e:business@3302.5", "best-1"),
    R("best", "I did a lot of hotels and I go to North Carolina, buy furniture, for years.", "w:I did@3303", 3307.50, "best-1", cont=True),
    R("best", "And all of a sudden I see it thinning out, thinning out, thinning out.", 3307.50, 3310.70, "best-2", note="Repeats it: “thinning out”.", marks=[("thinning out, thinning out, thinning out", 3308.5)]),   # lf5f (lead 2026-12-07): the whole repeat underlined from the first "thinning", one unique phrase (the listens matched different repeats of "thinning out")
    R("best", "This was before I was in politics, but I'm a smart guy.", 3310.70, 3314.48, "best-3", note="Praises himself: “I'm a smart guy”.", marks=[("I'm a smart guy", 3313)]),
    R("best", "I saw what was happening.", 3314.48, 3315.90, "best-4"),
    R("best", "And all the furniture, that entire industry moved to China.", 3315.90, 3319.28, "best-5", note="Goes big: “that entire industry”.", marks=[("that entire industry", 3317)]),
    R("best", "And North Carolina furniture, it was the capital of the world.", 3319.28, 3323.72, "best-6"),
    R("best", "Most talented people, they could make a chair, just carve it right in front of your eyes.", 3323.72, 3327.88, "best-7", note="Goes big: “Most talented people”.", marks=[("Most talented people", 3324)]),
    R("best", "I'd like to have a little higher back, bum bum bum.", 3327.88, 3330.56, "best-8"),
    R("best", "It was an amazing place.", 3330.56, 3332.96, "best-9"),
    R("best", "And now it's all coming back because we're charging tariffs in reverse.", 3332.96, 3336.20, "best-10", note="Claims a win: “all coming back”.", marks=[("all coming back", 3334)]),
    R("best", "Jobs and businesses are coming back in record numbers.", 3336.20, 3339.36, "best-11", carry="trump-best-1"),
    R("best", "Our country's financial and jobs numbers are the best ever, best ever,", 3339.36, 3343.90, "best-12", carry="trump-best-2"),
    R("best", "all because of what I've done, because of our great election on November 3rd,", 3344.08, "e:3rd@3348.5", None, carry_row=2),
    R("best", "and because of tariffs, and I guess because of me, because you have to have somebody sell it.", "w:and because of tariffs@3349.5", 3353.60, None, carry_row=3)])
SEG["zandi"] = dict(clips=[C(2025.515, "No. 4 · Asked", Q4a, "S", question=True, answerer="Z"), C("w:Thank you for that@2071", "No. 4 · Asked", Q4a, "Z"),
                           C("w:Do you believe@2077.3", "No. 4 · Asked again", Q4b, "S", question=True, answerer="Z", at_pad=-0.1), C("w:Thanks again@2089.7", "No. 4 · Asked again", Q4b, "Z"),
                           C(2104.80, "No. 4 · Asked", Q4c, "S", question=True, answerer="Z"), C("w:Senator, thank you@2111.9", "No. 4 · Asked", Q4c, "Z"),
                           C(2141.95, "No. 4 · Asked", Q4c, "S", question=True, answerer="Z"), C("w:Good's case@2145.9", "No. 4 · Asked", Q4c, "Z", at_pad=-0.15)], rows=[
    R("S", "Mr. Zandi, nearly one year ago, Renée Good, a 37-year-old mother of three children,", 2025.82, "e:children@2031.5", None, q=True),
    R("S", "was driving away from a masked ICE officer when she was fatally shot.", "w:was driving@2032.5", 2038.10, None, q=True),
    R("S", "Your office did not investigate the officer who shot her.", 2039.43, 2042.92, None, q=True),
    R("S", "In fact, it shut down the standard investigation that is conducted any time a federal officer uses force.", 2043.77, 2050.19, None, q=True),
    R("S", "Instead, your office opened an investigation into Ms. Good's widow.", 2050.99, 2056.30, None, q=True),
    R("S", "President Trump called Ms. Good a, quote, “professional agitator,” end of quote.", 2057.96, 2063.62, None, q=True),
    R("S", "Mr. Zandi, do you believe that Ms. Good was a professional agitator?", 2064.59, 2070.12, None, q=True),
    R("Z", "Thank you for that question, Senator.", 2070.94, "e:Senator@2072.2", "zandi-1", carry="zandi-a-1", duck="z1-1"),
    R("Z", "Since that's an active investigation by the Department of Justice, I can't comment on that, Senator.", "w:Since that's@2072.6", 2076.25, "zandi-2", carry="zandi-a-2", duck="z1-2"),
    R("S", "Really?", 2076.30, 2076.62, None, host=True,
      split_note="lf1b: 'Really?' (2076.30-2076.6, EXCHANGE.md row 11) is captioned as an interjection inside Zandi's clip, as 'You're not?' is; the question clip starts at 'Do you believe' (gates check-lf1b item 25: the question clip at 2076.25 cleared 'Refuses: can't comment' 0.75 s after it landed, 0.86 s needed). Words unchanged, one caption made two."),
    R("S", "Do you believe opening an investigation into the widow,", "w:Do you believe@2077.3", "e:widow@2082", None, q=True),
    R("S", "the widow, the bereaved widow of someone killed by ICE officers is appropriate?", "w:the widow, the bereaved@2083", 2088.23, None, q=True),
    R("Z", "Thanks again, Senator.", 2089.67, "e:Senator@2090.3", "zandi-3", carry="zandi-b-1", duck="z2-1"),
    R("Z", "Again, I'm not actually aware of that investigation.", "w:Again, I'm@2090.6", 2093.55, "zandi-4", carry="zandi-b-2", duck="z2-2"),
    R("Z", "I'm not, but", "w:I'm not, but@2094.0", "e:but@2094.4", "zandi-5", carry="zandi-b-3", duck="z2-3"),
    R("S", "You're not? The whole world is.", "w:You're not@2094.8", "e:is@2096.0", None, host=True),
    R("Z", "That's not something within my purview, but again, I can't comment on it.", "w:that's not something@2096.6", 2101.20, "zandi-6", carry="zandi-b-4", duck="z2-4",
      note="Says it is outside his role: “my purview”."),
    R("Z", "If there is an investigation, I cannot comment on an active investigation.", 2101.37, 2104.66, "zandi-7", carry="zandi-b-5", duck="z2-5"),
    R("S", "Do you think the Department of Justice should investigate officers who shoot unarmed citizens?", 2104.84, 2111.23, None, q=True),
    R("Z", "Senator, thank you.", 2111.84, "e:thank you@2112.6", "zandi-8", duck="z3-1"),
    R("Z", "Actually, at the Civil Rights Department, we have a special section for that,", "w:Actually@2113.1", "e:that@2116.8", "zandi-9", duck="z3-2",
      note="Answers in general: “a special section”.", marks=[("a special section", 2115.5)], note_src="meter devices: Selective answer 'we have a special section for that' 3 of 3 runs; dial downplaying 3/3; D1 r1+r2 z3-2 Ducked (answers a different question)"),
    R("Z", "our Special Litigation Section and our Criminal Section, which investigate officer shootings.", "w:our Special@2117.1", 2121.20, "zandi-9", cont=True),
    R("Z", "I can tell you, in the past year and a half while I have been there,", 2121.30, "e:there@2124.6", "zandi-10", duck="z3-3"),
    R("Z", "over 50 police officers and prison guards have been prosecuted.", "w:over 50@2125", 2127.85, "zandi-10", cont=True, marks=[("over 50", 2125)],
      note="Cites a record: “over 50”.", note_src="meter devices: Citing the record 'over 50 police officers and prison guards' 3 of 3 runs"),
    R("Z", "In particular, we had a scenario in San Diego when an unarmed individual was shot by a police officer in the back,", 2128.16, 2134.92, "zandi-11", duck="z3-4",
      note="Picks one case: “San Diego”.", marks=[("San Diego", 2130.5)], note_src="meter devices: Selective answer 'we had a scenario in San Diego' 3 of 3 runs"),
    R("Z", "and we tried that case, Senator, three times.", 2135.35, 2137.60, "zandi-11", cont=True),
    R("Z", "The first two times, the jury came back and it was a hung...", "w:The first two@2137.8", 2142.00, "zandi-12", duck="z3-5"),
    R("S", "But, if I may, not in the case of Ms. Good?", "w:But if I may@2142.1", 2144.55, None, q=True),
    R("Z", "Ms. Good's case is still under investigation.", 2145.80, 2147.97, "zandi-13", duck="z4-1",
      note="Still open: “still under investigation”.", note_was="Says it is still open: “still under investigation”. (lf1a; 8 words need 2.29 s, the slate leaves 1.6 s: gates check-lf1b item 25)", marks=[("still under investigation", 2146.8)], note_src="meter dial downplaying 3/3; D1 r1+r2 z4-1 answers")])
SEG["johnson"] = dict(clips=[C(58.695, "No. 3 · Booed by protesters", "", "J"), C("w:I want to extend@85.3", "No. 3 · Booed by protesters", "", "J", note_break=True, drop=True)], rows=[
    R("J", "Well, welcome to the United States Capitol.", 59.10, 60.84, "johnson-1", carry="johnson-1"),
    R("J", "We are so happy to welcome you all here.", 60.84, 63.31, "johnson-2", carry="johnson-2"),
    R("J", "It's so great to be with Secretary Rollins and this incredible delegation.", 64.42, 68.20, "johnson-3"),
    R("J", "The, the Idaho delegation, the senators and the representatives are some of the most powerful,", 69.19, 74.40, "johnson-4", b_was=73.37,
      note="Goes big: “the most powerful”.", marks=[("the most powerful", 72.3)], note_src="meter devices: Unsupported superlative 'the most powerful, the most important' 3 of 3 runs; dial overplaying 3/3"),
    R("J", "the most important, most effective members of Congress.", 74.75, 77.16, "johnson-4", cont=True, a_was=73.74),   # lf1b: 'powerful' runs to ~74.4 and 'the most important' starts 74.77 (whisper-cli on mix-lf1d/speech.wav 255.5-262.5 output; check-lf1c item 6: 'powerful' begins 258.82 output, after the old row end)
    R("J", "To all of you that are here to celebrate the Christmas spirit,", 78.02, "e:spirit@80.6", None, carry_row=0, reading_of="johnson-5"),
    R("J", "I apologize on behalf of these folks who don't really believe in that, I guess.", "w:I apologize@80.9", 83.57, "johnson-5", carry="johnson-3"),
    R("J", "I want to extend my gratitude to everyone who helped make this evening possible.", 85.30, 89.02, "johnson-6"),
    R("J", "Our Architect of the Capitol, Thomas Austin, Chief Tom Schultz of the U.S. Forest Service,", 89.66, 95.10, "johnson-7"),
    R("J", "and all the workers and volunteers and students,", 95.76, "e:students@98.6", "johnson-7", cont=True),
    R("J", "and of course, the wonderful drivers who shepherded this tree all across the country.", "w:and of course@98.8", 102.51, "johnson-7", cont=True),
    R("J", "And I want to tell you that this is the largest crowd we've had since I've been involved,", 129.29, "e:involved@132.7", "johnson-8"),
    R("J", "so thank you for being here.", "w:so thank you@132.9", 134.18, "johnson-8", cont=True),
    R("J", "That's a, a great testament to Idaho as well, I know.", 134.18, 136.62, "johnson-9"),
    R("J", "Of all the responsibilities that come with being Speaker of the House,", 140.30, "e:House@142.9", "johnson-10"),
    R("J", "this is one of the ones that we look forward to every year.", "w:this is one of@143.1", 145.30, "johnson-10", cont=True),
    R("J", "The tradition really does capture the very best of the American spirit,", 145.32, 148.73, "johnson-11"),
    R("J", "and even free speech.", 149.56, 150.60, "johnson-11", cont=True)])
SEG["banks"] = dict(clips=[C(9703.73, "No. 2 · Asked", Q2a, "BK", question=True, answerer="H"), C(9728.42, "No. 2 · Asked", Q2a, "H"),
                           C(9744.50, "No. 2 · Asked", Q2a, "H", note_break=True),
                           C(9758.93, "No. 2 · Asked again", Q2b, "BK", question=True, answerer="H"),
                           C(9768.44, "No. 2 · Asked again", Q2b, "H")], rows=[
    R("BK", "Mr. Huang, yesterday your general counsel, who you just defended moments ago,", 9704.03, 9710.04, None, q=True),
    R("BK", "revealed that Nvidia made a secret agreement with the Chinese Communist Party", 9710.82, 9717.10, None, q=True),
    R("BK", "not to onshore critical technology to the United States as a condition of its acquisition of Mellanox. What does that mean?", 9717.61, 9726.56, None, q=True),
    R("H", "It wasn't a secret, it was a non-public agreement.", 9728.42, 9733.04, "banks-1", carry="banks-1", duck="b1-1"),
    R("H", "The Mellanox is a company based in Israel and their engineers were based in Israel.", 9733.65, 9738.35, "banks-2", carry="banks-2", duck="b1-2"),
    R("H", "We wanted, when we purchased Mellanox, we wanted to keep the engineers in Israel.", 9738.87, 9744.50, "banks-3", carry="banks-3", duck="b1-3"),
    R("H", "We now have some 70, when we purchased Mellanox, we had 2,500 people.", 9744.50, 9749.34, "banks-4", duck="b1-4",
      note="Gives a head count: “2,500 people”.", marks=[("2,500 people", 9748.3)], note_src="meter devices: Selective answer 'when we purchased Mellanox, we had 2,500' 3 of 3 runs; dial downplaying 3/3"),
    R("H", "We now have about 7,000 employees in Israel, and they're excellent engineers.", 9749.42, 9753.02, "banks-5", duck="b1-5",
      note="Cites growth: “about 7,000”.", marks=[("about 7,000", 9750.2)], note_src="meter devices: Citing the record 'We now have about 7,000 employees' 2 of 3; Selective answer 3 of 3; dial downplaying 3/3"),
    R("H", "They're really good at networking.", 9753.02, 9753.81, "banks-6", duck="b1-6"),
    R("H", "They're really good at cybersecurity, and we want to build that site there.", 9754.21, 9758.87, "banks-7", duck="b1-7",
      note="Talks plans: “build that site”.", marks=[("build that site", 9757.6)], note_src="meter devices: Selective answer 'we want to build that site there' 2 of 3 runs; dial downplaying 3/3"),
    R("BK", "Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party?", 9758.93, 9765.42, None, q=True),
    R("BK", "That's how you assess it?", 9765.74, 9766.60, None, q=True),
    R("H", "That's the way they describe it.", 9768.44, 9770.06, "banks-8", duck="b2-1",
      note="Puts it on others: “they describe it”.", marks=[("they describe it", 9769.4)], note_src="D1 r1+r2 b2-1 'defers to someone else' (r2 Ducked, r1 not: no duck claim, BRIEF-v1 item 6); meter dial straight 2/3"),
    R("H", "I don't think it's the way we describe it.", 9770.28, 9771.40, "banks-9", duck="b2-2", heard="Max's ear, RULINGS 2026-12-07 15:36")])
SEG["lawn"] = dict(clips=[C(1164.22, "No. 1 · On a museum tour", "", "T1"), C("w:Are you planning@1167.9", "No. 1 · Asked", Q1, "RP", question=True, answerer="T1", at_pad=-0.2),
                          C("w:Well, not much@1181.4", "No. 1 · Asked", Q1, "T1", at_pad=-0.12), C("w:And the grass was@1194.2", "No. 1 · Asked", Q1, "T1", note_break=True),
                          C("w:And he was getting@1215.1", "No. 1 · Asked", Q1, "T1", note_break=True, line_break=True)], rows=[
    R("T1", "But only questions on this, please.", 1164.36, 1165.70, "lawn-1"),
    R("T1", "Do you have any questions for Stewart?", 1165.84, 1167.60, "lawn-2"),
    R("RP", "Are you planning it to replicate the helipad and the ballroom when it's complete?", "w:Are you planning@1167.9", "e:complete@1171.5", None, q=True),
    R("RP", "And then, Mr. President, you talked about the treaties, the history of treaties being signed", "w:And then, Mr.@1171.9", "e:signed@1176.0", None, q=True),
    R("RP", "in the White House. I know Russia and Ukraine has been one that's elusive. Can you give us an update on that as well?", 1176.38, 1181.20, None, q=True),
    R("T1", "Yeah. Well, not much of an update.", 1181.28, "e:update@1183.0", "lawn-5", carry="trump-grass-1", duck="l1-2", folded="lawn-4"),
    R("T1", "I can just say that the grounds of the White House have been brought up to a new level.", 1183.36, 1188.20, "lawn-6", carry="trump-grass-2", duck="l1-3"),
    R("T1", "You know, the grass has been completely replaced.", 1188.30, "e:replaced@1191.0", "lawn-7", carry="trump-grass-3", duck="l1-4"),
    R("T1", "Grass, like people, has a life.", "w:Grass, like@1191.5", 1193.10, "lawn-8", carry="trump-grass-4", duck="l1-5"),
    R("T1", "You know that?", 1193.16, 1194.10, "lawn-9", carry="trump-grass-5", duck="l1-6"),
    R("T1", "And the grass was in very, very bad shape.", 1194.16, 1196.62, "lawn-10", carry="trump-grass-6", duck="l1-7"),
    R("T1", "But we redid the entire grass using Scotts.", 1196.68, 1200.30, "lawn-11", carry="trump-grass-7", duck="l1-8"),
    R("T1", "They did a fantastic job, elevated because...", "w:They did a fantastic@1201.3", 1203.85, "lawn-12", duck="l1-9",
      note="Praises the work: “fantastic job”.", marks=[("fantastic job", 1202.2)], note_src="meter dial overplaying 3/3 (no device named); D1 r1+r2 l1-9 Ducked (carried from l1-3, changes the subject)"),
    R("M", "And using wonderful people like Dale Haney...", "w:And you've seen@1204.0", 1205.42, None, host=True),
    R("M", "Who's been at the White House grounds crew since 1972.", "w:who's been at@1206", "e:1972@1209", None, host=True),
    R("M", "And that's an example of the continuity from president to president that really works with you to take care of that.", "w:And that's an example@1209.6", 1214.95, None, host=True),
    R("T1", "And he was getting ready to retire.", 1215.04, 1216.40, "lawn-14", duck="l1-11",
      note="Still not Ukraine: the groundskeeper.", note_src="D1 r1+r2 l1-11 Ducked (carried from l1-3, changes the subject); meter dial straight 3/3"),
    R("T1", "He takes care of the grounds, and I, I sort of fell in love with him.", 1216.44, 1219.70, "lawn-15", duck="l1-12"),
    R("T1", "He's been there a long time, and I think he's in his 55th year or something.", 1219.84, 1223.70, "lawn-16", duck="l1-13"),
    R("T1", "And I said why don't you stay for another four years?", 1223.80, 1227.20, "lawn-17", duck="l1-14"),
    R("T1", "And he liked what we were doing.", 1227.32, 1228.45, "lawn-18", duck="l1-15"),
    R("T1", "He loved the idea of the ballroom, the whole thing.", 1228.52, 1230.40, "lawn-19", duck="l1-16",
      note="Then the ballroom: “the ballroom”.", marks=[("the ballroom", 1229.3)], note_src="D1 r1+r2 l1-16 Ducked (carried from l1-3); meter dial straight 3/3"),
    R("T1", "And him and Todd. You know Todd Robinson.", 1230.48, "e:Robinson@1233.2", "lawn-20", duck="l1-17"),
    R("T1", "They're some great people that I'll put you in touch with, and you'll get some very good stories.", "w:there's some great@1233.9", 1238.10, "lawn-21", duck="l1-18")])
# lf4: the Mullin bonus (../src/6-mullin-bonus/EXCHANGE.md rows and edges; captions clean verbatim, fillers "um"/"uh" dropped per plugin judgment item 27;
# the question's tail "or are they any of them?" per EXCHANGE.md readings (captions + transcript outrank Whisper))
QB = "“Are they all immigrants?”"
SEG["mullin"] = dict(clips=[C(2463.52, "Bonus · Asked", QB, "RPA", question=True, answerer="MM"), C(2469.50, "Bonus · Asked", QB, "MM")], rows=[
    R("RPA", "Can you clarify, of those 5,200 arrests, roughly,", 2463.60, 2466.32, None, q=True),
    R("RPA", "are any of them, are they all immigrants or are they any of them?", 2466.32, 2469.50, None, q=True),
    R("MM", "Yes.", 2469.55, 2470.15, "mullin-1", duck="m1-1"),
    R("MM", "The ones that we're talking about, the 5,188", 2470.20, 2472.75, "mullin-2", duck="m1-2"),
    R("MM", "were all, in my opinion, issued a CDL illegally.", 2472.75, 2477.95, "mullin-2", cont=True,   # lf4c: split before "were" (2472.69 speech-stem whisper, 2472.93 whisper-cli) so the underline is 4 of 9 words (gates item 6: max 50%) note="Answers a different question: “issued a CDL illegally”.",
      marks=[("issued a CDL illegally", 2475.0)], note_src="lead's call on Max's direction 2026-12-07: asked about immigration status, answers on the licenses; D1 r2 m1-2 Ducked (answers a different question)")])
# one call per segment (the Short's key lines, chips, tags, slates; spec-v29)
KEY = {"best": "best-12", "zandi": "zandi-4", "johnson": "johnson-5", "banks": "banks-1", "lawn": "lawn-6", "mullin": "mullin-2"}
DUCKSEG = {"zandi", "lawn"} | ({"mullin"} if BONUS_CALL == "ducked" else set())
SHORT_L = {l.get("id"): l for l in SHORT["lines"] if l.get("id")}
SHORT_ROWS = {l["text"]: l for l in SHORT["lines"]}
def tm(seg, v, end=False):
    if isinstance(v, (int, float)): return float(v)
    kind, rest = v.split(":", 1); words, near = rest.rsplit("@", 1); a, b = find(seg, words, float(near))
    if kind == "w": return a
    return b
def src_t(seg, v, end=False): return tm(seg, v, end)
def T(seg, s):
    x = P.src_to_tape(seg, s)
    if x is None: raise SystemExit("time %.3f of %s falls outside its parts" % (s, seg))
    return x
lines = []; clips = []; slates = []; heads_by_seg = {}; NB = []
tl, END = P.timeline()
GATES = {}
for S_ in P.SEGS:
    k = S_["key"]; sd = SEG[k]; num = S_["num"]
    for c in sd["clips"]:
        at = T(k, tm(k, c["at"]) + c.get("at_pad", 0.0)); spk = NAME[c["who"]]
        cl = dict(at=round(math.floor(at * 1000) / 1000 - 0.001, 3),   # lf1b: 1 ms early, so the first frame of a clip after a slate (frame times kept to 4 decimals) falls in that clip (gates check-lf1b item 9: a 65 deg "step inside a clip" across the No. 1 number card)
                  seg=num if num is not None else 6, num=str(num) if num is not None else None, label=c["label"], asked=c["asked"], who=WHO[c["who"]].replace("best", ""), speaker=spk, src=SRC[k])
        if cl["num"] is None: del cl["num"]   # lf4: no number badge on the bonus (BONUS is on its card)
        if c.get("question"): cl["question"] = True; cl["answerer"] = NAME[c["answerer"]]
        if c.get("note_break"):   # lf1b: not a clip; a time where the notes box clears (spec.note_breaks, template-wide04-lf1b M10)
            if not c.get("drop"): NB.append(dict(at=round(at + c.get("break_pad", 0.0), 3), seg=num, line_break=bool(c.get("line_break")),
                                                why="the notes box holds <= 4; a break clears it" + (" (moved %.2f s later so the note before it is read: gates check-lf1b item 25)" % c["break_pad"] if c.get("break_pad") else "")))
            continue
        clips.append(cl)
    prev_head = None
    for i, r in enumerate(sd["rows"]):
        a = tm(k, r["a"]); b = tm(k, r["b"]); spk = NAME[r["who"]]
        l = dict(speaker=spk, text=r["text"], at=T(k, a), until=T(k, b), source_s=[round(a, 3), round(b, 3)])
        mk = r.get("key")
        if r.get("q"): l.update(claim=False, heat=1, status="noclaim", call=None, tag=None, question=True, source="EXCHANGE.md + words.json")
        elif r.get("host"): l.update(claim=False, heat=1, status="noclaim", call=None, tag=None, host=True, who=WHO[r["who"]])
        if r.get("unscored_key"): l["meter_key_not_shown"] = r["unscored_key"]; l["meter_note"] = "said inside the reporter's question; the dashboard holds during a question, so it is captioned, not scored on screen"
        if mk and not r.get("cont"):
            m = MC[mk]; sh = SHORT_L.get(r.get("carry")) if r.get("carry") else None
            call = "straight" if k in DUCKSEG else m["dial"]
            l.update(claim=True, heat=m["heat"], status="scored", call=call, tag=None, reading_id=r.get("duck") or mk, id=mk, appeal=m["appeal"], chips=[], calltag=None, why=None, short=None, badge=False,
                     meter=dict(key=mk, heat=m["heat"], heats=m["heats"], dial=m["dial"], dials=m["dials"], appeal=m["appeal"], devices=m["devices"], carried_from=m.get("carried_from"), source="../scoring/meter/meter-combined.json (3 runs, $0 local Opus meter)"),
                     call_source=("duck segment: heads straight so the needle rests at center, as the Short (spec-v29); meter dial %s" % m["dial"]) if k in DUCKSEG else "meter dial %s (%s)" % (m["dial"], "/".join(m["dials"])))
            if r.get("duck"):
                x1, x2 = (DM1 or {}).get(r["duck"]) if k == "mullin" else D1.get(r["duck"]), (DM2 or {}).get(r["duck"]) if k == "mullin" else D2.get(r["duck"])
                if x1 and x2: l["duck"] = dict(id=r["duck"], r1=[x1["said"], x1["label"], x1["how"]], r2=[x2["said"], x2["label"], x2["how"]], source="../scoring/duck%s/r1,r2/out/ducked.json" % ("-mullin" if k == "mullin" else ""))
            if r.get("folded"): l["folded"] = "%s ('Yeah.', 0.08 s) captioned with this line; its own reading (heat %s, %s) is not a separate head on screen" % (r["folded"], MC[r["folded"]]["heat"], MC[r["folded"]]["dial"])
            if sh:   # the Short's content fields, kept word for word
                for f in ("note", "chips", "calltag", "why", "short", "badge", "key", "call_source_short"):
                    if f in sh and sh[f] is not None: l[f] = copy.deepcopy(sh[f])
                if sh.get("marks"): l["marks"] = [dict(words=x["words"], near=None, nth=x.get("nth")) for x in sh["marks"]]
                l["carried_from"] = "funniest-week spec-v29 %s" % r["carry"]
            if r.get("note"): l["note"] = r["note"]; l["note_source"] = r.get("note_src", "")
            if k == "mullin" and BONUS_CALL != "ducked": l["call"] = None; l["call_source"] = "bonus: D1 reads %s, so no call is shown (lead 2026-12-07)" % BONUS_CALL
            if k == "mullin" and mk == KEY[k] and BONUS_CALL == "ducked":   # lf4: the duck chip that grays the gauge and sets the box to Ducked (as No. 4 / No. 1)
                l["chips"] = [dict(label="Ducked the question", kind="duck", source="lead's call on Max's direction 2026-12-07 (BONUS_CALL above); D1 reads kept as provenance")]
                l["call_source"] = "duck segment (lead's call): heads straight so the needle rests at center, as No. 4 and No. 1; meter dial %s" % m["dial"]
            if mk == KEY[k]: l["key"] = True
            elif "key" in l: del l["key"]
            if k == "mullin" and mk == KEY[k]: pass
            elif mk != KEY[k]: l["chips"] = []; l["calltag"] = None; l["why"] = None; l["short"] = None; l["badge"] = False
            prev_head = l
        elif mk and r.get("cont"):
            l.update(claim=False, heat=1, status="noclaim", call=None, tag=None, reading_id=mk, part_of=mk)
        elif not r.get("q") and not r.get("host"):
            l.update(claim=False, heat=1, status="noclaim", call=None, tag=None, reading_id=r.get("reading_of") or (prev_head or {}).get("id"))
            if r.get("carry_row") is not None: l["carried_from"] = "funniest-week spec-v29 row"
        if r.get("marks"):
            l["marks"] = [dict(words=w, near=n) for w, n in r["marks"]]
        if r.get("carry_row") is not None and not r.get("marks"):
            sr = SHORT_ROWS.get(r["text"])
            if sr:
                if sr.get("note"): l["note"] = sr["note"]
                if sr.get("marks"): l["marks"] = [dict(words=x["words"], near=None, nth=x.get("nth")) for x in sr["marks"]]
        if r.get("heard"): l["text_source"] = r["heard"]
        if r.get("note") and not l.get("note"): l["note"] = r["note"]; l["note_source"] = r.get("note_src", "")
        # mark times: whisper words, then the gates' measured onset when known
        for m in l.get("marks", []):
            near = m.pop("near") or (a + b) / 2; nth = m.get("nth")
            if nth:
                occ = [w for w in range(len(WORDS[k])) if a - 0.3 <= WORDS[k][w][1] <= b + 0.3 and norm(WORDS[k][w][0])[:4] == norm(m["words"].split()[0])[:4]]
                near = WORDS[k][occ[nth - 1]][1] if len(occ) >= nth else near
            if not nth: m.pop("nth", None)
            s0, s1 = find(k, m["words"], near + rowshift(k, l["text"], a), span=6.0)
            sh_ = -rowshift(k, l["text"], a); s0 += sh_; s1 += sh_   # whisper drifts (No. 2 up to 1.9 s, EXCHANGE.md): place the phrase relative to the row's measured start
            s0 = max(s0, a); s1 = min(max(s1, s0 + 0.2), b + 0.3)
            m.update(at0=T(k, s0), at1=T(k, s1), kind="note", source="whisper small.en word times (../src/%s words.json)" % k)
            g = GB.get(m["words"])
            if g is not None:   # gate_b_lf1.json is on the output clock (the --gates report's onsets); the spec is on the body clock
                on = g["on"] - P.OPEN; d0 = round(on + 0.05, 3) - m["at0"]; m["at0_whisper"] = m["at0"]; m["at0"] = round(on + 0.05, 3)
                m["at1"] = round(max(m["at1"] + d0, m["at0"] + 0.2, (g["last"] - P.OPEN + 0.15) if g.get("last") else 0), 3)
                m["source"] += "; at0 = --gates onset %.3f + 0.05%s (gate_b_lf1.json)" % (g["on"], ", at1 >= last word %.3f + 0.15" % g["last"] if g.get("last") else "")
        gl = GB.get("L:" + l["text"][:24])
        if gl is not None:   # a note with no underline lands at its line's start: the line starts at the measured onset of its first word
            l["at_whisper"] = l["at"]; l["at"] = round(gl["on"] - P.OPEN, 3); l["at_source"] = "--gates onset %.3f of its first words (gate_b_lf1.json)" % gl["on"]
        if l.get("call"):
            l["call_at"] = round(l["until"] - 0.05, 3)
        for c in l.get("chips", []):
            if c["kind"] == "duck":
                m0 = (l.get("marks") or [{}])[0]; c["at"] = round(m0.get("at0", l["at"]) + 0.35, 3)   # lf1b: 0.35 s after its note (gates check-lf1b items 7/40: same frame)
            else:
                ms = l.get("marks") or []; c["at"] = round((ms[0]["at0"] if ms else l["at"]) + 0.35, 3)
        lines.append(l)
    if k == "mullin": continue   # lf4: the bonus has its BONUS card (below) and no verdict slate
    # slates: the number card before the tape (PRE), the Short's verdict slate after it (POST)
    pre = next(p for p in tl if p["kind"] == "gap" and p["seg"] == k and p["role"] == "pre"); post = next(p for p in tl if p["kind"] == "gap" and p["seg"] == k and p["role"] == "post")
    sv = copy.deepcopy(next(s for s in SHORT["slates"] if s["num"] == str(num)))
    CARD = {5: ("Donald Trump", "President · In a speech · Dec. 4"), 4: ("Bernie Sanders and Matthew Zandi", "Senate hearing on Zandi's nomination · Dec. 2"),
            3: ("Mike Johnson", "House Speaker, R-La. · Capitol Christmas tree lighting · Dec. 2"), 2: ("Jim Banks and Jensen Huang", "Senate Banking hearing · Dec. 3"),
            1: ("Donald Trump", "President · Touring a museum next to the White House · Dec. 2")}
    slates.append(dict(at=pre["t0"], secs=round(pre["d"], 4), num=str(num), name=CARD[num][0], role=CARD[num][1], rows=[], kind_lf="number card", narration=pre["take"] + ".wav",
                       source="cut-list-and-script-v5-APPROVED (who, where, when) + vo-v1 line %s" % pre["take"]))
    sv.update(at=post["t0"], secs=round(post["d"], 4), narration=post["take"] + ".wav", kind_lf="verdict slate (the Short's, spec-v29)")
    slates.append(sv)
# lf2 ending slates (BRIEF-v4b): the ledger (report card), the BONUS card, the bonus-tape PLACEHOLDER
TH = json.load(open(os.path.join(B, "ledger-thumbs/thumbs-v1.json")))
gp = {p["seg"]: p for p in tl if p["kind"] == "gap" and p["seg"] in ("ledger", "bonus")}
LED = [  # BRIEF-v4b 5' word for word; only the speakers' own words inside quotation marks
    dict(n="5", who="Donald Trump", title="President", asked="No question: a speech", asked_note=True, call="up", stamp="Played it up", tell="“Best ever,” the day 6,000 jobs were lost"),
    dict(n="4", who="Matthew Zandi", title="Job-discrimination nominee", asked="Is investigating the widow appropriate?", call="duck", stamp="Ducked", tell="“Not actually aware”"),   # lf5: title from the audit of render 2 (plain words; was "EEOC nominee")
    dict(n="3", who="Mike Johnson", title="House Speaker", asked="No question: booed by anti-war protesters", asked_note=True, call="up", stamp="Played it up", tell="“Don't really believe” in the Christmas spirit"),
    dict(n="2", who="Jensen Huang", title="Nvidia CEO", asked="What was the secret China deal?", call="down", stamp="Played it down", tell="“Non-public,” not secret"),
    dict(n="1", who="Donald Trump", title="President", asked="An update on Russia and Ukraine?", call="duck", stamp="Ducked", tell="7 words on Ukraine, 60 on the lawn")]
for r in LED: r["img"] = TH[r["n"]]["data"]; r["img_src"] = "%s (tape %.1f s, crop %s; clean source frame, no overlays)" % (TH[r["n"]]["file"], TH[r["n"]]["tape_s"], TH[r["n"]]["crop"])
gl_ = gp["ledger"]; t12 = P.VO["12"]
RA = [round(P.VO_LEAD + 0.6 + k * (t12 - 2.0) / 5, 3) for k in range(5)]   # rows slide in 5 to 1 under take 12 (BRIEF-v4b 5'); the last one ~2 s before the take ends
slates.append(dict(at=gl_["t0"], secs=round(gl_["d"], 4), kind="ledger", num="", name="", kicker="LITMUS · Report card", title="The week's top 5 non-answers",
                   cols=["No.", "", "Who", "Asked", "Call", "The tell"], ledger=LED, rows_at=RA, rows=[], narration="12.wav", kind_lf="ledger report card (BRIEF-v4b 5', report-card-mock/ledger-v5.html)",
                   take_note="vo-v2 take 12 %.2f s (BRIEF-v4b addendum)" % t12))
gb_ = gp["bonus"]
slates.append(dict(at=gb_["t0"], secs=round(gb_["d"], 4), num="BONUS", name="Markwayne Mullin", role="Homeland Security Secretary · Press conference on truck-driver arrests · Dec. 3", rows=[],
                   kind_lf="BONUS card (BRIEF-v4b 6'), no narrator", role_source="../src/6-mullin-bonus/FACTS.md (title: DHS description; event: video title; date: DHS description + stream start Dec. 3); no party, no place, per FACTS"))
_mk = [l for l in lines if l.get("id") == "mullin-2"]; _mc = [l for l in lines if l.get("part_of") == "mullin-2" and l.get("marks")]
if _mk and _mc and _mk[0].get("chips"):   # lf4: the bonus chip lands 0.35 s after its note's underline, which sits on the continuation row
    for c in _mk[0]["chips"]: c["at"] = round(_mc[0]["marks"][0]["at0"] + 0.35, 3)
lines.sort(key=lambda l: l["at"]); clips.sort(key=lambda c: c["at"])
for b_ in NB:
    if b_.pop("line_break"):
        ln = min((l for l in lines if l.get("at_whisper") is not None), key=lambda l: abs(l["at_whisper"] - b_["at"]))
        if abs(ln["at_whisper"] - b_["at"]) < 0.5: b_["at"] = round(ln["at"] - 0.05, 3); b_["why"] += "; on its line's measured start"
NB.sort(key=lambda b_: b_["at"])
# the template's headFor() points a line without an id at the next head of its speaker; for a line after its segment's last head that is
# the next segment's first head (No. 5's last lines pointed at lawn-1, so No. 1's first head lost its talk bounce: gates check-lf1b item 9)
segat = lambda t: max((c for c in clips if c["at"] <= t + 1e-6), key=lambda c: c["at"])["seg"]
hds = [l for l in lines if l.get("call") and not l.get("cont")]
for l in lines:
    if l.get("id") or l.get("call") or l.get("question") or l.get("host") or not l.get("reading_id"): continue
    nx = next((h for h in hds if h["speaker"] == l["speaker"] and h["at"] >= l["at"] - 1e-6), None)
    if nx is not None and segat(nx["at"]) != segat(l["at"]) and any(h.get("id") == l["reading_id"] for h in hds):
        l["id"] = l["reading_id"]; l["id_note"] = "lf1b: id = its own head, so the template's headFor() does not point it at the next segment's first head"
# crosstalk rows (EXCHANGE.md CROSSTALK) overlap on the source clock; a caption holds until the next one starts
for i, l in enumerate(lines[:-1]):
    nx = lines[i + 1]["at"]
    if l["until"] > nx: l["until_source_overlap"] = round(l["until"], 3); l["until"] = round(max(l["at"] + 0.2, nx), 4)
    if l.get("call"): l["call_at"] = round(l["until"] - 0.05, 3)
    for m in l.get("marks", []): m["at1"] = round(min(m["at1"], max(l["until"], m["at0"] + 0.2)), 3)
for m in lines[-1].get("marks", []): m["at1"] = round(min(m["at1"], lines[-1]["until"]), 3)
S = copy.deepcopy(SHORT)
S.update(lines=lines, clips=clips, slates=slates, template="template-wide04-lf5.html", kind="C",   # lf1c: BRIEF-v2 item 10 band at 0.892; lf1d/lf1e: sound bar box 176 px (check-lf1e item 17); lf1f: one-page pager hidden (BRIEF-v3 item 2)
           
         speaker="Five exchanges, Dec. 1-7, 2026", occasion="Week of Dec. 1, 2026", segment_order=[s["key"] for s in P.SEGS], count_segs=[5, 3, 2])
S["voice"] = dict(file="seg-lf5/joined-lf5L.mov", video="seg-lf5/joined-lf5L.mov", start=0.0, end=round(END, 4), fade_out=0.04,
                  cut_note="tools/tape_lf1.py: parts frame-exact from the sources at BRIEF-v1 item 4, card gaps in the template gap color", level_note="tools/level_lf1.py")
S["opening"] = dict(secs=round(P.OPEN, 4), footage="seg-lf1/open-lf1.mov", footage_src=P.OPEN_FOOTAGE["note"], top="The week's<br>top 5 non-answers", bottom="Every one <em>scored</em>.",
                    top_note="the Short's opening (BRIEF-v1 item 12)", narration="01.wav")
S["hold"] = dict(secs=0.4, note="lf5 (check-v2 item 33): a 0.4 s paper hold after the close, so the footage and the dashboard fade out to paper before the end slate fades in (render 2 started the end slate AT the close and it faded in over the fading footage)")
S.pop("card", None)   # lf2: the six-panel report card is replaced by the ledger slate (BRIEF-v4b 5')
S["endcard"] = dict(lead="LITMUS scores the language, whatever the side.", url="litmustimes.com", secs=P.ENDCARD,
                    note="the Short's end card text; 20 s end slate for YouTube end-screen elements, text clear of a left-of-center video tile and a right-of-center subscribe circle (BRIEF-v2 item 4)")
S["source_line"] = "Video: Reagan Foundation, Senate Health, Education, Labor and Pensions Committee, The Hill, Senate Banking Committee, Factba.se, U.S. Department of Homeland Security."
S["paired_short"] = "43KQipUa_Cc (BRIEF-v2 item 6)"
# narration takes on the output clock: 0.4 s into each card (BRIEF item 9); the checker places them relative to the close
OPEN = P.OPEN; close_out = OPEN + END - 0.4
starts = [0.4] + [OPEN + sl["at"] + 0.4 for sl in slates if sl.get("narration")] + [OPEN + END - 0.4 + 0.4 + 0.4]   # lf5: take 13 0.4 s into the end slate (the slate starts after the 0.4 s hold)   # lf4d: take 13 0.6 s into the end slate, 0.2 s after the tape's last audio edit (gates check-lf4c item 1: speech AT the edit)   # lf2: take 12 rides the ledger slate; the BONUS card and placeholder carry none   # take 12 0.45 s in: at 0.4 it starts on the picture cut (526.2), read as a word cut at an edit (gates check-lf1b item 1)
files = [P.TAKE["01"]] + [P.TAKE[sl["narration"][:-4]] for sl in slates if sl.get("narration")] + [P.TAKE["13"]]   # lf3: vo-v2 where new (BRIEF-v4b addendum)
S["note_breaks"] = NB
S["music"] = dict(bed="music/litmus-reading-swing-2m05.m4a", card=None, note="Max 2026-12-07: the swing Cover for the countdown; 125.2 s, looped on bar lines by tools/mix_lf1.py to the 562.5 s video (loop points in mix-lf1*/mix-lf1-report.json)")
S["narration"] = dict(files=files, starts_after_close=[round(x - close_out, 4) for x in starts], output_starts=[round(x, 4) for x in starts],
                      note="each take 0.4 s into its card: opening, number card, verdict slate, report card (BRIEF-v1 item 9; vo-v1, Anchorman R2 V3, script v5 APPROVED)")
S["build_notes"] = dict(builder="tools/build_spec_lf2.py from funniest-week spec-v29.json", plan="tools/lf4_plan.py (lf1 cuts, narration v3 card lengths, ledger, BONUS card, Mullin tape)", tape="tools/tape_lf1.py, tools/level_lf1.py, tools/tape_lf4.py",
                        no2="Max 2026-12-07 'Keep Played it down (Recommended)': D1 r1+r2 read b1 Ducked; shown as Played it down, the duck reading kept per line under 'duck'")
S["readings"] = dict(source="../scoring/meter/meter-combined.json; ../scoring/duck/r1, r2 out/ducked.json", whole_answer="../scoring/meter/*-verdict-*.json (meter-combined.json men)")
for k_ in ("picture_patches", "deviations", "report", "target", "sources"): S.pop(k_, None)
S["sources"] = dict(banks_party="banks.senate.gov 'U.S. Senator for Indiana'; Ballotpedia: Republican (RULINGS 15:37)", sanders_party="I-Vt. (RULINGS 15:36)", johnson_party="R-La. (the Short)",
                    jobs_report="BLS November payrolls -6,000 reported Dec. 4 (the Short's slate, Max's ruling for it)", mclaurin="Stewart McLaurin, host (BRIEF-v1 item 8; title not sourced in EXCHANGE.md, so 'Host')")
S["plain_words_ok"] = dict(SHORT.get("plain_words_ok") or {})
# the tape's speech envelope, 15 steps a second, 0-9 (RMS dB -45..-20 to 0..9), from the leveled tape (the Short's builder v48 (10))
import numpy as np
ENVSRC = os.path.join(B, "seg-lf5/joined-lf5L.mov"); FPSE = 15
a_ = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", ENVSRC, "-vn", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
hop = 48000 // FPSE; db = [20 * math.log10(math.sqrt(float((a_[i:i + hop] ** 2).mean())) + 1e-9) for i in range(0, len(a_) - hop + 1, hop)]
S["env"] = {"fps": FPSE, "src": "seg-lf5/joined-lf5L.mov RMS per 1/15 s, (dB+45)/25*9 clipped 0-9", "v": "".join(str(max(0, min(9, round((d + 45) / 25 * 9)))) for d in db)}
S["voice"]["level_note"] = "tools/level_lf1.py: each speaker span to the answer median %.2f LUFS, 40 ms ramps (seg-lf1/level-lf1.json)" % json.load(open(os.path.join(B, "seg-lf1/level-lf1.json")))["target"]
OUTN = sys.argv[1] if len(sys.argv) > 1 else "spec-lf1a.json"
json.dump(S, open(os.path.join(B, OUTN), "w"), indent=1, ensure_ascii=False)
print("lines", len(lines), "heads", sum(1 for l in lines if l.get("call")), "clips", len(clips), "slates", len(slates), "tape end", END, "total", round(OPEN + END - 0.4 + P.ENDCARD, 3))
