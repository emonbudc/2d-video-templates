#!/usr/bin/env python3
"""Generate the same line in several Fish voices for comparison (Actions)."""
import json, os, pathlib, urllib.request

VARIANTS = [
    ("1-sila", "b2fb96c5cf3f48e78479ef7b09829a31"),
    ("2-pradipta", "c8c693bccdb7465bb909ccff75ffe027"),
    ("3-shanto", "361bb97c692b412c950262bff0517bfe"),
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
