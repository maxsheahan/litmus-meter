import json,urllib.request,base64,subprocess,sys
L=["We watched the ten most-viewed TikToks on the Red Cross building sale.",
"Nine of the ten told you it's selling for far less than its assessed value.",
"Only one told you what the agency says: that the price is forty-five percent above an outside appraisal, and the Red Cross can stay.",
"There are two ways to look at that price. Most of them gave you one.",
"Did your feed tell you?",
"Litmus shows you what got left out."]
out={}
for i,t in enumerate(L):
    b={"text":t,"model_id":"eleven_v4","voice_settings":{"stability":0.5,"similarity_boost":0.8,"style":0}}
    if i: b["previous_text"]=" ".join(L[:i])
    if i<len(L)-1: b["next_text"]=L[i+1]
    r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/hbl1ApCfXrFbjNowsAUZ/with-timestamps?output_format=mp3_44100_128",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","xi-api-key":"dummy"})
    j=json.load(urllib.request.urlopen(r,timeout=120))
    open(f"/tmp/rcv/vo/{i+1:02d}.mp3","wb").write(base64.b64decode(j["audio_base64"]))
    out[i+1]={"text":t,"al":j["alignment"]}
    print(i+1,"ok",j["alignment"]["character_end_times_seconds"][-1])
json.dump(out,open("/tmp/rcv/vo/align.json","w"))
