#!/usr/bin/env python3
"""2D story-video backgrounds, YouTube 16:9 (1920x1080), flat SVG.
Regenerate: python3 generate-backgrounds.py
Output: backgrounds/*.svg + preview.html (all 12 inline) + README.md
Style matches the 30-character cast: flat shapes, #222 outline, cream palette.
Lower centre of every scene is kept clear for characters to stand in frame.
"""
import pathlib

OUT = pathlib.Path(__file__).parent.parent / "backgrounds"
O = "#222"

def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff">'
            '<ellipse cx="0" cy="0" rx="62" ry="28"/><ellipse cx="44" cy="-14" rx="46" ry="26"/>'
            '<ellipse cx="-46" cy="-10" rx="40" ry="22"/></g>')

def tree(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-12 0 L-7-150 L8-150 L15 0Z" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>'
            '<path d="M0-115 L-56-172 M3-128 L60-184" stroke="#7A4A2B" stroke-width="14" stroke-linecap="round"/>'
            f'<circle cx="-62" cy="-194" r="62" fill="#2E8B6E" stroke="{O}" stroke-width="4"/>'
            f'<circle cx="62" cy="-204" r="68" fill="#35A07C" stroke="{O}" stroke-width="4"/>'
            f'<circle cx="0" cy="-250" r="76" fill="#2E8B6E" stroke="{O}" stroke-width="4"/>'
            '<circle cx="-26" cy="-226" r="8" fill="#E5484D"/><circle cx="40" cy="-190" r="8" fill="#E5484D"/>'
            '<circle cx="10" cy="-266" r="8" fill="#F2A93B"/></g>')

def sun(x=1140, y=110):
    return f'<circle cx="{x}" cy="{y}" r="54" fill="#F6C945" stroke="{O}" stroke-width="4"/>'

def sign(x, y, w, text, bg="#16365E", fg="#fff", size=44):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="76" rx="14" fill="{bg}" stroke="{O}" stroke-width="4"/>'
            f'<text x="{x+w/2}" y="{y+52}" text-anchor="middle" font-family="Anek Bangla, sans-serif" '
            f'font-size="{size}" font-weight="bold" fill="{fg}">{text}</text>')

SCENES = {}

# 1. Village courtyard
SCENES["01-gramer-uthan"] = ("গ্রামের উঠান", f"""
<rect width="1280" height="720" fill="#BFE3F5"/>{sun()}{cloud(220,110)}{cloud(640,80,.8)}{cloud(980,170,.65)}
<path d="M0 520 Q420 470 1280 520 L1280 720 L0 720Z" fill="#8FC97A"/>
<path d="M520 720 Q580 610 620 540 L700 540 Q730 620 800 720Z" fill="#E4C08A"/>
<g><path d="M90 330 L360 220 L630 330 L580 330 L360 252 L140 330Z" fill="#8E5A3B" stroke="{O}" stroke-width="4"/>
<rect x="150" y="330" width="420" height="200" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<path d="M150 380 h420 M150 430 h420 M150 480 h420" stroke="#E2C88F" stroke-width="5"/>
<rect x="320" y="390" width="80" height="140" rx="5" fill="#7A4A2B" stroke="{O}" stroke-width="4"/><circle cx="384" cy="464" r="6" fill="#F2A93B"/>
<rect x="196" y="372" width="66" height="76" fill="#BFE3F5" stroke="{O}" stroke-width="4"/><path d="M229 372 v76 M196 410 h66" stroke="{O}" stroke-width="3"/>
<rect x="456" y="372" width="66" height="76" fill="#BFE3F5" stroke="{O}" stroke-width="4"/><path d="M489 372 v76 M456 410 h66" stroke="{O}" stroke-width="3"/>
<rect x="128" y="530" width="464" height="18" fill="#C99A5B" stroke="{O}" stroke-width="4"/></g>
{tree(1080,560,1.05)}{tree(880,540,.7)}
<g stroke="#8A5A2B" stroke-width="7"><path d="M0 580 h300 M0 614 h300"/><path d="M30 556 v84 M100 556 v84 M170 556 v84 M240 556 v84"/></g>
<g><path d="M1010 640 v-78 M1010 562 h44 M1054 562 v28" stroke="#5D6D7E" stroke-width="13" fill="none" stroke-linecap="round"/>
<rect x="990" y="634" width="42" height="16" fill="#5D6D7E" stroke="{O}" stroke-width="3"/><ellipse cx="1034" cy="678" rx="52" ry="13" fill="#7FB3D5"/></g>
<circle cx="120" cy="668" r="9" fill="#F26D8D"/><circle cx="160" cy="686" r="9" fill="#F2A93B"/><circle cx="1160" cy="668" r="9" fill="#F26D8D"/>
""")

# 2. Living room
SCENES["02-bosar-ghor"] = ("বসার ঘর", f"""
<rect width="1280" height="720" fill="#F7E8CE"/>
<path d="M0 540 h1280 v180 H0Z" fill="#C98A5A"/><path d="M0 590 h1280 M0 646 h1280" stroke="#B97A4E" stroke-width="5"/>
<ellipse cx="640" cy="656" rx="330" ry="48" fill="#A84A66" stroke="{O}" stroke-width="4"/><ellipse cx="640" cy="656" rx="262" ry="34" fill="none" stroke="#F2A93B" stroke-width="5"/>
<g><rect x="90" y="80" width="250" height="300" fill="#BFE3F5" stroke="{O}" stroke-width="4"/><circle cx="272" cy="146" r="34" fill="#F6C945"/>
<path d="M215 80 v300 M90 230 h250" stroke="{O}" stroke-width="4"/>
<path d="M90 80 h52 v300 q-34-46-52-100Z M340 80 h-52 v300 q34-46 52-100Z" fill="#C0392B" stroke="{O}" stroke-width="4"/>
<rect x="74" y="62" width="282" height="16" rx="8" fill="#7A4A2B"/></g>
<g><circle cx="520" cy="150" r="56" fill="#fff" stroke="{O}" stroke-width="4"/><path d="M520 150 L520 114 M520 150 L546 166" stroke="{O}" stroke-width="6" stroke-linecap="round"/><circle cx="520" cy="150" r="6" fill="#E5484D"/></g>
<g><rect x="640" y="92" width="84" height="112" fill="#fff" stroke="{O}" stroke-width="4"/><rect x="640" y="92" width="84" height="28" fill="#E5484D"/>
<circle cx="682" cy="156" r="19" fill="none" stroke="#E5484D" stroke-width="4"/><path d="M656 188 h52" stroke="#C0CBD6" stroke-width="6"/></g>
<g><rect x="800" y="110" width="360" height="220" rx="12" fill="#222"/><rect x="816" y="126" width="328" height="188" rx="6" fill="#33506E"/>
<circle cx="980" cy="196" r="40" fill="#F2A93B"/><path d="M850 300 Q980 238 1110 300 L1110 314 L850 314Z" fill="#2E8B6E"/>
<rect x="946" y="330" width="68" height="14" fill="#444"/></g>
<g><rect x="300" y="428" width="680" height="52" rx="20" fill="#1B4F8A" stroke="{O}" stroke-width="4"/>
<rect x="272" y="468" width="736" height="96" rx="22" fill="#16365E" stroke="{O}" stroke-width="4"/>
<path d="M516 468 v96 M764 468 v96" stroke="#102A52" stroke-width="7"/>
<rect x="340" y="442" width="92" height="66" rx="14" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<rect x="848" y="442" width="92" height="66" rx="14" fill="#C65D7B" stroke="{O}" stroke-width="4"/>
<rect x="316" y="564" width="20" height="30" fill="#7A4A2B"/><rect x="944" y="564" width="20" height="30" fill="#7A4A2B"/></g>
<g><path d="M1120 560 l14-86 h48 l14 86Z" fill="#C65D7B" stroke="{O}" stroke-width="4"/>
<path d="M1158 474 q-44-56-14-96 M1158 474 q6-66 50-82 M1158 474 q-56-26-72-66" stroke="#2E8B6E" stroke-width="11" fill="none" stroke-linecap="round"/></g>
""")

# 3. Computer shop
SCENES["03-computer-dokan"] = ("কম্পিউটার দোকান", f"""
<rect width="1280" height="720" fill="#DCEFEA"/>
<path d="M0 560 h1280 v160 H0Z" fill="#B9C6D2"/><path d="M0 616 h1280 M0 672 h1280" stroke="#9FB2C2" stroke-width="5"/>
{sign(290,36,700,"কম্পিউটার দোকান")}
<g><rect x="60" y="216" width="330" height="16" fill="#8A5A2B"/>
<rect x="84" y="150" width="42" height="66" fill="#F2A93B" stroke="{O}" stroke-width="3"/><rect x="140" y="162" width="42" height="54" fill="#E5484D" stroke="{O}" stroke-width="3"/>
<rect x="196" y="142" width="42" height="74" fill="#2E8B6E" stroke="{O}" stroke-width="3"/><rect x="252" y="156" width="60" height="60" fill="#fff" stroke="{O}" stroke-width="3"/>
<rect x="60" y="344" width="330" height="16" fill="#8A5A2B"/>
<rect x="84" y="278" width="66" height="66" fill="#fff" stroke="{O}" stroke-width="3"/><path d="M96 300 h42 M96 318 h42" stroke="#9AB6D2" stroke-width="6"/>
<rect x="168" y="290" width="56" height="54" fill="#7FB3D5" stroke="{O}" stroke-width="3"/><rect x="242" y="278" width="58" height="66" fill="#F6C6D4" stroke="{O}" stroke-width="3"/></g>
<g><rect x="890" y="150" width="320" height="216" rx="10" fill="#fff" stroke="{O}" stroke-width="4"/>
<rect x="890" y="150" width="320" height="52" fill="#F2A93B"/>
<text x="1050" y="188" text-anchor="middle" font-family="Anek Bangla, sans-serif" font-size="34" font-weight="bold" fill="#1E2A3A">সেবা সমূহ</text>
<path d="M946 240 h210 M946 282 h160 M946 324 h190" stroke="#9AB6D2" stroke-width="10" stroke-linecap="round"/>
<circle cx="928" cy="240" r="7" fill="#2E8B6E"/><circle cx="928" cy="282" r="7" fill="#2E8B6E"/><circle cx="928" cy="324" r="7" fill="#2E8B6E"/></g>
<g><circle cx="640" cy="196" r="16" fill="#5D6D7E"/>
<path d="M640 196 L500 158 Q488 196 514 216Z M640 196 L780 158 Q792 196 766 216Z M640 196 L610 316 Q650 326 668 300Z" fill="#9FB2C2" stroke="{O}" stroke-width="3"/></g>
<g><rect x="90" y="466" width="1100" height="36" rx="10" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="126" y="502" width="1028" height="110" fill="#A9713F" stroke="{O}" stroke-width="4"/>
<path d="M468 502 v110 M812 502 v110" stroke="#8A5A2B" stroke-width="7"/>
<g><rect x="190" y="352" width="220" height="114" rx="8" fill="#222"/><rect x="204" y="364" width="192" height="90" fill="#BFE3F5"/>
<path d="M222 434 L268 392 L304 410 L368 372" fill="none" stroke="#2E8B6E" stroke-width="7"/>
<path d="M176 466 h248 l14 16 H162Z" fill="#444" stroke="{O}" stroke-width="3"/></g>
<g><rect x="850" y="398" width="240" height="68" rx="10" fill="#E8EDF2" stroke="{O}" stroke-width="4"/>
<rect x="892" y="340" width="156" height="66" fill="#fff" stroke="{O}" stroke-width="3"/>
<path d="M914 364 h112 M914 384 h84" stroke="#9AB6D2" stroke-width="7"/>
<rect x="900" y="430" width="140" height="16" fill="#C0CBD6"/><circle cx="1064" cy="416" r="7" fill="#2E8B6E"/></g></g>
""")

