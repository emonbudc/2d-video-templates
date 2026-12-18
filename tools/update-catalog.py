#!/usr/bin/env python3
"""Regenerate catalog.json + README.md from the three generators."""
import importlib.util, json, pathlib

ROOT = pathlib.Path(__file__).parent.parent

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def main():
    chars = load("generate-characters")
    bgs = load("generate-backgrounds")
    props = load("generate-props")
    catalog = {
        "name": "2d-video-templates",
        "format": "YouTube 16:9 (1920x1080)",
        "style": "Flat 2D SVG, #222 outline, round-head characters, cream palette",
        "character_scale": "adults ~480-540px tall in 1920x1080, children ~360px, toddler ~280px",
        "characters": [{"file": f"characters/{s}.svg", "name": n, "role": r} for s, n, r, _ in chars.CAST],
        "expressions": [{"file": f"characters/expressions/rafik-{e}.svg", "character": "রফিক", "expression": e}
                        for e in ["happy", "sad", "angry", "surprised", "think", "love"]],
        "backgrounds": [{"file": f"backgrounds/{s}.svg", "name": n, "size": "1920x1080"} for s, (n, _) in bgs.SCENES.items()],
        "props": [{"file": f"props/{s}.svg", "name": n} for s, (n, _) in props.PROPS.items()],
    }
    (ROOT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    char_rows = "\n".join(f"| {n} | {r} | `characters/{s}.svg` |" for s, n, r, _ in chars.CAST)
    bg_rows = "\n".join(f"| {n} | `backgrounds/{s}.svg` |" for s, (n, _) in bgs.SCENES.items())
    prop_rows = "\n".join(f"| {n} | `props/{s}.svg` |" for s, (n, _) in props.PROPS.items())
    readme = f"""# 2D Video Templates

বাংলা 2D কার্টুন/গল্পের ভিডিওর জন্য রিইউজেবল টেমপ্লেট লাইব্রেরি — YouTube **16:9 (1920×1080)** ফরম্যাটে। সবই flat SVG কোডে আঁকা, তাই Remotion-এ সরাসরি বসে এবং প্রতিটা সিনে চেহারা হুবহু একই থাকে।

## কী আছে

- **characters/** — {len(chars.CAST)}টা ক্যারেক্টার, transparent SVG (640×1140)। `characters/expressions/`-এ রফিকের ৬টা এক্সপ্রেশন (happy, sad, angry, surprised, think, love)।
- **backgrounds/** — {len(bgs.SCENES)}টা ব্যাকগ্রাউন্ড, 1920×1080। নিচের মাঝখানটা ক্যারেক্টার দাঁড়ানোর জন্য ফাঁকা রাখা।
- **props/** — {len(props.PROPS)}টা প্রপ/অবজেক্ট, transparent SVG (রিকশা, বাস, নৌকা, মোবাইল ইত্যাদি)।
- **catalog.json** — সব ফাইলের নাম/ভূমিকার তালিকা (প্রোগ্রাম থেকে পড়ার জন্য)।
- **tools/** — জেনারেটর স্ক্রিপ্ট; নতুন টেমপ্লেট যোগ বা রঙ বদলাতে এগুলো চালালেই সব ফাইল আবার তৈরি হয়:
  - `python3 tools/generate-characters.py`
  - `python3 tools/generate-backgrounds.py`
  - `python3 tools/generate-props.py`
  - `python3 tools/update-catalog.py`
- প্রিভিউ: প্রতিটা ফোল্ডারের `preview.html` ব্রাউজারে খুললেই সব একসঙ্গে দেখা যাবে।

## 16:9 সিনে বসানোর মাপ

1920×1080 সিনে প্রাপ্তবয়স্ক ক্যারেক্টার ~৪৮০–৫৪০px উঁচু, শিশু ~৩৬০px, বাবু ~২৮০px; পা ফ্লোর লাইনে রাখতে হবে।

## ক্যারেক্টার ({len(chars.CAST)})

| নাম | ভূমিকা | ফাইল |
|---|---|---|
{char_rows}

## ব্যাকগ্রাউন্ড ({len(bgs.SCENES)})

| নাম | ফাইল |
|---|---|
{bg_rows}

## প্রপস ({len(props.PROPS)})

| নাম | ফাইল |
|---|---|
{prop_rows}

## স্টাইল

Flat 2D vector, গোল মাথা, `#222` আউটলাইন, নেভি `#16365E` + অ্যাকসেন্ট `#F2A93B` + ক্রিম `#FFF7EA` প্যালেট। নতুন টেমপ্লেট যোগ করলে এই স্টাইলই ধরে রাখতে হবে।
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"catalog: {len(chars.CAST)} characters, {len(bgs.SCENES)} backgrounds, {len(props.PROPS)} props")

if __name__ == "__main__":
    main()
