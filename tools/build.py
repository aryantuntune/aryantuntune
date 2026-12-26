"""Builds every self-hosted SVG for the game-style GitHub profile README.

Usage: python3 -I build.py <simple-icons dir> <output assets dir>
"""
import math, os, re, sys, random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import avatar

ICONS_DIR, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

FONT = "font-family:'Courier New',Courier,'Liberation Mono',monospace;font-weight:700;"
BG = "#0e0b24"
INK = "#e6e9ff"
DIM = "#8f97c9"
GOLD = "#ffd166"
MINT = "#7cffcb"
PINK = "#ff5c8a"
SKY = "#5fd3ff"
VIOLET = "#c38bff"
ORANGE = "#ff9f5c"
FRAME = "#5f4bff"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


CRISP = ''


def svg(w, h, body, label, style="", crisp=True):
    CRISP = ' shape-rendering="crispEdges"' if crisp else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(label)}"{CRISP}>\n<title>{esc(label)}</title>\n'
            f'<defs><style>.m{{{FONT}}}{style}</style></defs>\n{body}\n</svg>\n')


def text(x, y, t, size=16, fill=INK, anchor="start", extra=""):
    cls = "" if "class=" in extra else 'class="m" '
    return f'<text x="{x}" y="{y}" {cls}font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(t)}</text>'


def frame(w, h, color=FRAME):
    return (f'<rect width="{w}" height="{h}" rx="10" fill="{BG}"/>'
            f'<rect x="5" y="5" width="{w-10}" height="{h-10}" rx="8" fill="none" stroke="{color}" stroke-width="4"/>'
            f'<rect x="13" y="13" width="{w-26}" height="{h-26}" rx="6" fill="none" stroke="#2c2466" stroke-width="2"/>')


def pixels(cells, scale, ox=0, oy=0):
    return "".join(f'<rect x="{ox+x*scale}" y="{oy+y*scale}" width="{scale}" height="{scale}" fill="{c}"/>' for x, y, c in cells)


def grid_art(rows, palette, scale, ox, oy):
    out = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in palette:
                out.append(f'<rect x="{ox+x*scale}" y="{oy+y*scale}" width="{scale}" height="{scale}" fill="{palette[ch]}"/>')
    return "".join(out)


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)


# ---------------------------------------------------------------- avatar group
AV_CELLS = avatar.cells()


def avatar_group(scale, ox, oy, animated=True):
    body = pixels(AV_CELLS, scale, ox, oy)
    if not animated:
        return body
    # blink: skin-coloured lids over the eyes (eyes are at x 12-13 and 21-22, y 13-15)
    lids = (f'<g class="blink-eye">'
            f'<rect x="{ox+12*scale}" y="{oy+13*scale}" width="{2*scale}" height="{3*scale}" fill="#f0bf94"/>'
            f'<rect x="{ox+21*scale}" y="{oy+13*scale}" width="{2*scale}" height="{3*scale}" fill="#f0bf94"/>'
            f'<rect x="{ox+12*scale}" y="{oy+15*scale}" width="{2*scale}" height="{scale}" fill="#1b1030"/>'
            f'<rect x="{ox+21*scale}" y="{oy+15*scale}" width="{2*scale}" height="{scale}" fill="#1b1030"/></g>')
    return f'<g class="idle">{body}{lids}</g>'


AVATAR_STYLE = (".idle{animation:idle 1.4s steps(2) infinite}@keyframes idle{50%{transform:translateY(-6px)}}"
                ".blink-eye{opacity:0;animation:blinkeye 4s steps(1) infinite}"
                "@keyframes blinkeye{0%,92%,100%{opacity:0}93%,97%{opacity:1}}")