# 4. Union parishad office
SCENES["04-union-office"] = ("ইউনিয়ন পরিষদ অফিস", f"""
<rect width="1280" height="720" fill="#EAF2E4"/>
<path d="M0 560 h1280 v160 H0Z" fill="#C9B18C"/><path d="M0 616 h1280 M0 672 h1280" stroke="#B39A72" stroke-width="5"/>
{sign(340,30,600,"ইউনিয়ন পরিষদ",bg="#0F5132")}
<g><path d="M110 140 v300" stroke="#8A5A2B" stroke-width="9"/>
<path d="M110 146 h196 v122 H110Z" fill="#006A4E" stroke="{O}" stroke-width="4"/><circle cx="198" cy="207" r="36" fill="#F42A41"/></g>
<g><circle cx="1140" cy="176" r="54" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M1140 176 L1140 140 M1140 176 L1166 192" stroke="{O}" stroke-width="6" stroke-linecap="round"/></g>
<g><rect x="470" y="140" width="300" height="240" rx="8" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="490" y="160" width="260" height="200" fill="#F6E3B4"/>
<rect x="516" y="182" width="76" height="100" fill="#fff" stroke="{O}" stroke-width="3" transform="rotate(-4 554 232)"/>
<rect x="630" y="184" width="76" height="100" fill="#fff" stroke="{O}" stroke-width="3" transform="rotate(3 668 234)"/>
<path d="M532 214 h44 M532 236 h44 M646 216 h44 M646 238 h32" stroke="#9AB6D2" stroke-width="6"/></g>
<g><rect x="70" y="360" width="190" height="252" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<path d="M70 444 h190 M70 528 h190" stroke="#5E3A20" stroke-width="7"/>
<rect x="92" y="380" width="28" height="64" fill="#E5484D"/><rect x="128" y="380" width="28" height="64" fill="#F2A93B"/>
<rect x="164" y="380" width="28" height="64" fill="#2F6FBE"/><rect x="200" y="380" width="28" height="64" fill="#2E8B6E"/>
<rect x="92" y="464" width="28" height="64" fill="#8E44AD"/><rect x="128" y="464" width="28" height="64" fill="#16A085"/>
<rect x="164" y="464" width="28" height="64" fill="#E07B39"/><rect x="200" y="464" width="28" height="64" fill="#34495E"/>
<rect x="96" y="548" width="138" height="44" fill="#F6E3B4" stroke="{O}" stroke-width="3"/></g>
<g><rect x="560" y="386" width="160" height="150" rx="20" fill="#34495E" stroke="{O}" stroke-width="4"/>
<rect x="586" y="408" width="108" height="92" rx="14" fill="#2B3A4A"/></g>
<g><rect x="400" y="486" width="760" height="34" rx="10" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="436" y="520" width="688" height="100" fill="#A9713F" stroke="{O}" stroke-width="4"/>
<path d="M780 520 v100" stroke="#8A5A2B" stroke-width="7"/>
<rect x="500" y="430" width="130" height="58" fill="#F2A93B" stroke="{O}" stroke-width="3" transform="rotate(-4 565 459)"/>
<rect x="860" y="416" width="120" height="72" fill="#fff" stroke="{O}" stroke-width="3"/>
<path d="M882 442 h76 M882 464 h56" stroke="#9AB6D2" stroke-width="7"/>
<path d="M1080 486 v-66 M1080 420 h-52" stroke="#5D6D7E" stroke-width="9" fill="none"/>
<path d="M1000 420 h58 l-12 36 h-34Z" fill="#F6C945" stroke="{O}" stroke-width="3"/></g>
""")

# 5. Classroom
SCENES["05-classroom"] = ("স্কুলের ক্লাসরুম", f"""
<rect width="1280" height="720" fill="#FFF3D6"/>
<path d="M0 560 h1280 v160 H0Z" fill="#D9B98A"/><path d="M0 616 h1280 M0 672 h1280" stroke="#C4A271" stroke-width="5"/>
<g><rect x="300" y="56" width="680" height="320" rx="10" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<rect x="326" y="82" width="628" height="268" fill="#1E4D3B"/>
<text x="400" y="190" font-family="Anek Bangla, sans-serif" font-size="84" font-weight="bold" fill="#fff">অ আ</text>
<text x="700" y="190" font-family="Anek Bangla, sans-serif" font-size="84" font-weight="bold" fill="#F6C945">ক খ</text>
<path d="M380 248 h420 M380 292 h520 M380 332 h320" stroke="#DCEFEA" stroke-width="8" stroke-linecap="round" opacity=".8"/></g>
<g><rect x="60" y="110" width="170" height="270" fill="#BFE3F5" stroke="{O}" stroke-width="4"/>
<path d="M145 110 v270 M60 245 h170" stroke="{O}" stroke-width="4"/><circle cx="192" cy="160" r="26" fill="#F6C945"/></g>
<g><rect x="1050" y="110" width="170" height="230" fill="#fff" stroke="{O}" stroke-width="4"/>
<rect x="1050" y="110" width="170" height="44" fill="#E5484D"/>
<circle cx="1102" cy="216" r="28" fill="#F2A93B"/>
<path d="M1168 190 l12 26 28 4-20 20 5 28-25-13-25 13 5-28-20-20 28-4Z" fill="#2E8B6E"/>
<path d="M1082 292 h106" stroke="#9AB6D2" stroke-width="9" stroke-linecap="round"/></g>
<g><rect x="490" y="440" width="300" height="30" rx="8" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="522" y="470" width="236" height="86" fill="#A9713F" stroke="{O}" stroke-width="4"/>
<rect x="548" y="388" width="88" height="54" fill="#2F6FBE" stroke="{O}" stroke-width="3"/>
<rect x="656" y="402" width="76" height="40" fill="#E5484D" stroke="{O}" stroke-width="3"/></g>
<g><rect x="90" y="584" width="360" height="26" rx="8" fill="#B97A4E" stroke="{O}" stroke-width="4"/>
<rect x="116" y="610" width="18" height="66" fill="#8A5A2B"/><rect x="406" y="610" width="18" height="66" fill="#8A5A2B"/>
<rect x="830" y="584" width="360" height="26" rx="8" fill="#B97A4E" stroke="{O}" stroke-width="4"/>
<rect x="856" y="610" width="18" height="66" fill="#8A5A2B"/><rect x="1146" y="610" width="18" height="66" fill="#8A5A2B"/>
<rect x="180" y="540" width="76" height="46" fill="#F2A93B" stroke="{O}" stroke-width="3"/>
<rect x="980" y="540" width="76" height="46" fill="#C65D7B" stroke="{O}" stroke-width="3"/></g>
""")

# 6. Bazaar road
SCENES["06-bazar-rasta"] = ("বাজারের রাস্তা", f"""
<rect width="1280" height="720" fill="#BFE3F5"/>{sun(120,100)}{cloud(520,90,.9)}{cloud(950,140,.7)}
<path d="M0 500 h1280 v220 H0Z" fill="#9AA7B4"/>
<path d="M380 720 L560 500 h160 L900 720Z" fill="#7E8B99"/>
<path d="M636 530 v44 M638 606 v56 M640 692 v28" stroke="#fff" stroke-width="11" stroke-linecap="round"/>
<g><rect x="40" y="270" width="380" height="240" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<path d="M20 270 L230 190 L440 270Z" fill="#C0392B" stroke="{O}" stroke-width="4"/>
{sign(90,288,280,"মুদি দোকান",size=40)}
<path d="M56 382 h348 l-24 48 H80Z" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<path d="M140 382 l-10 48 M230 382 v48 M320 382 l10 48" stroke="#fff" stroke-width="10"/>
<rect x="130" y="440" width="200" height="70" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<circle cx="176" cy="478" r="22" fill="#E5484D"/><circle cx="230" cy="478" r="22" fill="#F2A93B"/><circle cx="282" cy="478" r="20" fill="#2E8B6E"/></g>
<g><rect x="860" y="270" width="380" height="240" fill="#DCEFEA" stroke="{O}" stroke-width="4"/>
<path d="M840 270 L1050 190 L1260 270Z" fill="#0F766E" stroke="{O}" stroke-width="4"/>
{sign(910,288,280,"চায়ের দোকান",bg="#F2A93B",fg="#1E2A3A",size=40)}
<path d="M876 382 h348 l-24 48 H900Z" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<path d="M960 382 l-10 48 M1050 382 v48 M1140 382 l10 48" stroke="#fff" stroke-width="10"/>
<rect x="950" y="440" width="200" height="70" fill="#5E3A20" stroke="{O}" stroke-width="4"/>
<g fill="#fff" stroke="{O}" stroke-width="3"><path d="M986 462 h40 l-5 34 h-30Z"/><path d="M1066 462 h40 l-5 34 h-30Z"/></g>
<path d="M1002 450 q6-14 0-26 M1082 450 q6-14 0-26" stroke="#B9C6D2" stroke-width="6" fill="none" stroke-linecap="round"/></g>
{tree(640,530,.72)}
<g><circle cx="150" cy="646" r="42" fill="none" stroke="#222" stroke-width="9"/>
<circle cx="300" cy="646" r="42" fill="none" stroke="#222" stroke-width="9"/>
<path d="M150 646 L222 548 L300 646 M222 548 h70 M292 548 l18-40" stroke="#C0392B" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M176 548 h116 l-14-52 H192Z" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<path d="M192 496 Q234 440 280 496" fill="#E5484D" stroke="{O}" stroke-width="4"/></g>
""")

