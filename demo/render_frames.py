#!/usr/bin/env python3
"""Render 30s 16:9 demo frames as SVG (24fps, 720 frames) from template repo.
Encode: ffmpeg -framerate 24 -i frames/f%04d.svg -c:v libx264 -pix_fmt yuv420p out.mp4
"""
import base64, io, math, pathlib
from PIL import Image, ImageDraw, ImageFont

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(__file__).parent / "frames"
FPS, SECONDS, SCENE = 24, 30, 6

def inner(path):
    t = (REPO / path).read_text(encoding="utf-8")
    return t.split(">", 1)[1].rsplit("</svg>", 1)[0]

ASSETS = {
    "bgUthan": "backgrounds/01-gramer-uthan.svg",
    "bgGhor": "backgrounds/02-bosar-ghor.svg",
    "bgDokan": "backgrounds/03-computer-dokan.svg",
    "bgOffice": "backgrounds/04-union-office.svg",
    "bgSchool": "backgrounds/26-school-building.svg",
    "rafik": "characters/01-rafik.svg",
    "rafikThink": "characters/expressions/rafik-think.svg",
    "rafikSurprised": "characters/expressions/rafik-surprised.svg",
    "nusrat": "characters/02-nusrat.svg",
    "arif": "characters/05-arif.svg",
    "kamal": "characters/07-kamal-dokandar.svg",
    "secretary": "characters/08-secretary.svg",
    "schoolbag": "props/school-bag.svg",
    "book": "props/book.svg",
}
DEFS = "\n".join(f'<g id="{k}">{inner(v)}</g>' for k, v in ASSETS.items())


_FONT="/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf"
_cache={}
def text_img(text,size=33,color="#1E2A3A"):
    key=(text,size,color)
    if key in _cache: return _cache[key]
    scale=3
    font=ImageFont.truetype(_FONT,size*scale,layout_engine=ImageFont.Layout.RAQM)
    tmp=Image.new("RGBA",(10,10)); d=ImageDraw.Draw(tmp)
    box=d.textbbox((0,0),text,font=font)
    w,h=box[2]-box[0]+16,box[3]-box[1]+16
    img=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.text((8-box[0],8-box[1]),text,font=font,fill=color)
    buf=io.BytesIO(); img.save(buf,"PNG")
    uri="data:image/png;base64,"+base64.b64encode(buf.getvalue()).decode()
    _cache[key]=(uri,w/scale,h/scale)
    return _cache[key]

def text_at(text,x,y,size=33,color="#1E2A3A"):
    uri,w,h=text_img(text,size,color)
    return f'<image href="{uri}" x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}"/>'

def clamp(v, a, b): return max(a, min(b, v))
def ease(t): return 1 - (1 - clamp(t, 0, 1)) ** 3
def pop(t):
    t = clamp(t, 0, 1)
    return ease(t / .6) * 1.08 if t < .6 else 1.08 - .08 * ease((t - .6) / .4)

def char(cid, x, h, floor, dx, lt, phase=0):
    slide = (1 - ease(lt / 0.9)) * dx
    # gentle walk bob only while sliding in; then a barely-there idle sway
    bob = (abs(math.sin((lt * 2.2 + phase) * math.pi)) * 5 * (1 - ease(lt / 0.9))
           + math.sin((lt * 0.5 + phase) * math.pi) * 1.2)
    w = h * 160 / 285
    return (f'<g transform="translate({x+slide-w/2:.1f} {floor-h-bob:.1f}) scale({h/285:.4f})">'
            f'<use href="#{cid}"/></g>')

def prop(pid, x, y, w, lt, delay=0):
    s = pop((lt - delay) / 0.5); h = w * 240 / 320
    return (f'<g transform="translate({x} {y}) scale({s:.3f}) translate({-w/2} {-h/2})">'
            f'<use href="#{pid}" transform="scale({w/320:.4f})"/></g>')

