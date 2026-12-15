#!/usr/bin/env python3
"""base-spec.json + stand-in verdict.json for each same-question segment (sunday-2028-20261213).
Caption times: whisper small.en words on the final clip.wav, boundaries checked against 20 ms RMS pauses (gaps.py)."""
import json, sys
ref = json.load(open('/home/user/litmus-meter/pipeline/reference/spec-reference-v1.json'))
SEG = {
 "sherrill": dict(A="Mikie Sherrill", role="Governor of New Jersey (D)", Q="Dana Bash", qrole="CNN anchor", key="run",
   occ="CNN, State of the Union · Dec. 13, 2026", asked="Will you run for president in the future?",
   lines=[("Q", 0.18, 4.40, "You said, “I am not running for president. I am running the state of New Jersey.”"),
          ("Q", 4.72, 7.40, "Both of those are present-tense, accurate statements."),
          ("Q", 9.50, 14.04, "But you didn't answer whether or not you are going to potentially run."),
          ("A", 14.28, 15.70, None, "Not planning to run"),
          ("Q", 15.84, 17.86, "Is this like a hard no?"),
          ("A", 17.92, 19.40, None, "Running New Jersey")],
   cut="clip.mp4 = CNN's own video of the State of the Union interview (cnn.com/2026/12/13/politics/video/sherrill-new-jersey-sotu, 720p), clip t = source 305 + 14.85 + t (source section src.mp4 starts at video 305 s). In at src 14.85 in silence before Bash's 'You said'; out at src 34.85 in silence after 'New Jersey.'. No internal cut. Bash's 'Is this like a hard no?' overlaps Sherrill's end of line 1.",
   src="CNN, State of the Union, December 13, 2026"),
 "emanuel": dict(A="Rahm Emanuel", role="Former ambassador to Japan (D)", Q="Kristen Welker", qrole="NBC moderator", key="odds",
   occ="NBC News, Meet the Press · Dec. 13, 2026", asked="If you run, how do you overcome 1% odds?",
   lines=[("Q", 0.04, 4.90, "In our poll, Ambassador, you sit at 1%. I know it's still early."),
          ("Q", 5.36, 12.30, "I do know you're considering a potential run for president. If you decide to get into this race, how do you overcome those odds?"),
          ("A", 14.56, 15.40, None, "Get to two"),
          ("A", 16.76, 19.30, None, "Very simple"),
          ("A", 19.64, 23.40, None, "Nowhere to go but up")],
   cut="clip.mp4 = NBC News's own video of the Meet the Press interview (nbcnews.com/meet-the-press/video/rahm-emanuel-says-he-s-in-good-company-at-bottom-of-polls-as-he-weighs-2028-bid-full-interview-275190853739, 720p), source section 1:38-2:25, clip t = src 12.64 + t. In in silence before Welker's 'In our poll'; out in silence after 'good company.' No internal cut; the 2.3 s pause before 'Try to get to two' and his laugh are kept.",
   src="NBC News, Meet the Press, December 13, 2026"),
 "raskin": dict(A="Jamie Raskin", role="Representative (D-Md.)", Q="Jonathan Karl", qrole="ABC anchor", key="pelosi",
   occ="ABC News, This Week · Dec. 13, 2026", asked="Did Pelosi urge you to run in 2028?",
   lines=[("Q", 0.05, 8.45, "My friend Jonathan Martin with Politico reported that Nancy Pelosi had urged you to consider running for president in 2028. Is that happening?"),
          ("A", 8.55, 11.00, None, "Don't know where it's from"),
          ("Q", 11.05, 12.10, "Is it true?"),
          ("A", 12.32, 17.00, None, "Private"),
          ("A", 17.10, 21.90, None, "Anything my party needs"),
          ("Q", 21.94, 23.40, "Including possibly a presidential run?"),
          ("A", 23.50, 27.30, None, "Would look at that"),
          ("A", 27.55, 28.10, None, "Of course")],
   cut="clip.mp4 = ABC News's own video of the This Week interview (abcnews.go.com/ThisWeek/video/x-138884242), source section 10:00-11:01, two pieces: src 9.62-26.69 (clip 0-17.07) and src 46.45-57.70 (clip 17.07-28.32). One internal cut, both ends in measured silence, 20/30 ms fades: it drops about 20 s in which Raskin talks about his Judiciary Committee work after 'private' and before 'But obviously'. No word of the 2028 exchange is dropped.",
   src="ABC News, This Week, December 13, 2026"),
 "raimondo": dict(A="Gina Raimondo", role="Former Commerce Secretary (D)", Q="Jonathan Karl", qrole="ABC anchor", key="raise",
   occ="ABC News, This Week · Dec. 13, 2026", asked="Are you running for president?",
   lines=[("Q", 0.46, 4.50, "And before you go, very simple question. Are you running for president?"),
          ("A", 7.54, 17.74, None, "Raise Us"),
          ("A", 17.90, 22.28, None, "Critical issue in '28"),
          ("Q", 23.34, 26.12, "So was that a no, a yes, a maybe?"),
          ("A", 28.16, 36.88, None, "CEO of Raise Us"),
          ("Q", 37.32, 39.76, "All right, sounds like a potential platform.")],
   cut="clip.mp4 = ABC News's own video of the This Week interview (abcnews.go.com/ThisWeek/video/x-138884241), source section 7:12-8:07, two pieces: src 7.25-25.03 (clip 0-17.78) and src 30.85-53.33 (clip 17.78-40.30). One internal cut, both ends in measured silence: it drops one sentence (about 6 s) about her own family after 'without losing their job,' and before 'So that's where my focus is'. Karl's question, his follow-up and both her answers are whole.",
   src="ABC News, This Week, December 13, 2026"),
}
s0 = sys.argv[1]; g = SEG[s0]
plan = json.load(open(f'{s0}/video-plan.json'))[0]
ducked = {r['id']: r for r in json.load(open(f'{s0}/duck-out/ducked.json'))}
whoA = f"<b>{g['A']}</b> {g['role']}"; whoQ = f"<b>{g['Q']}</b> {g['qrole']}"
lines, clips, ai = [], [], 0
for ent in g['lines']:
    if ent[0] == "Q":
        _, a, b, text = ent
        lines.append(dict(speaker=g['Q'], text=text, at=a, until=b, who=whoQ))
        clips.append(dict(speaker=g['Q'], at=a, label=g['Q'], who=whoQ, asked=g['asked'], question=True, answerer=g['A']))
    else:
        _, a, b, _, short = ent
        lid = f"{g['key']}-{ai + 1}"
        chips = []
        if ducked.get(lid, {}).get('label') == 'Ducked' and not ducked[lid].get('voided'):
            chips.append({"kind": "duck", "label": "Ducked the question", "source": "D1 duck reading"})
        lines.append(dict(speaker=g['A'], text=plan['lines'][ai], at=a, until=b, who=whoA, id=lid, chips=chips, short=short))
        clips.append(dict(speaker=g['A'], at=a, label=g['Q'], who=whoA, asked=g['asked']))
        ai += 1