# 7. Hospital ward
SCENES["07-hospital"] = ("হাসপাতাল", f"""
<rect width="1280" height="720" fill="#EAF4F8"/>
<path d="M0 560 h1280 v160 H0Z" fill="#C7D8E2"/><path d="M0 616 h1280 M0 672 h1280" stroke="#AEC6D4" stroke-width="5"/>
{sign(440,34,400,"হাসপাতাল",bg="#fff",fg="#C0392B")}
<path d="M620 52 h40 v14 h14 v14 h-14 v14 h-40 v-14 h-14 v-14 h14Z" fill="#E5484D" transform="translate(-260 0)"/>
<g><rect x="80" y="150" width="240" height="280" fill="#BFE3F5" stroke="{O}" stroke-width="4"/>
<path d="M200 150 v280 M80 290 h240" stroke="{O}" stroke-width="4"/><circle cx="268" cy="206" r="28" fill="#F6C945"/>
<path d="M80 150 h44 v280 q-28-40-44-88Z M320 150 h-44 v280 q28-40 44-88Z" fill="#7FB3D5" stroke="{O}" stroke-width="4"/></g>
<g><rect x="960" y="150" width="240" height="180" rx="8" fill="#fff" stroke="{O}" stroke-width="4"/>
<rect x="960" y="150" width="240" height="42" fill="#2F6FBE"/>
<path d="M992 232 h176 M992 266 h128 M992 300 h152" stroke="#9AB6D2" stroke-width="9" stroke-linecap="round"/></g>
<g><rect x="470" y="170" width="340" height="150" rx="10" fill="#222"/>
<rect x="486" y="186" width="308" height="118" fill="#123524"/>
<path d="M510 246 h60 l18-38 30 72 22-34 h130" fill="none" stroke="#35E08A" stroke-width="7" stroke-linejoin="round"/></g>
<g><rect x="120" y="470" width="430" height="34" rx="12" fill="#fff" stroke="{O}" stroke-width="4"/>
<rect x="120" y="504" width="430" height="58" fill="#DCE9F5" stroke="{O}" stroke-width="4"/>
<rect x="140" y="436" width="110" height="42" rx="14" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M250 470 h300 v34 H250Z" fill="#7FB3D5"/>
<rect x="150" y="562" width="18" height="52" fill="#5D6D7E"/><rect x="502" y="562" width="18" height="52" fill="#5D6D7E"/>
<circle cx="159" cy="628" r="14" fill="#34495E"/><circle cx="511" cy="628" r="14" fill="#34495E"/>
<path d="M120 470 v-70 M550 470 v-70" stroke="#5D6D7E" stroke-width="10"/></g>
<g><path d="M1050 610 V360 M1010 610 h80" stroke="#5D6D7E" stroke-width="10" stroke-linecap="round"/>
<rect x="1018" y="300" width="64" height="86" rx="16" fill="#DFF3FA" stroke="{O}" stroke-width="4"/>
<path d="M1050 386 q0 60-40 84" fill="none" stroke="#7FB3D5" stroke-width="6"/></g>
<g><rect x="700" y="500" width="150" height="112" fill="#fff" stroke="{O}" stroke-width="4"/>
<rect x="724" y="524" width="30" height="52" fill="#E5484D" stroke="{O}" stroke-width="3"/>
<rect x="766" y="534" width="30" height="42" fill="#2E8B6E" stroke="{O}" stroke-width="3"/>
<rect x="806" y="544" width="26" height="32" fill="#F2A93B" stroke="{O}" stroke-width="3"/></g>
""")

# 8. Mosque courtyard
SCENES["08-mosque"] = ("মসজিদ প্রাঙ্গণ", f"""
<rect width="1280" height="720" fill="#FDEBD0"/>
<circle cx="640" cy="300" r="120" fill="#F6C945" opacity=".55"/>
{cloud(200,100,.8)}{cloud(1080,90,.9)}
<path d="M0 540 h1280 v180 H0Z" fill="#D9C6A5"/>
<path d="M480 720 L590 540 h100 L800 720Z" fill="#C4AE86"/>
<g><rect x="340" y="330" width="600" height="216" fill="#F7F3E8" stroke="{O}" stroke-width="4"/>
<path d="M470 330 Q470 190 640 150 Q810 190 810 330Z" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<path d="M640 150 v-44" stroke="#0F766E" stroke-width="9"/>
<path d="M664 84 a30 30 0 1 0 18 52 a24 24 0 1 1-18-52Z" fill="#F2A93B" stroke="{O}" stroke-width="3"/>
<g fill="#BFE3F5" stroke="{O}" stroke-width="4">
<path d="M420 546 v-110 a34 34 0 0 1 68 0 v110Z"/><path d="M606 546 v-130 a34 34 0 0 1 68 0 v130Z"/><path d="M792 546 v-110 a34 34 0 0 1 68 0 v110Z"/></g>
<path d="M340 366 h600" stroke="#0F766E" stroke-width="10"/></g>
<g><rect x="196" y="250" width="72" height="296" fill="#F7F3E8" stroke="{O}" stroke-width="4"/>
<path d="M186 250 L232 160 L278 250Z" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<rect x="182" y="330" width="100" height="22" fill="#0F766E" stroke="{O}" stroke-width="3"/>
<path d="M214 470 v-60 a18 18 0 0 1 36 0 v60Z" fill="#BFE3F5" stroke="{O}" stroke-width="3"/></g>
<g><rect x="1012" y="250" width="72" height="296" fill="#F7F3E8" stroke="{O}" stroke-width="4"/>
<path d="M1002 250 L1048 160 L1094 250Z" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<rect x="998" y="330" width="100" height="22" fill="#0F766E" stroke="{O}" stroke-width="3"/>
<path d="M1030 470 v-60 a18 18 0 0 1 36 0 v60Z" fill="#BFE3F5" stroke="{O}" stroke-width="3"/></g>
{tree(110,560,.8)}{tree(1170,560,.8)}
<g fill="#8FC97A"><ellipse cx="300" cy="640" rx="170" ry="34"/><ellipse cx="980" cy="640" rx="170" ry="34"/></g>
""")

# 9. River ghat
SCENES["09-river-ghat"] = ("নদীর ঘাট", f"""
<rect width="1280" height="720" fill="#FDE3C0"/>
<circle cx="640" cy="330" r="86" fill="#F2994A" stroke="{O}" stroke-width="4"/>
{cloud(220,110)}{cloud(1040,90,.85)}
<path d="M0 400 Q320 366 640 396 Q960 426 1280 392 L1280 720 L0 720Z" fill="#5DB9E8"/>
<path d="M60 470 q60-22 120 0 q60 22 120 0 M700 500 q60-22 120 0 q60 22 120 0 M240 580 q60-22 120 0 q60 22 120 0 M820 620 q60-22 120 0 q60 22 120 0" fill="none" stroke="#DFF3FA" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="640" cy="470" rx="90" ry="14" fill="#F6C945" opacity=".7"/>
<path d="M0 400 L300 400 L420 720 L0 720Z" fill="#C9A86A"/>
<path d="M60 470 h220 M110 560 h220 M160 650 h220" stroke="#A9874F" stroke-width="10"/>
{tree(120,430,.95)}
<g><path d="M760 560 Q900 620 1080 560 L1040 620 Q900 664 800 620Z" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<path d="M820 562 Q920 500 1020 562" fill="none" stroke="#6E452B" stroke-width="10"/>
<path d="M856 548 Q920 478 986 548 L962 566 Q920 516 880 566Z" fill="#E07B39" stroke="{O}" stroke-width="4"/>
<path d="M1040 560 L1140 470" stroke="#8A5A2B" stroke-width="11" stroke-linecap="round"/>
<path d="M1140 470 l34 44 h-52Z" fill="#A9713F" stroke="{O}" stroke-width="3"/></g>
<g stroke="#34495E" stroke-width="5" fill="none" stroke-linecap="round">
<path d="M300 170 q16-16 32 0 q16-16 32 0"/><path d="M420 130 q13-13 26 0 q13-13 26 0"/><path d="M880 150 q14-14 28 0 q14-14 28 0"/></g>
""")

# 10. Paddy field
SCENES["10-paddy-field"] = ("ধানক্ষেত", f"""
<rect width="1280" height="720" fill="#BFE3F5"/>{sun()}{cloud(260,100)}{cloud(720,70,.8)}
<path d="M0 380 Q360 330 1280 386 L1280 720 L0 720Z" fill="#7FBF5A"/>
<path d="M0 470 Q420 424 1280 476 L1280 720 L0 720Z" fill="#93CE6B"/>
<path d="M560 720 Q600 560 626 452 L668 452 Q690 560 740 720Z" fill="#E4C08A"/>
<g stroke="#5E9B42" stroke-width="7" stroke-linecap="round">
<path d="M120 640 q-6-44-24-62 M140 642 q2-48-8-72 M162 640 q10-42 28-58"/>
<path d="M330 676 q-6-44-24-62 M352 678 q2-48-8-72 M374 676 q10-42 28-58"/>
<path d="M920 656 q-6-44-24-62 M942 658 q2-48-8-72 M964 656 q10-42 28-58"/>
<path d="M1100 600 q-6-40-22-56 M1120 602 q2-44-8-66 M1140 600 q10-38 26-52"/></g>
<g fill="#F2D492"><ellipse cx="96" cy="572" rx="10" ry="20" transform="rotate(-24 96 572)"/><ellipse cx="132" cy="564" rx="10" ry="20"/>
<ellipse cx="306" cy="608" rx="10" ry="20" transform="rotate(-24 306 608)"/><ellipse cx="344" cy="600" rx="10" ry="20"/>
<ellipse cx="896" cy="588" rx="10" ry="20" transform="rotate(-24 896 588)"/><ellipse cx="934" cy="580" rx="10" ry="20"/></g>
{tree(150,470,.9)}{tree(1140,480,.8)}
<g><path d="M820 430 L920 382 L1020 430 L990 430 L920 398 L850 430Z" fill="#8E5A3B" stroke="{O}" stroke-width="4"/>
<rect x="862" y="430" width="116" height="72" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<rect x="900" y="452" width="40" height="50" fill="#7A4A2B" stroke="{O}" stroke-width="3"/></g>
<g stroke="#34495E" stroke-width="5" fill="none" stroke-linecap="round">
<path d="M420 160 q16-16 32 0 q16-16 32 0"/><path d="M540 120 q13-13 26 0 q13-13 26 0"/></g>
""")

