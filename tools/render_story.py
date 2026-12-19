#!/usr/bin/env python3
"""Render a story video WITH voice. Runs on GitHub Actions (not locally).

Pipeline (all inside the Actions runner):
  1. edge-tts generates each dialogue line's voice (per-character voice/pitch)
  2. scene durations are fitted to the voice lengths
  3. SVG frames are drawn from the template library
  4. ffmpeg encodes MP4 and muxes the voice track

Usage: python3 tools/render_story.py stories/01-arifer-school-bhorti.json out.mp4
"""
import asyncio, base64, io, json, math, os, pathlib, subprocess, sys, time, urllib.error, urllib.request, wave

import edge_tts
from PIL import Image, ImageDraw, ImageFont

REPO = pathlib.Path(__file__).resolve().parent.parent
FPS = 24
WORK = REPO / ".story-work"
FONT = "/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf"


def run(*args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], text=True)
    return float(out.strip())


# ---------- voice ----------
async def tts(text, voice, pitch, rate, out):
    await edge_tts.Communicate(text, voice, pitch=pitch, rate=rate).save(str(out))


def eleven_tts(text, voice_id, out):
    """Studio-level voice via ElevenLabs Eleven v3 (Bengali supported)."""
    key = os.environ.get("ELEVENLABS_API_KEY", "")
    if not key:
        raise SystemExit("ELEVENLABS_API_KEY secret is not set in GitHub Actions")
    body = json.dumps({
        "text": text,
        "model_id": os.environ.get("ELEVENLABS_MODEL", "eleven_v3"),
        "voice_settings": {"stability": 0.45, "similarity_boost": 0.8,
                           "style": 0.35, "use_speaker_boost": True},
    }).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        data=body, method="POST",
        headers={"xi-api-key": key, "Content-Type": "application/json",
                 "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        out.write_bytes(resp.read())


def fish_tts(text, style, out, reference_id=None, speed=1.05):
    """Free Fish Audio TTS (s3-pro-free) with [emotion] tags."""
    key = os.environ.get("FISH_AUDIO_API_KEY", "")
    if not key:
        raise SystemExit("FISH_AUDIO_API_KEY secret is not set")
    body = {"text": f"[{style}] {text}", "format": "mp3",
            "mp3_bitrate": 192, "normalize": True,
            "prosody": {"speed": speed, "volume": 0}}
    if reference_id:
        body["reference_id"] = reference_id
    last = None
    for model in [os.environ.get("FISH_MODEL", "s3-pro-free"),
                  "s2.1-pro-free", "s2-pro"]:
        req = urllib.request.Request(
            "https://api.fish.audio/v1/tts",
            data=json.dumps(body).encode(), method="POST",
            headers={"Authorization": f"Bearer {key}", "model": model,
                     "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                out.write_bytes(resp.read())
            return
        except Exception as e:
            last = e
    raise SystemExit(f"Fish Audio failed: {last}")


def make_voices(story):
    """All dialogue TTS in parallel. Returns per-scene [(line, wav, secs)]."""
    WORK.mkdir(exist_ok=True)
    jobs = []
    for si, scene in enumerate(story["scenes"]):
        for li, line in enumerate(scene["lines"]):
            v = story["voices"][line["speaker"]]
            jobs.append((si, li, line, v, WORK / f"s{si}-l{li}.mp3"))

    engine = os.environ.get("VOICE_ENGINE", "fish")
    if engine == "fish":
        async def all_fish():
            sem = asyncio.Semaphore(5)
            async def one(line, v, mp3):
                async with sem:
                    await asyncio.to_thread(
                        fish_tts, line["text"], line.get("style", v.get("style", "warmly")),
                        mp3, v.get("fish_voice"), v.get("fish_speed", 1.05))
            await asyncio.gather(*[one(line, v, mp3)
                                   for _, _, line, v, mp3 in jobs])
        asyncio.run(all_fish())
    elif engine == "elevenlabs":
        async def all_eleven():
            await asyncio.gather(*[
                asyncio.to_thread(eleven_tts, line["text"],
                                  v["eleven_id"], mp3)
                for _, _, line, v, mp3 in jobs])
        asyncio.run(all_eleven())
    else:
        async def all_tts():
            await asyncio.gather(*[
                tts(line["text"], v["voice"], v.get("pitch", "+0Hz"),
                    v.get("rate", "+0%"), mp3)
                for _, _, line, v, mp3 in jobs])
        asyncio.run(all_tts())
    print("voice engine:", engine)

    result = [[] for _ in story["scenes"]]
    for si, li, line, v, mp3 in jobs:
        wav = WORK / f"s{si}-l{li}.wav"
        run("ffmpeg", "-y", "-v", "error", "-i", str(mp3),
            "-filter:a", "atempo=1.18",
            "-ar", "44100", "-ac", "1", str(wav))
        result[si].append((line, wav, duration(wav)))
    print(f"voice: {len(jobs)} lines generated in parallel")
    return result


def scene_timing(lines):
    """(scene_seconds, [(line_start, line_end), ...])"""
    t, spans = 0.8, []
    for _, _, d in lines:
        spans.append((t, t + d))
        t += d + 0.35
    return t + 0.5, spans


def build_audio(story, voices, timings, out_wav):
    """Assemble one wav: silence + dialogue at the right offsets."""
    sr = 44100
    total = sum(t[0] for t in timings)
    buf = bytearray(int(total * sr) * 2)
    offset = 0.0
    for lines, (scene_secs, spans) in zip(voices, timings):
        for (_, wav, _), (start, _) in zip(lines, spans):
            with wave.open(str(wav)) as w:
                frames = w.readframes(w.getnframes())
            pos = int((offset + start) * sr) * 2
            buf[pos:pos + len(frames)] = frames[:len(buf) - pos]
        offset += scene_secs
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(bytes(buf))
    return total


# ---------- drawing ----------
def inner(path):
    t = (REPO / path).read_text(encoding="utf-8")
    return t.split(">", 1)[1].rsplit("</svg>", 1)[0]


_cache = {}
def text_img(text, size=33, color="#1E2A3A"):
    key = (text, size, color)
    if key in _cache:
        return _cache[key]
    scale = 3
    font = ImageFont.truetype(FONT, size * scale,
                               layout_engine=ImageFont.Layout.RAQM)
    tmp = Image.new("RGBA", (10, 10)); d = ImageDraw.Draw(tmp)
    box = d.textbbox((0, 0), text, font=font)
    w, h = box[2] - box[0] + 16, box[3] - box[1] + 16
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.text((8 - box[0], 8 - box[1]), text, font=font, fill=color)
    buf = io.BytesIO(); img.save(buf, "PNG")
    uri = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    _cache[key] = (uri, w / scale, h / scale)
    return _cache[key]


def text_at(text, x, y, size=33, color="#1E2A3A"):
    uri, w, h = text_img(text, size, color)
    return (f'<image href="{uri}" x="{x-w/2:.1f}" y="{y-h/2:.1f}" '
            f'width="{w:.1f}" height="{h:.1f}"/>')


def clamp(v, a, b): return max(a, min(b, v))
def ease(t): return 1 - (1 - clamp(t, 0, 1)) ** 3
def pop(t):
    t = clamp(t, 0, 1)
    return ease(t / .6) * 1.08 if t < .6 else 1.08 - .08 * ease((t - .6) / .4)


def gsap_power3_out(t):
    """GSAP power3.out easing curve."""
    return 1 - (1 - clamp(t, 0, 1)) ** 4


def char(cid, x, h, floor, dx, lt, phase=0, talking=False, mouth_amp=0.0):
    # No jumping/bobbing/swaying (owner rule): characters stay planted.
    # Only a smooth GSAP-eased slide-in, plus lip-sync mouth while talking.
    slide = (1 - gsap_power3_out(lt / 0.9)) * dx
    w = h * 160 / 285
    mouth = ""
    if talking:
        ry = 1.2 + clamp(mouth_amp, 0, 1) * 6.5
        rx = 8.5 + clamp(mouth_amp, 0, 1) * 2.5
        mouth = (f'<ellipse cx="80" cy="98" rx="{rx:.1f}" ry="{ry:.1f}" '
                 f'fill="#7A3B2E" stroke="#222" stroke-width="2.5"/>')
    return (f'<g transform="translate({x+slide-w/2:.1f} {floor-h:.1f}) '
            f'scale({h/285:.4f})"><use href="#{cid}"/>{mouth}</g>')


def prop(pid, x, y, w, lt, delay=0.9):
    s = pop((lt - delay) / 0.5); h = w * 240 / 320
    return (f'<g transform="translate({x} {y}) scale({s:.3f}) '
            f'translate({-w/2} {-h/2})"><use href="#{pid}" '
            f'transform="scale({w/320:.4f})"/></g>')


def wrap(text, width=24):
    words, lines, cur = text.split(), [], ""
    for word in words:
        if len(cur) + len(word) + 1 > width and cur:
            lines.append(cur); cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines


def bubble(x, y, speaker, text, lt, delay):
    s = pop((lt - delay) / 0.4)
    if s <= 0.01:
        return ""
    lines = wrap(text)
    bh = 78 + len(lines) * 40
    w = 520
    parts = [text_at(speaker, 0, -bh / 2 + 30, 24, "#B7791F")]
    parts += [text_at(l, 0, -bh / 2 + 72 + i * 40) for i, l in enumerate(lines)]
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<path d="M-24 {bh/2-4:.0f} L0 {bh/2+34:.0f} L30 {bh/2-4:.0f}Z" '
            f'fill="#fff" stroke="#222" stroke-width="4"/>'
            f'<rect x="{-w/2}" y="{-bh/2:.0f}" width="{w}" height="{bh}" rx="26" '
            f'fill="#fff" stroke="#222" stroke-width="4"/>{"".join(parts)}</g>')


def line_amplitudes(wav_path, fps):
    """Per-frame RMS amplitude (0..1) of a dialogue wav, for lip-sync."""
    import struct
    with wave.open(str(wav_path)) as w:
        sr, n = w.getframerate(), w.getnframes()
        raw = w.readframes(n)
    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    per = max(1, int(sr / fps))
    amps = []
    for i in range(0, len(samples), per):
        chunk = samples[i:i + per]
        rms = math.sqrt(sum(v * v for v in chunk) / max(1, len(chunk)))
        amps.append(clamp(rms / 9000, 0, 1))
    # smooth like a GSAP tween between frames (no jitter)
    out = []
    for i, a in enumerate(amps):
        prev = amps[i - 1] if i else a
        nxt = amps[i + 1] if i + 1 < len(amps) else a
        out.append((prev + 2 * a + nxt) / 4)
    return out


def main():
    story_path = REPO / sys.argv[1]
    out_mp4 = REPO / sys.argv[2]
    story = json.loads(story_path.read_text(encoding="utf-8"))

    voices = make_voices(story)
    timings = [scene_timing(lines) for lines in voices]
    audio = WORK / "voice-track.wav"
    total = build_audio(story, voices, timings, audio)
    print(f"total {total:.1f}s")

    # collect assets
    assets = {}
    def aid(path):
        if path not in assets:
            assets[path] = f"a{len(assets)}"
        return assets[path]
    for scene in story["scenes"]:
        aid(scene["bg"])
        for c in scene["chars"]:
            aid(c[0])
        for p in scene.get("props", []):
            aid(p[0])
    scene_defs = []
    for scene in story["scenes"]:
        paths = [scene["bg"]] + [c[0] for c in scene["chars"]] + \
                [p[0] for p in scene.get("props", [])]
        scene_defs.append("\n".join(
            f'<g id="{assets[p]}">{inner(p)}</g>' for p in dict.fromkeys(paths)))

    frames_dir = WORK / "frames"
    frames_dir.mkdir(exist_ok=True)
    for old in frames_dir.glob("f*.svg"):
        old.unlink()

    # scene start offsets
    starts, acc = [], 0.0
    for secs, _ in timings:
        starts.append(acc); acc += secs

    fps = story.get("fps", FPS)
    amps = [[line_amplitudes(wav, fps) for _, wav, _ in lines]
            for lines in voices]
    n_frames = int(total * fps)
    for fi in range(n_frames):
        t = fi / fps
        si = max(i for i, s in enumerate(starts) if s <= t)
        scene = story["scenes"][si]
        lt = t - starts[si]
        secs, spans = timings[si]
        zoom = 1 + 0.04 * ease(lt / secs)
        op = min(ease(lt / 0.4), 1 - ease((lt - (secs - 0.4)) / 0.4))
        content = [f'<use href="#{aid(scene["bg"])}"/>']
        talking_ci = -1
        mouth_amp = 0.0
        for li, ((line, _, _), (start, end)) in enumerate(zip(voices[si], spans)):
            if start <= lt <= end:
                talking_ci = line.get("ci", -1)
                idx = int((lt - start) * fps)
                if idx < len(amps[si][li]):
                    mouth_amp = amps[si][li][idx]
        for i, (path, x, h) in enumerate(scene["chars"]):
            dx = -300 if x < 640 else 300
            content.append(char(aid(path), x, h, 655, dx, lt, i * 0.3,
                                talking=(i == talking_ci),
                                mouth_amp=mouth_amp))
        for path, x, y, w in scene.get("props", []):
            content.append(prop(aid(path), x, y, w, lt))
        for (line, _, _), (start, end) in zip(voices[si], spans):
            if start - 0.15 <= lt <= end + 0.3:
                content.append(bubble(640, 195, line["speaker"],
                                      line["text"], lt, start - 0.15))
        # on-screen Bangla caption bar (bottom) for sound-off viewers
        for (line, _, _), (start, end) in zip(voices[si], spans):
            if start <= lt <= end:
                clines = wrap(line["text"], 52)[:2]
                ch = 34 + len(clines) * 40
                content.append(
                    f'<rect x="140" y="{720 - ch - 12}" width="1000" height="{ch}" rx="18" fill="#0A192F" opacity="0.82"/>'
                    + "".join(text_at(cl, 640, 720 - ch + 22 + i * 40, 30, "#ffffff")
                              for i, cl in enumerate(clines)))
        extra = ""
        if scene.get("end_card") and lt > secs - 2.2:
            eop = ease((lt - (secs - 2.2)) / 0.8)
            extra = (f'<g opacity="{eop:.3f}">'
                     f'<rect width="1280" height="720" fill="#16365E" opacity="0.92"/>'
                     + text_at(story["episode"], 640, 330, 58, "#ffffff")
                     + text_at(story["title"], 640, 410, 38, "#F2A93B") + "</g>")
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" '
               f'viewBox="0 0 1280 720"><defs>{scene_defs[si]}</defs>'
               f'<g opacity="{op:.3f}"><g transform="translate(640 360) '
               f'scale({zoom:.4f}) translate(-640 -360)">{"".join(content)}</g></g>'
               f'{extra}</svg>')
        (frames_dir / f"f{fi:04d}.svg").write_text(svg, encoding="utf-8")
    print(n_frames, "frames")

    run("ffmpeg", "-y", "-v", "error", "-framerate", str(fps),
        "-i", str(frames_dir / "f%04d.svg"), "-i", str(audio),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
        "-preset", "veryfast", "-af",
        "highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", "-shortest", str(out_mp4))
    print("done", out_mp4, f"{duration(out_mp4):.1f}s")


if __name__ == "__main__":
    main()
