"""Generate narration from a story JSON via Fish Audio, build plan.json + voice.mp3.
Usage: python3 tools/gen_voice.py ../stories/12-acharer-byabsha.json
"""
import json, os, pathlib, subprocess, sys, urllib.request

story = json.load(open(sys.argv[1], encoding="utf-8"))
key = os.environ["FISH_AUDIO_API_KEY"]
root = pathlib.Path(__file__).resolve().parent.parent
work = root / "voice-parts"; work.mkdir(exist_ok=True)
(root / "public").mkdir(exist_ok=True)

SPEED = 1.10  # owner default speed
CHAR_ID = {"03-ma": "shashuri", "02-nusrat": "nazma", "01-rafik": "selim", "04-baba": "baba"}
SPEAKER_ID = {"উপস্থাপিকা": "uposthapika", "মিম": "mim", "রিয়া": "riya", "সাকিব": "sakib", "চাচি ১": "chachi", "চাচি ২": "chachi2", "বৃদ্ধ চাচা": "chacha", "মহাজন": "mohajon", "কর্মচারী": "kormochari", "সাকিবের মা": "sakibma", "কাজি": "kazi", "শাশুড়ি": "shashuri", "নাজমা": "nazma", "সেলিম": "selim", "বর্ণনাকারী": "narrator", "শারমিন": "nazma", "হারুন": "selim", "মা": "shashuri", "বাবা": "baba", "ইমন": "selim", "জুঁই": "nazma", "দোকানদার": "baba", "আব্দুল জলিল": "baba"}

def tts(text, voice, speed, out):
    # s3-pro-free rejects custom prosody.speed (400 since 2026-12-25); omit prosody.
    body = json.dumps({"text": text, "reference_id": voice, "format": "mp3",
                       "mp3_bitrate": 192, "normalize": True}).encode()
    for model in ["s3-pro-free"]:
        req = urllib.request.Request("https://api.fish.audio/v1/tts", data=body, method="POST",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "model": model})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                out.write_bytes(r.read()); return
        except Exception as e:
            errbody = ""
            try:
                errbody = e.read().decode()[:300]
            except Exception:
                pass
            print("retry", model, e, errbody)
    raise SystemExit(f"TTS failed: {text[:40]}")

def dur(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))

def wrap(text, width=22):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur: lines.append(cur)
    return "\n".join(lines[:2]) if len(lines) <= 2 else "\n".join(
        [" ".join(lines[:len(lines)//2]), " ".join(lines[len(lines)//2:])])

caps, speak, scenes, parts = [], {}, [], []
t = 0.3
parts.append(("silence", 0.3))
for si, scene in enumerate(story["scenes"]):
    s_start = t
    chars = []
    for c in scene.get("chars", []):
        name = pathlib.Path(c[0]).stem
        if name in CHAR_ID and CHAR_ID[name] not in chars:
            chars.append(CHAR_ID[name])
    scene_text = " ".join(l["text"] for l in scene["lines"])
    prop = ("envelope" if "খাম" in scene_text else "jar" if any(k in scene_text for k in ["আচার", "বয়াম"]) else
            "phone" if any(k in scene_text for k in ["ফোন", "অনলাইন", "ছবি"]) else
            "money" if any(k in scene_text for k in ["টাকা", "লাভ", "বেতন", "ভাড়া", "মোহর", "পয়সা", "দেনা"]) else "none")
    for li, line in enumerate(scene["lines"]):
        v = story["voices"][line["speaker"]]
        out = work / f"{si:02d}-{li:02d}.mp3"
        if not out.exists():
            tts(f"[{line['style']}] {line['text']}", v["fish_voice"], v.get("fish_speed", 1.0) * SPEED, out)
        d = dur(out)
        caps.append({"s": round(t, 2), "e": round(t + d, 2), "t": wrap(line["text"]),
                     **({"who": line["speaker"]} if line["speaker"] != "বর্ণনাকারী" else {})})
        sid = SPEAKER_ID.get(line["speaker"], "narrator")
        speak.setdefault(sid, []).append([round(t, 2), round(t + d, 2)])
        if sid not in chars and sid != "narrator":
            chars.append(sid)
        parts.append(("file", str(out))); t += d
        pause = 0.55 if li == len(scene["lines"]) - 1 else 0.35
        parts.append(("silence", pause)); t += pause
    scenes.append({"s": round(s_start, 2), "e": round(t, 2), "chars": chars,
                   "prop": prop, "bg": scene.get("bgn", si % 3)})

total = round(t + 1.2, 2)
# concat with silences
inputs, filt, idx = [], [], 0
for kind, val in parts:
    if kind == "file":
        inputs += ["-i", val]
    else:
        inputs += ["-f", "lavfi", "-t", str(val), "-i", "anullsrc=r=44100:cl=stereo"]
    filt.append(f"[{idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo[a{idx}]")
    idx += 1
filt.append("".join(f"[a{i}]" for i in range(idx)) + f"concat=n={idx}:v=0:a=1[out]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filt),
                "-map", "[out]", "-codec:a", "libmp3lame", "-b:a", "192k",
                str(root / "public" / "voice.mp3")], check=True)

plan = {"total": total, "caps": caps, "speak": speak, "scenes": scenes,
        "tags": [{"s": scenes[0]["s"], "e": scenes[0]["e"], "tag": story.get("tag", story.get("title", ""))}]}
json.dump(plan, open(root / "src" / "plan.json", "w", encoding="utf-8"), ensure_ascii=False)
print("total", total, "caps", len(caps), "scenes", len(scenes))