# 11. Bus stand
SCENES["11-bus-stand"] = ("বাসস্ট্যান্ড", f"""
<rect width="1280" height="720" fill="#DCE9F5"/>{cloud(240,90,.9)}{cloud(980,80,.8)}
<g fill="#B9C6D2" stroke="{O}" stroke-width="3">
<rect x="40" y="170" width="150" height="330"/><rect x="1090" y="140" width="150" height="360"/><rect x="910" y="220" width="120" height="280"/></g>
<g fill="#EAF2F8"><rect x="66" y="200" width="34" height="34"/><rect x="122" y="200" width="34" height="34"/><rect x="66" y="262" width="34" height="34"/><rect x="122" y="262" width="34" height="34"/>
<rect x="1116" y="176" width="34" height="34"/><rect x="1172" y="176" width="34" height="34"/><rect x="1116" y="238" width="34" height="34"/><rect x="1172" y="238" width="34" height="34"/></g>
<path d="M0 500 h1280 v220 H0Z" fill="#7E8B99"/>
<path d="M40 610 h150 M300 610 h150 M560 610 h150 M820 610 h150 M1080 610 h150" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
<g><rect x="300" y="250" width="680" height="250" rx="36" fill="#2E8B6E" stroke="{O}" stroke-width="5"/>
<rect x="300" y="250" width="680" height="76" rx="36" fill="#F2A93B"/>
<text x="640" y="304" text-anchor="middle" font-family="Anek Bangla, sans-serif" font-size="44" font-weight="bold" fill="#1E2A3A">ঢাকা — বগুড়া</text>
<g fill="#BFE3F5" stroke="{O}" stroke-width="4">
<rect x="336" y="350" width="104" height="76" rx="10"/><rect x="466" y="350" width="104" height="76" rx="10"/>
<rect x="596" y="350" width="104" height="76" rx="10"/><rect x="726" y="350" width="104" height="76" rx="10"/></g>
<rect x="856" y="344" width="92" height="156" rx="10" fill="#25755C" stroke="{O}" stroke-width="4"/>
<path d="M902 344 v156" stroke="{O}" stroke-width="4"/>
<circle cx="430" cy="516" r="46" fill="#222"/><circle cx="430" cy="516" r="20" fill="#C0CBD6"/>
<circle cx="850" cy="516" r="46" fill="#222"/><circle cx="850" cy="516" r="20" fill="#C0CBD6"/>
<circle cx="336" cy="466" r="14" fill="#F6C945" stroke="{O}" stroke-width="3"/></g>
<g><path d="M150 560 V300" stroke="#34495E" stroke-width="10"/>
<rect x="86" y="220" width="128" height="84" rx="10" fill="#16365E" stroke="{O}" stroke-width="4"/>
<text x="150" y="274" text-anchor="middle" font-family="Anek Bangla, sans-serif" font-size="34" font-weight="bold" fill="#fff">বাসস্ট্যান্ড</text></g>
<g><rect x="1020" y="520" width="190" height="22" rx="8" fill="#8A5A2B" stroke="{O}" stroke-width="3"/>
<rect x="1044" y="542" width="16" height="48" fill="#6E452B"/><rect x="1170" y="542" width="16" height="48" fill="#6E452B"/>
<rect x="1076" y="470" width="72" height="52" rx="8" fill="#C0392B" stroke="{O}" stroke-width="3"/>
<path d="M1096 470 v-16 h32 v16" fill="none" stroke="#333" stroke-width="7"/></g>
""")

# 12. Bedroom at night
SCENES["12-bedroom-night"] = ("রাতের শোবার ঘর", f"""
<rect width="1280" height="720" fill="#2B3A5E"/>
<path d="M0 560 h1280 v160 H0Z" fill="#4A3A5E"/>
<ellipse cx="640" cy="660" rx="320" ry="42" fill="#34495E" stroke="{O}" stroke-width="4"/>
<g><rect x="880" y="70" width="300" height="330" fill="#16233F" stroke="{O}" stroke-width="4"/>
<path d="M1030 70 v330 M880 235 h300" stroke="{O}" stroke-width="4"/>
<path d="M1086 128 a52 52 0 1 0 34 92 a42 42 0 1 1-34-92Z" fill="#F6E3B4"/>
<g fill="#fff"><circle cx="936" cy="140" r="5"/><circle cx="990" cy="300" r="5"/><circle cx="1120" cy="310" r="5"/><circle cx="950" cy="340" r="4"/><circle cx="1150" cy="170" r="4"/></g>
<path d="M880 70 h54 v330 q-36-48-54-104Z M1180 70 h-54 v330 q36-48 54-104Z" fill="#5B4A8C" stroke="{O}" stroke-width="4"/></g>
<g><rect x="110" y="120" width="200" height="150" rx="8" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<circle cx="176" cy="176" r="30" fill="#F2A93B"/><path d="M126 252 Q210 196 294 252 L294 262 L126 262Z" fill="#2E8B6E"/></g>
<g><circle cx="470" cy="160" r="50" fill="#F7F3E8" stroke="{O}" stroke-width="4"/>
<path d="M470 160 L470 128 M470 160 L494 174" stroke="{O}" stroke-width="6" stroke-linecap="round"/></g>
<g><rect x="90" y="420" width="640" height="56" rx="16" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<rect x="90" y="476" width="640" height="86" fill="#5E3A20" stroke="{O}" stroke-width="4"/>
<rect x="90" y="330" width="56" height="180" rx="14" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="170" y="386" width="150" height="52" rx="20" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M330 420 h400 v56 H330Z" fill="#C65D7B"/>
<path d="M330 448 h400" stroke="#A84A66" stroke-width="8"/>
<circle cx="470" cy="448" r="10" fill="#F6C6D4"/><circle cx="590" cy="448" r="10" fill="#F6C6D4"/></g>
<g><rect x="790" y="470" width="120" height="92" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<path d="M850 470 v-72 M850 398 h-40" stroke="#F2A93B" stroke-width="9" fill="none"/>
<path d="M778 398 h64 l-12 44 h-40Z" fill="#F6C945" stroke="{O}" stroke-width="3"/>
<circle cx="810" cy="430" r="66" fill="#F6C945" opacity=".22"/></g>
<text x="560" y="250" font-family="Anek Bangla, sans-serif" font-size="54" font-weight="bold" fill="#BFE3F5" opacity=".85">Z z z</text>
""")

# 13. Kitchen
SCENES["13-kitchen"] = ("রান্নাঘর", f"""
<rect width="1280" height="720" fill="#FDF0DC"/>
<path d="M0 560 h1280 v160 H0Z" fill="#C98A5A"/><path d="M0 616 h1280 M0 672 h1280" stroke="#B97A4E" stroke-width="5"/>
<g><rect x="80" y="90" width="220" height="260" fill="#BFE3F5" stroke="{O}" stroke-width="4"/>
<path d="M190 90 v260 M80 220 h220" stroke="{O}" stroke-width="4"/><circle cx="252" cy="146" r="26" fill="#F6C945"/></g>
<g><rect x="420" y="110" width="500" height="16" fill="#8A5A2B"/>
<g stroke="{O}" stroke-width="3"><rect x="450" y="48" width="44" height="62" rx="6" fill="#E5484D"/><rect x="514" y="58" width="44" height="52" rx="6" fill="#F2A93B"/>
<rect x="578" y="44" width="44" height="66" rx="6" fill="#2E8B6E"/><rect x="642" y="56" width="44" height="54" rx="6" fill="#7FB3D5"/>
<rect x="706" y="48" width="44" height="62" rx="6" fill="#C65D7B"/><rect x="770" y="58" width="44" height="52" rx="6" fill="#16A085"/></g>
<rect x="420" y="250" width="500" height="16" fill="#8A5A2B"/>
<circle cx="490" cy="216" r="32" fill="#C0CBD6" stroke="{O}" stroke-width="3"/><circle cx="580" cy="216" r="32" fill="#9FB2C2" stroke="{O}" stroke-width="3"/>
<rect x="660" y="190" width="90" height="60" rx="8" fill="#E07B39" stroke="{O}" stroke-width="3"/>
<rect x="780" y="196" width="110" height="54" rx="8" fill="#F6E3B4" stroke="{O}" stroke-width="3"/></g>
<g><rect x="60" y="440" width="1160" height="34" rx="10" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="96" y="474" width="1088" height="120" fill="#A9713F" stroke="{O}" stroke-width="4"/>
<path d="M460 474 v120 M820 474 v120" stroke="#8A5A2B" stroke-width="7"/>
<g><ellipse cx="250" cy="440" rx="86" ry="18" fill="#34495E"/>
<path d="M196 440 a54 40 0 0 1 108 0Z" fill="#5D6D7E" stroke="{O}" stroke-width="4"/>
<path d="M228 386 q8-18 0-34 M258 386 q8-18 0-34" fill="none" stroke="#B9C6D2" stroke-width="7" stroke-linecap="round"/></g>
<g><rect x="560" y="396" width="170" height="46" rx="8" fill="#E8EDF2" stroke="{O}" stroke-width="4"/>
<circle cx="604" cy="419" r="15" fill="#222"/><circle cx="688" cy="419" r="15" fill="#222"/></g>
<g><path d="M980 440 l10-70 h70 l10 70Z" fill="#C65D7B" stroke="{O}" stroke-width="4"/>
<circle cx="1006" cy="362" r="14" fill="#E5484D"/><circle cx="1036" cy="354" r="14" fill="#F2A93B"/><circle cx="1062" cy="364" r="14" fill="#2E8B6E"/></g></g>
""")

# 14. Grocery shop interior
SCENES["14-grocery-shop"] = ("মুদি দোকানের ভেতর", f"""
<rect width="1280" height="720" fill="#FFF3D6"/>
<path d="M0 560 h1280 v160 H0Z" fill="#D9B98A"/><path d="M0 616 h1280 M0 672 h1280" stroke="#C4A271" stroke-width="5"/>
{sign(390,30,500,"মুদি দোকান",bg="#C0392B")}
<g><rect x="60" y="180" width="1160" height="18" fill="#8A5A2B"/><rect x="60" y="330" width="1160" height="18" fill="#8A5A2B"/>
<g stroke="{O}" stroke-width="3">
<rect x="90" y="104" width="56" height="76" fill="#F2A93B"/><rect x="164" y="116" width="56" height="64" fill="#E5484D"/><rect x="238" y="98" width="56" height="82" fill="#2E8B6E"/>
<rect x="312" y="110" width="56" height="70" fill="#7FB3D5"/><rect x="386" y="104" width="56" height="76" fill="#C65D7B"/><rect x="460" y="116" width="56" height="64" fill="#16A085"/>
<rect x="760" y="104" width="56" height="76" fill="#E07B39"/><rect x="834" y="98" width="56" height="82" fill="#8E44AD"/><rect x="908" y="110" width="56" height="70" fill="#F2D492"/>
<rect x="982" y="104" width="56" height="76" fill="#2F6FBE"/><rect x="1056" y="116" width="56" height="64" fill="#E5484D"/>
<rect x="90" y="254" width="56" height="76" fill="#2E8B6E"/><rect x="164" y="266" width="56" height="64" fill="#F6C6D4"/><rect x="238" y="248" width="56" height="82" fill="#F2A93B"/>
<rect x="760" y="254" width="56" height="76" fill="#7FB3D5"/><rect x="834" y="248" width="56" height="82" fill="#E5484D"/><rect x="908" y="260" width="56" height="70" fill="#2E8B6E"/>
<rect x="982" y="254" width="56" height="76" fill="#F2D492"/><rect x="1056" y="266" width="56" height="64" fill="#16A085"/></g>
<circle cx="640" cy="150" r="44" fill="#fff" stroke="{O}" stroke-width="4"/><path d="M640 150 L640 122 M640 150 L660 164" stroke="{O}" stroke-width="6" stroke-linecap="round"/></g>
<g><rect x="90" y="466" width="1100" height="34" rx="10" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="126" y="500" width="1028" height="112" fill="#A9713F" stroke="{O}" stroke-width="4"/>
<g><path d="M220 466 l14-64 h84 l14 64Z" fill="#E9C46A" stroke="{O}" stroke-width="4"/><ellipse cx="276" cy="402" rx="42" ry="12" fill="#F6E3B4" stroke="{O}" stroke-width="3"/></g>
<g><path d="M430 466 l14-64 h84 l14 64Z" fill="#D9A066" stroke="{O}" stroke-width="4"/><ellipse cx="486" cy="402" rx="42" ry="12" fill="#C98A5A" stroke="{O}" stroke-width="3"/></g>
<g><rect x="860" y="392" width="150" height="74" rx="10" fill="#34495E" stroke="{O}" stroke-width="4"/>
<rect x="884" y="356" width="102" height="44" rx="6" fill="#BFE3F5" stroke="{O}" stroke-width="3"/>
<circle cx="896" cy="436" r="9" fill="#F2A93B"/><circle cx="930" cy="436" r="9" fill="#fff"/><circle cx="964" cy="436" r="9" fill="#fff"/></g></g>
""")

