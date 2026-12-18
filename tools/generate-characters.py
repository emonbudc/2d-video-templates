#!/usr/bin/env python3
"""2D story-video cast: 48 characters as transparent SVG files.
Sized for YouTube 16:9 (1920x1080) scenes: place at ~480-540px tall
(adults), ~360px children, ~280px toddler; feet on the scene floor line.
Regenerate: python3 generate-characters.py
Output: characters/*.svg, characters/expressions/rafik-*.svg,
        characters/preview.html + preview-fragment.html, README.md
Style: flat shapes, #222 outline, round head — matches backgrounds/.
"""
import pathlib

OUT = pathlib.Path(__file__).parent.parent / "characters"
O = "#222"
SK = "#E8B088"

# slug, Bangla name, role, config
CAST = [
 ("01-rafik","রফিক","প্রধান ক্যারেক্টার",dict(body="panjabi",c="#16365E",accent="#F2A93B",hair="side",beard="small")),
 ("02-nusrat","নুসরাত","স্ত্রী",dict(body="dress",c="#C65D7B",hijab="#0F766E",female=1)),
 ("03-ma","মা","মা",dict(body="dress",c="#E9E2D0",hijab="#FFFFFF",female=1,glasses=1,prop="tasbih",skin="#EFC39E")),
 ("04-baba","বাবা","বাবা",dict(body="panjabi",c="#EFE3C8",hair="cap",beard="white",glasses=1,prop="cane")),
 ("05-arif","আরিফ","ছেলে",dict(body="child",c="#F2A93B",hair="spiky")),
 ("06-sakib","সাকিব","বন্ধু",dict(body="shirt",c="#2E8B6E",pant="#33506E",hair="curly",glasses=1,prop="tea")),
 ("07-kamal-dokandar","কামাল","দোকানদার",dict(body="shirt",c="#E07B39",pant="#4A4A4A",hair="capred",mustache=1,prop="calculator",apron="#2F5D50")),
 ("08-secretary","সচিব সাহেব","ইউপি সচিব",dict(body="shirt",c="#DCE9F5",pant="#2B3A4A",hair="side",glasses=1,mustache=1,prop="file",tie="#8E2F3C")),
 ("09-teacher","স্যার","শিক্ষক",dict(body="shirt",c="#F5EFE0",pant="#5B4A3A",hair="grey",glasses=1,prop="book",vest="#7A5C3E",skin="#D99E6E")),
 ("10-doctor","ডাক্তার আপা","ডাক্তার",dict(body="coat",c="#FFFFFF",hijab="#7FB3D5",female=1,prop="stethoscope")),
 ("11-farmer","কৃষক চাচা","কৃষক",dict(body="lungi",c="#A8C686",lungi="#3E7CB1",hair="gamcha",beard="grey",prop="basket",skin="#C98A5A")),
 ("12-mim","মিম","স্কুলছাত্রী",dict(body="school",c="#FFFFFF",hair="braids",female=1)),
 ("13-chairman","চেয়ারম্যান সাহেব","চেয়ারম্যান",dict(body="panjabi",c="#FFFFFF",hair="side",glasses=1,mustache=1,vest="#1E2A3A",wave=1)),
 ("14-hujur","হুজুর","ইমাম",dict(body="panjabi",c="#F7F3E8",accent="#0F766E",hair="cap",beard="small",prop="book2")),
 ("15-gram-police","গ্রাম পুলিশ","গ্রাম পুলিশ",dict(body="shirt",c="#3E6B4F",pant="#2E4A3A",hair="policecap",mustache=1,prop="stick",skin="#D99E6E")),
 ("16-rickshaw","রিকশাচালক","রিকশাচালক",dict(body="lungi",c="#5DB9E8",lungi="#7A4A8C",hair="gamcha",skin="#B97A4E")),
 ("17-khala","খালা","প্রতিবেশী",dict(body="sari",c="#8E44AD",hair="bun",female=1,prop="bowl")),
 ("18-dadi","দাদি","দাদি",dict(body="dress",c="#DCE9F5",hijab="#F2F2F2",female=1,glasses=1,prop="cane",skin="#EFC39E")),
 ("19-tania","তানিয়া","কলেজ ছাত্রী",dict(body="dress",c="#F2A93B",hijab="#F6E3B4",female=1,prop="book",backpack="#E5484D")),
 ("20-riyad","রিয়াদ","উদ্যোক্তা",dict(body="shirt",c="#1B4F8A",pant="#2B3A4A",hair="side",beard="small",prop="laptop")),
 ("21-bank-officer","ব্যাংক অফিসার","ব্যাংক কর্মকর্তা",dict(body="dress",c="#34495E",hijab="#5D6D7E",female=1,prop="money")),
 ("22-journalist","সাংবাদিক","রিপোর্টার",dict(body="shirt",c="#C0392B",pant="#4A4A4A",hair="capblue",prop="mic",skin="#D99E6E")),
 ("23-mechanic","মেকানিক","মেকানিক",dict(body="shirt",c="#E67E22",pant="#33506E",hair="capgreen",mustache=1,prop="wrench",skin="#C98A5A")),
 ("24-boatman","মাঝি চাচা","মাঝি",dict(body="lungi",c="#16A085",lungi="#B03A2E",hair="straw",beard="grey",prop="oar",skin="#A96B3F")),
 ("25-nurse","নার্স আপা","নার্স",dict(body="dress",c="#A9CCE3",hijab="#FFFFFF",female=1,prop="clipboard",cross=1)),
 ("26-rider","রাইডার","ডেলিভারি রাইডার",dict(body="shirt",c="#E5484D",pant="#2B3A4A",hair="helmet",prop="parcel")),
 ("27-driver","বাস চালক","চালক",dict(body="shirt",c="#5D6D7E",pant="#4A4A4A",hair="capnavy",mustache=1,prop="steering",skin="#D99E6E")),
 ("28-tailor","দর্জি খালা","দর্জি",dict(body="dress",c="#16A085",hijab="#F2A93B",female=1,glasses=1,prop="scissors")),
 ("29-expat","প্রবাসী ভাই","প্রবাসী",dict(body="shirt",c="#7FB3D5",pant="#33506E",hair="side",beard="small",sunglasses=1,prop="suitcase")),
 ("30-babu","বাবু","শিশু",dict(body="toddler",c="#F6C6D4",hair="tuft",female=1)),
 ("31-postman","পোস্টম্যান","ডাকপিয়ন",dict(body="shirt",c="#C9A86A",pant="#5B4A3A",hair="capgreen",mustache=1,prop="parcel")),
 ("32-hawker","ফেরিওয়ালা","ফেরিওয়ালা",dict(body="lungi",c="#F2A93B",lungi="#2E8B6E",hair="gamcha",prop="basket",skin="#C98A5A")),
 ("33-dada","দাদা","দাদা",dict(body="panjabi",c="#DCE9F5",accent="#5D6D7E",hair="cap",beard="white",glasses=1,prop="cane",skin="#EFC39E")),
 ("34-bon","বোন","বোন",dict(body="dress",c="#2E8B6E",hijab="#F6C6D4",female=1,prop="book")),
 ("35-traffic-police","ট্রাফিক পুলিশ","ট্রাফিক পুলিশ",dict(body="shirt",c="#FFFFFF",pant="#16365E",hair="capblue",mustache=1,prop="stick",skin="#D99E6E")),
 ("36-woman-entrepreneur","মহিলা উদ্যোক্তা","উদ্যোক্তা",dict(body="dress",c="#16365E",hijab="#8E2F3C",female=1,prop="laptop")),
 ("37-butcher","কসাই","কসাই",dict(body="shirt",c="#E8EDF2",pant="#4A4A4A",hair="capred",mustache=1,apron="#8E2F3C",skin="#D99E6E")),
 ("38-fisherman","জেলে","জেলে",dict(body="lungi",c="#7FB3D5",lungi="#8E44AD",hair="gamcha",beard="small",prop="basket",skin="#A96B3F")),
 ("39-electrician","ইলেকট্রিশিয়ান","ইলেকট্রিশিয়ান",dict(body="shirt",c="#2F6FBE",pant="#2B3A4A",hair="capgreen",prop="wrench")),
 ("40-barber","নাপিত","নাপিত",dict(body="shirt",c="#FFFFFF",pant="#33506E",hair="side",mustache=1,prop="scissors",skin="#D99E6E")),
 ("41-housewife","গৃহিণী","গৃহিণী",dict(body="sari",c="#0F766E",hair="bun",female=1,prop="bowl")),
 ("42-schoolboy","স্কুলছাত্র","স্কুলছাত্র",dict(body="child",c="#FFFFFF",hair="side")),
 ("43-madrasa-student","মাদ্রাসার ছাত্র","মাদ্রাসার ছাত্র",dict(body="child",c="#F7F3E8",hair="cap")),
 ("44-woman-farmer","কৃষাণী","কৃষাণী",dict(body="sari",c="#E07B39",hair="bun",female=1,prop="basket",skin="#D99E6E")),
 ("45-police-officer","পুলিশ অফিসার","পুলিশ অফিসার",dict(body="shirt",c="#16365E",pant="#2B3A4A",hair="capnavy",sunglasses=1,prop="stick")),
 ("46-lawyer","উকিল","উকিল",dict(body="shirt",c="#FFFFFF",pant="#222222",hair="grey",glasses=1,vest="#222222",tie="#222222",prop="book")),
 ("47-engineer","ইঞ্জিনিয়ার","ইঞ্জিনিয়ার",dict(body="shirt",c="#F6C945",pant="#33506E",hair="helmet",prop="laptop")),
 ("48-photographer","ফটোগ্রাফার","ফটোগ্রাফার",dict(body="shirt",c="#8E44AD",pant="#4A4A4A",hair="capblue",prop="camera",skin="#D99E6E")),
]

