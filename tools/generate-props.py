#!/usr/bin/env python3
"""2D story-video props/objects: transparent SVG, flat style matching cast.
Regenerate: python3 tools/generate-props.py  ->  props/*.svg + preview.html
"""
import pathlib

OUT = pathlib.Path(__file__).parent.parent / "props"
O = "#222"

PROPS = {
"rickshaw": ("রিকশা", f"""
<circle cx="70" cy="190" r="42" fill="none" stroke="{O}" stroke-width="9"/>
<circle cx="250" cy="190" r="42" fill="none" stroke="{O}" stroke-width="9"/>
<circle cx="160" cy="200" r="30" fill="none" stroke="{O}" stroke-width="8"/>
<path d="M70 190 L150 96 L250 190 M150 96 h86 M236 96 l22-40" stroke="#C0392B" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M84 96 h140 l-16-52 H102Z" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<path d="M102 44 Q154 -8 208 44" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<path d="M120 44 Q154 6 190 44" fill="none" stroke="#fff" stroke-width="6"/>"""),
"bus": ("বাস", f"""
<rect x="24" y="52" width="272" height="132" rx="24" fill="#2E8B6E" stroke="{O}" stroke-width="5"/>
<rect x="24" y="52" width="272" height="42" rx="24" fill="#F2A93B"/>
<text x="160" y="84" text-anchor="middle" font-family="Anek Bangla, sans-serif" font-size="28" font-weight="bold" fill="#1E2A3A">ঢাকা — বগুড়া</text>
<g fill="#BFE3F5" stroke="{O}" stroke-width="4"><rect x="44" y="108" width="52" height="44" rx="8"/><rect x="112" y="108" width="52" height="44" rx="8"/><rect x="180" y="108" width="52" height="44" rx="8"/></g>
<rect x="246" y="104" width="36" height="80" rx="8" fill="#25755C" stroke="{O}" stroke-width="4"/>
<circle cx="86" cy="192" r="28" fill="#222"/><circle cx="86" cy="192" r="12" fill="#C0CBD6"/>
<circle cx="234" cy="192" r="28" fill="#222"/><circle cx="234" cy="192" r="12" fill="#C0CBD6"/>"""),
"boat": ("নৌকা", f"""
<path d="M30 150 Q160 206 290 150 L262 196 Q160 228 58 196Z" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<path d="M96 148 Q160 92 224 148" fill="none" stroke="#6E452B" stroke-width="9"/>
<path d="M116 140 Q160 78 204 140 L186 154 Q160 112 134 154Z" fill="#E07B39" stroke="{O}" stroke-width="4"/>
<path d="M262 150 L306 84" stroke="#8A5A2B" stroke-width="10" stroke-linecap="round"/>
<path d="M306 84 l26 34 h-42Z" fill="#A9713F" stroke="{O}" stroke-width="3"/>
<path d="M50 224 q30-14 60 0 q30 14 60 0 M180 224 q30-14 60 0 q30 14 60 0" fill="none" stroke="#5DB9E8" stroke-width="8" stroke-linecap="round"/>"""),
"bicycle": ("সাইকেল", f"""
<circle cx="76" cy="176" r="50" fill="none" stroke="{O}" stroke-width="8"/>
<circle cx="244" cy="176" r="50" fill="none" stroke="{O}" stroke-width="8"/>
<path d="M76 176 L140 104 L210 104 L244 176 L150 176 L140 104 M210 104 L224 76 M140 104 L128 78" stroke="#C0392B" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M108 74 h44" stroke="#333" stroke-width="10" stroke-linecap="round"/>
<path d="M210 72 q26-8 34 10" fill="none" stroke="#333" stroke-width="8" stroke-linecap="round"/>
<circle cx="150" cy="176" r="14" fill="none" stroke="#333" stroke-width="6"/>"""),
"tree": ("গাছ", f"""
<path d="M146 232 L152 120 L168 120 L176 232Z" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<path d="M160 150 L104 96 M162 138 L218 84" stroke="#7A4A2B" stroke-width="14" stroke-linecap="round"/>
<circle cx="96" cy="84" r="54" fill="#2E8B6E" stroke="{O}" stroke-width="4"/>
<circle cx="224" cy="76" r="58" fill="#35A07C" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="48" r="62" fill="#2E8B6E" stroke="{O}" stroke-width="4"/>
<circle cx="126" cy="66" r="8" fill="#E5484D"/><circle cx="196" cy="52" r="8" fill="#E5484D"/><circle cx="162" cy="96" r="8" fill="#F2A93B"/>"""),
"house": ("বাড়ি", f"""
<path d="M30 116 L160 34 L290 116 L248 116 L160 62 L72 116Z" fill="#C0392B" stroke="{O}" stroke-width="4"/>
<rect x="62" y="116" width="196" height="116" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<rect x="138" y="152" width="46" height="80" rx="5" fill="#7A4A2B" stroke="{O}" stroke-width="4"/><circle cx="174" cy="194" r="5" fill="#F2A93B"/>
<rect x="84" y="142" width="38" height="44" fill="#BFE3F5" stroke="{O}" stroke-width="4"/><path d="M103 142 v44 M84 164 h38" stroke="{O}" stroke-width="3"/>
<rect x="200" y="142" width="38" height="44" fill="#BFE3F5" stroke="{O}" stroke-width="4"/><path d="M219 142 v44 M200 164 h38" stroke="{O}" stroke-width="3"/>
<rect x="50" y="232" width="220" height="14" fill="#C99A5B" stroke="{O}" stroke-width="4"/>"""),
"mobile": ("মোবাইল", f"""
<rect x="104" y="16" width="112" height="208" rx="20" fill="#222" stroke="{O}" stroke-width="4"/>
<rect x="116" y="38" width="88" height="152" rx="8" fill="#BFE3F5"/>
<circle cx="160" cy="206" r="8" fill="#444"/>
<rect x="146" y="26" width="28" height="6" rx="3" fill="#444"/>
<g><rect x="128" y="58" width="64" height="34" rx="12" fill="#fff" stroke="{O}" stroke-width="3"/>
<path d="M140 74 h40 M140 84 h26" stroke="#9AB6D2" stroke-width="5" stroke-linecap="round"/>
<rect x="128" y="108" width="64" height="34" rx="12" fill="#2E8B6E"/>
<path d="M140 124 h40 M140 134 h26" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>"""),
"laptop": ("ল্যাপটপ", f"""
<rect x="52" y="36" width="216" height="142" rx="12" fill="#222" stroke="{O}" stroke-width="4"/>
<rect x="66" y="50" width="188" height="114" rx="6" fill="#BFE3F5"/>
<path d="M86 140 L128 96 L164 116 L226 72" fill="none" stroke="#2E8B6E" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="226" cy="72" r="9" fill="#E5484D" stroke="{O}" stroke-width="3"/>
<path d="M36 178 h248 l18 30 H18Z" fill="#444" stroke="{O}" stroke-width="4"/>
<rect x="132" y="188" width="56" height="10" rx="5" fill="#666"/>"""),
"money": ("টাকার বান্ডিল", f"""
<g transform="rotate(-8 160 130)"><rect x="56" y="84" width="208" height="96" rx="10" fill="#2E8B6E" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="132" r="34" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<text x="160" y="146" text-anchor="middle" font-size="36" font-weight="bold" fill="#0F5132">৳</text>
<rect x="140" y="84" width="40" height="96" fill="#F2A93B" opacity=".85"/></g>
<g transform="rotate(6 160 60)"><rect x="76" y="24" width="168" height="72" rx="10" fill="#35A07C" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="60" r="24" fill="#F6E3B4" stroke="{O}" stroke-width="3"/></g>"""),
"tea-cup": ("চায়ের কাপ", f"""
<path d="M84 84 h140 l-14 116 a16 16 0 0 1-16 14 h-80 a16 16 0 0 1-16-14Z" fill="#fff" stroke="{O}" stroke-width="4"/>
<ellipse cx="154" cy="84" rx="70" ry="16" fill="#C97B3D" stroke="{O}" stroke-width="4"/>
<path d="M224 108 q52 6 44 44 q-7 34-56 30" fill="none" stroke="{O}" stroke-width="10"/>
<path d="M122 62 q10-18 0-36 M158 62 q10-18 0-36 M194 62 q10-18 0-36" fill="none" stroke="#B9C6D2" stroke-width="8" stroke-linecap="round"/>
<ellipse cx="154" cy="228" rx="104" ry="14" fill="#DCE9F5" stroke="{O}" stroke-width="4"/>"""),
"book": ("বই", f"""
<g transform="rotate(-6 160 130)"><rect x="76" y="30" width="168" height="196" rx="12" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<rect x="76" y="30" width="26" height="196" fill="#0B5A52"/>
<rect x="122" y="58" width="100" height="120" rx="8" fill="none" stroke="#F2A93B" stroke-width="5"/>
<path d="M172 84 c-10-14-34-4-26 12 l26 22 26-22 c8-16-16-26-26-12Z" fill="#F2A93B"/>
<path d="M140 196 h64" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>"""),
"umbrella": ("ছাতা", f"""
<path d="M24 140 Q34 40 160 34 Q286 40 296 140 Q262 112 228 140 Q194 112 160 140 Q126 112 92 140 Q58 112 24 140Z" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<path d="M160 34 Q110 70 92 140 M160 34 Q210 70 228 140" fill="none" stroke="#C0392B" stroke-width="7"/>
<path d="M160 34 v-14" stroke="#333" stroke-width="8" stroke-linecap="round"/>
<path d="M160 140 v66 q0 26-26 26 q-24 0-24-24" fill="none" stroke="#7A4A2B" stroke-width="11" stroke-linecap="round"/>"""),
}

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cards = []
    for slug, (name, inner) in PROPS.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="480" '
               f'viewBox="0 0 320 240">{inner}</svg>\n')
        (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")
        cards.append(f'<div class="card">{svg}<div class="name">{name}</div>'
                     f'<div class="file">{slug}.svg</div></div>')
    style = ('body{font-family:"Anek Bangla",system-ui,sans-serif;background:#FFF7EA;margin:0;padding:16px;color:#1E2A3A}'
             'h1{font-size:22px}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}'
             '.card{background:#fff;border:1px solid #F0DFC2;border-radius:14px;padding:8px;text-align:center}'
             '.card svg{width:100%;height:auto}.name{font-weight:700}.file{font-size:11px;color:#5B6B7D}'
             '@media(max-width:640px){.grid{grid-template-columns:repeat(2,1fr)}}')
    (OUT / "preview.html").write_text(
        f'<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8"><title>Props</title>'
        f'<style>{style}</style></head><body><h1>প্রপস / অবজেক্ট (১২)</h1>'
        f'<div class="grid">{"".join(cards)}</div></body></html>', encoding="utf-8")
    (OUT / "README.md").write_text(
        "# Props\n\n" + "\n".join(f"- `{s}.svg` — {n}" for s, (n, _) in PROPS.items()) +
        "\n\nTransparent SVG, viewBox 320×240. Regenerate: `../tools/generate-props.py`.\n",
        encoding="utf-8")
    print(f"{len(PROPS)} props -> {OUT}")

if __name__ == "__main__":
    main()