# 15. Train station
SCENES["15-rail-station"] = ("রেলস্টেশন", f"""
<rect width="1280" height="720" fill="#DCE9F5"/>{cloud(240,90,.9)}{cloud(1000,80,.8)}
<path d="M0 470 h1280 v250 H0Z" fill="#9AA7B4"/>
<path d="M0 560 h1280 M0 620 h1280" stroke="#5D6D7E" stroke-width="12"/>
<g stroke="#7A4A2B" stroke-width="10"><path d="M60 540 v100 M220 540 v100 M380 540 v100 M540 540 v100 M700 540 v100 M860 540 v100 M1020 540 v100 M1180 540 v100"/></g>
<g><rect x="120" y="300" width="900" height="170" rx="28" fill="#0F766E" stroke="{O}" stroke-width="5"/>
<rect x="120" y="300" width="900" height="54" rx="28" fill="#F2A93B"/>
<g fill="#BFE3F5" stroke="{O}" stroke-width="4">
<rect x="160" y="378" width="92" height="62" rx="10"/><rect x="286" y="378" width="92" height="62" rx="10"/>
<rect x="412" y="378" width="92" height="62" rx="10"/><rect x="538" y="378" width="92" height="62" rx="10"/>
<rect x="664" y="378" width="92" height="62" rx="10"/></g>
<rect x="796" y="372" width="86" height="98" rx="10" fill="#0B5A52" stroke="{O}" stroke-width="4"/>
<path d="M1020 330 L1130 470 h-110Z" fill="#0F766E" stroke="{O}" stroke-width="5"/>
<circle cx="1086" cy="404" r="20" fill="#F6C945" stroke="{O}" stroke-width="4"/>
<circle cx="240" cy="486" r="34" fill="#222"/><circle cx="240" cy="486" r="14" fill="#C0CBD6"/>
<circle cx="560" cy="486" r="34" fill="#222"/><circle cx="560" cy="486" r="14" fill="#C0CBD6"/>
<circle cx="880" cy="486" r="34" fill="#222"/><circle cx="880" cy="486" r="14" fill="#C0CBD6"/></g>
<g><path d="M150 300 V170" stroke="#34495E" stroke-width="10"/>
<rect x="60" y="96" width="300" height="80" rx="12" fill="#16365E" stroke="{O}" stroke-width="4"/>
<text x="210" y="150" text-anchor="middle" font-family="Anek Bangla, sans-serif" font-size="42" font-weight="bold" fill="#fff">বগুড়া স্টেশন</text></g>
<g><rect x="1060" y="540" width="170" height="20" rx="8" fill="#8A5A2B" stroke="{O}" stroke-width="3"/>
<rect x="1082" y="560" width="14" height="44" fill="#6E452B"/><rect x="1194" y="560" width="14" height="44" fill="#6E452B"/></g>
""")

# 16. City road
SCENES["16-city-road"] = ("শহরের রাস্তা", f"""
<rect width="1280" height="720" fill="#CFE6F5"/>{sun(1160,90)}{cloud(300,90,.85)}
<g stroke="{O}" stroke-width="3">
<rect x="30" y="150" width="190" height="360" fill="#B9C6D2"/><rect x="250" y="90" width="170" height="420" fill="#9FB2C2"/>
<rect x="860" y="110" width="180" height="400" fill="#B9C6D2"/><rect x="1070" y="180" width="180" height="330" fill="#9FB2C2"/></g>
<g fill="#EAF2F8">
<rect x="58" y="184" width="40" height="40"/><rect x="122" y="184" width="40" height="40"/><rect x="58" y="252" width="40" height="40"/><rect x="122" y="252" width="40" height="40"/>
<rect x="58" y="320" width="40" height="40"/><rect x="122" y="320" width="40" height="40"/>
<rect x="280" y="126" width="40" height="40"/><rect x="344" y="126" width="40" height="40"/><rect x="280" y="194" width="40" height="40"/><rect x="344" y="194" width="40" height="40"/>
<rect x="280" y="262" width="40" height="40"/><rect x="344" y="262" width="40" height="40"/>
<rect x="892" y="146" width="40" height="40"/><rect x="956" y="146" width="40" height="40"/><rect x="892" y="214" width="40" height="40"/><rect x="956" y="214" width="40" height="40"/>
<rect x="1100" y="216" width="40" height="40"/><rect x="1164" y="216" width="40" height="40"/><rect x="1100" y="284" width="40" height="40"/><rect x="1164" y="284" width="40" height="40"/></g>
<path d="M0 510 h1280 v210 H0Z" fill="#7E8B99"/>
<path d="M420 720 L570 510 h140 L860 720Z" fill="#6E7B89"/>
<path d="M636 540 v40 M638 612 v52 M640 692 v28" stroke="#fff" stroke-width="11" stroke-linecap="round"/>
<g><path d="M520 510 V330" stroke="#34495E" stroke-width="10"/>
<rect x="486" y="216" width="68" height="120" rx="14" fill="#222" stroke="{O}" stroke-width="4"/>
<circle cx="520" cy="246" r="16" fill="#E5484D"/><circle cx="520" cy="282" r="16" fill="#F6C945"/><circle cx="520" cy="318" r="16" fill="#35E08A"/></g>
{tree(150,540,.75)}{tree(1130,540,.75)}
<g><rect x="120" y="576" width="230" height="66" rx="20" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<path d="M160 576 Q190 524 250 524 Q306 524 326 576Z" fill="#C0392B" stroke="{O}" stroke-width="4"/>
<path d="M186 568 Q204 536 240 536 L240 568Z M254 536 Q292 536 306 568 L254 568Z" fill="#BFE3F5"/>
<circle cx="176" cy="646" r="26" fill="#222"/><circle cx="176" cy="646" r="11" fill="#C0CBD6"/>
<circle cx="296" cy="646" r="26" fill="#222"/><circle cx="296" cy="646" r="11" fill="#C0CBD6"/></g>
""")

# 17. Pond bank
SCENES["17-pond"] = ("পুকুরপাড়", f"""
<rect width="1280" height="720" fill="#BFE3F5"/>{sun()}{cloud(260,100)}{cloud(760,76,.8)}
<path d="M0 420 Q400 380 1280 424 L1280 720 L0 720Z" fill="#8FC97A"/>
<ellipse cx="640" cy="580" rx="520" ry="118" fill="#5DB9E8" stroke="{O}" stroke-width="4"/>
<ellipse cx="640" cy="566" rx="430" ry="88" fill="#7CC7EE"/>
<path d="M300 580 q50-18 100 0 q50 18 100 0 M700 616 q50-18 100 0 q50 18 100 0" fill="none" stroke="#DFF3FA" stroke-width="8" stroke-linecap="round"/>
<g><circle cx="470" cy="590" r="26" fill="#2E8B6E"/><path d="M470 590 L492 574 A26 26 0 0 1 494 602Z" fill="#7CC7EE"/>
<circle cx="820" cy="548" r="22" fill="#2E8B6E"/><path d="M820 548 L838 534 A22 22 0 0 1 840 560Z" fill="#7CC7EE"/>
<path d="M470 578 c-8-14 8-24 14-10 c6-14 22-4 14 10 l-14 10Z" fill="#F26D8D" stroke="{O}" stroke-width="2.5"/></g>
{tree(140,500,1.0)}{tree(1140,500,.9)}
<g><path d="M980 470 L1064 420 L1148 470 L1122 470 L1064 438 L1006 470Z" fill="#8E5A3B" stroke="{O}" stroke-width="4"/>
<rect x="1010" y="470" width="108" height="66" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<rect x="1044" y="490" width="40" height="46" fill="#7A4A2B" stroke="{O}" stroke-width="3"/></g>
<g stroke="#34495E" stroke-width="5" fill="none" stroke-linecap="round">
<path d="M420 170 q16-16 32 0 q16-16 32 0"/><path d="M560 130 q13-13 26 0 q13-13 26 0"/></g>
""")

