#!/usr/bin/env python3
"""Generate 10s demo for every native Bengali Fish Audio voice (Actions only)."""
import json, os, pathlib, re, urllib.parse, urllib.request
key=os.environ["FISH_AUDIO_API_KEY"]
out=pathlib.Path("voice-demos"); out.mkdir(exist_ok=True)
voices={}; page=1
while True:
    params={"language":"bn","page_size":50,"page_number":page,"sort_by":"score"}
    url="https://api.fish.audio/model?"+urllib.parse.urlencode(params)
    req=urllib.request.Request(url,headers={"Authorization":f"Bearer {key}"})
    with urllib.request.urlopen(req,timeout=60) as r: data=json.loads(r.read())
    items=data.get("items",[])
    for v in items: voices[v.get("_id") or v.get("id")]=v
    print("page",page,"total",data.get("total"),"got",len(items))
    if not items or len(voices)>=(data.get("total") or 0): break
    page+=1
    if page>1: break
print("voices",len(voices))
LINE="আসসালামু আলাইকুম। আমি মনের গল্পঘরের গল্প বলছি। মা বললেন, বাবা, তুই ফিরে আয়। সেই ডাক শুনে চোখে পানি এসে গেল।"
index=[]
for i,(vid,v) in enumerate(voices.items(),1):
    title=v.get("title") or vid
    safe=re.sub(r'[^\w\- ]','',title).strip().replace(' ','-')[:40] or vid[:8]
    fn=out/f"{i:03d}-{safe}.mp3"
    body=json.dumps({"text":LINE,"reference_id":vid,"format":"mp3"}).encode()
    req=urllib.request.Request("https://api.fish.audio/v1/tts",data=body,
        headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","model":"s3-pro-free"})
    try:
        with urllib.request.urlopen(req,timeout=120) as r: fn.write_bytes(r.read())
        print(i,title,"ok",fn.stat().st_size)
    except Exception as e:
        print(i,title,"ERROR",e)
    index.append(f"{i:03d}. {title} | {vid} | {','.join(v.get('tags') or [])} | {fn.name}")
(out/"index.md").write_text("# Fish Audio বাংলা ভয়েস ডেমো\n\n"+"\n".join(index),encoding="utf-8")
