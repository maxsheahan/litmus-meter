import json,subprocess
K=1.12;a=json.load(open('vo/align.json'));t=3.62;L=[]
clip=[("It'll",5.48),("be",5.74),("worth",5.86),("hundreds",6.06),("of",6.52),("thousands",6.88),("of",7.22),("dollars",7.66),("when",8.0),("you",8.26),("get",8.4),("older.",8.56)]
S=5.5;L.append({"trump":1,"start":0,"end":3.5,"words":[[w,max(0,s-S),0] for w,s in clip]})
gap=[.18,.22,.22,.28,0]
num={"fifty-eight hundred":"$5,800"}
for i,x in enumerate(a):
    subprocess.run(f'ffmpeg -v error -y -i vo/{i+1:02d}.mp3 -af atempo={K} -ar 48000 vo/{i+1:02d}.wav',shell=True,check=True)
    w=[[c,round(t+s/K,3),round(t+e/K,3)] for c,s,e in x["words"]]
    L.append({"start":round(t,3),"end":w[-1][2],"words":w,"i":i+1});t=w[-1][2]+gap[i]
json.dump({"lines":L,"total":round(L[-1]["end"]+2.4,2)},open('tl.json','w'));print([(l["start"],l["end"]) for l in L],L[-1]["end"]+2.4)
