import json,os,pathlib,urllib.request
key=os.environ["FISH_AUDIO_API_KEY"]
out=pathlib.Path("emotion-demo"); out.mkdir(exist_ok=True)
VOICE="a76d242cc76442cf825311ed33bdf2be"  # Rajia Sultana mother voice
line="তুই ফিরে আয় বাবা। তোর বাবা মুখে বলে না, কিন্তু প্রতিরাতে তোর ঘরের দরজায় দাঁড়িয়ে থাকে।"
variants={
 "1-shanto":"[soft emotional storytelling, slow and heartfelt] ",
 "2-kanna":"[crying, voice trembling with tears, sobbing between words, heartbroken mother] ",
 "3-ragi":"[angry and scolding, loud harsh voice, furious mother] ",
 "4-fisfis":"[whispering secretly, afraid of being overheard, trembling voice] ",
}
for name,tag in variants.items():
    body=json.dumps({"text":tag+line,"reference_id":VOICE,"format":"mp3","mp3_bitrate":192,"normalize":True,"prosody":{"speed":0.95,"volume":0}}).encode()
    for model in ["s3-pro-free","s2.1-pro-free"]:
        req=urllib.request.Request("https://api.fish.audio/v1/tts",data=body,method="POST",
            headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","model":model})
        try:
            with urllib.request.urlopen(req,timeout=120) as r: data=r.read()
            (out/f"{name}.mp3").write_bytes(data); print(name,model,len(data)); break
        except Exception as e: print(name,model,"ERROR",e)
