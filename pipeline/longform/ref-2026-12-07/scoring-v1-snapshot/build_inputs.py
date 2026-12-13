#!/usr/bin/env python3
"""Builds the scoring INPUTS for the weekly long-form (2026-12-07). Runs nothing, calls no model.
Writes: meter/video-plan.json, meter/carried.json, duck/r1/lines.json, duck/r2/lines.json, lines-table.json (feeds LINES.md).
Line text: captions plus the reading that makes sense (src/*/EXCHANGE.md), except CARRIED lines, which keep the Short's
exact meter/reading text so their readings carry (spec-v27 keys in CARRIED below).
Reads the Short (~/litmus-shorts-work/funniest-week-2026-12-07/build) read-only."""
import json, os
H = os.path.expanduser("~/litmus-shorts-work")
SHORT = f"{H}/funniest-week-2026-12-07/build"
OUT = f"{H}/weekly-long-2026-12-07/scoring"
short_duck = {g["group"]: g for g in json.load(open(f"{SHORT}/readings/duck/r1/lines.json"))["groups"]}
v11 = {g["group"]: g for g in json.load(open(f"{SHORT}/readings-v11/duck/r1/lines.json"))["groups"]}

# ---------- carried lines: new meter key -> the Short's sources ----------
# meter_dir/meter_key: the Short's per-run dial-N.json / readings-N.json entries; spec: spec-v27 lines[].id; duck: reading id + folder
CARRIED = {
 "best-11":   dict(meter_dir="meter-run", meter_key="trump-best-1", spec="trump-best-1", reading="s2-1 (readings/caller, readings/finder)"),
 "best-12":   dict(meter_dir="meter-run", meter_key="trump-best-2", spec="trump-best-2 (shown as 3 rows; one meter line)", reading="s2-2 (readings/caller, readings/finder)"),
 "zandi-1":   dict(meter_dir="meter-run", meter_key="zandi-a-1", spec="zandi-a-1", reading="s3a-1 (readings/duck)", duck="z1-1"),
 "zandi-2":   dict(meter_dir="meter-run", meter_key="zandi-a-2", spec="zandi-a-2", reading="s3a-2 (readings/duck)", duck="z1-2"),
 "zandi-3":   dict(meter_dir="meter-run", meter_key="zandi-b-1", spec="zandi-b-1", reading="s3b-1 (readings/duck)", duck="z2-1"),
 "zandi-4":   dict(meter_dir="meter-run", meter_key="zandi-b-2", spec="zandi-b-2", reading="s3b-2 (readings/duck)", duck="z2-2"),
 "zandi-5":   dict(meter_dir="meter-run", meter_key="zandi-b-3", spec="zandi-b-3", reading="s3b-3 (readings/duck)", duck="z2-3"),
 "zandi-6":   dict(meter_dir="meter-run", meter_key="zandi-b-4", spec="zandi-b-4", reading="s3b-4 (readings/duck)", duck="z2-4"),
 "zandi-7":   dict(meter_dir="meter-run", meter_key="zandi-b-5", spec="zandi-b-5", reading="s3b-5 (readings/duck)", duck="z2-5"),
 "johnson-1": dict(meter_dir="meter-run-johnson", meter_key="johnson-1", spec="johnson-1", reading="none (no question; meter only)"),
 "johnson-2": dict(meter_dir="meter-run-johnson", meter_key="johnson-2", spec="johnson-2", reading="none (no question; meter only)"),
 "johnson-5": dict(meter_dir="meter-run-johnson", meter_key="johnson-3", spec="johnson-3 (shown as 2 rows; one meter line)", reading="none (no question; meter only)"),
 "banks-1":   dict(meter_dir="meter-run-banks", meter_key="banks-1", spec="banks-1", reading="s2-1 (readings-v11)", duck="b1-1"),
 "banks-2":   dict(meter_dir="meter-run-banks", meter_key="banks-2", spec="banks-2", reading="s2-2 (readings-v11)", duck="b1-2"),
 "banks-3":   dict(meter_dir="meter-run-banks", meter_key="banks-3", spec="banks-3", reading="s2-3 (readings-v11)", duck="b1-3"),
 "lawn-5":    dict(meter_dir="meter-run", meter_key="trump-grass-1", spec="trump-grass-1", reading="sb-1 (readings/duck)", duck="l1-2"),
 "lawn-6":    dict(meter_dir="meter-run", meter_key="trump-grass-2", spec="trump-grass-2 (spec shows 'I can'; meter and reading text 'I could')", reading="sb-2 (readings/duck)", duck="l1-3"),
 "lawn-7":    dict(meter_dir="meter-run", meter_key="trump-grass-3", spec="trump-grass-3", reading="sb-3 (readings/duck)", duck="l1-4"),
 "lawn-8":    dict(meter_dir="meter-run", meter_key="trump-grass-4", spec="trump-grass-4", reading="sb-4 (readings/duck)", duck="l1-5"),
 "lawn-9":    dict(meter_dir="meter-run", meter_key="trump-grass-5", spec="trump-grass-5", reading="sb-5 (readings/duck)", duck="l1-6"),
 "lawn-10":   dict(meter_dir="meter-run", meter_key="trump-grass-6", spec="trump-grass-6", reading="sb-6 (readings/duck)", duck="l1-7"),
 "lawn-11":   dict(meter_dir="meter-run", meter_key="trump-grass-7", spec="trump-grass-7", reading="sb-7 (readings/duck)", duck="l1-8"),
}
def short_text(k):
    c = CARRIED[k]; return json.load(open(f"{SHORT}/{c['meter_dir']}/dial-1.json"))["lines"][c["meter_key"]]["text"]