# ---------------------------------------------------------------- hero
def build_hero():
    random.seed(7)
    stars = []
    for _ in range(54):
        x, y = random.randint(10, 990), random.randint(8, 250)
        s = random.choice([2, 2, 3, 4])
        stars.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#fff" class="tw" '
                     f'style="animation-delay:{random.uniform(0,3):.2f}s;animation-duration:{random.uniform(1.6,3.4):.2f}s"/>')
    ship = ('<rect x="0" y="262" width="12" height="18" fill="#ff5c8a"/>'
            '<rect x="16" y="252" width="70" height="20" fill="#f4f4f4"/>'
            + "".join(f'<rect x="{22+i*14}" y="257" width="8" height="8" fill="#5fd3ff"/>' for i in range(4)) +
            '<rect x="34" y="236" width="10" height="16" fill="#ffd166"/>'
            '<rect x="-6" y="272" width="118" height="12" fill="#d93a5e"/>'
            '<rect x="0" y="284" width="104" height="6" fill="#8a1f3a"/>')
    # small avatar standing on the ferry deck
    mini = pixels(AV_CELLS, 1.5, 50, 183)
    style = (".tw{animation-name:tw;animation-iteration-count:infinite;animation-timing-function:steps(2)}"
             "@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}"
             ".blink{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"
             ".title{animation:rise 1.2s ease-out both}.sub{animation:rise 1.2s .5s ease-out both}"
             "@keyframes rise{from{transform:translateY(24px);opacity:0}to{transform:none;opacity:1}}"
             ".ship{animation:sail 20s linear infinite}@keyframes sail{from{transform:translateX(-170px)}to{transform:translateX(1080px)}}"
             ".bob{animation:bob 1.4s steps(2) infinite}@keyframes bob{50%{transform:translateY(3px)}}"
             ".waves{animation:wv 3s linear infinite}@keyframes wv{from{transform:translateX(0)}to{transform:translateX(-40px)}}"
             ".shoot{animation:shoot 7s linear infinite}@keyframes shoot{0%{transform:translate(0,0);opacity:0}2%{opacity:1}12%{transform:translate(-260px,110px);opacity:0}100%{opacity:0}}")
    body = f'''
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07051a"/><stop offset="0.6" stop-color="#1b0f45"/><stop offset="1" stop-color="#3a1260"/></linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#123a7a"/><stop offset="1" stop-color="#071a3a"/></linearGradient>
<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity="0.18"/></pattern>
<pattern id="wave" width="40" height="16" patternUnits="userSpaceOnUse"><rect x="0" y="6" width="8" height="4" fill="#3d7bd9"/><rect x="8" y="2" width="12" height="4" fill="#3d7bd9"/><rect x="20" y="6" width="8" height="4" fill="#3d7bd9"/></pattern>
</defs>
<rect width="1000" height="360" fill="url(#sky)"/>
<g>{"".join(stars)}</g>
<g class="shoot"><rect x="820" y="30" width="6" height="3" fill="#fff"/><rect x="826" y="28" width="14" height="2" fill="#fff" opacity=".5"/></g>
<g fill="#ffe9a8" opacity="0.9"><rect x="860" y="40" width="40" height="8"/><rect x="852" y="48" width="56" height="32"/><rect x="860" y="80" width="40" height="8"/></g>
<rect x="872" y="56" width="8" height="8" fill="#e9cf86"/><rect x="888" y="68" width="8" height="8" fill="#e9cf86"/>
{text(28,36,"1UP",16,PINK)}{text(28,56,"SYSTEMS IN PROD: 02",16)}
{text(500,36,"HI-SCORE",16,PINK,"middle")}{text(500,56,"SHIPPED, NOT JUST CODED",16,INK,"middle")}
<g class="title">
{text(503,153,"ARYAN TUNTUNE",68,"#2b1a6b","middle",'letter-spacing="8"')}
{text(500,150,"ARYAN TUNTUNE",68,"#ffffff","middle",'letter-spacing="8" filter="url(#glow)"')}
</g>
<g class="sub">
{text(500,190,"PLAYER 1  ·  CLASS: SYSTEMS ENGINEER",20,GOLD,"middle",'letter-spacing="3"')}
{text(500,218,"BACKEND · SAAS · AI · INFRA · EMBEDDED LINUX",15,"#9fb4ff","middle",'letter-spacing="2"')}
</g>
<g class="blink"><rect x="384" y="242" width="6" height="18" fill="{MINT}"/><rect x="390" y="245" width="6" height="12" fill="{MINT}"/><rect x="396" y="248" width="6" height="6" fill="{MINT}"/>
{text(512,258,"PRESS START",22,MINT,"middle",'letter-spacing="4"')}</g>
<rect x="0" y="288" width="1000" height="72" fill="url(#sea)"/>
<g class="waves"><rect x="0" y="284" width="1080" height="16" fill="url(#wave)"/></g>
<g class="ship"><g class="bob">{mini}{ship}</g></g>
<rect width="1000" height="360" fill="url(#scan)"/>'''
    write("hero.svg", svg(1000, 360, body, "Aryan Tuntune. Player 1. Class: Systems Engineer. Press start.", style))


# ---------------------------------------------------------------- dialogue
def build_dialogue():
    lines = [("A wild DEVELOPER appeared!", GOLD),
             ('"I build systems that real businesses run on."', "#ffffff"),
             ('"Two of them are live in production right now."', "#ffffff"),
             ("What will you do?   > HIRE   > COLLAB   > SAY HI", MINT)]
    fs, cw = 20, 12.0
    clips, parts, t = [], [], 0.4
    for i, (txt, c) in enumerate(lines):
        n, dur, y = len(txt), round(len(txt) * 0.045, 2), 58 + i * 34
        vals = ";".join(str(round(k * cw + (4 if k == n else 0), 1)) for k in range(n + 1))
        kt = ";".join(str(round(k / n, 4)) for k in range(n + 1))
        clips.append(f'<clipPath id="c{i}"><rect x="40" y="{y-22}" height="30" width="0"><animate attributeName="width" '
                     f'values="{vals}" keyTimes="{kt}" calcMode="discrete" begin="{t:.2f}s" dur="{dur}s" fill="freeze"/></rect></clipPath>')
        parts.append(f'<text x="40" y="{y}" class="m" font-size="{fs}" fill="{c}" clip-path="url(#c{i})" xml:space="preserve">{esc(txt)}</text>')
        t += dur + 0.5
    style = f".blink{{opacity:0;animation:bl .9s steps(1) {t:.1f}s infinite}}@keyframes bl{{0%{{opacity:1}}50%{{opacity:0}}}}"
    body = (f'<defs>{"".join(clips)}</defs>'
            f'<rect x="4" y="4" width="992" height="192" rx="12" fill="{BG}" stroke="#f4f4f4" stroke-width="6"/>'
            f'<rect x="14" y="14" width="972" height="172" rx="8" fill="none" stroke="{FRAME}" stroke-width="3"/>'
            + "".join(parts) +
            f'<g class="blink"><rect x="944" y="164" width="18" height="6" fill="{MINT}"/><rect x="948" y="170" width="10" height="6" fill="{MINT}"/></g>')
    write("dialogue.svg", svg(1000, 200, body, "A wild developer appeared! I build systems that real businesses run on. Two of them are live in production right now.", style))