def arm(x, r, c, skin):
    return (f'<g transform="rotate({r} {x} 138)"><rect x="{x-9}" y="138" width="18" height="58" rx="9" '
            f'fill="{c}" stroke="{O}" stroke-width="2.5"/><circle cx="{x}" cy="200" r="9" fill="{skin}" stroke="{O}" stroke-width="2.5"/></g>')

def legs(pant="#fff", shoe="#7A4A2B"):
    return (f'<rect x="56" y="218" width="20" height="42" rx="6" fill="{pant}" stroke="{O}" stroke-width="2.5"/>'
            f'<rect x="84" y="218" width="20" height="42" rx="6" fill="{pant}" stroke="{O}" stroke-width="2.5"/>'
            f'<path d="M48 262 h30 v8 h-34 q-4-8 4-8Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>'
            f'<path d="M82 262 h30 q8 0 4 8 h-34Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/>')

def shoes(color="#7A3B4F"):
    return (f'<path d="M52 262 h24 v8 h-28 q-3-8 4-8Z M84 262 h24 q7 0 4 8 h-28Z" fill="{color}" stroke="{O}" stroke-width="2.5"/>')

def face(cfg, expr="happy"):
    female = cfg.get("female")
    brows = {
        "happy": "M52 62 Q62 56 72 62 M88 62 Q98 56 108 62",
        "sad": "M52 58 Q62 64 72 60 M108 58 Q98 64 88 60",
        "angry": "M52 56 L72 64 M108 56 L88 64",
        "surprised": "M52 56 Q62 50 72 56 M88 56 Q98 50 108 56",
        "think": "M52 60 Q62 55 72 60 M88 57 Q98 52 108 57",
        "love": "M52 62 Q62 56 72 62 M88 62 Q98 56 108 62",
    }[expr]
    if cfg.get("sunglasses"):
        eyes = (f'<path d="M44 70 h30 v16 q-15 8-30 0Z M86 70 h30 v16 q-15 8-30 0Z" fill="#222" stroke="{O}" stroke-width="2.5"/>'
                '<path d="M74 74 h12 M44 72 L36 66 M116 72 L124 66" stroke="#222" stroke-width="4"/>')
    elif cfg.get("glasses"):
        eyes = (f'<circle cx="62" cy="76" r="12" fill="none" stroke="{O}" stroke-width="2.5"/>'
                f'<circle cx="98" cy="76" r="12" fill="none" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M74 76 h12" stroke="{O}" stroke-width="2.5"/>'
                f'<circle cx="62" cy="77" r="3.2" fill="{O}"/><circle cx="98" cy="77" r="3.2" fill="{O}"/>')
    elif expr in ("happy", "love"):
        eyes = f'<path d="M54 76 Q62 68 70 76 M90 76 Q98 68 106 76" fill="none" stroke="{O}" stroke-width="3.5" stroke-linecap="round"/>'
    elif expr == "surprised":
        eyes = (f'<circle cx="62" cy="74" r="6" fill="#fff" stroke="{O}" stroke-width="2.5"/>'
                f'<circle cx="98" cy="74" r="6" fill="#fff" stroke="{O}" stroke-width="2.5"/>'
                f'<circle cx="62" cy="75" r="2.6" fill="{O}"/><circle cx="98" cy="75" r="2.6" fill="{O}"/>')
    else:
        eyes = f'<circle cx="62" cy="74" r="3.6" fill="{O}"/><circle cx="98" cy="74" r="3.6" fill="{O}"/>'
    mouth = {
        "happy": f'<path d="M68 94 Q80 106 92 94 Q80 100 68 94Z" fill="#7A3B2E" stroke="{O}" stroke-width="2.5"/>',
        "sad": f'<path d="M70 100 Q80 92 90 100" fill="none" stroke="{O}" stroke-width="3" stroke-linecap="round"/>',
        "angry": f'<path d="M70 98 L90 98" stroke="{O}" stroke-width="3.5" stroke-linecap="round"/>',
        "surprised": f'<ellipse cx="80" cy="97" rx="6" ry="8" fill="#7A3B2E" stroke="{O}" stroke-width="2.5"/>',
        "think": f'<path d="M72 98 Q82 95 90 98" fill="none" stroke="{O}" stroke-width="3" stroke-linecap="round"/>',
        "love": f'<path d="M68 93 Q80 105 92 93" fill="none" stroke="{O}" stroke-width="3" stroke-linecap="round"/>',
    }[expr]
    extra = ""
    if expr == "sad":
        extra = f'<path d="M50 84 Q44 96 50 100 Q56 96 50 84Z" fill="#5DB9E8" stroke="{O}" stroke-width="1.8"/>'
    elif expr == "angry":
        extra = ('<circle cx="46" cy="88" r="7" fill="#F49B8A" opacity=".8"/><circle cx="114" cy="88" r="7" fill="#F49B8A" opacity=".8"/>'
                 '<path d="M118 44 l10 10 M128 44 l-10 10" stroke="#E5484D" stroke-width="4" stroke-linecap="round"/>')
    elif expr == "surprised":
        extra = f'<path d="M122 60 Q116 74 122 78 Q128 74 122 60Z" fill="#5DB9E8" stroke="{O}" stroke-width="1.8"/>'
    elif expr == "love":
        extra = (f'<path d="M42 52 c-6-8-20-2-14 8 l14 12 14-12 c6-10-8-16-14-8Z" fill="#F26D8D" stroke="{O}" stroke-width="2"/>'
                 f'<path d="M120 40 c-5-6-16-2-11 6 l11 10 11-10 c5-8-6-12-11-6Z" fill="#F26D8D" stroke="{O}" stroke-width="2"/>')
    elif expr == "think":
        extra = '<text x="118" y="52" font-size="30" font-weight="bold" fill="#F2A93B">?</text>'
    lashes = '<path d="M53 72 l-5-4 M107 72 l5-4" stroke="#222" stroke-width="2.5" stroke-linecap="round"/>' if female and not cfg.get("glasses") else ""
    return (f'<path d="{brows}" fill="none" stroke="{O}" stroke-width="3.5" stroke-linecap="round"/>{lashes}{eyes}'
            f'<path d="M80 78 Q84 86 79 89" fill="none" stroke="#C47F52" stroke-width="2.5" stroke-linecap="round"/>'
            '<circle cx="50" cy="90" r="6" fill="#F4A988" opacity=".65"/><circle cx="110" cy="90" r="6" fill="#F4A988" opacity=".65"/>'
            f'{mouth}{extra}')