def bubble(x, y, text, lt, delay=0.7, w=430):
    s = pop((lt - delay) / 0.45)
    if s <= 0.01: return ""
    lines = text.split("|"); bh = 54 + len(lines) * 40
    tspans = "".join(text_at(l, 0, -bh/2+40+i*40) for i, l in enumerate(lines))
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<path d="M-24 {bh/2-4:.0f} L0 {bh/2+34:.0f} L30 {bh/2-4:.0f}Z" fill="#fff" stroke="#222" stroke-width="4"/>'
            f'<rect x="{-w/2}" y="{-bh/2:.0f}" width="{w}" height="{bh}" rx="26" fill="#fff" stroke="#222" stroke-width="4"/>'
            f'{tspans}</g>')

def scene(bg, lt, content):
    zoom = 1 + 0.045 * ease(lt / SCENE)
    op = min(ease(lt / 0.45), 1 - ease((lt - 5.55) / 0.45))
    return (f'<g opacity="{op:.3f}"><g transform="translate(640 360) scale({zoom:.4f}) '
            f'translate(-640 -360)"><use href="#{bg}"/>{content}</g></g>')

SCENES = [
    lambda lt: scene("bgUthan", lt,
        char("nusrat", 470, 330, 655, -260, lt) + char("arif", 640, 255, 655, 260, lt, .4)
        + char("rafik", 800, 345, 655, 320, lt, .2)
        + bubble(560, 215, "কাল সকালে আরিফের|স্কুলে ভর্তি!", lt)),
    lambda lt: scene("bgGhor", lt,
        char("rafikThink", 560, 345, 655, -300, lt) + char("nusrat", 790, 330, 655, 300, lt, .3)
        + bubble(560, 200, "কিন্তু জন্ম সনদটাই|তো নেই!", lt)),
    lambda lt: scene("bgDokan", lt,
        char("kamal", 440, 345, 655, -280, lt) + char("rafikSurprised", 800, 345, 655, 300, lt, .2)
        + prop("book", 640, 470, 150, lt, 1.1)
        + bubble(620, 195, "চিন্তা নেই! রেপডক-এ|সব টেমপ্লেট রেডি!", lt, 0.9, 470)),
    lambda lt: scene("bgOffice", lt,
        char("secretary", 450, 345, 655, -280, lt) + char("rafik", 810, 345, 655, 300, lt, .2)
        + bubble(630, 200, "সনদ তৈরি!|কাজ শেষ!", lt)),
    lambda lt: scene("bgSchool", lt,
        char("nusrat", 450, 330, 660, -280, lt) + char("arif", 625, 255, 660, 0, lt, .4)
        + char("rafik", 795, 345, 660, 300, lt, .2)
        + prop("schoolbag", 700, 585, 110, lt, 1.0)
        + bubble(620, 205, "ভর্তি সফল!|আলহামদুলিল্লাহ", lt, 0.9)),
]

def frame(t):
    idx = min(4, int(t // SCENE)); lt = t - idx * SCENE
    extra = ""
    if t > 27.6:
        op = ease((t - 27.6) / 0.8)
        extra = (f'<g opacity="{op:.3f}"><rect width="1280" height="720" fill="#16365E" opacity="0.9"/>'
                 + text_at("রেপডক 2D টেমপ্লেট ডেমো",640,320,64,"#ffffff")
                 + text_at("৪৮ ক্যারেক্টার · ৩০ ব্যাকগ্রাউন্ড · ৩৬ প্রপস — YouTube 16:9",640,400,34,"#F2A93B") + '</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1280 720">'
            f'<style>text{{font-family:"Noto Sans Bengali",sans-serif}}</style>'
            f'<defs>{DEFS}</defs>{SCENES[idx](lt)}{extra}</svg>')

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("f*.svg"): old.unlink()
    total = FPS * SECONDS
    for i in range(total):
        (OUT / f"f{i:04d}.svg").write_text(frame(i / FPS), encoding="utf-8")
    print(total, "frames ->", OUT)

if __name__ == "__main__":
    main()