# ---------------------------------------------------------------- buttons
def build_button(name, label, sub, color):
    w, h = 320, 64
    style = ".press{animation:press 2.4s steps(1) infinite}@keyframes press{0%,88%,100%{transform:none}90%,96%{transform:translateY(4px)}}"
    body = (f'<rect x="0" y="8" width="{w}" height="{h-8}" rx="8" fill="#000" opacity=".45"/>'
            f'<g class="press"><rect x="0" y="0" width="{w}" height="{h-8}" rx="8" fill="{BG}" stroke="{color}" stroke-width="4"/>'
            f'<rect x="20" y="18" width="6" height="20" fill="{color}"/><rect x="26" y="21" width="6" height="14" fill="{color}"/><rect x="32" y="24" width="6" height="8" fill="{color}"/>'
            f'{text(52,26,label,18,color)}{text(52,44,sub,12,DIM)}</g>')
    write(name, svg(w, h, body, f"{label}: {sub}", style))


# ---------------------------------------------------------------- section banners
def build_banner(name, stage, title, sub, color):
    style = (".sp{animation:sp 1.6s steps(2) infinite}@keyframes sp{50%{opacity:.2}}"
             ".slide{animation:slide 1s ease-out both}@keyframes slide{from{transform:translateX(-40px);opacity:0}to{transform:none;opacity:1}}")
    body = (f'<rect width="1000" height="74" rx="8" fill="{BG}"/>'
            f'<rect x="0" y="0" width="12" height="74" fill="{color}"/>'
            f'<rect x="12" y="66" width="988" height="8" fill="{color}" opacity=".35"/>'
            f'<g class="slide">{text(36,32,stage,14,color)}{text(36,58,title,26,"#ffffff",extra=chr(32)+"letter-spacing=\"3\"")}</g>'
            f'{text(968,44,sub,14,DIM,"end")}'
            f'<g class="sp"><rect x="975" y="12" width="4" height="12" fill="{color}"/><rect x="971" y="16" width="12" height="4" fill="{color}"/></g>')
    write(name, svg(1000, 74, body, f"{stage}: {title}. {sub}", style))


# ---------------------------------------------------------------- character sheet
def build_character():
    stats = [("BACKEND & APIs", 92, MINT), ("DATABASES & DATA MODELS", 88, MINT), ("AI & LLM SYSTEMS", 88, VIOLET),
             ("DEVOPS, CI/CD & INFRA", 85, SKY), ("SECURITY & TENANT ISOLATION", 80, PINK), ("MOBILE & DESKTOP APPS", 76, GOLD),
             ("EMBEDDED LINUX & NETWORKING", 72, ORANGE), ("SHIPPING UNDER PRESSURE", 95, PINK)]
    rows, y = [], 96
    for i, (n, v, c) in enumerate(stats):
        w = int(452 * v / 100)
        d = 0.3 + i * 0.2
        rows.append(text(500, y, n, 14, "#cfd6ff") + text(964, y, f"LV {v}", 14, c, "end") +
                    f'<rect x="500" y="{y+8}" width="464" height="16" fill="#1d1840" stroke="#3b3375" stroke-width="2"/>'
                    f'<rect x="506" y="{y+12}" width="0" height="8" fill="{c}"><animate attributeName="width" from="0" to="{w}" '
                    f'begin="{d:.2f}s" dur="1.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.8 0.2 1"/></rect>'
                    + "".join(f'<rect x="{506+k*57}" y="{y+12}" width="2" height="8" fill="{BG}" opacity=".6"/>' for k in range(1, 8)))
        y += 48
    info = [("NAME", "ARYAN TUNTUNE"), ("CLASS", "SYSTEMS ENGINEER"), ("GUILD", "KALVI EDUCATION"),
            ("DEGREE", "B.TECH CE (DATA SCI)"), ("ACADEMY", "RAIT, NAVI MUMBAI")]
    info_svg = "".join(text(280, 96 + i * 46, k, 13, DIM) + text(280, 116 + i * 46, v, 15, "#ffffff") for i, (k, v) in enumerate(info))
    # floating code particles from the laptop
    parts = "".join(
        f'<g class="fl" style="animation-delay:{d}s">{text(x,330,g,16,c)}</g>'
        for x, g, c, d in [(70, "{ }", MINT, 0), (130, "</>", GOLD, 1.1), (190, "SQL", SKY, 2.2), (100, "AI", VIOLET, 3.3)])
    style = AVATAR_STYLE + (".fl{opacity:0;animation:fl 4.4s linear infinite}@keyframes fl{0%{opacity:0;transform:translateY(0)}15%{opacity:1}100%{opacity:0;transform:translateY(-120px)}}"
                            ".blink{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}")
    body = (frame(1000, 520) + text(44, 56, "CHARACTER SHEET", 20, GOLD) + text(500, 56, "SKILL TREE", 20, GOLD)
            + '<line x1="470" y1="32" x2="470" y2="488" stroke="#2c2466" stroke-width="2"/>'
            + '<rect x="36" y="360" width="232" height="10" fill="#2c2466"/>'
            + avatar_group(6, 44, 86) + parts + info_svg
            + text(44, 410, "SPECIAL MOVE", 13, DIM) + text(44, 432, "Idea > schema > API > app > server", 15, MINT)
            + text(44, 462, "PASSIVE", 13, DIM) + text(44, 484, "AI-native: pairs with coding agents", 15, VIOLET)
            + "".join(rows) + text(964, 500, "SCROLL FOR QUESTS", 12, MINT, "end", 'class="m blink"'))
    write("character.svg", svg(1000, 520, body, "Character sheet for Aryan Tuntune, Systems Engineer, with eight skill levels", style))


