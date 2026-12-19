import json,os,pathlib,urllib.request
key=os.environ["FISH_AUDIO_API_KEY"]
out=pathlib.Path("elder-demo"); out.mkdir(exist_ok=True)
cands={
 "shashuri-1-ma":("3d6df8d2b70141b6ae5fcdf623814e81","[furious, scolding angrily, stern elderly mother-in-law] আচার বেচবি তুই? এই বাড়ির বউ বাজারে নামবে? তোর আচার কেউ কিনবে না! এক বয়ামও না!"),
 "shashuri-2-praggo-probin":("c81e37fbe36649889a6d620abf898c22","[furious, scolding angrily, stern elderly mother-in-law] আচার বেচবি তুই? এই বাড়ির বউ বাজারে নামবে? তোর আচার কেউ কিনবে না! এক বয়ামও না!"),
 "shashuri-3-driro-kontho":("c9985ca5a6bc4e4eb6c6689aae652032","[furious, scolding angrily, stern elderly mother-in-law] আচার বেচবি তুই? এই বাড়ির বউ বাজারে নামবে? তোর আচার কেউ কিনবে না! এক বয়ামও না!"),
 "shashuri-4-shanto-bolistho":("f8f923d6e00d4be7a482625aada3f06c","[furious, scolding angrily, stern elderly mother-in-law] আচার বেচবি তুই? এই বাড়ির বউ বাজারে নামবে? তোর আচার কেউ কিনবে না! এক বয়ামও না!"),
}
for name,(vid,text) in cands.items():
    body=json.dumps({"text":text,"reference_id":vid,"format":"mp3","mp3_bitrate":192,"normalize":True,"prosody":{"speed":0.95,"volume":0}}).encode()
    for model in ["s3-pro-free","s2.1-pro-free"]:
        req=urllib.request.Request("https://api.fish.audio/v1/tts",data=body,method="POST",headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","model":model})
        try:
            with urllib.request.urlopen(req,timeout=120) as r: data=r.read()
            (out/f"{name}.mp3").write_bytes(data); print(name,len(data)); break
        except Exception as e: print(name,model,e)
