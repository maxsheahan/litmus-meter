import json, subprocess, re, base64, os
REF="/home/user/litmus-meter/pipeline/longform/ref-2026-12-07/build/spec-lf5f.json"
base=json.load(open(REF)); A=json.load(open('aligned.json')); tape=json.load(open('seg/tape.json'))
def calls(f):
    d=json.load(open(f)); return list(d.values())[0]['lines']
C={'pirro':calls('pirro-calls.json'),'hannity':calls('hannity-calls.json'),'dolan':calls('dolan-calls-ktr.json'),'mullin':calls('mullin-calls.json'),'patel':calls('patel-calls.json')}
# the Short's readings win on the lines both videos show (Max 2026-12-07: the paired video's call stands)
for seg,f,off in [('mullin','mullin-calls-s.json',0),('hannity','hannity-short-calls-s.json',5),('patel','patel-short-calls-s.json',9)]:
    for l in calls(f):
        tgt=C[seg][off+l['index']]; assert tgt['text'].split()[:4]==l['text'].split()[:4],(seg,tgt['text'],l['text'])
        tgt.update({k:l[k] for k in ('call','score','dial') if k in l}); tgt['carried_from']=f
MAP={'bigger':'overplaying','smaller':'downplaying','straight':'straight'}
SEG={'pirro':dict(n=5,who="<b>Jeanine Pirro</b> · U.S. attorney for D.C. · Fox News · Dec. 12",label="No. 5 · Asked",asked="How did you pull off the record bust?",key=13,qwho="<b>Kayleigh McEnany</b> · Fox News host · Dec. 12",
   notes={7:("Credits Trump:","with President Trump"),13:("Credits Trump:","President Trump was the first")}),
 'hannity':dict(n=4,who="<b>Sean Hannity</b> · Fox News host · Patriot Awards · Dec. 10",label="No. 4 · Introducing Rubio",asked="",key=None,
   notes={5:("Praises Rubio:","living proof")}),
 'dolan':dict(n=3,who="<b>James Dolan</b> · Knicks owner · White House · Dec. 7",label="No. 3 · Bringing a gift",asked="",key=1,qwho="<b>Donald Trump</b> · President · White House · Dec. 7",
   notes={0:("The gift:","genuine player championship ring")}),
 'mullin':dict(n=2,who="<b>Markwayne Mullin</b> · Homeland Security Secretary · Fox News · Dec. 12",label="No. 2 · Asked",asked="What will a bust this size do on our streets?",key=3,qwho="<b>Lara Trump</b> · Fox News host · Dec. 12",
   notes={0:("Credits Trump:","President Trump's initiative"),3:("Credits Trump:","President Trump's leadership")}),
 'patel':dict(n=1,who="<b>Kash Patel</b> · FBI director · Quantico · Dec. 10",label="No. 1 · Introducing the president",asked="",key=9,
   notes={2:("Praises his boss:","the greatest commander in chief"),6:("Praises his boss:","the greatest president"),9:("Praises his boss:","the greatest president in U.S. history")}),}
lines=[];clips=[]
for seg in ['pirro','hannity','dolan','mullin','patel']:
    S=SEG[seg]; ai=0; prev=None
    for x in A[seg]:
        q = x['role'] in ('q','o')
        if prev!=x['speaker']:
            c=dict(at=x['at'],seg=S['n'],num=str(S['n']),label=S['label'],asked=S['asked'],speaker=x['speaker'])
            if q: c.update(question=True,who=S.get('qwho',''),answerer=[y['speaker'] for y in A[seg] if y['role']=='a'][0])
            else: c.update(who=S['who'])
            clips.append(c); prev=x['speaker']
        L=dict(speaker=x['speaker'],text=x['text'],at=x['at'],until=x['until'],claim=False,heat=1,status="noclaim",call=None,tag=None,seg=S['n'])
        if q: L['question']=True
        else:
            r=C[seg][ai]; assert r['text']==x['text'],(r['text'],x['text'])
            call=r.get('call')
            if call in MAP:
                L.update(claim=True,heat=r['score'],status="scored",call=MAP[call],id=f"{seg}-{ai+1}",appeal=None,chips=[],calltag=None,why=None,short=None,
                         badge=(ai==S['key']),call_at=round(x['until']-0.05,3),meter=dict(key=f"{seg}-{ai+1}",heat=r['score'],dial=r.get('dial'),source="3 runs, $0 local Opus meter"+(" (the Short's readings)" if r.get('carried_from') else "")))
                if ai==S['key']: L['key']=True
            if ai in S['notes']:
                lab,w=S['notes'][ai]; L['note']=f"{lab} “{w}”."; L['marks']=[dict(words=w,kind="note")]
                assert w.lower() in x['text'].lower(),(w,x['text'])
            ai+=1
        lines.append(L)
# fallacy chip on Patel's key line (meter verdict names "Unsupported superlative")
for L in lines:
    if L.get('key') and L['speaker']=="Kash Patel": L['chips']=[dict(label="Unsupported superlative",kind="fallacy",at=L['call_at']-0.4)]
P={p['seg']+p['kind']:p for p in tape['pieces']}
def sl(seg,kind): return P[seg+kind]['at'],P[seg+kind]['secs']
# Max 2026-12-13 8:53 AM (card "Who glazed whom + the line"): no verdict stamp; each slate names who was glazed and quotes the line
V={'pirro':("Jeanine Pirro","To her boss, President Trump","“President Trump was the first person to recognize that we can … get them before they come to our shores.”"),
   'hannity':("Sean Hannity","To Marco Rubio, Patriot of the Year","“Tonight's Patriot of the Year is living proof that it is alive and well today.”"),
   'dolan':("James Dolan","To President Trump, with a ring","“First time ever that a president has received one of these rings.”"),
   'mullin':("Markwayne Mullin","To his boss, President Trump","“It's because of President Trump's leadership and the team that he has put together.”"),
   'patel':("Kash Patel","To his boss, President Trump","“The greatest president in U.S. history … is now officially made a special agent.”")}