def hair(cfg):
    h = cfg.get("hair", "side")
    if cfg.get("hijab"):
        c = cfg["hijab"]
        return (f'<path d="M30 78 Q26 18 80 16 Q134 18 130 78 Q132 126 116 140 L44 140 Q28 126 30 78Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
                f'<circle cx="80" cy="72" r="40" fill="{cfg.get("skin",SK)}" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M40 66 Q44 30 80 28 Q116 30 120 66 Q104 40 80 40 Q56 40 40 66Z" fill="{c}"/>')
    base = (f'<rect x="70" y="104" width="20" height="18" rx="6" fill="{cfg.get("skin",SK)}" stroke="{O}" stroke-width="2.5"/>'
            f'<circle cx="38" cy="76" r="9" fill="{cfg.get("skin",SK)}" stroke="{O}" stroke-width="2.5"/>'
            f'<circle cx="122" cy="76" r="9" fill="{cfg.get("skin",SK)}" stroke="{O}" stroke-width="2.5"/>'
            f'<circle cx="80" cy="72" r="44" fill="{cfg.get("skin",SK)}" stroke="{O}" stroke-width="2.5"/>')
    beard = ""
    if cfg.get("beard") == "small":
        beard = '<path d="M40 92 Q44 118 80 118 Q116 118 120 92 Q112 110 80 110 Q48 110 40 92Z" fill="#2B2B2B"/>'
    elif cfg.get("beard") in ("white", "grey"):
        col = "#F5F5F5" if cfg["beard"] == "white" else "#DDDDDD"
        beard = f'<path d="M38 84 Q40 132 80 138 Q120 132 122 84 Q112 112 80 112 Q48 112 38 84Z" fill="{col}" stroke="{O}" stroke-width="2.5"/>'
    styles = {
        "side": '<path d="M36 70 Q32 26 80 24 Q128 26 124 70 Q118 44 96 40 Q64 34 48 48 Q38 56 36 70Z" fill="#222"/>',
        "grey": '<path d="M38 66 Q40 30 80 28 Q120 30 122 66 Q108 44 80 44 Q52 44 38 66Z" fill="#555"/>',
        "curly": '<g fill="#222"><circle cx="48" cy="42" r="14"/><circle cx="68" cy="30" r="15"/><circle cx="90" cy="30" r="15"/><circle cx="110" cy="42" r="14"/><circle cx="80" cy="40" r="15"/></g>',
        "spiky": '<path d="M38 62 Q36 30 58 34 L52 22 L70 30 L74 16 L86 28 L100 18 L100 32 Q124 34 122 62 Q110 42 80 42 Q50 42 38 62Z" fill="#222"/>',
        "cap": f'<path d="M34 58 Q36 24 80 22 Q124 24 126 58 L34 58Z" fill="#FFFFFF" stroke="{O}" stroke-width="2.5"/><path d="M34 50 L126 50" stroke="#0F766E" stroke-width="5"/>',
        "gamcha": (f'<path d="M34 62 Q38 22 80 20 Q122 22 126 62 L34 62Z" fill="#E5484D" stroke="{O}" stroke-width="2.5"/>'
                   '<path d="M40 40 L120 40 M52 24 L52 60 M80 20 L80 60 M108 24 L108 60" stroke="#fff" stroke-width="4" opacity=".7"/>'
                   f'<path d="M118 54 Q138 66 132 92 L118 86Z" fill="#E5484D" stroke="{O}" stroke-width="2.5"/>'),
        "bun": (f'<circle cx="80" cy="26" r="16" fill="#222" stroke="{O}" stroke-width="2.5"/><circle cx="80" cy="26" r="6" fill="#E5484D"/>'
                '<path d="M36 72 Q32 28 80 26 Q128 28 124 72 Q116 44 92 42 Q58 40 44 54 Q38 62 36 72Z" fill="#222"/>'
                f'<circle cx="80" cy="58" r="4.5" fill="#E5484D" stroke="{O}" stroke-width="1.5"/>'),
        "braids": ('<path d="M34 84 Q30 24 80 22 Q130 24 126 84 L112 84 Q116 46 80 44 Q44 46 48 84Z" fill="#222"/>'
                   f'<g fill="#222" stroke="{O}" stroke-width="2"><circle cx="38" cy="96" r="10"/><circle cx="40" cy="114" r="9"/><circle cx="42" cy="130" r="8"/>'
                   '<circle cx="122" cy="96" r="10"/><circle cx="120" cy="114" r="9"/><circle cx="118" cy="130" r="8"/></g>'
                   f'<circle cx="42" cy="142" r="6" fill="#F26D8D" stroke="{O}" stroke-width="2"/><circle cx="118" cy="142" r="6" fill="#F26D8D" stroke="{O}" stroke-width="2"/>'),
        "straw": (f'<ellipse cx="80" cy="44" rx="56" ry="16" fill="#E9C46A" stroke="{O}" stroke-width="2.5"/>'
                  f'<path d="M48 44 Q52 16 80 14 Q108 16 112 44Z" fill="#F2D492" stroke="{O}" stroke-width="2.5"/>'),
        "helmet": (f'<path d="M32 76 Q30 20 80 18 Q130 20 128 76 L112 76 Q114 44 80 42 Q46 44 48 76Z" fill="#F2A93B" stroke="{O}" stroke-width="2.5"/>'
                   f'<path d="M48 52 Q80 40 112 52 L112 66 Q80 54 48 66Z" fill="#BFE3F5" opacity=".85" stroke="{O}" stroke-width="2"/>'
                   f'<path d="M32 76 h96 v8 h-96Z" fill="#D98E22" stroke="{O}" stroke-width="2"/>'),
        "tuft": ('<path d="M38 62 Q38 28 80 26 Q122 28 122 62 Q108 42 80 42 Q52 42 38 62Z" fill="#222"/>'
                 f'<circle cx="80" cy="24" r="11" fill="#222" stroke="{O}" stroke-width="2.5"/><circle cx="80" cy="24" r="5" fill="#F26D8D"/>'),
    }
    for key, col in [("capred","#C0392B"),("capblue","#1B4F8A"),("capgreen","#2E4A3A"),("capnavy","#2B3A4A"),("policecap","#2E4A3A")]:
        styles[key] = ('<path d="M36 68 Q34 28 80 26 Q126 28 124 68 Q116 42 92 40 Q58 38 44 52 Q38 58 36 68Z" fill="#222"/>'
                       f'<path d="M34 52 Q80 34 126 52 L126 42 Q80 20 34 42Z" fill="{col}" stroke="{O}" stroke-width="2.5"/>'
                       f'<path d="M96 44 Q132 40 140 54 Q118 60 98 54Z" fill="{col}" stroke="{O}" stroke-width="2.5"/>')
    if h == "policecap":
        styles[h] += f'<circle cx="80" cy="42" r="8" fill="#F2A93B" stroke="{O}" stroke-width="2"/>'
    mustache = '<path d="M62 92 Q80 85 98 92 Q92 101 80 100 Q68 101 62 92Z" fill="#333"/>' if cfg.get("mustache") else ""
    return base + beard + styles.get(h, styles["side"]) + mustache

