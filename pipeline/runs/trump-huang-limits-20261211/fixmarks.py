import json
# check_short item 5 (stills run 1): the underline 'genius of making chips' came up 0.16 s before its words (whisper word time 21.90; RMS onset clip 22.09). Start it at the measured onset.
s=json.load(open('spec-v1.json'))
for l in s['lines']:
    if l.get('id')=='limits-c6':
        for m in l['marks']:
            if m['words']=='genius of making': m['at0']=22.12
json.dump(s,open('spec-v1.json','w'),indent=1)
