import json,os,pathlib,urllib.request
key=os.environ["FISH_AUDIO_API_KEY"]
out=pathlib.Path("elder-demo"); out.mkdir(exist_ok=True)
cands={
 "moddho-1-mostak":("a0679c9bd433422983f6cd6a99a2eec9","[emotional, voice breaking, middle-aged man] মা, আমি আর পারছি না। প্রবাসে থেকে প্রতিদিন তোমার মুখটা মনে পড়ে।"),
 "moddho-2-purush-kontho":("8f5cd7ad0a9a461ba54f0cf099bb691b","[emotional, voice breaking, middle-aged man] মা, আমি আর পারছি না। প্রবাসে থেকে প্রতিদিন তোমার মুখটা মনে পড়ে।"),
 "moddho-3-pranbonto":("be6b12226afb49ccad2e98f2e8f6465e","[emotional, voice breaking, middle-aged man] মা, আমি আর পারছি না। প্রবাসে থেকে প্রতিদিন তোমার মুখটা মনে পড়ে।"),
 "moddho-4-gombhir":("aa979ee9b71046499930a299103e83bc","[emotional, voice breaking, middle-aged man] মা, আমি আর পারছি না। প্রবাসে থেকে প্রতিদিন তোমার মুখটা মনে পড়ে।"),
}
for name,(vid,text) in cands.items():
    body=json.dumps({"text":text,"reference_id":vid,"format":"mp3","mp3_bitrate":192,"normalize":True,"prosody":{"speed":0.95,"volume":0}}).encode()
    for model in ["s3-pro-free","s2.1-pro-free"]:
        req=urllib.request.Request("https://api.fish.audio/v1/tts",data=body,method="POST",headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","model":model})
        try:
            with urllib.request.urlopen(req,timeout=120) as r: data=r.read()
            (out/f"{name}.mp3").write_bytes(data); print(name,len(data)); break
        except Exception as e: print(name,model,e)