# ---------- lines per exchange: (meter key suffix order) text, time range, duck id or None, note ----------
# time ranges: source seconds of the clock the cut list uses for that exchange
BEST = [  # YouTube -jn6VTOXm2Q seconds (EXCHANGE.md rows 29-41)
 ("If you take a look at one industry, the furniture business, I did a lot of hotels and I go to North Carolina, buy furniture, for years.", "3299.72-3307.50", None, "'buy' for the 'by' both tracks wrote (sense)"),
 ("And all of a sudden I see it thinning out, thinning out, thinning out.", "3307.50-3310.70", None, ""),
 ("This was before I was in politics, but I'm a smart guy.", "3310.70-3314.48", None, ""),
 ("I saw what was happening.", "3314.48-3315.90", None, ""),
 ("And all the furniture, that entire industry moved to China.", "3315.90-3319.28", None, "sentence break after 'China' (captions; 0.75 s pause)"),
 ("And North Carolina furniture, it was the capital of the world.", "3319.28-3323.72", None, ""),
 ("Most talented people, they could make a chair, just carve it right in front of your eyes.", "3323.72-3327.88", None, ""),
 ("I'd like to have a little higher back, bum bum bum.", "3327.88-3330.56", None, ""),
 ("It was an amazing place.", "3330.56-3332.96", None, ""),
 ("And now it's all coming back because we're charging tariffs in reverse.", "3332.96-3336.20", None, ""),
 (None, "3336.20-3339.36", None, ""),  # carried best-11
 (None, "3339.36-3353.67", None, "carried as the Short's ONE meter line; captions break it into two sentences after the second 'best ever'"),  # best-12
]
ZANDI = [  # Senate ISVP hearing seconds (EXCHANGE.md rows 10-26; split rows timed by whisper words, +-0.3 s)
 (None, "2070.94-~2072.4", "z1-1", ""),
 (None, "~2072.50-2076.3", "z1-2", "audible 'I can't comment on that, Senator' (captions expand it to 'I cannot')"),
 (None, "2089.67-~2090.4", "z2-1", ""),
 (None, "~2090.46-2093.6", "z2-2", ""),
 (None, "~2093.86-2094.6", "z2-3", "trails off under Sanders"),
 (None, "~2096.1-2101.2", "z2-4", "carried text; EXCHANGE.md reads 'I'm... that's not something within my purview. But again, I can't comment on it.'"),
 (None, "2101.37-2104.66", "z2-5", ""),
 ("Senator, thank you.", "2111.84-~2112.9", "z3-1", ""),
 ("Actually, at the Civil Rights Department, we have a special section for that, our Special Litigation Section and our Criminal Section, which investigate officer shootings.", "~2113.02-2121.2", "z3-2", "'Special Litigation Section' (Whisper both passes; caption 'MITIGATION' is a mishearing)"),
 ("I can tell you, in the past year and a half while I have been there, over 50 police officers and prison guards have been prosecuted.", "2121.3-2127.85", "z3-3", ""),
 ("In particular, we had a scenario in San Diego when an unarmed individual was shot by a police officer in the back, and we tried that case, Senator, three times.", "2128.16-2137.6", "z3-4", "one sentence across EXCHANGE rows 22-23"),
 ("The first two times, the jury came back and it was a hung", "2137.6-2142.0", "z3-5", "cut off by Sanders; whether he says 'jury' is not established"),
 ("Ms. Good's case is still under investigation.", "2145.80-2147.97", "z4-1", "'Ms.' as the Short (captions 'MISS'; same sound, house style)"),
]
JOHNSON = [  # The Hill 7LesgV41Omo file seconds t (upload = t + 1360); trim 103.46-129.06 removed
 (None, "59.10-60.84", None, ""),
 (None, "60.84-63.31", None, ""),
 ("It's so great to be with Secretary Rollins and this incredible delegation.", "64.42-68.2", None, "under the loudest shouting; wording rests on captions + Whisper, flagged unsure in words.json"),
 ("The, the Idaho delegation, the senators and the representatives are some of the most powerful, the most important, most effective members of Congress.", "69.19-77.16", None, "pause 73.37-73.74 inside"),
 (None, "78.02-83.57", None, ""),
 ("I want to extend my gratitude to everyone who helped make this evening possible.", "85.30-89.02", None, ""),
 ("Our Architect of the Capitol, Thomas Austin, Chief Tom Schultz of the U.S. Forest Service, and all the workers and volunteers and students, and of course, the wonderful drivers who shepherded this tree all across the country.", "89.66-102.51", None, "one sentence across two EXCHANGE rows (pause 92.20-92.93)"),
 ("And I want to tell you that this is the largest crowd we've had since I've been involved, so thank you for being here.", "129.29-134.2", None, "first line after the 25.6 s trim"),
 ("That's a, a great testament to Idaho as well, I know.", "134.18-136.62", None, "stammer kept as captions have it"),
 ("Of all the responsibilities that come with being Speaker of the House, this is one of the ones that we look forward to every year.", "140.30-145.3", None, ""),
 ("The tradition really does capture the very best of the American spirit, and even free speech.", "145.32-150.60", None, "one sentence; 0.83 s pause (148.73-149.56) before 'and even free speech' (display may split it)"),
]
BANKS = [  # Senate Banking hearing seconds = file + 9680.981 (EXCHANGE.md rows 10-19)
 (None, "9728.42-9733.04", "b1-1", ""),
 (None, "9733.65-9738.35", "b1-2", ""),
 (None, "9738.87-9744.52", "b1-3", "an 'um' precedes it"),
 ("We now have some 70, when we purchased Mellanox, we had 2,500 people.", "9744.50-9749.34", "b1-4", "restart kept (turbo; captions confirm the restart)"),
 ("We now have about 7,000 employees in Israel, and they're excellent engineers.", "9749.42-9753.04", "b1-5", ""),
 ("They're really good at networking.", "9753.02-9753.81", "b1-6", ""),
 ("They're really good at cybersecurity, and we want to build that site there.", "9754.21-9758.87", "b1-7", ""),
 ("That's the way they describe it.", "9768.44-9770.06", "b2-1", "cut out moved to 9771.48 to keep the aside (Max's ear, 2026-12-07)"),
 ("I don't think it's the way we describe it.", "9770.28-9771.48", "b2-2", "low aside under Banks's next words; wording is Max's ear (2026-12-07), models split"),
]
LAWN = [  # Factba.se Vimeo 1252185305 seconds (EXCHANGE.md table; split rows timed by whisper words, +-0.3 s)
 ("But only questions on this, please.", "1164.36-~1165.8", None, "before the question"),
 ("Do you have any questions for Stuart?", "1165.84-1167.2", None, "before the question; 'Stuart' as published (Stewart McLaurin)"),
 ("Right.", "~1175.9-1176.3", None, "said during the reporter's question; published transcript only (not separable in Whisper)"),
 ("Yeah.", "1181.28-~1181.36", "l1-1", "published (Factba.se = White House captions) and YouTube auto; Whisper small drops it; the Short's text left it out"),
 (None, "~1181.36-1183.36", "l1-2", ""),
 (None, "1183.36-1188.3", "l1-3", "carried text 'I could'; published/on-screen reading is 'I can'"),
 (None, "1188.3-~1191.8", "l1-4", ""),
 (None, "1191.83-1193.16", "l1-5", ""),
 (None, "1193.16-1194.16", "l1-6", ""),
 (None, "1194.16-1196.68", "l1-7", ""),
 (None, "1196.68-1200.3", "l1-8", ""),
 ("They did a fantastic job, elevated because", "1200.9-1203.9", "l1-9", "NEW in the long cut: the Short's duck reading sb-8 was the shorter 'They did a fantastic job.' (Ducked, carried from sb-2); 'because' is soft, under McLaurin's entry"),
 ("Dale.", "~1205.5", "l1-10", "under McLaurin's cut-in; published transcript only, speaker not confirmed by ear"),
 ("And he was getting ready to retire.", "1215.04-1216.44", "l1-11", ""),
 ("He takes care of the grounds, and I, I sort of fell in love with him.", "1216.44-1219.84", "l1-12", "published 'and I -- I sort of'"),
 ("He's been there a long time, and I think he's in his 55th year or something.", "1219.84-1223.8", "l1-13", ""),
 ("And I said why don't you stay for another four years?", "1223.8-1227.32", "l1-14", "Trump, not McLaurin (published speaker-label slip)"),
 ("And he liked what we were doing.", "1227.32-1228.52", "l1-15", ""),
 ("He loved the idea of the ballroom, the whole thing.", "1228.52-1230.48", "l1-16", ""),
 ("And him and Todd. You know Todd Robinson.", "1230.48-~1232.5", "l1-17", "one thought, two published sentences"),
 ("They're some great people that I'll put you in touch with, and you'll get some very good stories.", "~1232.5-1238.15", "l1-18", "cut out at 1238.15"),
]
EX = [("best", "Donald Trump", BEST), ("zandi", "Matthew Zandi", ZANDI), ("johnson", "Mike Johnson", JOHNSON),
      ("banks", "Jensen Huang", BANKS), ("lawn", "Donald Trump", LAWN)]