def prop(cfg):
    p = cfg.get("prop")
    if not p:
        return ""
    props = {
        "tasbih": '<circle cx="132" cy="196" r="4" fill="#8A5A2B"/><circle cx="138" cy="208" r="4" fill="#8A5A2B"/><circle cx="132" cy="220" r="4" fill="#8A5A2B"/>',
        "cane": '<path d="M124 196 L132 268" stroke="#8A5A2B" stroke-width="6" stroke-linecap="round"/><path d="M118 196 Q124 184 134 190" fill="none" stroke="#8A5A2B" stroke-width="6" stroke-linecap="round"/>',
        "stick": '<path d="M128 150 L138 262" stroke="#8A5A2B" stroke-width="7" stroke-linecap="round"/>',
        "tea": f'<path d="M128 182 h24 l-3 24 h-18Z" fill="#fff" stroke="{O}" stroke-width="2.5"/><path d="M152 188 q12 4 0 14" fill="none" stroke="{O}" stroke-width="2.5"/><path d="M134 172 q4-6 0-12 M144 172 q4-6 0-12" fill="none" stroke="#B9C6D2" stroke-width="3" stroke-linecap="round"/>',
        "calculator": f'<rect x="122" y="168" width="30" height="40" rx="4" fill="#333" stroke="{O}" stroke-width="2.5"/><rect x="127" y="174" width="20" height="10" fill="#BFE3F5"/><circle cx="132" cy="193" r="2.5" fill="#fff"/><circle cx="140" cy="193" r="2.5" fill="#fff"/><circle cx="148" cy="193" r="2.5" fill="#fff"/>',
        "file": f'<g transform="rotate(-10 136 192)"><rect x="118" y="162" width="36" height="48" rx="3" fill="#F2A93B" stroke="{O}" stroke-width="2.5"/><rect x="118" y="162" width="36" height="10" fill="#D98E22"/><path d="M126 186 h20 M126 196 h20" stroke="#8A5A2B" stroke-width="3" stroke-linecap="round"/></g>',
        "book": f'<g transform="rotate(10 22 190)"><rect x="6" y="166" width="32" height="44" rx="3" fill="#0F766E" stroke="{O}" stroke-width="2.5"/><path d="M14 180 h16 M14 190 h16" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>',
        "book2": f'<g transform="rotate(-8 136 192)"><rect x="120" y="164" width="32" height="44" rx="3" fill="#0F766E" stroke="{O}" stroke-width="2.5"/><rect x="126" y="172" width="20" height="28" fill="none" stroke="#F2A93B" stroke-width="2.5"/><circle cx="136" cy="186" r="6" fill="none" stroke="#F2A93B" stroke-width="2.5"/></g>',
        "stethoscope": f'<path d="M62 128 Q62 168 84 172 Q104 174 104 150" fill="none" stroke="#333" stroke-width="4"/><circle cx="104" cy="142" r="8" fill="#C0CBD6" stroke="{O}" stroke-width="2.5"/><circle cx="62" cy="124" r="5" fill="#333"/>',
        "basket": f'<path d="M112 196 h44 l-6 34 h-32Z" fill="#C99A5B" stroke="{O}" stroke-width="2.5"/><path d="M114 208 h40 M117 220 h34" stroke="#8A5A2B" stroke-width="3"/><circle cx="126" cy="192" r="9" fill="#E5484D" stroke="{O}" stroke-width="2"/><circle cx="142" cy="190" r="9" fill="#F2A93B" stroke="{O}" stroke-width="2"/>',
        "bowl": f'<ellipse cx="24" cy="176" rx="20" ry="8" fill="#C0CBD6" stroke="{O}" stroke-width="2.5"/><path d="M8 176 Q24 196 40 176Z" fill="#9FB2C2" stroke="{O}" stroke-width="2.5"/><circle cx="18" cy="170" r="6" fill="#F6E3B4" stroke="{O}" stroke-width="2"/><circle cx="30" cy="169" r="6" fill="#F6E3B4" stroke="{O}" stroke-width="2"/>',
        "laptop": f'<rect x="38" y="178" width="84" height="54" rx="6" fill="#333" stroke="{O}" stroke-width="2.5"/><rect x="45" y="185" width="70" height="40" rx="3" fill="#BFE3F5"/><path d="M52 216 L68 200 L82 208 L100 190" fill="none" stroke="#2E8B6E" stroke-width="4" stroke-linecap="round"/><circle cx="100" cy="190" r="4" fill="#E5484D"/>',
        "money": f'<g transform="rotate(-8 136 192)"><rect x="118" y="168" width="36" height="24" rx="3" fill="#2E8B6E" stroke="{O}" stroke-width="2.5"/><circle cx="136" cy="180" r="7" fill="#F6E3B4" stroke="{O}" stroke-width="2"/></g>',
        "mic": f'<g transform="rotate(24 140 150)"><rect x="134" y="128" width="12" height="44" rx="5" fill="#333" stroke="{O}" stroke-width="2.5"/><circle cx="140" cy="118" r="16" fill="#222" stroke="{O}" stroke-width="2.5"/><rect x="124" y="140" width="32" height="20" rx="3" fill="#E5484D" stroke="{O}" stroke-width="2.5"/><circle cx="140" cy="150" r="5" fill="#fff"/></g>',
        "wrench": f'<g transform="rotate(30 142 138)"><path d="M136 104 a13 13 0 1 0 12 18 l-4 34 h-12 l-4-34 a13 13 0 0 0 8-18Z" fill="#C0CBD6" stroke="{O}" stroke-width="2.5"/></g>',
        "oar": f'<path d="M122 96 L142 262" stroke="#8A5A2B" stroke-width="7" stroke-linecap="round"/><path d="M142 262 l-14 12 h24Z" fill="#A9713F" stroke="{O}" stroke-width="2.5"/>',
        "clipboard": f'<g transform="rotate(8 22 192)"><rect x="4" y="168" width="36" height="46" rx="4" fill="#fff" stroke="{O}" stroke-width="2.5"/><rect x="14" y="162" width="16" height="10" rx="3" fill="#C0CBD6" stroke="{O}" stroke-width="2"/><path d="M12 186 h20 M12 196 h20 M12 206 h13" stroke="#9AB6D2" stroke-width="3.5" stroke-linecap="round"/></g>',
        "parcel": f'<g transform="rotate(-8 138 192)"><rect x="118" y="168" width="40" height="40" rx="4" fill="#D9A066" stroke="{O}" stroke-width="2.5"/><path d="M118 182 h40 M138 168 v40" stroke="#A9713F" stroke-width="4"/></g>',
        "steering": f'<circle cx="80" cy="196" r="34" fill="none" stroke="#222" stroke-width="9"/><circle cx="80" cy="196" r="9" fill="#C0CBD6" stroke="{O}" stroke-width="2.5"/><path d="M48 188 L72 194 M112 188 L88 194 M80 204 L80 228" stroke="#222" stroke-width="7" stroke-linecap="round"/>',
        "scissors": f'<g transform="rotate(-14 140 186)"><circle cx="132" cy="200" r="9" fill="none" stroke="{O}" stroke-width="3.5"/><circle cx="150" cy="200" r="9" fill="none" stroke="{O}" stroke-width="3.5"/><path d="M134 192 L152 158 M148 192 L130 158" stroke="#C0CBD6" stroke-width="5" stroke-linecap="round"/></g>',
        "camera": f'<rect x="104" y="168" width="56" height="40" rx="8" fill="#333" stroke="{O}" stroke-width="2.5"/><circle cx="132" cy="188" r="14" fill="#BFE3F5" stroke="{O}" stroke-width="3"/><circle cx="132" cy="188" r="7" fill="#16365E"/><rect x="118" y="158" width="28" height="12" rx="4" fill="#333" stroke="{O}" stroke-width="2"/><circle cx="150" cy="176" r="4" fill="#F6C945"/>',
        "suitcase": f'<path d="M124 196 L128 222" stroke="#333" stroke-width="6" stroke-linecap="round"/><rect x="106" y="222" width="46" height="48" rx="7" fill="#C0392B" stroke="{O}" stroke-width="2.5"/><path d="M118 222 v48 M140 222 v48" stroke="#922B21" stroke-width="5"/><rect x="120" y="210" width="18" height="14" rx="5" fill="none" stroke="#333" stroke-width="4"/><circle cx="116" cy="274" r="5" fill="#333"/><circle cx="144" cy="274" r="5" fill="#333"/>',
    }
    return props.get(p, "")

