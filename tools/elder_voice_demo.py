import json,os,pathlib,urllib.request
key=os.environ["FISH_AUDIO_API_KEY"]
out=pathlib.Path("elder-demo"); out.mkdir(exist_ok=True)
cands={
 "mohila-1-shanto-boyosko":("c44f0ecc5bd0424d8a9b2a294d0e48e2","[crying, voice trembling, heartbroken elderly mother] তুই ফিরে আয় বাবা। তোর বাবা মুখে বলে না, কিন্তু প্রতিরাতে তোর ঘরের দরজায় দাঁড়িয়ে থাকে।"),
 "mohila-2-bangla":("ad79814debac4dca9b17f3431184b481","[crying, voice trembling, heartbroken elderly mother] তুই ফিরে আয় বাবা। তোর বাবা মুখে বলে না, কিন্তু প্রতিরাতে তোর ঘরের দরজায় দাঁড়িয়ে থাকে।"),
 "mohila-3-elena":("81c358a1f0774f7e8e523baa6ed53599","[crying, voice trembling, heartbroken elderly mother] তুই ফিরে আয় বাবা। তোর বাবা মুখে বলে না, কিন্তু প্রতিরাতে তোর ঘরের দরজায় দাঁড়িয়ে থাকে।"),
 "purush-1-sabit":("527fa85118bc4329a1277b3bbcbbc1f6","[furious, shouting angrily, stern elderly father] এই বিয়ে আমি মানি না! কোনোদিন মানব না! আমার বাড়ির দরজা তোর জন্য বন্ধ!"),
 "purush-2-probin-kothok":("147fe34378194dfa813911e8debff731","[furious, shouting angrily, stern elderly father] এই বিয়ে আমি মানি না! কোনোদিন মানব না! আমার বাড়ির দরজা তোর জন্য বন্ধ!"),
 "purush-3-abegprobon":("38dcf30648144bc5b55c967e1aac7ec9","[furious, shouting angrily, stern elderly father] এই বিয়ে আমি মানি না! কোনোদিন মানব না! আমার বাড়ির দরজা তোর জন্য বন্ধ!"),
}
for name,(vid,text) in cands.items():
    body=json.dumps({"text":text,"reference_id":vid,"format":"mp3","mp3_bitrate":192,"normalize":True,"prosody":{"speed":0.95,"volume":0}}).encode()
    for model in ["s3-pro-free","s2.1-pro-free"]:
        req=urllib.request.Request("https://api.fish.audio/v1/tts",data=body,method="POST",headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","model":model})
        try:
            with urllib.request.urlopen(req,timeout=120) as r: data=r.read()
            (out/f"{name}.mp3").write_bytes(data); print(name,len(data)); break
        except Exception as e: print(name,model,e)
