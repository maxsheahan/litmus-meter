import json,urllib.request,base64
from concurrent.futures import ThreadPoolExecutor as T
L=["Trump's own White House says the government's thousand dollars grows to about fifty-eight hundred by eighteen.",
"To reach three hundred thousand, your family has to add the max: about five thousand a year.",
"We read the ten most-viewed TikToks we found. None gave you the fifty-eight hundred.",
"And if you're old enough to watch this, you don't get the thousand. It's for babies born twenty twenty-five through twenty twenty-eight.",
"Did your feed tell you that?"]
def f(i):
    b={"text":L[i],"model_id":"eleven_v4","voice_settings":{"stability":0.5,"similarity_boost":0.8,"style":0}}
    if i: b["previous_text"]=" ".join(L[:i])
    if i<4: b["next_text"]=L[i+1]
    r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/hbl1ApCfXrFbjNowsAUZ/with-timestamps?output_format=mp3_44100_128",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","xi-api-key":"dummy"})
    j=json.load(urllib.request.urlopen(r,timeout=120));open(f"vo/{i+1:02d}.mp3","wb").write(base64.b64decode(j["audio_base64"]))
    a=j["alignment"];w=[];c="";s=0
    for ch,x,y in zip(a["characters"],a["character_start_times_seconds"],a["character_end_times_seconds"]):
        if ch==" ":
            if c:w.append([c,s,e])
            c=""
        else:
            if not c:s=x
            c+=ch;e=y
    if c:w.append([c,s,e])
    return {"text":L[i],"words":w}
o=list(T(3).map(f,range(1)))+json.load(open('vo/align.json'))[1:];json.dump(o,open("vo/align.json","w"));print([round(x["words"][-1][2],2) for x in o])