# 18. Fair ground
SCENES["18-fair"] = ("মেলার মাঠ", f"""
<rect width="1280" height="720" fill="#FDEBD0"/>{cloud(220,90,.85)}{cloud(1020,80,.9)}
<path d="M0 520 h1280 v200 H0Z" fill="#A8D68F"/>
<g><circle cx="640" cy="300" r="196" fill="none" stroke="#8E44AD" stroke-width="14"/>
<circle cx="640" cy="300" r="26" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<g stroke="#8E44AD" stroke-width="8"><path d="M640 300 L640 104 M640 300 L810 202 M640 300 L810 398 M640 300 L640 496 M640 300 L470 398 M640 300 L470 202"/></g>
<g stroke="{O}" stroke-width="3">
<rect x="612" y="76" width="56" height="44" rx="10" fill="#E5484D"/><rect x="782" y="174" width="56" height="44" rx="10" fill="#2E8B6E"/>
<rect x="782" y="370" width="56" height="44" rx="10" fill="#F2A93B"/><rect x="612" y="468" width="56" height="44" rx="10" fill="#2F6FBE"/>
<rect x="442" y="370" width="56" height="44" rx="10" fill="#C65D7B"/><rect x="442" y="174" width="56" height="44" rx="10" fill="#16A085"/></g>
<path d="M560 560 L640 330 L720 560" fill="none" stroke="#5D6D7E" stroke-width="14"/></g>
<g><path d="M60 560 L60 420 L190 350 L320 420 L320 560Z" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<path d="M40 424 L190 338 L340 424 L300 424 L190 368 L80 424Z" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<rect x="104" y="452" width="172" height="108" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<circle cx="146" cy="496" r="20" fill="#F2A93B"/><circle cx="196" cy="496" r="20" fill="#C65D7B"/><circle cx="244" cy="496" r="20" fill="#2E8B6E"/></g>
<g><path d="M960 560 L960 420 L1090 350 L1220 420 L1220 560Z" fill="#DCEFEA" stroke="{O}" stroke-width="4"/>
<path d="M940 424 L1090 338 L1240 424 L1200 424 L1090 368 L980 424Z" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<rect x="1004" y="452" width="172" height="108" fill="#5E3A20" stroke="{O}" stroke-width="4"/>
<circle cx="1046" cy="496" r="20" fill="#E5484D"/><circle cx="1096" cy="496" r="20" fill="#F6C945"/><circle cx="1144" cy="496" r="20" fill="#7FB3D5"/></g>
<g><path d="M60 130 Q640 230 1220 130" fill="none" stroke="#34495E" stroke-width="4"/>
<g stroke="{O}" stroke-width="2"><path d="M220 158 l26 4 l-16 30Z" fill="#E5484D"/><path d="M420 182 l26 2 l-14 32Z" fill="#F2A93B"/>
<path d="M620 192 h26 l-13 32Z" fill="#2E8B6E"/><path d="M820 182 l26-2 l-12 32Z" fill="#C65D7B"/><path d="M1020 158 l26-4 l-10 32Z" fill="#2F6FBE"/></g></g>
""")


# 19. Office room
SCENES["19-office-room"] = ("অফিস রুম", f"""
<rect width="1280" height="720" fill="#EAF2F8"/>
<path d="M0 560 h1280 v160 H0Z" fill="#B9C6D2"/><path d="M0 616 h1280 M0 672 h1280" stroke="#9FB2C2" stroke-width="5"/>
<g><rect x="70" y="80" width="300" height="330" fill="#BFE3F5" stroke="{O}" stroke-width="4"/>
<path d="M220 80 v330 M70 245 h300" stroke="{O}" stroke-width="4"/><circle cx="310" cy="150" r="30" fill="#F6C945"/>
<g fill="#9FB2C2"><rect x="96" y="300" width="60" height="110"/><rect x="180" y="268" width="60" height="142"/><rect x="264" y="316" width="60" height="94"/></g></g>
<g><rect x="480" y="90" width="320" height="200" rx="10" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M516 150 h180 M516 196 h240 M516 242 h140" stroke="#9AB6D2" stroke-width="11" stroke-linecap="round"/>
<circle cx="736" cy="140" r="26" fill="#F2A93B"/><path d="M520 262 L600 216 L664 238 L756 186" fill="none" stroke="#2E8B6E" stroke-width="8"/></g>
<g><circle cx="1120" cy="160" r="56" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M1120 160 L1120 124 M1120 160 L1146 176" stroke="{O}" stroke-width="6" stroke-linecap="round"/></g>
<g><rect x="880" y="300" width="330" height="26" fill="#8A5A2B"/>
<g stroke="{O}" stroke-width="3"><rect x="904" y="228" width="34" height="72" fill="#E5484D"/><rect x="946" y="228" width="34" height="72" fill="#F2A93B"/>
<rect x="988" y="228" width="34" height="72" fill="#2E8B6E"/><rect x="1030" y="228" width="34" height="72" fill="#2F6FBE"/>
<rect x="1072" y="228" width="34" height="72" fill="#8E44AD"/><rect x="1114" y="228" width="34" height="72" fill="#16A085"/></g></g>
<g><rect x="330" y="470" width="760" height="34" rx="10" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="366" y="504" width="688" height="112" fill="#A9713F" stroke="{O}" stroke-width="4"/>
<g><rect x="470" y="330" width="250" height="140" rx="10" fill="#222"/><rect x="486" y="344" width="218" height="112" fill="#BFE3F5"/>
<path d="M508 430 L562 382 L606 402 L678 356" fill="none" stroke="#2E8B6E" stroke-width="8"/>
<rect x="566" y="470" width="58" height="12" fill="#444"/></g>
<rect x="800" y="424" width="150" height="46" fill="#fff" stroke="{O}" stroke-width="3"/>
<path d="M822 442 h106 M822 458 h76" stroke="#9AB6D2" stroke-width="7"/></g>
<g><rect x="120" y="420" width="120" height="130" rx="18" fill="#34495E" stroke="{O}" stroke-width="4"/>
<rect x="142" y="442" width="76" height="84" rx="12" fill="#2B3A4A"/></g>
""")

# 20. Bank interior
SCENES["20-bank"] = ("ব্যাংকের ভেতর", f"""
<rect width="1280" height="720" fill="#EAF4F8"/>
<path d="M0 560 h1280 v160 H0Z" fill="#C7D8E2"/><path d="M0 616 h1280 M0 672 h1280" stroke="#AEC6D4" stroke-width="5"/>
{sign(440,30,400,"ব্যাংক",bg="#16365E")}
<g><rect x="90" y="170" width="1100" height="200" fill="#DFF3FA" stroke="{O}" stroke-width="4"/>
<path d="M365 170 v200 M640 170 v200 M915 170 v200" stroke="{O}" stroke-width="4"/>
<g fill="#BFE3F5"><circle cx="228" cy="270" r="52"/><circle cx="502" cy="270" r="52"/><circle cx="778" cy="270" r="52"/><circle cx="1052" cy="270" r="52"/></g>
<g fill="#16365E"><rect x="170" y="140" width="116" height="44" rx="8"/><rect x="444" y="140" width="116" height="44" rx="8"/>
<rect x="720" y="140" width="116" height="44" rx="8"/><rect x="994" y="140" width="116" height="44" rx="8"/></g>
<g font-family="Anek Bangla, sans-serif" font-size="30" font-weight="bold" fill="#fff" text-anchor="middle">
<text x="228" y="172">১</text><text x="502" y="172">২</text><text x="778" y="172">৩</text><text x="1052" y="172">৪</text></g></g>
<g><rect x="70" y="440" width="1140" height="36" rx="10" fill="#16365E" stroke="{O}" stroke-width="4"/>
<rect x="106" y="476" width="1068" height="128" fill="#1B4F8A" stroke="{O}" stroke-width="4"/>
<path d="M373 476 v128 M640 476 v128 M907 476 v128" stroke="#16365E" stroke-width="7"/>
<g><rect x="180" y="392" width="96" height="48" rx="6" fill="#2E8B6E" stroke="{O}" stroke-width="3"/><circle cx="228" cy="416" r="14" fill="#F6E3B4"/></g>
<g><rect x="730" y="392" width="96" height="48" rx="6" fill="#2E8B6E" stroke="{O}" stroke-width="3"/><circle cx="778" cy="416" r="14" fill="#F6E3B4"/></g></g>
""")

# 21. Pharmacy
SCENES["21-pharmacy"] = ("ফার্মেসি", f"""
<rect width="1280" height="720" fill="#EAF7F0"/>
<path d="M0 560 h1280 v160 H0Z" fill="#BFE3D2"/><path d="M0 616 h1280 M0 672 h1280" stroke="#9FD2BC" stroke-width="5"/>
{sign(390,30,500,"ফার্মেসি",bg="#0F766E")}
<path d="M622 44 h36 v12 h12 v12 h-12 v12 h-36 v-12 h-12 v-12 h12Z" fill="#fff" transform="translate(-300 6)"/>
<g><rect x="60" y="210" width="1160" height="18" fill="#5D6D7E"/><rect x="60" y="360" width="1160" height="18" fill="#5D6D7E"/>
<g stroke="{O}" stroke-width="3">
<rect x="92" y="134" width="52" height="76" fill="#fff"/><rect x="162" y="146" width="52" height="64" fill="#F6C6D4"/><rect x="232" y="128" width="52" height="82" fill="#BFE3F5"/>
<rect x="302" y="140" width="52" height="70" fill="#F2D492"/><rect x="372" y="134" width="52" height="76" fill="#C8E6C9"/><rect x="442" y="146" width="52" height="64" fill="#fff"/>
<rect x="786" y="134" width="52" height="76" fill="#BFE3F5"/><rect x="856" y="128" width="52" height="82" fill="#fff"/><rect x="926" y="140" width="52" height="70" fill="#F6C6D4"/>
<rect x="996" y="134" width="52" height="76" fill="#F2D492"/><rect x="1066" y="146" width="52" height="64" fill="#C8E6C9"/>
<rect x="92" y="284" width="52" height="76" fill="#C8E6C9"/><rect x="162" y="296" width="52" height="64" fill="#fff"/><rect x="232" y="278" width="52" height="82" fill="#F6C6D4"/>
<rect x="786" y="284" width="52" height="76" fill="#fff"/><rect x="856" y="278" width="52" height="82" fill="#F2D492"/><rect x="926" y="290" width="52" height="70" fill="#BFE3F5"/>
<rect x="996" y="284" width="52" height="76" fill="#C8E6C9"/><rect x="1066" y="296" width="52" height="64" fill="#fff"/></g>
<g fill="#E5484D"><path d="M110 156 h16 v10 h10 v16 h-10 v10 h-16 v-10 h-10 v-16 h10Z"/><path d="M874 150 h16 v10 h10 v16 h-10 v10 h-16 v-10 h-10 v-16 h10Z"/></g>
<circle cx="640" cy="290" r="66" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M624 246 h32 v28 h28 v32 h-28 v28 h-32 v-28 h-28 v-32 h28Z" fill="#E5484D"/></g>
<g><rect x="90" y="466" width="1100" height="34" rx="10" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<rect x="126" y="500" width="1028" height="112" fill="#12836F" stroke="{O}" stroke-width="4"/>
<rect x="300" y="410" width="120" height="56" rx="8" fill="#fff" stroke="{O}" stroke-width="3"/>
<path d="M322 432 h76 M322 450 h52" stroke="#9AB6D2" stroke-width="7"/>
<rect x="860" y="398" width="140" height="68" rx="10" fill="#34495E" stroke="{O}" stroke-width="4"/>
<rect x="884" y="366" width="92" height="40" rx="6" fill="#BFE3F5" stroke="{O}" stroke-width="3"/></g>
""")