def body(cfg):
    c, skin = cfg["c"], cfg.get("skin", SK)
    kind = cfg["body"]
    raised = -40 if cfg.get("prop") not in (None, "cane", "stick", "oar", "suitcase", "steering", "laptop") else -14
    if cfg.get("prop") in ("book", "clipboard", "bowl"):
        arms = arm(42, -38, c, skin) + arm(118, 16, c, skin)
    elif cfg.get("wave"):
        arms = arm(42, 16, c, skin) + ('<g transform="rotate(155 118 138)"><rect x="109" y="138" width="18" height="58" rx="9" '
               f'fill="{c}" stroke="{O}" stroke-width="2.5"/><circle cx="118" cy="200" r="9" fill="{skin}" stroke="{O}" stroke-width="2.5"/></g>')
    elif cfg.get("prop") in ("steering", "laptop"):
        arms = arm(42, -44, c, skin) + arm(118, -44, c, skin)
    else:
        arms = arm(42, 16, c, skin) + arm(118, raised, c, skin)
    accent = cfg.get("accent", "#F2A93B")
    if kind == "panjabi":
        vest = ""
        if cfg.get("vest"):
            v = cfg["vest"]
            vest = (f'<path d="M50 118 L70 118 L70 234 L42 234 L44 140Z M110 118 L90 118 L90 234 L118 234 L116 140Z" fill="{v}" stroke="{O}" stroke-width="2.5"/>')
        return (legs() + arms +
                f'<path d="M44 132 Q44 118 62 116 L98 116 Q116 118 116 132 L120 226 Q120 234 112 234 L48 234 Q40 234 40 226Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M68 116 L80 134 L92 116 L86 112 L80 120 L74 112Z" fill="{accent}" stroke="{O}" stroke-width="2"/>'
                f'<circle cx="80" cy="150" r="3" fill="{accent}"/><circle cx="80" cy="166" r="3" fill="{accent}"/><circle cx="80" cy="182" r="3" fill="{accent}"/>' + vest)
    if kind in ("dress", "sari"):
        drape = ""
        if kind == "sari":
            drape = f'<path d="M46 130 L114 196 L124 262 L92 262 L38 164Z" fill="#6C3483"/><path d="M38 164 L92 262" stroke="#F2A93B" stroke-width="5"/>'
        cross = '<path d="M74 140 h12 v10 h10 v12 h-10 v10 h-12 v-10 h-10 v-12 h10Z" fill="#E5484D" stroke="#222" stroke-width="2"/>' if cfg.get("cross") else ""
        backpack = f'<rect x="24" y="124" width="22" height="60" rx="10" fill="{cfg["backpack"]}" stroke="{O}" stroke-width="2.5"/>' if cfg.get("backpack") else ""
        return (shoes() + backpack + arms +
                f'<path d="M46 130 Q46 116 64 114 L96 114 Q114 116 114 130 L124 262 L36 262Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M36 238 L124 238 L124 262 L36 262Z" fill="{accent}" opacity=".55"/>' + drape + cross)
    if kind == "coat":
        return (legs("#33506E", "#222") + arms +
                f'<path d="M44 130 Q44 116 62 114 L98 114 Q116 116 116 130 L122 238 L38 238Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
                '<path d="M62 114 L80 150 L98 114 L98 238 L62 238Z" fill="#BFE3F5"/>')
    if kind == "lungi":
        return (f'<rect x="56" y="240" width="18" height="26" rx="6" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
                f'<rect x="86" y="240" width="18" height="26" rx="6" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M48 264 h28 v7 h-32 q-3-7 4-7Z M84 264 h28 q7 0 4 7 h-32Z" fill="#8A5A2B" stroke="{O}" stroke-width="2.5"/>' + arms +
                f'<path d="M44 132 Q44 118 62 116 L98 116 Q116 118 116 132 L118 198 L42 198Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M42 198 L118 198 L114 246 L84 246 L80 224 L76 246 L46 246Z" fill="{cfg["lungi"]}" stroke="{O}" stroke-width="2.5"/>'
                '<path d="M46 214 L116 214 M48 230 L114 230" stroke="#F2A93B" stroke-width="4"/>')
    if kind == "child":
        return ('<g transform="translate(0,58) scale(.82) translate(18,0)">'
                f'<rect x="58" y="222" width="17" height="34" rx="6" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
                f'<rect x="86" y="222" width="17" height="34" rx="6" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M50 258 h28 v9 h-32 q-3-9 4-9Z M82 258 h28 q7 0 4 9 h-32Z" fill="#E5484D" stroke="{O}" stroke-width="2.5"/>' + arms +
                f'<path d="M48 196 L112 196 L108 230 L84 230 L80 212 L76 230 L52 230Z" fill="#2F6FBE" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M44 132 Q44 118 62 116 L98 116 Q116 118 116 132 L114 198 L46 198Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
                f'<circle cx="80" cy="158" r="14" fill="#fff" stroke="{O}" stroke-width="2.5"/>'
                '<path d="M80 148 l3 7 7 1 -5 5 1 7 -6-3 -6 3 1-7 -5-5 7-1Z" fill="#E5484D"/>')
    if kind == "school":
        return ('<g transform="translate(0,58) scale(.82) translate(18,0)">'
                f'<rect x="58" y="226" width="17" height="30" rx="6" fill="#fff" stroke="{O}" stroke-width="2.5"/>'
                f'<rect x="86" y="226" width="17" height="30" rx="6" fill="#fff" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M50 258 h28 v9 h-32 q-3-9 4-9Z M82 258 h28 q7 0 4 9 h-32Z" fill="#222" stroke="{O}" stroke-width="2.5"/>'
                f'<rect x="26" y="126" width="20" height="52" rx="9" fill="#F26D8D" stroke="{O}" stroke-width="2.5"/>'
                f'<rect x="114" y="126" width="20" height="52" rx="9" fill="#F26D8D" stroke="{O}" stroke-width="2.5"/>' + arms +
                f'<path d="M46 192 L114 192 L122 232 L38 232Z" fill="#16365E" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M44 132 Q44 118 62 116 L98 116 Q116 118 116 132 L114 194 L46 194Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
                f'<path d="M64 116 L80 134 L96 116 L88 112 L80 120 L72 112Z" fill="#16365E" stroke="{O}" stroke-width="2"/>'
                f'<path d="M74 126 h12 l-6 22Z" fill="#C0392B" stroke="{O}" stroke-width="2"/>')
    if kind == "toddler":
        return ('<g transform="translate(0,104) scale(.62) translate(48,0)">'
                f'<rect x="58" y="226" width="18" height="30" rx="7" fill="{skin}" stroke="{O}" stroke-width="3"/>'
                f'<rect x="86" y="226" width="18" height="30" rx="7" fill="{skin}" stroke="{O}" stroke-width="3"/>'
                f'<path d="M50 258 h28 v10 h-32 q-3-10 4-10Z M82 258 h28 q7 0 4 10 h-32Z" fill="#F26D8D" stroke="{O}" stroke-width="3"/>'
                + arm(42, -52, c, skin) + arm(118, -52, c, skin) +
                f'<path d="M46 188 L114 188 L126 234 L34 234Z" fill="#F26D8D" stroke="{O}" stroke-width="3"/>'
                f'<path d="M44 132 Q44 118 62 116 L98 116 Q116 118 116 132 L114 190 L46 190Z" fill="{c}" stroke="{O}" stroke-width="3"/>'
                f'<circle cx="80" cy="156" r="13" fill="#fff" stroke="{O}" stroke-width="3"/>'
                '<path d="M80 146 c-4-6-14-2-10 5 l10 9 10-9 c4-7-6-11-10-5Z" fill="#E5484D"/>')
    # shirt
    extra = ""
    if cfg.get("apron"):
        extra = (f'<path d="M54 140 L106 140 L110 222 L50 222Z" fill="{cfg["apron"]}" stroke="{O}" stroke-width="2.5"/>'
                 '<rect x="66" y="182" width="28" height="22" rx="3" fill="none" stroke="#F2A93B" stroke-width="2.5"/>')
    if cfg.get("vest"):
        v = cfg["vest"]
        extra = (f'<path d="M52 118 L72 118 L72 222 L44 222 L44 140Z M108 118 L88 118 L88 222 L116 222 L116 140Z" fill="{v}" stroke="{O}" stroke-width="2.5"/>')
    if cfg.get("tie"):
        extra += f'<path d="M76 130 h8 l3 44 h-14Z" fill="{cfg["tie"]}" stroke="{O}" stroke-width="2"/>'
    return (legs(cfg.get("pant", "#33506E"), "#222") + arms +
            f'<path d="M44 132 Q44 118 62 116 L98 116 Q116 118 116 132 L118 222 L42 222Z" fill="{c}" stroke="{O}" stroke-width="2.5"/>'
            f'<path d="M64 116 L80 138 L96 116 L80 128Z" fill="#fff" stroke="{O}" stroke-width="2"/>' + extra)

