#!/usr/bin/env python3
"""Generate the same line in several Fish voices for comparison (Actions)."""
import json, os, pathlib, urllib.request

VARIANTS = [
    ("1-raju-bo-soft", "2a23912a3b814cb3a7288ad7489dcff7"),
    ("2-sifat-calm", "e4ffe7b890fb44708ac6568bc3592628"),
    ("3-rakib-energetic", "0a8f45e56e5946b0b2363d175b97867b"),
    ("4-bakibilla-smooth", "6833e294717f47b5b57a3373c8df5248"),
]
TEXT = "[warm and natural, like a young village father] আরে নুসরাত, কাল সকালে আরিফের স্কুল ভর্তি। জন্ম সনদটা কোথায় রেখেছো?"
key = os.environ["FISH_AUDIO_API_KEY"]
out = pathlib.Path("voice-test"); out.mkdir(exist_ok=True)
for name, vid in VARIANTS:
    body = {"text": TEXT, "format": "mp3", "mp3_bitrate": 192,
            "normalize": True, "reference_id": vid,
            "prosody": {"speed": 1.05, "volume": 0}}
    req = urllib.request.Request(
        "https://api.fish.audio/v1/tts",
        data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": f"Bearer {key}", "model": "s3-pro-free",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        (out / f"{name}.mp3").write_bytes(r.read())
    print(name, "ok")
