import json,os,pathlib,urllib.request
key=os.environ["FISH_AUDIO_API_KEY"]
out=pathlib.Path("elder-demo"); out.mkdir(exist_ok=True)
cands={
 "moddho-mohila-1-m":("a21d6a800e904877909accd9f0d1fbc5","[emotional, crying, middle-aged woman] আমার ছেলেটা তিন বছর ধরে বাড়ি আসে না। ঈদের দিনও শুধু ফোনে কথা হয়।"),
 "moddho-mohila-2-emotional-narrator":("6497b68d100f4e2186ef406e154452b6","[emotional, crying, middle-aged woman] আমার ছেলেটা তিন বছর ধরে বাড়ি আসে না। ঈদের দিনও শুধু ফোনে কথা হয়।"),
 "moddho-mohila-3-maliha":("a76d242cc76442cf825311ed33bdf2be","[emotional, crying, middle-aged woman] আমার ছেলেটা তিন বছর ধরে বাড়ি আসে না। ঈদের দিনও শুধু ফোনে কথা হয়।"),
 "moddho-mohila-4-anu":("c921881a034144b98a7a1d2719ca8961","[emotional, crying, middle-aged woman] আমার ছেলেটা তিন বছর ধরে বাড়ি আসে না। ঈদের দিনও শুধু ফোনে কথা হয়।"),
}
for name,(vid,text) in cands.items():
    body=json.dumps({"text":text,"reference_id":vid,"format":"mp3","mp3_bitrate":192,"normalize":True,"prosody":{"speed":0.95,"volume":0}}).encode()
    for model in ["s3-pro-free","s2.1-pro-free"]:
        req=urllib.request.Request("https://api.fish.audio/v1/tts",data=body,method="POST",headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","model":model})
        try:
            with urllib.request.urlopen(req,timeout=120) as r: data=r.read()
            (out/f"{name}.mp3").write_bytes(data); print(name,len(data)); break
        except Exception as e: print(name,model,e)
