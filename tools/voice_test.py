#!/usr/bin/env python3
"""Generate the same line in several Fish voices for comparison (Actions)."""
import json, os, pathlib, urllib.request

VARIANTS = [
    ("1-sifat-calm", "e4ffe7b890fb44708ac6568bc3592628"),
    ("2-raju-bo-soft", "2a23912a3b814cb3a7288ad7489dcff7"),
    ("3-male-calm-deep", "7b1be8d7714b4fa3a48ce78d16d978fb"),
]
TEXT = "[soft emotional storytelling, slow and heartfelt] প্রতিদিন রাতে মা খাবার টেবিলে দুটো প্লেট সাজিয়ে রাখেন। একটা নিজের জন্য, আরেকটা ছেলের জন্য।"
key = os.environ["FISH_AUDIO_API_KEY"]
out = pathlib.Path("voice-test"); out.mkdir(exist_ok=True)
for name, vid in VARIANTS:
    body = {"text": TEXT, "format": "mp3", "mp3_bitrate": 192,
            "normalize": True, "reference_id": vid,
            "prosody": {"speed": 0.95, "volume": 0}}
    req = urllib.request.Request(
        "https://api.fish.audio/v1/tts",
        data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": f"Bearer {key}", "model": "s3-pro-free",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        (out / f"{name}.mp3").write_bytes(r.read())
    print(name, "ok")