# ---------------------------------------------------------------- world map (story mode)
def build_worldmap():
    nodes = [(90, 210, "LEVEL 1", "RAIT", "B.Tech CE, Data Science", SKY),
             (290, 120, "LEVEL 2", "CNERGEE", "OpenWrt internship", ORANGE),
             (500, 220, "LEVEL 3", "SSMSPL", "Ferry platform, live", MINT),
             (710, 120, "LEVEL 4", "GASPRO PLUS", "SaaS, live", PINK),
             (910, 210, "LEVEL 5", "KALVI EDU", "You are here", GOLD)]
    path = "M " + " L ".join(f"{x} {y}" for x, y, *_ in nodes)
    random.seed(3)
    tiles = "".join(f'<rect x="{random.randint(0,980)}" y="{random.randint(40,330)}" width="8" height="8" fill="#1f5a3a" opacity=".55"/>' for _ in range(70))
    trees = ""
    for tx, ty in [(190, 260), (400, 90), (610, 300), (820, 290), (40, 110), (960, 80), (360, 300), (650, 60)]:
        trees += (f'<rect x="{tx}" y="{ty}" width="24" height="16" fill="#2f8f4e"/><rect x="{tx+4}" y="{ty-8}" width="16" height="8" fill="#3fb563"/>'
                  f'<rect x="{tx+9}" y="{ty+16}" width="6" height="8" fill="#6b3f1f"/>')
    node_svg = ""
    for i, (x, y, lv, name, sub, c) in enumerate(nodes):
        last = i == len(nodes) - 1
        node_svg += (f'<rect x="{x-18}" y="{y-18}" width="36" height="36" fill="{BG}" stroke="{c}" stroke-width="4"/>'
                     f'<rect x="{x-8}" y="{y-8}" width="16" height="16" fill="{c}" {"class=\"pulse\"" if last else ""}/>'
                     f'<rect x="{x+10}" y="{y-46}" width="4" height="30" fill="#ddd"/><rect x="{x+14}" y="{y-46}" width="18" height="12" fill="{c}" class="flag"/>'
                     + text(x, y + 40, lv, 12, c, "middle") + text(x, y + 58, name, 15, "#ffffff", "middle") + text(x, y + 75, sub, 12, DIM, "middle"))
    walker = pixels(AV_CELLS, 1.2, -21.6, -50)
    style = (".pulse{animation:pl 1s steps(2) infinite}@keyframes pl{50%{opacity:.25}}"
             ".flag{animation:fg .8s steps(2) infinite}@keyframes fg{50%{transform:translateY(2px)}}"
             ".dash{animation:dash 1.5s linear infinite}@keyframes dash{to{stroke-dashoffset:-24}}")
    body = (f'<rect width="1000" height="340" rx="10" fill="#174a30"/>{tiles}'
            f'<rect x="0" y="0" width="1000" height="34" fill="{BG}" opacity=".85"/>'
            + text(20, 23, "WORLD MAP · STORY MODE", 16, GOLD) + text(980, 23, "5 LEVELS · 1 IN PROGRESS", 14, MINT, "end")
            + trees
            + f'<path d="{path}" fill="none" stroke="#f2e2b0" stroke-width="10" stroke-linejoin="miter"/>'
            + f'<path d="{path}" fill="none" stroke="#a5875a" stroke-width="3" stroke-dasharray="12 12" class="dash"/>'
            + node_svg
            + f'<g>{walker}<animateMotion dur="14s" repeatCount="indefinite" path="{path}" keyPoints="0;1;1" keyTimes="0;0.85;1" calcMode="linear"/></g>')
    write("worldmap.svg", svg(1000, 340, body, "World map: RAIT, Cnergee internship, SSMSPL ferry platform, GasPro Plus SaaS, and Kalvi Education where I am now", style))