NC={'pirro':("Jeanine Pirro","U.S. attorney for D.C. · With Kayleigh McEnany on Fox News · Dec. 12"),
    'hannity':("Sean Hannity","Fox News host · Introducing Marco Rubio, Patriot of the Year · Dec. 10"),
    'dolan':("James Dolan","Knicks owner · Bringing President Trump a ring · White House · Dec. 7"),
    'mullin':("Markwayne Mullin","Homeland Security Secretary · With Lara Trump on Fox News · Dec. 12"),
    'patel':("Kash Patel","FBI director · Introducing President Trump · Quantico · Dec. 10")}
slates=[]
for seg in ['pirro','hannity','dolan','mullin','patel']:
    n=str(SEG[seg]['n']); a,s=sl(seg,'card'); slates.append(dict(at=a,secs=s,num=n,name=NC[seg][0],role=NC[seg][1],rows=[],kind_lf="number card"))
    a,s=sl(seg,'verdict'); v=V[seg]
    slates.append(dict(at=a,secs=s,num=n,name=v[0],role=v[1],rows=[],line=v[2],kind_lf="glaze slate"))
# ledger with thumbnails from the tape
def thumb(t,crop):
    f=f"/tmp/th-{t}.jpg"; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i","seg/joined.mov","-frames:v","1","-vf",f"crop={crop},scale=384:216","-q:v","3",f],check=True)
    return "data:image/jpeg;base64,"+base64.b64encode(open(f,'rb').read()).decode()
TH={'pirro':(P['pirroPart' if False else 'pirropart']['at']+60,"1152:648:600:120"),'hannity':(P['hannitypart']['at']+30,"1152:648:384:60"),'dolan':(P['dolanpart']['at']+12,"1152:648:384:200"),
    'mullin':(P['mullinpart']['at']+20,"1152:648:600:100"),'patel':(P['patelpart']['at']+62,"1152:648:384:120")}
LED=[('5','Jeanine Pirro','U.S. attorney for D.C.','Her boss, President Trump',"“President Trump was the first”"),
     ('4','Sean Hannity','Fox News host','Marco Rubio',"“Living proof” of the American dream"),
     ('3','James Dolan','Knicks owner','President Trump',"“First time ever” a president got the ring"),
     ('2','Markwayne Mullin','Homeland Security Secretary','His boss, President Trump',"“President Trump's leadership”"),
     ('1','Kash Patel','FBI director','His boss, President Trump',"“The greatest president in U.S. history”")]
segn={'5':'pirro','4':'hannity','3':'dolan','2':'mullin','1':'patel'}
a,s=sl('ledger','ledger')
slates.append(dict(at=a,secs=s,kind="ledger",num="",name="",kicker="LITMUS · Report card",title="Kiss the Ring: the week's top 5 glazes",cols=["No.","","Who","Glazing","The line"],nocall=True,
   ledger=[dict(n=n,who=w,title=ti,asked=g,tell=te,img=thumb(*TH[segn[n]])) for n,w,ti,g,te in LED],rows_at=[1.0,2.66,4.321,5.981,7.641],rows=[]))
# sound-bar envelope
raw=subprocess.run(["ffmpeg","-v","error","-i","seg/joined.mov","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout
import numpy as np
x=np.frombuffer(raw,dtype=np.float32); h=48000//15
db=[20*np.log10(np.sqrt(np.mean(x[i:i+h]**2))+1e-9) for i in range(0,len(x)-h+1,h)]
env="".join(str(int(min(9,max(0,(d+45)/25*9)))) for d in db)
end=tape['end']
spec=dict(base)
for k in ['build_notes','readings','segment_order','paired_short','note_breaks','narration','sources','plain_words_ok','music']: spec.pop(k,None)
spec.update(template="template-wide04-ktr.html",count_segs=[5,4,3,2,1],speaker="Five glazes, Dec. 7-12, 2026",occasion="Week of Dec. 7, 2026",
  voice=dict(file="seg/joined.mov",video="seg/joined.mov",start=0.0,end=end,fade_out=0.04),
  source_line="Video: Fox News (Saturday in America; Patriot Awards; My View with Lara Trump; White House; FBI National Academy graduation).",
  lines=lines,clips=clips,slates=slates,hold=dict(secs=0.4),endcard=dict(lead="LITMUS scores the language, whatever the side.",url="litmustimes.com",secs=20.0),
  opening=dict(secs=5.5333,footage="seg/open.mov",top="Kiss the Ring:<br>the week's top 5 glazes",bottom="Every one <em>scored</em>."),
  env=dict(fps=15,src="seg/joined.mov RMS per 1/15 s, (dB+45)/25*9 clipped 0-9",v=env),answer_row=dict(answered=[],ducked=[],why={}),
  surnames={"Kayleigh McEnany":"MCENANY","Markwayne Mullin":"MULLIN","Jeanine Pirro":"PIRRO","Sean Hannity":"HANNITY","James Dolan":"DOLAN","Kash Patel":"PATEL","Donald Trump":"TRUMP","Lara Trump":"TRUMP"})
json.dump(spec,open('spec-v1.json','w'),indent=1)
print(len(lines),"lines",len(clips),"clips",len(slates),"slates; end",end)
for c in clips: print(c['at'],c['speaker'],c.get('question',False))