def character(cfg, expr="happy"):
    inner = body(cfg)
    closing = "</g>" if cfg["body"] in ("child", "school", "toddler") else ""
    return (f'<ellipse cx="80" cy="274" rx="46" ry="7" fill="#000" opacity=".12"/>'
            + inner + hair(cfg) + face(cfg, expr) + closing + prop(cfg))

def svg_file(inner):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="1140" '
            f'viewBox="0 0 160 285">{inner}</svg>\n')

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "expressions").mkdir(exist_ok=True)
    cards = []
    for slug, name, role, cfg in CAST:
        inner = character(cfg)
        (OUT / f"{slug}.svg").write_text(svg_file(inner), encoding="utf-8")
        cards.append(f'<div class="card"><svg viewBox="0 0 160 285">{inner}</svg>'
                     f'<div class="name">{name}</div><div class="file">{role} · {slug}.svg</div></div>')
    rafik = CAST[0][3]
    for expr in ["happy", "sad", "angry", "surprised", "think", "love"]:
        (OUT / "expressions" / f"rafik-{expr}.svg").write_text(
            svg_file(character(rafik, expr)), encoding="utf-8")
    # 16:9 sample frame: courtyard background + family at scene scale
    bg = (pathlib.Path(__file__).parent.parent / "backgrounds" / "01-gramer-uthan.svg").read_text(encoding="utf-8")
    bg_inner = bg.split(">", 1)[1].rsplit("</svg>", 1)[0]
    def place(cfg, x, h):
        w = h * 160 / 285
        return (f'<g transform="translate({x-w/2} {660-h}) scale({h/285})">{character(cfg)}</g>')
    sample = (f'<svg viewBox="0 0 1280 720">{bg_inner}'
              + place(CAST[1][3], 500, 325) + place(CAST[0][3], 640, 340)
              + place(CAST[4][3], 765, 250) + "</svg>")
    style = ('body{font-family:"Anek Bangla",system-ui,sans-serif;background:#FFF7EA;margin:0;padding:16px;color:#1E2A3A}'
             'h1{font-size:22px}.grid{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}'
             '.card{background:#fff;border:1px solid #F0DFC2;border-radius:14px;padding:8px;text-align:center}'
             '.card svg{width:100%;height:auto}.name{font-weight:700}.file{font-size:11px;color:#5B6B7D}'
             '.sample{width:100%;height:auto;border-radius:14px;display:block;margin-bottom:16px}'
             '@media(max-width:640px){.grid{grid-template-columns:repeat(3,1fr)}}')
    body_html = (f'<h1>৩০ ক্যারেক্টার — 16:9 ভিডিওর জন্য (transparent SVG)</h1>'
                 f'<div>{sample}</div><div class="grid">{"".join(cards)}</div>')
    (OUT / "preview.html").write_text(
        f'<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8"><title>Characters</title>'
        f'<style>{style}</style></head><body>{body_html}</body></html>', encoding="utf-8")
    (OUT / "preview-fragment.html").write_text(f"<style>{style}</style><div>{body_html}</div>", encoding="utf-8")
    readme = "# Characters — 2D story-video cast (30)\n\n" + "\n".join(
        f"- `{slug}.svg` — {name} ({role})" for slug, name, role, _ in CAST) + (
        "\n\nTransparent SVG, viewBox 160×285, exported 640×1140. For a 1920×1080 "
        "scene place adults ~480–540px tall, children ~360px, toddler ~280px, "
        "feet on the floor line. Rafik expressions in `expressions/`. "
        "Backgrounds: `../backgrounds/`. Regenerate: `../generate-characters.py`.\n")
    (OUT / "README.md").write_text(readme, encoding="utf-8")
    print(f"{len(CAST)} characters + 6 expressions -> {OUT}")

if __name__ == "__main__":
    main()