# ---------------------------------------------------------------- quest cards
def quest_card(name, title, tag, color, scene, stats, label):
    st = "".join(
        f'<rect x="{430+(i%3)*182}" y="{120+(i//3)*84}" width="170" height="72" rx="6" fill="#151034" stroke="{c}" stroke-width="2"/>'
        + text(430 + (i % 3) * 182 + 85, 120 + (i // 3) * 84 + 34, v, 26, c, "middle")
        + text(430 + (i % 3) * 182 + 85, 120 + (i // 3) * 84 + 56, k, 11, DIM, "middle")
        for i, (v, k, c) in enumerate(stats))
    style = (".live{animation:lv 1s steps(2) infinite}@keyframes lv{50%{opacity:.2}}"
             ".hp{animation:hp 2.5s ease-out both}@keyframes hp{from{width:0}}"
             ".waves{animation:wv 3s linear infinite}@keyframes wv{from{transform:translateX(0)}to{transform:translateX(-40px)}}"
             ".bob{animation:bob 1.4s steps(2) infinite}@keyframes bob{50%{transform:translateY(3px)}}"
             ".drive{animation:drive 9s linear infinite}@keyframes drive{from{transform:translateX(-140px)}to{transform:translateX(420px)}}"
             ".flame{animation:fl .5s steps(2) infinite}@keyframes fl{50%{transform:translateY(-3px);opacity:.7}}")
    body = (frame(1000, 320, color)
            + f'<clipPath id="sc"><rect x="22" y="22" width="380" height="276" rx="4"/></clipPath><g clip-path="url(#sc)">{scene}</g>'
            + f'<rect x="22" y="22" width="380" height="276" rx="4" fill="none" stroke="#2c2466" stroke-width="2"/>'
            + text(430, 52, tag, 13, color) + text(430, 84, title, 28, "#ffffff")
            + f'<g class="live"><rect x="852" y="38" width="12" height="12" fill="{MINT}"/></g>' + text(872, 49, "LIVE", 14, MINT)
            + text(430, 108, "BOSS HP", 11, DIM) + f'<rect x="500" y="99" width="260" height="10" fill="#1d1840"/>'
            + f'<rect x="500" y="99" width="8" height="10" fill="{PINK}"><animate attributeName="width" from="260" to="8" dur="2.5s" fill="freeze"/></rect>' + text(964, 108, "DEFEATED · RUNNING IN PROD", 11, PINK, "end")
            + st)
    write(name, svg(1000, 320, body, label, style))


def build_quests():
    ferry_scene = f'''
<rect x="0" y="0" width="420" height="300" fill="#1b0f45"/>
<rect x="0" y="0" width="420" height="150" fill="#2a1a6b"/>
<g fill="#ffe9a8"><rect x="320" y="40" width="30" height="6"/><rect x="314" y="46" width="42" height="24"/><rect x="320" y="70" width="30" height="6"/></g>
<rect x="0" y="190" width="420" height="120" fill="#123a7a"/>
<pattern id="wv2" width="40" height="16" patternUnits="userSpaceOnUse"><rect x="0" y="6" width="8" height="4" fill="#3d7bd9"/><rect x="8" y="2" width="12" height="4" fill="#3d7bd9"/><rect x="20" y="6" width="8" height="4" fill="#3d7bd9"/></pattern>
<g class="waves"><rect x="0" y="186" width="480" height="16" fill="url(#wv2)"/><rect x="0" y="236" width="480" height="16" fill="url(#wv2)" opacity=".6"/></g>
<rect x="0" y="150" width="120" height="44" fill="#6b4a2b"/><rect x="0" y="146" width="130" height="8" fill="#8a6239"/>
{"".join(f'<rect x="{10+i*28}" y="194" width="8" height="60" fill="#4a3220"/>' for i in range(4))}
<rect x="36" y="110" width="50" height="36" fill="#d93a5e"/><rect x="42" y="118" width="38" height="14" fill="#ffd166"/>
{text(61,129,"TICKETS",8,"#2a1a10","middle")}
<g class="bob">
<rect x="170" y="150" width="160" height="30" fill="#f4f4f4"/>
{"".join(f'<rect x="{180+i*24}" y="158" width="14" height="12" fill="#5fd3ff"/>' for i in range(6))}
<rect x="200" y="126" width="80" height="24" fill="#f4f4f4"/><rect x="210" y="132" width="60" height="10" fill="#5fd3ff"/>
<rect x="232" y="104" width="14" height="22" fill="#ffd166"/>
<rect x="150" y="180" width="200" height="18" fill="#d93a5e"/><rect x="160" y="198" width="180" height="8" fill="#8a1f3a"/>
<rect x="180" y="184" width="20" height="8" fill="#ffffff"/><rect x="290" y="184" width="20" height="8" fill="#ffffff"/>
</g>
<rect x="190" y="230" width="44" height="60" rx="4" fill="#111" stroke="#7cffcb" stroke-width="2"/>
<rect x="196" y="238" width="32" height="32" fill="#ffffff"/>
{"".join(f'<rect x="{198+(i%4)*7}" y="{240+(i//4)*7}" width="5" height="5" fill="#111"/>' for i in (0,1,3,4,6,9,10,12,13,15))}
{text(212,284,"QR",9,MINT,"middle")}'''
    quest_card("quest-ssmspl.svg", "SSMSPL FERRY TICKETING", "BOSS 1 · CLIENT WORK · PRIVATE REPO", SKY, ferry_scene,
               [("35+", "DATA MODELS", SKY), ("35+", "API ROUTERS", MINT), ("9", "REPORT ENGINES", GOLD),
                ("3", "APPS: WEB + 2 MOBILE", VIOLET), ("2", "PROD SERVERS", PINK), ("10+", "OPS WORKFLOWS", ORANGE)],
               "Boss 1: SSMSPL Ferry Ticketing, live. 35 plus data models, 35 plus API routers, 9 report engines, 3 apps, 2 production servers, 10 plus ops workflows.")
    cyl = lambda x, y, c: (f'<rect x="{x+6}" y="{y}" width="16" height="8" fill="#888"/><rect x="{x}" y="{y+8}" width="28" height="46" rx="6" fill="{c}"/>'
                           f'<rect x="{x+4}" y="{y+22}" width="20" height="6" fill="#ffffff" opacity=".8"/>')
    gas_scene = f'''
<rect x="0" y="0" width="420" height="300" fill="#2b1442"/>
<rect x="0" y="230" width="420" height="70" fill="#3a3550"/><rect x="0" y="226" width="420" height="6" fill="#56506e"/>
{"".join(f'<rect x="{i*60}" y="262" width="30" height="5" fill="#ffd166"/>' for i in range(8))}
<rect x="20" y="80" width="170" height="146" fill="#55309a"/><rect x="20" y="70" width="170" height="14" fill="#7a4cd1"/>
<rect x="40" y="96" width="130" height="22" fill="#ff5c8a"/>{text(105,112,"GAS AGENCY",12,"#ffffff","middle")}
<rect x="80" y="160" width="50" height="66" fill="#2b1442"/>
{cyl(210,170,"#ff5c8a")}{cyl(244,170,"#ff5c8a")}{cyl(278,170,"#5fd3ff")}{cyl(312,170,"#ff5c8a")}
<g class="flame"><rect x="356" y="182" width="10" height="16" fill="#ffd166"/><rect x="359" y="176" width="6" height="8" fill="#ff9f5c"/></g>
<g class="drive">
<rect x="0" y="236" width="90" height="34" fill="#d93a5e"/><rect x="90" y="246" width="34" height="24" fill="#f4f4f4"/><rect x="98" y="250" width="18" height="10" fill="#5fd3ff"/>
{cyl(8,206,"#ff5c8a")}{cyl(40,206,"#ff5c8a")}
<rect x="14" y="268" width="16" height="16" fill="#111"/><rect x="96" y="268" width="16" height="16" fill="#111"/>
</g>
'''
    quest_card("quest-gaspro.svg", "GASPRO PLUS", "BOSS 2 · MULTI-TENANT SAAS · PRIVATE REPO", PINK, gas_scene,
               [("55+", "BACKEND MODULES", PINK), ("1", "SCHEMA PER AGENCY", MINT), ("4", "ROLE LEVELS", GOLD),
                ("2X", "DOUBLE-ENTRY BOOKS", SKY), ("3", "TEST SUITES", VIOLET), ("GST", "TAX REPORTING", ORANGE)],
               "Boss 2: GasPro Plus, a live multi-tenant SaaS for LPG gas agencies. 55 plus backend modules, one schema per agency, four role levels, double-entry accounting, three test suites, GST reporting.")


# ---------------------------------------------------------------- inventory (skill icons)
def icon_path(slug):
    with open(os.path.join(ICONS_DIR, f"{slug}.svg")) as f:
        s = f.read()
    return re.search(r' d="([^"]+)"', s).group(1)


def readable(hexcolor):
    h = hexcolor.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
    return "#ffffff" if lum < 0.35 else "#" + h


def build_inventory():
    groups = [
        ("BACKEND & DATA", "LEGENDARY", GOLD, [("python", "Python", "3776AB"), ("fastapi", "FastAPI", "009688"), ("sqlalchemy", "SQLAlchemy", "D71F00"),
                                             ("postgresql", "PostgreSQL", "4169E1"), ("redis", "Redis", "FF4438"), ("nodedotjs", "Node.js", "5FA04E"),
                                             ("typescript", "TypeScript", "3178C6"), ("pytest", "pytest", "0A9EDC")]),
        ("APPS & CLIENTS", "EPIC", VIOLET, [("nextdotjs", "Next.js", "000000"), ("react", "React", "61DAFB"), ("expo", "Expo / RN", "000020"),
                                           ("flutter", "Flutter", "02569B"), ("tauri", "Tauri", "24C8DB"), ("rust", "Rust", "000000"),
                                           ("svelte", "Svelte", "FF3E00"), ("vitest", "Vitest", "6E9F18")]),
        ("INFRA & OPS", "EPIC", SKY, [("docker", "Docker", "2496ED"), ("kubernetes", "Kubernetes", "326CE5"), ("nginx", "Nginx", "009639"),
                                      ("githubactions", "Actions", "2088FF"), ("grafana", "Grafana", "F46800"), ("linux", "Linux", "FCC624"),
                                      ("gnubash", "Bash", "4EAA25"), ("openwrt", "OpenWrt", "00B5E2")]),
        ("AI & SPECIAL ITEMS", "MYTHIC", PINK, [("claude", "Claude", "D97757"), ("ollama", "Ollama", "000000"), ("huggingface", "Hugging Face", "FFD21E"),
                                              ("tensorflow", "TF Lite", "FF6F00"), ("opencv", "OpenCV", "5C3EE8"), ("go", "Go", "00ADD8"),
                                              ("apachekafka", "Kafka", "231F20"), ("git", "Git", "F05032")]),
    ]
    body = frame(1000, 600) + text(44, 56, "INVENTORY", 20, GOLD) + text(956, 56, "32 / 32 SLOTS EQUIPPED", 14, MINT, "end")
    y = 82
    d = 0
    for gname, rarity, color, items in groups:
        body += text(44, y + 18, gname, 14, "#ffffff") + text(956, y + 18, rarity, 12, color, "end")
        for i, (slug, label, hexc) in enumerate(items):
            x = 44 + i * 115
            col = readable("#" + hexc)
            body += (f'<g class="pop" style="animation-delay:{d*0.05:.2f}s">'
                     f'<rect x="{x}" y="{y+28}" width="102" height="92" rx="6" fill="#151034" stroke="{color}" stroke-width="2"/>'
                     f'<rect x="{x+4}" y="{y+32}" width="94" height="4" fill="{color}" opacity=".25"/>'
                     f'<g transform="translate({x+33} {y+42}) scale(1.5)"><path d="{icon_path(slug)}" fill="{col}"/></g>'
                     + text(x + 51, y + 110, label, 11, INK, "middle") + '</g>')
            d += 1
        y += 128
    style = ".pop{animation:pop .4s ease-out both;transform-box:fill-box;transform-origin:center}@keyframes pop{from{opacity:0;transform:scale(.7)}to{opacity:1;transform:none}}"
    write("inventory.svg", svg(1000, 600, body, "Inventory of tools: Python, FastAPI, SQLAlchemy, PostgreSQL, Redis, Node.js, TypeScript, pytest, Next.js, React, Expo, Flutter, Tauri, Rust, Svelte, Vitest, Docker, Kubernetes, Nginx, GitHub Actions, Grafana, Linux, Bash, OpenWrt, Claude, Ollama, Hugging Face, TensorFlow Lite, OpenCV, Go, Kafka, Git", style, crisp=False))


# ---------------------------------------------------------------- achievements
ICONS8 = {
    "ship": ["...X....", "...XX...", "...X....", ".XXXXXX.", "XXXXXXXX", ".XXXXXX.", "XXXXXXXX", "........"],
    "bldg": ["XXXXXXXX", "X.X..X.X", "XXXXXXXX", "X.X..X.X", "XXXXXXXX", "X.X..X.X", "XXXXXXXX", "XXX..XXX"],
    "book": [".XXXXXX.", "X......X", "X.XXXX.X", "X......X", "X.XXXX.X", "X......X", "X.XXX..X", ".XXXXXX."],
    "phone": ["..XXXX..", "..X..X..", "..X..X..", "..X..X..", "..X..X..", "..XXXX..", "..X.XX..", "..XXXX.."],
    "ant": ["X......X", ".X....X.", "..X..X..", "...XX...", "...XX...", "...XX...", "..XXXX..", ".XXXXXX."],
    "shield": ["XXXXXXXX", "X......X", "X..XX..X", "X.XXXX.X", "X..XX..X", ".X....X.", "..X..X..", "...XX..."],
    "chip": [".X.X.X..", "XXXXXXX.", ".X...X..", "XX.X.XX.", ".X...X..", "XXXXXXX.", ".X.X.X..", "........"],
    "bot": ["...XX...", "XXXXXXXX", "X.XXXX.X", "XXXXXXXX", "XX....XX", "XXXXXXXX", "..X..X..", "..X..X.."],
    "chart": ["X.......", "X.....X.", "X....XX.", "X.X.XXX.", "X.XXXXX.", "XXXXXXX.", "XXXXXXXX", "........"],
    "disk": ["XXXXXXX.", "X.XXX.XX", "X.XXX..X", "X......X", "X.XXXX.X", "X.X..X.X", "X.XXXX.X", "XXXXXXXX"],
    "check": ["........", "......XX", ".....XX.", "X...XX..", "XX.XX...", ".XXX....", "..X.....", "........"],
    "globe": ["..XXXX..", ".X.XX.X.", "X..XX..X", "XXXXXXXX", "X..XX..X", "X..XX..X", ".X.XX.X.", "..XXXX.."],
}


def build_achievements():
    ach = [("ship", "PORT CAPTAIN", "Ferry ticketing used", "at the counter daily", SKY),
           ("bldg", "TENANT TAMER", "One database schema", "per gas agency", MINT),
           ("book", "LEDGER LORD", "Double-entry accounting", "core with GST reports", GOLD),
           ("phone", "POCKET DEPLOY", "Passenger + staff", "mobile apps", ORANGE),
           ("ant", "ROUTER WHISPERER", "OpenWrt SD-WAN,", "5G modems, mesh Wi-Fi", PINK),
           ("shield", "ZERO TRUST", "LLM security gateway", "with PII masking", VIOLET),
           ("chip", "LOCAL HERO", "Local-first AI with", "vision + RAG", MINT),
           ("bot", "AI-NATIVE", "Ships daily with", "coding agents", SKY),
           ("chart", "REPORT FORGE", "9 report engines,", "emailed on schedule", GOLD),
           ("disk", "BACKUP KEEPER", "Nightly backups +", "replication monitors", ORANGE),
           ("check", "TEST PILOT", "pytest, Vitest and", "Playwright suites", PINK),
           ("globe", "POLYGLOT", "Python, TS, Rust,", "Dart and Go shipped", VIOLET)]
    tiles = []
    for i, (ic, t, l1, l2, c) in enumerate(ach):
        col, row = i % 4, i // 4
        x, y = 20 + col * 245, 70 + row * 150
        icon = "".join(f'<rect x="{x+16+cx*5}" y="{y+18+cy*5}" width="5" height="5" fill="{c}"/>'
                       for cy, r in enumerate(ICONS8[ic]) for cx, ch in enumerate(r) if ch == "X")
        tiles.append(f'<g class="pop" style="animation-delay:{i*0.25:.2f}s">'
                     f'<rect x="{x}" y="{y}" width="225" height="130" rx="6" fill="#151034" stroke="{c}" stroke-width="3"/>'
                     f'<rect x="{x+12}" y="{y+14}" width="48" height="48" rx="4" fill="#0b0820" stroke="{c}" stroke-width="2"/>{icon}'
                     + text(x + 70, y + 34, t, 14, c) + text(x + 70, y + 54, "UNLOCKED", 11, DIM)
                     + text(x + 14, y + 90, l1, 13, INK) + text(x + 14, y + 110, l2, 13, INK) + '</g>')
    trophy = ["XXXXXXXX", "X.XXXX.X", "X.XXXX.X", ".XXXXXX.", "..XXXX..", "...XX...", "..XXXX..", ".XXXXXX."]
    tr = "".join(f'<rect x="{20+c*3}" y="{22+r*3}" width="3" height="3" fill="{GOLD}"/>' for r, row in enumerate(trophy) for c, ch in enumerate(row) if ch == "X")
    style = (".pop{animation:pop .5s ease-out both;transform-box:fill-box;transform-origin:center}@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}"
             ".sweep{animation:sw 5s 3s linear infinite}@keyframes sw{from{transform:translateX(-300px)}to{transform:translateX(1200px)}}")
    body = (f'<defs><linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="#fff" stop-opacity="0.16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
            f'<rect width="1000" height="530" rx="10" fill="{BG}"/>{tr}' + text(52, 44, "ACHIEVEMENTS UNLOCKED", 20, GOLD)
            + text(980, 44, "12 UNLOCKED", 16, MINT, "end") + "".join(tiles)
            + '<rect x="0" y="60" width="200" height="470" fill="url(#shine)" class="sweep"/>')
    write("achievements.svg", svg(1000, 530, body, "Twelve achievements unlocked, from Port Captain to Polyglot", style))


# ---------------------------------------------------------------- controller (how I play)
def build_controller():
    style = (".pa{animation:pa 4s steps(1) infinite}.pb{animation:pa 4s 1s steps(1) infinite}.px{animation:pa 4s 2s steps(1) infinite}.py{animation:pa 4s 3s steps(1) infinite}"
             "@keyframes pa{0%,20%{opacity:1}21%,100%{opacity:0}}"
             ".dpad{animation:dp 4s steps(1) infinite}@keyframes dp{0%,24%{fill:#7cffcb}25%,100%{fill:#3b3375}}")
    pad = (f'<rect x="300" y="80" width="400" height="190" rx="90" fill="#2a2466" stroke="#140c24" stroke-width="6"/>'
           f'<rect x="330" y="100" width="340" height="40" rx="20" fill="#34307a"/>'
           # dpad
           f'<rect x="370" y="150" width="30" height="90" fill="#3b3375"/><rect x="340" y="180" width="90" height="30" fill="#3b3375"/>'
           f'<rect x="370" y="150" width="30" height="28" fill="#3b3375" class="dpad"/>'
           # buttons
           f'<circle cx="620" cy="160" r="17" fill="{MINT}"/><circle cx="586" cy="194" r="17" fill="{GOLD}"/><circle cx="654" cy="194" r="17" fill="{PINK}"/><circle cx="620" cy="228" r="17" fill="{SKY}"/>'
           + text(620, 166, "A", 16, BG, "middle") + text(586, 200, "X", 16, BG, "middle") + text(654, 200, "B", 16, BG, "middle") + text(620, 234, "Y", 16, BG, "middle")
           + f'<circle cx="620" cy="160" r="21" fill="none" stroke="#fff" stroke-width="4" class="pa"/>'
           f'<circle cx="654" cy="194" r="21" fill="none" stroke="#fff" stroke-width="4" class="pb"/>'
           f'<circle cx="586" cy="194" r="21" fill="none" stroke="#fff" stroke-width="4" class="px"/>'
           f'<circle cx="620" cy="228" r="21" fill="none" stroke="#fff" stroke-width="4" class="py"/>'
           f'<rect x="470" y="214" width="26" height="10" rx="5" fill="#5a54a8"/><rect x="506" y="214" width="26" height="10" rx="5" fill="#5a54a8"/>')
    labels = [(60, 120, "D-PAD", "Design the data model first", MINT, (340, 165)),
              (60, 210, "START", "Ship small, ship often", GOLD, (483, 219)),
              (60, 300, "SELECT", "Pick boring, proven tools", DIM, (519, 224)),
              (720, 110, "A  BUILD", "Pair with AI coding agents", MINT, (640, 160)),
              (720, 180, "B  TEST", "pytest, Vitest, Playwright", PINK, (672, 194)),
              (720, 250, "X  REVIEW", "Read every diff before merge", GOLD, (566, 194)),
              (720, 320, "Y  OPERATE", "Backups, monitors, rollbacks", SKY, (620, 246))]
    lab = ""
    for x, y, k, v, c, (px, py) in labels:
        anchor_x = x + 220 if x < 300 else x - 10
        lab += f'<path d="M {anchor_x} {y-6} L {px} {py}" stroke="{c}" stroke-width="2" stroke-dasharray="4 4" fill="none" opacity=".7"/>'
        lab += text(x, y - 10, k, 14, c) + text(x, y + 10, v, 13, INK)
    body = frame(1000, 360) + text(44, 52, "GAME MANUAL · CONTROLS", 20, GOLD) + pad + lab
    write("controller.svg", svg(1000, 360, body, "Controls: design the data model first, ship small, pick proven tools, build with AI agents, test, review every diff, operate with backups and monitors", style, crisp=False))


# ---------------------------------------------------------------- continue
def build_continue():
    style = (".blink{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"
             ".n{opacity:0;animation:cd 10s steps(1) infinite}@keyframes cd{0%{opacity:1}10%{opacity:0}100%{opacity:0}}"
             ".coin{animation:spin 1.2s steps(4) infinite;transform-box:fill-box;transform-origin:center}@keyframes spin{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.15)}}")
    nums = "".join(f'<text x="720" y="70" class="m n" font-size="44" fill="{GOLD}" text-anchor="middle" style="animation-delay:{i}s">{n}</text>' for i, n in enumerate(range(9, -1, -1)))
    body = (f'<rect width="1000" height="190" rx="10" fill="#07051a"/>' + text(500, 70, "CONTINUE?", 44, PINK, "middle", 'letter-spacing="6"') + nums
            + f'<g class="coin"><rect x="262" y="104" width="26" height="34" rx="4" fill="{GOLD}"/><rect x="271" y="112" width="8" height="18" fill="#e0a800"/></g>'
            + text(306, 130, "INSERT COIN: CLICK TO SEND AN EMAIL", 20, MINT, extra='class="m blink" letter-spacing="2"')
            + text(500, 170, "THANKS FOR PLAYING", 13, DIM, "middle", 'letter-spacing="4"'))
    write("continue.svg", svg(1000, 190, body, "Continue? Insert coin: click to send an email. Thanks for playing.", style))


# ---------------------------------------------------------------- scoreboard placeholder (replaced daily by the workflow)
if __name__ == "__main__":
    build_hero(); build_dialogue(); build_character(); build_worldmap(); build_quests(); build_inventory()
    build_achievements(); build_controller(); build_continue()
    build_button("btn-email.svg", "SAY HI", "aryantuntune42@gmail.com", PINK)
    build_button("btn-portfolio.svg", "WORLD MAP", "aryantuntune.tech", MINT)
    build_button("btn-resume.svg", "SIDE QUESTS", "all public repos", GOLD)
    banners = [("banner-story.svg", "STAGE 1", "STORY MODE", "where I've been", SKY),
               ("banner-character.svg", "STAGE 2", "CHARACTER SELECT", "who you're playing with", GOLD),
               ("banner-main.svg", "STAGE 3", "MAIN QUESTS", "cleared, running in production", PINK),
               ("banner-side.svg", "STAGE 4", "SIDE QUESTS", "open source and experiments", MINT),
               ("banner-inventory.svg", "STAGE 5", "INVENTORY", "tools I actually use", VIOLET),
               ("banner-achievements.svg", "STAGE 6", "ACHIEVEMENTS", "milestones unlocked", GOLD),
               ("banner-manual.svg", "STAGE 7", "GAME MANUAL", "how I work", SKY),
               ("banner-arcade.svg", "BONUS STAGE", "CONTRIBUTION ARCADE", "updated every day", ORANGE)]
    for b in banners:
        build_banner(*b)
    print("built", len(os.listdir(OUT)), "files")
