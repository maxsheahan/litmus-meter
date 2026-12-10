import json,base64
s=json.load(open('out5/spec-c-v1.json'))
s['template']='template-meter66f.html'
for c in s['clips']:
    if 'num' in c: c['num']=None
for sl in s['slates']: sl['num']=""
F=[('losapio','LoSapio'),('chamberlain','Chamberlain'),('priebe','Priebe'),('davanzo',"D'Avanzo"),('steinau','Steinau')]
s['faces']=[{'img':'data:image/jpeg;base64,'+base64.b64encode(open(f'faces/{f}.jpg','rb').read()).decode(),'short':n} for f,n in F]
d=s.setdefault('deviations',{})
d['faces']="66f: five-face scoreboard on every slate (Max 2026-12-10, card: five faces, no numbers)"
d['clips[].num']="no numbers (Max 2026-12-10): the header badge is off"
d['template']="template-meter66f.html = v66 + the five-face slate scoreboard"
json.dump(s,open('out5/spec-c-v1.json','w'),indent=1)