# 22. Tea stall interior
SCENES["22-tea-stall"] = ("চায়ের দোকানের ভেতর", f"""
<rect width="1280" height="720" fill="#FDF0DC"/>
<path d="M0 560 h1280 v160 H0Z" fill="#C98A5A"/><path d="M0 616 h1280 M0 672 h1280" stroke="#B97A4E" stroke-width="5"/>
{sign(415,30,450,"চায়ের দোকান",bg="#F2A93B",fg="#1E2A3A")}
<g><rect x="70" y="180" width="340" height="16" fill="#8A5A2B"/><rect x="870" y="180" width="340" height="16" fill="#8A5A2B"/>
<g stroke="{O}" stroke-width="3"><rect x="96" y="116" width="56" height="64" fill="#F2D492"/><rect x="170" y="104" width="56" height="76" fill="#E5484D"/>
<rect x="244" y="116" width="56" height="64" fill="#2E8B6E"/><rect x="896" y="116" width="56" height="64" fill="#7FB3D5"/>
<rect x="970" y="104" width="56" height="76" fill="#C65D7B"/><rect x="1044" y="116" width="56" height="64" fill="#F2A93B"/></g>
<circle cx="640" cy="210" r="54" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M640 210 L640 176 M640 210 L664 224" stroke="{O}" stroke-width="6" stroke-linecap="round"/></g>
<g><rect x="90" y="450" width="1100" height="34" rx="10" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="126" y="484" width="1028" height="120" fill="#A9713F" stroke="{O}" stroke-width="4"/>
<g><path d="M240 450 q-6-84 56-96 l44 0 q62 12 56 96Z" fill="#C0CBD6" stroke="{O}" stroke-width="4"/>
<path d="M396 386 q64-16 74 30 l-62 12Z" fill="#9FB2C2" stroke="{O}" stroke-width="4"/>
<path d="M300 354 q10-24 0-44 M340 354 q10-24 0-44" fill="none" stroke="#B9C6D2" stroke-width="8" stroke-linecap="round"/>
<ellipse cx="318" cy="452" rx="96" ry="14" fill="#34495E"/></g>
<g fill="#fff" stroke="{O}" stroke-width="3"><path d="M620 404 h52 l-6 46 h-40Z"/><path d="M706 404 h52 l-6 46 h-40Z"/><path d="M792 404 h52 l-6 46 h-40Z"/></g>
<path d="M640 390 q6-14 0-26 M726 390 q6-14 0-26 M812 390 q6-14 0-26" fill="none" stroke="#B9C6D2" stroke-width="6" stroke-linecap="round"/>
<g><ellipse cx="1020" cy="424" rx="76" ry="26" fill="#C0CBD6" stroke="{O}" stroke-width="4"/>
<circle cx="984" cy="414" r="18" fill="#E9C46A"/><circle cx="1024" cy="406" r="18" fill="#E9C46A"/><circle cx="1060" cy="416" r="18" fill="#E9C46A"/></g></g>
""")

# 23. Playground
SCENES["23-playground"] = ("খেলার মাঠ", f"""
<rect width="1280" height="720" fill="#BFE3F5"/>{sun()}{cloud(260,100)}{cloud(720,76,.8)}
<path d="M0 400 Q420 364 1280 404 L1280 720 L0 720Z" fill="#7FBF5A"/>
<path d="M0 500 Q640 462 1280 504 L1280 720 L0 720Z" fill="#93CE6B"/>
<ellipse cx="640" cy="600" rx="150" ry="44" fill="none" stroke="#fff" stroke-width="9"/>
<path d="M640 470 V720" stroke="#fff" stroke-width="9"/>
<g><path d="M120 560 V380 M420 560 V380 M120 380 h300" fill="none" stroke="#fff" stroke-width="14"/>
<path d="M150 560 V410 M210 560 V410 M270 560 V410 M330 560 V410 M390 560 V410 M120 440 h300 M120 500 h300" stroke="#DCE9F5" stroke-width="5"/></g>
<g><path d="M860 560 V380 M1160 560 V380 M860 380 h300" fill="none" stroke="#fff" stroke-width="14"/>
<path d="M890 560 V410 M950 560 V410 M1010 560 V410 M1070 560 V410 M1130 560 V410 M860 440 h300 M860 500 h300" stroke="#DCE9F5" stroke-width="5"/></g>
{tree(90,470,.8)}{tree(1190,470,.8)}
<g><circle cx="640" cy="664" r="34" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M640 638 l16 18-8 22 h-16 l-8-22Z" fill="#222"/>
<path d="M612 646 l12 10 M668 646 l-12 10 M624 690 l8-12 M656 690 l-8-12" stroke="{O}" stroke-width="4"/></g>
""")

# 24. Rainy road
SCENES["24-rainy-road"] = ("বর্ষার রাস্তা", f"""
<rect width="1280" height="720" fill="#A9BFD2"/>
<g fill="#7E93A8"><ellipse cx="260" cy="120" rx="190" ry="62"/><ellipse cx="640" cy="92" rx="220" ry="68"/><ellipse cx="1020" cy="122" rx="190" ry="62"/></g>
<g fill="#93A9BE"><ellipse cx="420" cy="150" rx="150" ry="48"/><ellipse cx="860" cy="152" rx="150" ry="48"/></g>
<path d="M0 510 h1280 v210 H0Z" fill="#6E7B89"/>
<path d="M380 720 L560 510 h160 L900 720Z" fill="#5D6D7E"/>
<ellipse cx="300" cy="640" rx="150" ry="30" fill="#8FC3E8"/><ellipse cx="980" cy="620" rx="170" ry="32" fill="#8FC3E8"/>
<ellipse cx="640" cy="684" rx="120" ry="24" fill="#8FC3E8"/>
<g stroke="#DFF3FA" stroke-width="6" stroke-linecap="round">
<path d="M140 220 l-22 54 M300 240 l-22 54 M460 220 l-22 54 M620 240 l-22 54 M780 220 l-22 54 M940 240 l-22 54 M1100 220 l-22 54"/>
<path d="M220 330 l-22 54 M380 350 l-22 54 M540 330 l-22 54 M700 350 l-22 54 M860 330 l-22 54 M1020 350 l-22 54 M1180 330 l-22 54"/></g>
<g><rect x="60" y="330" width="300" height="190" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<path d="M40 330 L210 258 L380 330Z" fill="#8E5A3B" stroke="{O}" stroke-width="4"/>
<rect x="176" y="410" width="68" height="110" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<rect x="96" y="386" width="52" height="60" fill="#F6C945" stroke="{O}" stroke-width="4"/></g>
{tree(1120,540,.9)}
<g><path d="M520 470 Q640 380 760 470 Q700 438 640 470 Q580 438 520 470Z" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<path d="M640 470 v90" stroke="#7A4A2B" stroke-width="9" stroke-linecap="round"/></g>
""")


# 25. Village haat
SCENES["25-haat"] = ("গ্রামের হাট", f"""
<rect width="1280" height="720" fill="#BFE3F5"/>{sun(120,100)}{cloud(560,90,.9)}{cloud(1000,130,.7)}
<path d="M0 500 h1280 v220 H0Z" fill="#D9C6A5"/>
<g><path d="M70 500 L70 360 L230 300 L390 360 L390 500Z" fill="#F6E3B4" stroke="{O}" stroke-width="4"/>
<path d="M50 364 L230 292 L410 364 L366 364 L230 316 L94 364Z" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<rect x="110" y="420" width="240" height="80" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="458" r="24" fill="#E5484D"/><circle cx="220" cy="458" r="24" fill="#F2A93B"/><circle cx="280" cy="458" r="24" fill="#2E8B6E"/><circle cx="332" cy="458" r="20" fill="#8E44AD"/></g>
<g><path d="M890 500 L890 360 L1050 300 L1210 360 L1210 500Z" fill="#DCEFEA" stroke="{O}" stroke-width="4"/>
<path d="M870 364 L1050 292 L1230 364 L1186 364 L1050 316 L914 364Z" fill="#0F766E" stroke="{O}" stroke-width="4"/>
<rect x="930" y="420" width="240" height="80" fill="#5E3A20" stroke="{O}" stroke-width="4"/>
<circle cx="980" cy="458" r="24" fill="#F6C945"/><circle cx="1040" cy="458" r="24" fill="#C65D7B"/><circle cx="1100" cy="458" r="24" fill="#7FB3D5"/></g>
<g><path d="M640 250 L500 400 h280Z" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<path d="M640 250 L570 400 M640 250 L640 400 M640 250 L710 400" stroke="#D98E22" stroke-width="7"/>
<path d="M640 400 v120" stroke="#7A4A2B" stroke-width="10"/>
<rect x="520" y="470" width="240" height="56" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<circle cx="580" cy="448" r="22" fill="#2E8B6E"/><circle cx="640" cy="440" r="24" fill="#E5484D"/><circle cx="700" cy="448" r="22" fill="#F6C945"/></g>
{tree(460,520,.65)}{tree(820,520,.65)}
""")

# 26. School building
SCENES["26-school-building"] = ("স্কুল ভবন", f"""
<rect width="1280" height="720" fill="#BFE3F5"/>{sun()}{cloud(260,100)}{cloud(720,76,.8)}
<path d="M0 540 h1280 v180 H0Z" fill="#8FC97A"/>
<path d="M520 720 L600 540 h80 L760 720Z" fill="#E4C08A"/>
<g><rect x="240" y="240" width="800" height="300" fill="#FDF0DC" stroke="{O}" stroke-width="4"/>
<rect x="240" y="240" width="800" height="64" fill="#C0392B"/>
<text x="640" y="286" text-anchor="middle" font-family="Anek Bangla, sans-serif" font-size="42" font-weight="bold" fill="#fff">সরকারি প্রাথমিক বিদ্যালয়</text>
<path d="M210 240 L640 150 L1070 240Z" fill="#8E5A3B" stroke="{O}" stroke-width="4"/>
<g fill="#BFE3F5" stroke="{O}" stroke-width="4">
<rect x="300" y="344" width="92" height="104" rx="8"/><rect x="440" y="344" width="92" height="104" rx="8"/>
<rect x="748" y="344" width="92" height="104" rx="8"/><rect x="888" y="344" width="92" height="104" rx="8"/></g>
<rect x="592" y="384" width="96" height="156" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<circle cx="672" cy="466" r="6" fill="#F2A93B"/>
<path d="M300 396 h92 M440 396 h92 M748 396 h92 M888 396 h92" stroke="{O}" stroke-width="3"/></g>
<g><path d="M150 540 V250" stroke="#8A5A2B" stroke-width="9"/>
<path d="M150 256 h170 v104 H150Z" fill="#006A4E" stroke="{O}" stroke-width="4"/><circle cx="226" cy="308" r="30" fill="#F42A41"/></g>
{tree(1130,560,.9)}
<circle cx="180" cy="640" r="10" fill="#F26D8D"/><circle cx="226" cy="660" r="10" fill="#F2A93B"/><circle cx="1060" cy="650" r="10" fill="#F26D8D"/>
""")