# resolve text (carried lines take the Short's text)
for g, _, L in EX:
    for i, row in enumerate(L):
        k = f"{g}-{i+1}"
        if (row[0] is None) != (k in CARRIED): raise SystemExit(f"{k}: carried map and table disagree")
        if row[0] is None: L[i] = (short_text(k),) + row[1:]

# ---------- meter briefs ----------
SANDERS_SET = ("Renée Good, a 37-year-old mother of three children, was driving away from a masked ICE officer when she was fatally shot. "
               "Your office did not investigate the officer who shot her. In fact, it shut down the standard investigation that is conducted any time a federal officer uses force. "
               "Instead, your office opened an investigation into Ms. Good's widow. President Trump called Ms. Good a, quote, professional agitator, end of quote.")
BRIEF = {
 "best": "Setting: President Donald Trump, keynote speech at the Reagan National Defense Forum, Ronald Reagan Presidential Library, Simi Valley, California, December 4, 2026, the day the Bureau of Labor Statistics reported November payrolls fell by 6,000. Just before this passage he says other countries' tariffs drove a flight of jobs out of the USA. No question was asked; this is a speech.",
 "zandi": ("Setting: Senate HELP Committee nomination hearing, Washington, December 2, 2026; Matthew Zandi, nominee to the EEOC (Sanders: chief of staff at the Justice Department's Civil Rights Division), questioned by Sen. Bernie Sanders. "
           f"Sanders's set-up, his own account: \"Mr. Zandi, nearly one year ago, {SANDERS_SET}\"\n"
           "Asked, in turn:\n"
           "(1) Mr. Zandi, do you believe that Ms. Good was a professional agitator? Lines 1-2 answer it.\n"
           "(2) Really? Do you believe opening an investigation into the widow, the widow, the bereaved widow of someone killed by ICE officers is appropriate? Lines 3-7 answer it. After line 5 Sanders cut in: You're not? The whole world is.\n"
           "(3) Do you think the Department of Justice should investigate officers who shoot unarmed citizens? Lines 8-12 answer it; Sanders cut him off mid-sentence after line 12.\n"
           "(4) But if I may, not in the case of Ms. Good's. Line 13 answers it."),
 "johnson": "Setting: U.S. Capitol Christmas Tree lighting ceremony, U.S. Capitol, Washington, Wednesday December 2, 2026. House Speaker Mike Johnson (R-La.) opens his remarks while part of the crowd boos and shouts. C-SPAN's description of its clip: \"House Speaker Mike Johnson (R-LA) was booed by anti-Iran war protestors during his remarks at the annual Christmas tree lighting ceremony at the United States Capitol.\" No question was asked; he is responding to the booing. Between lines 7 and 8 about 25 seconds are cut (he welcomes a university marching band, says this is the fourth time he has hosted, and that he is the 56th Speaker).",
 "banks": ("Setting: Senate Banking Committee hearing, Washington, December 3, 2026; Nvidia CEO Jensen Huang questioned under oath by Sen. Jim Banks.\n"
           "Asked: Mr. Huang, yesterday your general counsel, who you just defended moments ago, revealed that Nvidia made a secret agreement with the Chinese Communist Party not to onshore critical technology to the United States as a condition of its acquisition of Mellanox. What does that mean? Lines 1-7 answer it.\n"
           "After line 7 Banks asked: Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party? That's how you assess it? Line 8 answers it."),
 "lawn": ("Setting: President Donald Trump with reporters during a tour of The People's House, the White House Historical Association's museum next to the White House, Washington, December 2, 2026. Just before, reporters asked about other matters and Stewart McLaurin, the association's president, tried to steer back to the museum; Trump then says lines 1-2.\n"
          "Asked (a reporter): Are you planning it to replicate the helipad and the ballroom when it's complete? And then, Mr. President, you talked about the treaties, the history of treaties being signed in the White House. I know Russia and Ukraine has been one that's elusive. Can you give us an update on that as well? Trump says line 3 during the question, after \"being signed\". Lines 4 onward follow the question.\n"
          "After line 12 McLaurin cut in: And using wonderful people like Dale Haney, who's been at the White House grounds crew since 1972. And that's an example of the continuity from president to president that really works with you to take care of that. Line 13 is said under it."),
}
plan = [dict(group=g, brief=BRIEF[g], lines=[r[0] for r in L]) for g, _, L in EX]
json.dump(plan, open(f"{OUT}/meter/video-plan.json", "w"), indent=1, ensure_ascii=False)
json.dump(CARRIED, open(f"{OUT}/meter/carried.json", "w"), indent=1, ensure_ascii=False)

