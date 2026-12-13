"""combine-mullin.py: ../meter/combine.py for the Mullin bonus (one group, 2 lines, nothing carried, no whole-answer verdict).
"""
#!/usr/bin/env python3
"""(weekly long-form 2026-12-07: copy of funniest-week meter-run/combine.py; group list = best zandi johnson banks lawn; each line also
records carried_from when its three runs were seeded from the Short (carried.json, seed-carried.py), else null = NEW, read here.)
Combine three local-meter runs (Opus, $0) for the funniest-week countdown, 2026-12-07 (copy of blanche-mccaul/meter-run/combine.py;
only the group list changes; a group with < 3 scored lines gets no whole-answer verdict: the meter refuses it, router.ts:204).
Rule (written here because the long-form's combiner was not saved as a script):
 per line: heat = median score of 3; dial = majority of 3; appeal = majority; a device (move or fallacy) is kept when its
 label appears in >= 2 of 3 runs, words = the most common words for that label (ties: earliest run);
 per man: verdict run = the run whose score is the median (first such); dims = median per part across runs;
 a fallacy counts when the whole-answer verdict names it in >= 2 of 3 runs; a line-level fallacy the verdict did not count is dropped.
Calls are NOT taken from here: they are ruled (RULINGS.md). The meter's dial is recorded beside them for disagreement."""
import json, statistics as st
from collections import Counter
R=(1,2,3)
CARRIED={}   # mullin: nothing carried
dial={n:json.load(open(f'dial-{n}.json'))['lines'] for n in R}
rd={n:json.load(open(f'readings-{n}.json'))['lines'] for n in R}
out={'lines':{}, 'men':{}}
for k in dial[1]:
    runs=[dial[n][k] for n in R]
    dc=Counter(r['dial'] for r in runs); ac=Counter(r['appeal'] for r in runs)
    labs=Counter(); words={}
    for r in runs:
        for d in r['device_detail']:
            labs[d['label']]+=1; words.setdefault(d['label'],[]).append((d['words'],d['kind']))
    dev=[]
    for lab,c in labs.items():
        if c>=2:
            wc=Counter(w for w,_ in words[lab]); w=wc.most_common(1)[0][0]
            dev.append(dict(label=lab,kind=words[lab][0][1],words=w,runs=c))
    out['lines'][k]=dict(text=runs[0]['text'],heat=st.median(r['score'] for r in runs),heats=[r['score'] for r in runs],
        dial=dc.most_common(1)[0][0],dials=[r['dial'] for r in runs],dial_runs=dc.most_common(1)[0][1],
        move_field=[r['move'] for r in runs],appeal=ac.most_common(1)[0][0],appeals=[r['appeal'] for r in runs],devices=dev,
        shrinks=[rd[n][k]['shrinks'] for n in R],inflates=[rd[n][k]['inflates'] for n in R],
        dial_reason=runs[0]['dial_reason'],
        carried_from=(CARRIED[k]['meter_dir']+'/meter-combined.json#'+CARRIED[k]['meter_key']) if k in CARRIED else None)
for man in ():   # mullin: 2 lines, under the meter's 3-line floor for a whole-answer verdict (router.ts:204), so no verdict is asked
    V=[json.load(open(f'{man}-verdict-{n}.json')) for n in R]
    if any(v.get('verdict') is None for v in V): out['men'][man]=dict(verdict=None,reason='fewer than 3 scored lines: the meter gives no whole-answer verdict'); continue
    sc=[v['verdict']['score'] for v in V]; med=st.median(sc); pick=sc.index(med)
    fc=Counter(f['name'] for v in V for f in v['verdict']['fallacies'])
    fal=[]
    for name,c in fc.items():
        if c>=2:
            ws=[f['words'] for v in V for f in v['verdict']['fallacies'] if f['name']==name]
            fal.append(dict(name=name,words=Counter(ws).most_common(1)[0][0],all_words=ws,runs=c))
    dims={p:st.median(v['verdict']['dims'][p] for v in V) for p in V[0]['verdict']['dims']}
    raised=Counter(x for v in V for x in v['verdict']['raised'])
    out['men'][man]=dict(scores=sc,heat=med,band=V[pick]['verdict']['band'],style=V[pick]['style_name'],styles=[v['style_name'] for v in V],
        verdict_run=pick+1,dims=dims,fallacies=fal,raised_runs=dict(raised),why=V[pick]['why'],summary=V[pick]['summary_text'])
json.dump(out,open('meter-combined.json','w'),indent=1)
for k,l in out['lines'].items(): print(k,l['heat'],l['dial'],f"{l['dial_runs']}/3",l['appeal'],[(d['label'],d['words'],d['runs']) for d in l['devices']])
for m,x in out['men'].items():
    if x.get('verdict',1) is None: print(m,'no verdict'); continue
    print(m,x['heat'],x['band'],x['style'],x['dims'],[(f['name'],f['words'],f['runs']) for f in x['fallacies']])
