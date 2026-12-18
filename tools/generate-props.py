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
"cng": ("সিএনজি", f"""
<path d="M52 196 L62 96 Q66 62 116 56 L214 56 Q258 62 272 116 L282 196Z" fill="#2E8B6E" stroke="{O}" stroke-width="4"/>
<path d="M84 120 L92 78 Q96 68 116 66 L150 66 L150 120Z M162 66 L210 66 Q236 70 246 120 L162 120Z" fill="#BFE3F5" stroke="{O}" stroke-width="4"/>
<rect x="52" y="150" width="230" height="18" fill="#F2A93B"/>
<circle cx="102" cy="200" r="28" fill="#222"/><circle cx="102" cy="200" r="12" fill="#C0CBD6"/>
<circle cx="236" cy="200" r="28" fill="#222"/><circle cx="236" cy="200" r="12" fill="#C0CBD6"/>
<circle cx="272" cy="140" r="11" fill="#F6C945" stroke="{O}" stroke-width="3"/>"""),
"motorbike": ("মোটরসাইকেল", f"""
<circle cx="74" cy="182" r="46" fill="none" stroke="{O}" stroke-width="10"/>
<circle cx="250" cy="182" r="46" fill="none" stroke="{O}" stroke-width="10"/>
<path d="M74 182 L140 118 L206 118 L250 182 M140 118 L160 182" stroke="#C0392B" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M118 104 h76 l-10 24 h-56Z" fill="#222" stroke="{O}" stroke-width="4"/>
<path d="M206 118 L228 76 M228 76 q24-6 32 12" fill="none" stroke="#333" stroke-width="9" stroke-linecap="round"/>
<circle cx="238" cy="108" r="14" fill="#F6C945" stroke="{O}" stroke-width="3"/>
<rect x="130" y="146" width="62" height="34" rx="10" fill="#5D6D7E" stroke="{O}" stroke-width="4"/>"""),
"train": ("ট্রেন", f"""
<rect x="28" y="62" width="238" height="112" rx="20" fill="#0F766E" stroke="{O}" stroke-width="5"/>
<rect x="28" y="62" width="238" height="38" rx="20" fill="#F2A93B"/>
<g fill="#BFE3F5" stroke="{O}" stroke-width="4"><rect x="48" y="114" width="44" height="40" rx="8"/><rect x="108" y="114" width="44" height="40" rx="8"/><rect x="168" y="114" width="44" height="40" rx="8"/></g>
<path d="M266 84 L306 174 h-40Z" fill="#0F766E" stroke="{O}" stroke-width="5"/>
<circle cx="292" cy="130" r="13" fill="#F6C945" stroke="{O}" stroke-width="3"/>
<circle cx="82" cy="188" r="24" fill="#222"/><circle cx="82" cy="188" r="10" fill="#C0CBD6"/>
<circle cx="200" cy="188" r="24" fill="#222"/><circle cx="200" cy="188" r="10" fill="#C0CBD6"/>
<path d="M16 216 h288" stroke="#5D6D7E" stroke-width="9" stroke-linecap="round"/>"""),
"cow": ("গরু", f"""
<ellipse cx="150" cy="128" rx="96" ry="56" fill="#fff" stroke="{O}" stroke-width="4"/>
<ellipse cx="116" cy="112" rx="34" ry="24" fill="#8A5A2B"/><ellipse cx="188" cy="146" rx="28" ry="20" fill="#8A5A2B"/>
<g fill="#fff" stroke="{O}" stroke-width="4"><rect x="84" y="164" width="20" height="58" rx="8"/><rect x="196" y="164" width="20" height="58" rx="8"/></g>
<path d="M56 104 Q30 76 52 52 Q84 34 108 58 Q120 92 96 116 Q72 126 56 104Z" fill="#fff" stroke="{O}" stroke-width="4"/>
<ellipse cx="66" cy="104" rx="24" ry="18" fill="#F6C6D4" stroke="{O}" stroke-width="3"/>
<circle cx="58" cy="102" r="3.5" fill="{O}"/><circle cx="76" cy="102" r="3.5" fill="{O}"/>
<circle cx="84" cy="72" r="5" fill="{O}"/>
<path d="M52 52 Q34 34 22 44 M104 54 Q118 34 132 42" fill="none" stroke="#C99A5B" stroke-width="9" stroke-linecap="round"/>
<path d="M244 96 q26 44 8 92" fill="none" stroke="{O}" stroke-width="7" stroke-linecap="round"/>
<circle cx="250" cy="196" r="12" fill="#8A5A2B"/>"""),
"goat": ("ছাগল", f"""
<ellipse cx="156" cy="134" rx="82" ry="48" fill="#E8EDF2" stroke="{O}" stroke-width="4"/>
<ellipse cx="128" cy="120" rx="28" ry="20" fill="#9FB2C2"/>
<g fill="#E8EDF2" stroke="{O}" stroke-width="4"><rect x="96" y="164" width="16" height="56" rx="7"/><rect x="200" y="164" width="16" height="56" rx="7"/></g>
<path d="M78 108 Q56 78 78 54 Q108 40 126 66 Q132 100 108 118 Q90 126 78 108Z" fill="#E8EDF2" stroke="{O}" stroke-width="4"/>
<ellipse cx="84" cy="108" rx="18" ry="14" fill="#F6C6D4" stroke="{O}" stroke-width="3"/>
<circle cx="102" cy="76" r="5" fill="{O}"/>
<path d="M84 54 Q72 28 52 30 M118 56 Q124 28 144 30" fill="none" stroke="#C99A5B" stroke-width="9" stroke-linecap="round"/>
<path d="M88 122 l-6 26 h18Z" fill="#C0CBD6" stroke="{O}" stroke-width="3"/>
<path d="M236 104 q22-26 34-16 q-6 30-28 38Z" fill="#E8EDF2" stroke="{O}" stroke-width="4"/>"""),
"hen": ("মুরগি", f"""
<ellipse cx="156" cy="148" rx="82" ry="58" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M96 132 Q60 84 30 92 Q52 132 78 158Z" fill="#E07B39" stroke="{O}" stroke-width="4"/>
<path d="M104 116 Q76 64 44 66 Q70 108 90 136Z" fill="#C0392B" stroke="{O}" stroke-width="4"/>
<circle cx="226" cy="92" r="36" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M204 62 q-4-24 14-26 q4 12 12 6 q14-8 18 8 q12 2 6 16 q-24 12-50-4Z" fill="#E5484D" stroke="{O}" stroke-width="3"/>
<path d="M258 92 l34 12-34 14Z" fill="#F2A93B" stroke="{O}" stroke-width="3"/>
<circle cx="234" cy="88" r="5" fill="{O}"/>
<ellipse cx="156" cy="152" rx="42" ry="30" fill="#F6E3B4" stroke="{O}" stroke-width="3"/>
<path d="M136 204 v24 M180 204 v24 M122 228 h28 M166 228 h28" stroke="#F2A93B" stroke-width="7" stroke-linecap="round"/>"""),
"cat": ("বিড়াল", f"""
<ellipse cx="160" cy="164" rx="76" ry="52" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="92" r="52" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<path d="M122 60 L112 16 L150 40Z M198 60 L208 16 L170 40Z" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<path d="M124 52 L120 30 L140 42Z M196 52 L200 30 L180 42Z" fill="#F6C6D4"/>
<path d="M128 92 Q138 84 148 92 M172 92 Q182 84 192 92" fill="none" stroke="{O}" stroke-width="4" stroke-linecap="round"/>
<path d="M154 104 h12 l-6 8Z" fill="#C65D7B"/>
<path d="M160 112 Q160 122 148 122 M160 112 Q160 122 172 122" fill="none" stroke="{O}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M104 104 h-34 M108 118 l-32 8 M216 104 h34 M212 118 l32 8" stroke="{O}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M232 178 q52-6 46-56" fill="none" stroke="#F2A93B" stroke-width="16" stroke-linecap="round"/>
<path d="M120 140 v30 M160 146 v30 M200 140 v30" stroke="#D98E22" stroke-width="8" stroke-linecap="round"/>"""),
"dog": ("কুকুর", f"""
<ellipse cx="156" cy="150" rx="86" ry="52" fill="#C98A5A" stroke="{O}" stroke-width="4"/>
<ellipse cx="190" cy="132" rx="34" ry="24" fill="#A9713F"/>
<g fill="#C98A5A" stroke="{O}" stroke-width="4"><rect x="92" y="182" width="20" height="44" rx="8"/><rect x="202" y="182" width="20" height="44" rx="8"/></g>
<circle cx="84" cy="104" r="46" fill="#C98A5A" stroke="{O}" stroke-width="4"/>
<path d="M52 76 Q30 118 52 142 Q78 128 74 84Z" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<ellipse cx="58" cy="122" rx="26" ry="20" fill="#E9C9A8" stroke="{O}" stroke-width="3"/>
<circle cx="44" cy="114" r="8" fill="#222"/>
<circle cx="88" cy="96" r="6" fill="{O}"/>
<path d="M58 138 q4 18 20 16" fill="none" stroke="#C65D7B" stroke-width="9" stroke-linecap="round"/>
<path d="M240 122 q44-30 58-6 q-20 34-52 34Z" fill="#C98A5A" stroke="{O}" stroke-width="4"/>
<rect x="96" y="132" width="34" height="16" rx="8" fill="#E5484D" transform="rotate(24 113 140)"/>"""),
"fish": ("মাছ", f"""
<path d="M36 120 Q120 40 220 84 Q268 104 284 120 Q268 136 220 156 Q120 200 36 120Z" fill="#5DB9E8" stroke="{O}" stroke-width="4"/>
<path d="M52 120 L6 72 Q18 120 6 168Z" fill="#2F6FBE" stroke="{O}" stroke-width="4"/>
<path d="M120 66 Q150 30 196 44 Q176 76 140 84Z" fill="#2F6FBE" stroke="{O}" stroke-width="4"/>
<path d="M150 156 Q176 192 214 184 Q196 152 166 144Z" fill="#2F6FBE" stroke="{O}" stroke-width="4"/>
<circle cx="238" cy="108" r="9" fill="#fff" stroke="{O}" stroke-width="3"/><circle cx="240" cy="109" r="4.5" fill="{O}"/>
<path d="M262 132 Q248 140 236 134" fill="none" stroke="{O}" stroke-width="4" stroke-linecap="round"/>
<path d="M196 76 Q176 120 196 164" fill="none" stroke="#2F6FBE" stroke-width="7"/>
<path d="M110 92 q18 14 0 28 M140 84 q18 14 0 28 M110 128 q18 14 0 28" fill="none" stroke="#BFE3F5" stroke-width="6" stroke-linecap="round"/>
<circle cx="282" cy="60" r="10" fill="none" stroke="#8FC3E8" stroke-width="4"/><circle cx="300" cy="36" r="7" fill="none" stroke="#8FC3E8" stroke-width="4"/>"""),
"school-bag": ("স্কুল ব্যাগ", f"""
<path d="M112 52 Q160 18 208 52" fill="none" stroke="#8E2F3C" stroke-width="12"/>
<rect x="76" y="48" width="168" height="178" rx="34" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<rect x="76" y="48" width="168" height="52" rx="26" fill="#C0392B"/>
<rect x="112" y="138" width="96" height="66" rx="18" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<path d="M112 162 h96" stroke="#D98E22" stroke-width="7"/>
<circle cx="160" cy="96" r="20" fill="#fff" stroke="{O}" stroke-width="3"/>
<path d="M160 82 l4 10 11 1-8 7 2 11-9-6-9 6 2-11-8-7 11-1Z" fill="#F2A93B"/>
<rect x="52" y="110" width="28" height="76" rx="13" fill="#C0392B" stroke="{O}" stroke-width="4"/>
<rect x="240" y="110" width="28" height="76" rx="13" fill="#C0392B" stroke="{O}" stroke-width="4"/>"""),
"chair": ("চেয়ার", f"""
<rect x="96" y="26" width="128" height="118" rx="20" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="118" y="48" width="84" height="74" rx="14" fill="#A9713F"/>
<rect x="76" y="144" width="168" height="30" rx="12" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<path d="M96 174 L84 228 M224 174 L236 228" stroke="#6E452B" stroke-width="14" stroke-linecap="round"/>
<path d="M90 204 h140" stroke="#6E452B" stroke-width="9" stroke-linecap="round"/>"""),
"table-fan": ("টেবিল ফ্যান", f"""
<circle cx="160" cy="104" r="86" fill="#DFF3FA" stroke="{O}" stroke-width="4"/>
<g fill="#7FB3D5" stroke="{O}" stroke-width="3">
<path d="M160 104 L160 34 Q204 52 196 96Z"/><path d="M160 104 L224 140 Q192 176 160 150Z"/><path d="M160 104 L96 140 Q128 176 160 150Z"/></g>
<circle cx="160" cy="104" r="20" fill="#5D6D7E" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="104" r="86" fill="none" stroke="#9FB2C2" stroke-width="5" stroke-dasharray="4 14"/>
<path d="M160 190 v22" stroke="#5D6D7E" stroke-width="12"/>
<path d="M96 228 h128 l-14-18 h-100Z" fill="#34495E" stroke="{O}" stroke-width="4"/>"""),
"camera": ("ক্যামেরা", f"""
<rect x="52" y="76" width="216" height="128" rx="22" fill="#333" stroke="{O}" stroke-width="4"/>
<rect x="118" y="48" width="84" height="36" rx="12" fill="#333" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="140" r="46" fill="#BFE3F5" stroke="{O}" stroke-width="5"/>
<circle cx="160" cy="140" r="28" fill="#16365E"/><circle cx="146" cy="126" r="9" fill="#fff"/>
<circle cx="238" cy="100" r="10" fill="#F6C945" stroke="{O}" stroke-width="3"/>
<rect x="72" y="94" width="44" height="18" rx="7" fill="#555"/>"""),
"tv": ("টিভি", f"""
<rect x="36" y="40" width="248" height="152" rx="14" fill="#222" stroke="{O}" stroke-width="4"/>
<rect x="50" y="54" width="220" height="124" rx="8" fill="#33506E"/>
<circle cx="160" cy="104" r="30" fill="#F2A93B"/>
<path d="M66 168 Q160 116 254 168 L254 178 L66 178Z" fill="#2E8B6E"/>
<path d="M110 40 L70 8 M210 40 L250 8" stroke="#555" stroke-width="7" stroke-linecap="round"/>
<rect x="132" y="192" width="56" height="14" fill="#444"/>
<path d="M84 222 h152" stroke="#333" stroke-width="12" stroke-linecap="round"/>"""),
"fridge": ("ফ্রিজ", f"""
<rect x="96" y="16" width="128" height="212" rx="18" fill="#DCE9F5" stroke="{O}" stroke-width="4"/>
<path d="M96 86 h128" stroke="{O}" stroke-width="4"/>
<path d="M204 44 v28 M204 104 v44" stroke="#5D6D7E" stroke-width="9" stroke-linecap="round"/>
<rect x="116" y="36" width="52" height="34" rx="6" fill="#fff" stroke="{O}" stroke-width="3"/>
<path d="M126 48 h32 M126 60 h22" stroke="#9AB6D2" stroke-width="5" stroke-linecap="round"/>
<circle cx="140" cy="128" r="14" fill="#F26D8D"/><circle cx="176" cy="152" r="11" fill="#F2A93B"/>
<path d="M116 228 v8 M204 228 v8" stroke="#333" stroke-width="9" stroke-linecap="round"/>"""),
"wardrobe": ("আলমারি", f"""
<rect x="76" y="18" width="168" height="210" rx="12" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<path d="M160 18 v210" stroke="#6E452B" stroke-width="7"/>
<rect x="96" y="42" width="44" height="72" rx="8" fill="#A9713F"/><rect x="180" y="42" width="44" height="72" rx="8" fill="#A9713F"/>
<rect x="96" y="134" width="44" height="72" rx="8" fill="#A9713F"/><rect x="180" y="134" width="44" height="72" rx="8" fill="#A9713F"/>
<circle cx="146" cy="126" r="7" fill="#F2A93B"/><circle cx="174" cy="126" r="7" fill="#F2A93B"/>
<path d="M92 228 v10 M228 228 v10" stroke="#6E452B" stroke-width="10" stroke-linecap="round"/>"""),
"bed": ("খাট", f"""
<rect x="36" y="86" width="40" height="118" rx="12" fill="#8A5A2B" stroke="{O}" stroke-width="4"/>
<rect x="36" y="150" width="252" height="34" rx="12" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M150 150 h138 v34 H150Z" fill="#C65D7B"/>
<rect x="84" y="118" width="76" height="38" rx="16" fill="#fff" stroke="{O}" stroke-width="4"/>
<rect x="36" y="184" width="252" height="26" fill="#7A4A2B" stroke="{O}" stroke-width="4"/>
<path d="M56 210 v22 M268 210 v22" stroke="#6E452B" stroke-width="12" stroke-linecap="round"/>
<circle cx="200" cy="167" r="8" fill="#F6C6D4"/><circle cx="244" cy="167" r="8" fill="#F6C6D4"/>"""),
"sofa": ("সোফা", f"""
<rect x="56" y="74" width="208" height="66" rx="24" fill="#1B4F8A" stroke="{O}" stroke-width="4"/>
<rect x="36" y="124" width="248" height="76" rx="24" fill="#16365E" stroke="{O}" stroke-width="4"/>
<path d="M160 124 v76" stroke="#102A52" stroke-width="8"/>
<rect x="76" y="92" width="56" height="48" rx="14" fill="#F2A93B" stroke="{O}" stroke-width="3"/>
<rect x="188" y="92" width="56" height="48" rx="14" fill="#C65D7B" stroke="{O}" stroke-width="3"/>
<path d="M64 200 v24 M256 200 v24" stroke="#7A4A2B" stroke-width="12" stroke-linecap="round"/>"""),
"tube-well": ("টিউবওয়েল", f"""
<path d="M150 224 V96 M150 96 h62 M212 96 v42" stroke="#5D6D7E" stroke-width="20" fill="none" stroke-linecap="round"/>
<path d="M150 110 L84 64" stroke="#34495E" stroke-width="13" stroke-linecap="round"/>
<circle cx="80" cy="60" r="12" fill="#C0392B" stroke="{O}" stroke-width="3"/>
<rect x="118" y="216" width="66" height="18" rx="6" fill="#5D6D7E" stroke="{O}" stroke-width="3"/>
<path d="M212 146 q4 34-8 52" fill="none" stroke="#5DB9E8" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="212" cy="222" rx="66" ry="15" fill="#7CC7EE"/>
<path d="M262 224 l6-44 h44 l6 44Z" fill="#C65D7B" stroke="{O}" stroke-width="3"/>"""),
"kite": ("ঘুড়ি", f"""
<path d="M160 14 L248 104 L160 196 L72 104Z" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<path d="M160 14 L160 196 M72 104 h176" stroke="#C0392B" stroke-width="6"/>
<path d="M160 14 L248 104 L160 104Z" fill="#F2A93B"/><path d="M72 104 L160 104 L160 196Z" fill="#2E8B6E"/>
<path d="M160 196 q-24 22 0 40" fill="none" stroke="{O}" stroke-width="4"/>
<path d="M146 216 l28 8-24 12Z M146 232 l28 8-24 12Z" fill="#8E44AD" stroke="{O}" stroke-width="2.5"/>"""),
"balloon": ("বেলুন", f"""
<ellipse cx="116" cy="86" rx="58" ry="70" fill="#E5484D" stroke="{O}" stroke-width="4"/>
<ellipse cx="212" cy="70" rx="50" ry="62" fill="#2F6FBE" stroke="{O}" stroke-width="4"/>
<ellipse cx="164" cy="116" rx="54" ry="64" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<ellipse cx="94" cy="58" rx="16" ry="26" fill="#fff" opacity=".45"/>
<ellipse cx="144" cy="90" rx="14" ry="22" fill="#fff" opacity=".45"/>
<path d="M116 156 q-6 40 24 72 M212 132 q0 52-52 96 M164 180 q-2 26-4 48" fill="none" stroke="{O}" stroke-width="3.5"/>"""),
"gift": ("উপহারের বাক্স", f"""
<rect x="64" y="104" width="192" height="118" rx="12" fill="#C65D7B" stroke="{O}" stroke-width="4"/>
<rect x="48" y="72" width="224" height="42" rx="12" fill="#A84A66" stroke="{O}" stroke-width="4"/>
<rect x="144" y="72" width="32" height="150" fill="#F2A93B"/>
<path d="M160 72 Q112 22 84 44 Q66 72 160 72 Q254 72 236 44 Q208 22 160 72Z" fill="#F2A93B" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="70" r="13" fill="#D98E22" stroke="{O}" stroke-width="3"/>"""),
"cake": ("কেক", f"""
<rect x="56" y="140" width="208" height="72" rx="14" fill="#F6C6D4" stroke="{O}" stroke-width="4"/>
<rect x="84" y="88" width="152" height="58" rx="14" fill="#fff" stroke="{O}" stroke-width="4"/>
<path d="M84 104 q18 20 36 0 q18 20 36 0 q18 20 36 0 q18 20 44 0 v-16 H84Z" fill="#F26D8D"/>
<path d="M56 156 q20 22 40 0 q20 22 40 0 q20 22 40 0 q20 22 40 0 q20 22 48 0 v-16 H56Z" fill="#C65D7B"/>
<g stroke="{O}" stroke-width="3"><rect x="116" y="48" width="12" height="42" fill="#7FB3D5"/><rect x="154" y="40" width="12" height="50" fill="#F2A93B"/><rect x="192" y="48" width="12" height="42" fill="#2E8B6E"/></g>
<g fill="#F6C945"><ellipse cx="122" cy="38" rx="8" ry="13"/><ellipse cx="160" cy="30" rx="8" ry="13"/><ellipse cx="198" cy="38" rx="8" ry="13"/></g>
<ellipse cx="160" cy="224" rx="128" ry="14" fill="#DCE9F5" stroke="{O}" stroke-width="4"/>"""),
"lantern": ("হারিকেন", f"""
<path d="M160 12 v26" stroke="#333" stroke-width="8" stroke-linecap="round"/>
<path d="M118 66 Q160 30 202 66" fill="none" stroke="#333" stroke-width="8"/>
<path d="M104 66 h112 l-14 26 h-84Z" fill="#34495E" stroke="{O}" stroke-width="4"/>
<path d="M118 92 h84 l12 92 h-108Z" fill="#FDEBD0" stroke="{O}" stroke-width="4"/>
<ellipse cx="160" cy="142" rx="22" ry="36" fill="#F6C945"/>
<ellipse cx="160" cy="150" rx="11" ry="22" fill="#F2994A"/>
<path d="M106 184 h108 l10 34 h-128Z" fill="#34495E" stroke="{O}" stroke-width="4"/>
<circle cx="160" cy="138" r="66" fill="#F6C945" opacity=".18"/>"""),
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