# 27. Police station
SCENES["27-police-station"] = ("থানা", f"""
<rect width="1280" height="720" fill="#DCE9F5"/>{cloud(260,90,.9)}{cloud(980,80,.8)}
<path d="M0 540 h1280 v180 H0Z" fill="#9AA7B4"/>
<g><rect x="290" y="230" width="700" height="310" fill="#EAF2F8" stroke="{O}" stroke-width="4"/>
<rect x="290" y="230" width="700" height="70" fill="#16365E"/>
<text x="640" y="278" text-anchor="middle" font-family="Anek Bangla, sans-serif" font-size="44" font-weight="bold" fill="#fff">থানা</text>
<path d="M260 230 L640 140 L1020 230Z" fill="#34495E" stroke="{O}" stroke-width="4"/>
<g fill="#BFE3F5" stroke="{O}" stroke-width="4">
<rect x="350" y="344" width="96" height="110" rx="8"/><rect x="834" y="344" width="96" height="110" rx="8"/></g>
<path d="M398 344 v110 M350 399 h96 M882 344 v110 M834 399 h96" stroke="{O}" stroke-width="3"/>
<rect x="586" y="374" width="108" height="166" fill="#16365E" stroke="{O}" stroke-width="4"/>
<circle cx="676" cy="460" r="6" fill="#F2A93B"/>
<circle cx="640" cy="336" r="24" fill="#F2A93B" stroke="{O}" stroke-width="3"/>
<path d="M640 320 l5 11 12 1-9 8 3 12-11-7-11 7 3-12-9-8 12-1Z" fill="#16365E"/></g>
<g><path d="M160 540 V260" stroke="#8A5A2B" stroke-width="9"/>
<path d="M160 266 h160 v98 H160Z" fill="#006A4E" stroke="{O}" stroke-width="4"/><circle cx="232" cy="315" r="28" fill="#F42A41"/></g>
<g><rect x="1020" y="470" width="190" height="70" rx="18" fill="#16365E" stroke="{O}" stroke-width="4"/>
<path d="M1052 470 Q1076 424 1124 424 Q1168 424 1186 470Z" fill="#1B4F8A" stroke="{O}" stroke-width="4"/>
<rect x="1096" y="404" width="40" height="22" rx="8" fill="#E5484D" stroke="{O}" stroke-width="3"/>
<circle cx="1066" cy="544" r="24" fill="#222"/><circle cx="1164" cy="544" r="24" fill="#222"/></g>
""")

# 28. Wedding hall
SCENES["28-wedding-hall"] = ("বিয়ের হল", f"""
<rect width="1280" height="720" fill="#FDF0F4"/>
<path d="M0 560 h1280 v160 H0Z" fill="#E8B7C8"/>
<path d="M440 720 L560 560 h160 L840 720Z" fill="#C0392B"/>
<g><rect x="340" y="150" width="600" height="330" rx="18" fill="#FFF7EA" stroke="{O}" stroke-width="4"/>
<path d="M340 220 Q640 130 940 220 L940 150 L340 150Z" fill="#C65D7B"/>
<g fill="#F6C945"><circle cx="430" cy="196" r="10"/><circle cx="540" cy="176" r="10"/><circle cx="640" cy="168" r="10"/><circle cx="740" cy="176" r="10"/><circle cx="850" cy="196" r="10"/></g>
<path d="M640 250 c-22-30-72-10-54 26 l54 46 54-46 c18-36-32-56-54-26Z" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<g><rect x="452" y="368" width="150" height="112" rx="22" fill="#8E2F3C" stroke="{O}" stroke-width="4"/>
<rect x="678" y="368" width="150" height="112" rx="22" fill="#8E2F3C" stroke="{O}" stroke-width="4"/>
<rect x="476" y="392" width="102" height="64" rx="16" fill="#A84A66"/><rect x="702" y="392" width="102" height="64" rx="16" fill="#A84A66"/></g></g>
<g><path d="M120 560 V300 M1160 560 V300" stroke="#8A5A2B" stroke-width="10"/>
<circle cx="120" cy="262" r="44" fill="#F26D8D" stroke="{O}" stroke-width="4"/><circle cx="170" cy="300" r="34" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<circle cx="1160" cy="262" r="44" fill="#F2A93B" stroke="{O}" stroke-width="4"/><circle cx="1110" cy="300" r="34" fill="#F26D8D" stroke="{O}" stroke-width="4"/></g>
<g fill="#F26D8D"><circle cx="240" cy="140" r="9"/><circle cx="360" cy="100" r="9"/><circle cx="920" cy="100" r="9"/><circle cx="1040" cy="140" r="9"/></g>
""")

# 29. Foggy winter morning
SCENES["29-winter-morning"] = ("শীতের সকাল", f"""
<rect width="1280" height="720" fill="#E3EBF2"/>
<circle cx="640" cy="300" r="110" fill="#F6C945" opacity=".45"/>
<circle cx="640" cy="300" r="70" fill="#F2D492" opacity=".7"/>
<path d="M0 470 Q420 430 1280 474 L1280 720 L0 720Z" fill="#B9CDB4"/>
<path d="M520 720 Q580 590 616 500 L664 500 Q700 590 760 720Z" fill="#D9C6A5"/>
<g opacity=".55" fill="#fff"><ellipse cx="300" cy="430" rx="340" ry="52"/><ellipse cx="980" cy="450" rx="360" ry="56"/>
<ellipse cx="640" cy="540" rx="520" ry="60"/><ellipse cx="240" cy="620" rx="380" ry="54"/><ellipse cx="1040" cy="630" rx="380" ry="54"/></g>
<g opacity=".8">{tree(150,520,.95)}{tree(1130,520,.9)}</g>
<g><path d="M880 470 L970 420 L1060 470 L1032 470 L970 440 L908 470Z" fill="#8E5A3B" stroke="{O}" stroke-width="4" opacity=".85"/>
<rect x="906" y="470" width="128" height="72" fill="#F6E3B4" stroke="{O}" stroke-width="4" opacity=".85"/>
<rect x="948" y="494" width="44" height="48" fill="#7A4A2B" opacity=".85"/></g>
<g><circle cx="330" cy="560" r="30" fill="#F2994A" opacity=".8"/><path d="M330 560 q-14-34 0-58 q14 24 0 58Z" fill="#E5484D" opacity=".8"/>
<path d="M296 592 h68 M306 606 h48" stroke="#7A4A2B" stroke-width="9" stroke-linecap="round"/></g>
""")

# 30. Rooftop night
SCENES["30-rooftop-night"] = ("ছাদের ওপর রাত", f"""
<rect width="1280" height="720" fill="#16233F"/>
<g fill="#fff"><circle cx="140" cy="110" r="5"/><circle cx="320" cy="70" r="4"/><circle cx="520" cy="130" r="5"/>
<circle cx="760" cy="80" r="4"/><circle cx="960" cy="140" r="5"/><circle cx="1140" cy="90" r="4"/><circle cx="640" cy="180" r="4"/></g>
<path d="M1050 90 a72 72 0 1 0 48 128 a56 56 0 1 1-48-128Z" fill="#F6E3B4"/>
<g fill="#0F1A30"><rect x="0" y="330" width="220" height="230"/><rect x="250" y="380" width="180" height="180"/>
<rect x="880" y="360" width="190" height="200"/><rect x="1090" y="310" width="190" height="250"/></g>
<g fill="#F6C945"><rect x="44" y="380" width="30" height="30"/><rect x="110" y="440" width="30" height="30"/><rect x="292" y="420" width="28" height="28"/>
<rect x="930" y="410" width="28" height="28"/><rect x="1140" y="370" width="30" height="30"/><rect x="1200" y="450" width="30" height="30"/></g>
<path d="M0 560 h1280 v160 H0Z" fill="#2B3A5E"/>
<rect x="0" y="520" width="1280" height="44" fill="#34495E" stroke="{O}" stroke-width="4"/>
<path d="M80 520 v44 M240 520 v44 M400 520 v44 M560 520 v44 M720 520 v44 M880 520 v44 M1040 520 v44 M1200 520 v44" stroke="#2B3A5E" stroke-width="8"/>
<g><path d="M120 300 Q640 420 1160 300" fill="none" stroke="#F2A93B" stroke-width="4"/>
<g><circle cx="300" cy="344" r="13" fill="#F6C945"/><circle cx="480" cy="372" r="13" fill="#F26D8D"/><circle cx="640" cy="380" r="13" fill="#35E08A"/>
<circle cx="800" cy="372" r="13" fill="#F6C945"/><circle cx="980" cy="344" r="13" fill="#F26D8D"/></g></g>
<g><rect x="150" y="440" width="90" height="82" rx="10" fill="#5D6D7E" stroke="{O}" stroke-width="4"/>
<path d="M168 440 q27-40 54 0" fill="none" stroke="#2E8B6E" stroke-width="11" stroke-linecap="round"/></g>
<g><rect x="1040" y="440" width="90" height="82" rx="10" fill="#5D6D7E" stroke="{O}" stroke-width="4"/>
<path d="M1058 440 q27-40 54 0" fill="none" stroke="#2E8B6E" stroke-width="11" stroke-linecap="round"/></g>
""")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cards = []
    for slug, (name, inner) in SCENES.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" '
               f'viewBox="0 0 1280 720">{inner}</svg>\n')
        (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")
        cards.append(f'<div class="card">{svg}<div class="name">{name}</div>'
                     f'<div class="file">{slug}.svg · 1920×1080</div></div>')
    preview = f"""<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8">
<title>2D Backgrounds 16:9</title><style>
body{{font-family:"Anek Bangla",system-ui,sans-serif;background:#FFF7EA;margin:0;padding:16px;color:#1E2A3A}}
h1{{font-size:22px}} .grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}}
.card{{background:#fff;border:1px solid #F0DFC2;border-radius:14px;padding:8px;text-align:center}}
.card svg{{width:100%;height:auto;border-radius:10px;display:block}}
.name{{font-weight:700;margin-top:8px}} .file{{font-size:12px;color:#5B6B7D}}
@media(max-width:640px){{.grid{{grid-template-columns:1fr}}}}
</style></head><body><h1>১২টা 2D ব্যাকগ্রাউন্ড — YouTube 16:9 (1920×1080)</h1>
<div class="grid">{''.join(cards)}</div></body></html>"""
    (OUT / "preview.html").write_text(preview, encoding="utf-8")
    readme = "# 2D Backgrounds — YouTube 16:9\n\n" + "\n".join(
        f"- `{slug}.svg` — {name} (1920×1080, viewBox 1280×720)"
        for slug, (name, _) in SCENES.items()) + (
        "\n\nFlat SVG, #222 outline, same style as the 30-character cast. "
        "Lower centre kept clear for characters. Regenerate with "
        "`../generate-backgrounds.py`. Preview: `preview.html`.\n")
    (OUT / "README.md").write_text(readme, encoding="utf-8")
    print(f"{len(SCENES)} backgrounds -> {OUT}")

if __name__ == "__main__":
    main()