assert ai == len(plan['lines']), (s0, ai)
# a turn change is one clip entry: merge consecutive same-speaker clip entries
mc = []
for c in clips:
    if mc and mc[-1]['speaker'] == c['speaker']: continue
    mc.append(c)
nd = sum(1 for r in ducked.values() if r.get('label') == 'Ducked' and not r.get('voided'))
na = [r['id'] for r in ducked.values() if r.get('said') == 'answers']
dur = json.load(open(f'{s0}/cuts.json'))['duration']
s = dict(template="template-meter66.html", speaker=g['A'], occasion=g['occ'],
  voice=dict(file="clip.mp4", video="clip.mp4", start=0.0, end=dur, fade_out=0.04, cut_note=g['cut']),
  source_line=f"Video and audio: {g['src']}. Scored by the LITMUS meter on December 13.",
  tagDelay=ref["tagDelay"], lines=lines,
  card=dict(pages=[{"id": "lines", "title": "Line by line", "at": 0.0}],
    columns=[dict(speaker=g['A'], name=g['A'], role=g['role'], answers=dict(ducked=nd, asked=len(plan['lines'])))],
    verdict={}, receipts={g['A']: []}, header=dict(label=g['Q'], text=g['asked']), answers_page="lines",
    parts=False, moves=False, lean=False, noUse=True, gap=28),
  endcard=dict(ref["endcard"]), hold=dict(ref["hold"]),
  reference_note="Built from pipeline/reference/spec-reference-v1.json for a kind C same-question segment (sunday-2028-20261213).",
  clips=mc, answer_row=dict(ducked=nd, answered=na),
  deviations={"clips": "one clip per speaking turn: the host's questions sit under the host's own name line",
    "answer_row": "D1 duck reading", "card": "kind C segment: no report card (compile_spec.py draws the slate)",
    "hold.secs": "kind C segment: no report card hold; compile_spec.py sets the slate",
    "lines[].chips": "D1 duck reading: every line read as Ducked carries the duck chip",
    "template": "template-meter66.html (v67 on main)"})
json.dump(s, open(f'{s0}/base-spec.json', 'w'), indent=1, ensure_ascii=False)
d = json.load(open(f'{s0}/video-dial.json'))['lines']
sc = [v['score'] for v in d.values() if v['status'] == 'scored']; m = round(sum(sc) / len(sc), 1)
json.dump({"verdict": {"score": m, "band": "Proportionate", "dims": [[k, m] for k in ("framing", "language", "sourcing", "fallacies", "structure")], "raised": [], "fallacies": []},
  "style_name": "not scored",
  "note": "STAND-IN, not a meter verdict: kind C segments show no report card, so the whole-excerpt verdict was not run. Score = mean of the claim heats from video-dial.json. Nothing from this file reaches the screen."},
  open(f'{s0}/verdict.json', 'w'), indent=1)
print(s0, 'ok', m, 'ducked', nd, 'answered', na)
