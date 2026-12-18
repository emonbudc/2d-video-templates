#!/usr/bin/env python3
"""List native Bengali voices from Fish Audio public library (Actions only)."""
import json, os, urllib.parse, urllib.request

key = os.environ["FISH_AUDIO_API_KEY"]
for params in ({"language": "bn", "page_size": 50},
               {"title": "bangla", "page_size": 50},
               {"title": "Bengali", "page_size": 50}):
    url = "https://api.fish.audio/model?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.loads(r.read())
    except Exception as e:
        print(params, "ERROR", e); continue
    print("===", params, "total", data.get("total"))
    for v in data.get("items", []):
        print(v.get("_id") or v.get("id"), "|", v.get("title"), "|",
              v.get("languages"), "|", ",".join(v.get("tags") or []),
              "|", (v.get("description") or "")[:110])