# ---------- duck lines.json ----------
def lines_for(prefix, about, L):
    return [dict(id=r[2], text=r[0], about=about) for r in L if r[2] and r[2].startswith(prefix + "-")]
s3a, s3b, sb, s2 = short_duck["s3a-zandi"], short_duck["s3b-zandi"], short_duck["sb-trump-grass"], v11["s2-huang-banks"]
HELP = "Senate HELP Committee hearing, Wednesday Dec. 2, 2026, on the nomination of Matthew Zandi to the Equal Employment Opportunity Commission. Zandi now works at the Justice Department's Civil Rights Division."
z_lines = {r[2]: r[0] for r in ZANDI}
def zq(ids): return " ".join(z_lines[i] for i in ids)
groups = [
 dict(group="z1-zandi", setting=s3a["setting"], said_before=s3a["said_before"],
      note="The whole answer. Sanders then says \"Really?\" and asks the next question (whether opening an investigation into Ms. Good's widow is appropriate).",
      lines=lines_for("z1", s3a["lines"][0]["about"], ZANDI)),
 dict(group="z2-zandi", setting=s3b["setting"], said_before=s3b["said_before"],
      note="Sanders cuts in between z2-3 and z2-4: \"You're not? The whole world is.\" After z2-5 Sanders asks a new question: \"Do you think the Department of Justice should investigate officers who shoot unarmed citizens?\"",
      lines=lines_for("z2", s3b["lines"][0]["about"], ZANDI)),
 dict(group="z3-zandi", setting=HELP,
      context_before=(f"Sanders, setting up his questions: \"Mr. Zandi, nearly one year ago, {SANDERS_SET}\" "
                      f"Sanders: \"Mr. Zandi, do you believe that Ms. Good was a professional agitator?\" Zandi: \"{zq(['z1-1','z1-2'])}\" "
                      f"Sanders: \"Really? Do you believe opening an investigation into the widow, the widow, the bereaved widow of someone killed by ICE officers is appropriate?\" "
                      f"Zandi: \"{zq(['z2-1','z2-2','z2-3'])}\" Sanders: \"You're not? The whole world is.\" Zandi: \"{zq(['z2-4','z2-5'])}\""),
      said_before="Do you think the Department of Justice should investigate officers who shoot unarmed citizens?",
      note="Sanders cuts him off in the middle of z3-5 (\"But if I may, not in the case of Ms. Good's.\"), and Zandi answers that in the next group.",
      lines=lines_for("z3", "whether the Department of Justice should investigate officers who shoot unarmed citizens", ZANDI)),
 dict(group="z4-zandi", setting=HELP,
      context_before=(f"Sanders: \"Do you think the Department of Justice should investigate officers who shoot unarmed citizens?\" "
                      f"Zandi: \"{zq(['z3-1','z3-2','z3-3','z3-4','z3-5'])}\" (cut off). Earlier in the round Sanders had said Zandi's office did not investigate the officer who shot Ms. Good and opened an investigation into her widow."),
      said_before="But if I may, not in the case of Ms. Good's.",
      note="The whole answer. Sanders then says \"All right.\" and moves to a different case (Alex Pretti).",
      lines=lines_for("z4", "whether the Department of Justice investigated the officer who shot Ms. Good", ZANDI)),
 dict(group="b1-huang-banks",
      setting="Senate Banking Committee hearing, Thursday Dec. 3, 2026. Sen. Jim Banks questions Jensen Huang, Nvidia CEO, under oath.",
      said_before="Mr. Huang, yesterday your general counsel, who you just defended moments ago, revealed that Nvidia made a secret agreement with the Chinese Communist Party not to onshore critical technology to the United States as a condition of its acquisition of Mellanox. What does that mean?",
      note="The whole answer; it is Banks's first question of his round (the chair has just called on him). Banks then says: \"Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party? That's how you assess it?\"",
      lines=lines_for("b1", s2["lines"][0]["about"], BANKS)),
 dict(group="b2-huang-banks",
      setting="Senate Banking Committee hearing, Thursday Dec. 3, 2026. Sen. Jim Banks questions Jensen Huang, Nvidia CEO, under oath.",
      context_before=("Banks: \"Mr. Huang, yesterday your general counsel, who you just defended moments ago, revealed that Nvidia made a secret agreement with the Chinese Communist Party not to onshore critical technology to the United States as a condition of its acquisition of Mellanox. What does that mean?\" "
                      "Huang: \"" + " ".join(r[0] for r in BANKS if r[2] and r[2].startswith("b1-")) + "\""),
      said_before="Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party? That's how you assess it?",
      note="b2-2 is a low aside Huang says under Banks's next words, right after b2-1. Banks then moves on to a CNBC article about Nvidia chips and Iran.",
      lines=lines_for("b2", "whether Huang himself assesses the agreement with the Chinese Communist Party as non-public rather than secret", BANKS)),
 dict(group="l1-trump-lawn", setting=sb["setting"],
      context_before=("Just before, reporters asked Trump about Howard Lutnick and about a person whose name the recording does not settle; Stewart McLaurin, president of the White House Historical Association, said: \"Why don't we take these questions back to the White House\". "
                      "Trump: \"I think we'll take them at a different point. But I have very strong feelings. What we've done is incredible. And the market's been up by trillions of dollars since I put him back. And as I say, he's Babe Ruth. And whether you like it or not, he's Babe Ruth of the chip business. But only questions on this, please. Do you have any questions for Stuart?\" "
                      "During the question below, after \"the history of treaties being signed\", Trump says \"Right.\""),
      # published wording (Factba.se = White House captions) keeps "planning it"; the Short's sb said_before dropped "it"
      said_before="Are you planning it to replicate the helipad and the ballroom when it's complete? And then, Mr. President, you talked about the treaties, the history of treaties being signed in the White House. I know Russia and Ukraine has been one that's elusive. Can you give us an update on that as well?",
      note=("Between l1-9 and l1-10 McLaurin cuts in: \"And using wonderful people like Dale Haney\" (l1-10, Trump's \"Dale.\", is said under it) \"who's been at the White House grounds crew since 1972. And that's an example of the continuity from president to president that really works with you to take care of that.\" "
            "After l1-18 McLaurin thanks him and goes back to the museum; the next question is about something else. He never answers the helipad and ballroom part."),
      lines=lines_for("l1", sb["lines"][0]["about"], LAWN)),
]
for r in ("r1", "r2"):
    json.dump({"groups": groups}, open(f"{OUT}/duck/{r}/lines.json", "w"), indent=1, ensure_ascii=False)

# ---------- table for LINES.md ----------
dk = {c["duck"]: k for k, c in CARRIED.items() if c.get("duck")}
rows = []
for g, who, L in EX:
    for i, (text, t, duck, note) in enumerate(L):
        k = f"{g}-{i+1}"; c = CARRIED.get(k)
        rows.append(dict(meter=k, duck=duck, speaker=who, text=text, time=t, status="CARRIED" if c else "NEW",
                         carried=c, note=note))
json.dump(rows, open(f"{OUT}/lines-table.json", "w"), indent=1, ensure_ascii=False)
print("meter lines", sum(len(p["lines"]) for p in plan), "| duck lines", sum(len(g["lines"]) for g in groups))
for g, _, L in EX:
    n = len(L); c = sum(1 for i in range(n) if f"{g}-{i+1}" in CARRIED); print(g, "lines", n, "NEW", n - c, "CARRIED", c)
for gr in groups: print(gr["group"], [l["id"] for l in gr["lines"]])
