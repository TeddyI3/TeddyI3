#!/usr/bin/env python3
"""Draws the animated images of the profile page.

    python3 assets/build.py          # needs fonttools, brotli, Barlow Condensed and Noto Serif CJK JP

Each image is one SVG that also works inside an <img>: CSS animation only, no script, fonts
embedded as subsets. With "reduce motion" on, every image is still and complete.
"""
import base64, html, io, math, random, re, subprocess, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

OUT = Path(__file__).parent
BG, ORANGE, TEAL, RED, CREAM, DIM = '#070504', '#FF9A1F', '#55C4B2', '#F0402F', '#F6EBDD', '#B58E62'
LATIN = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ·-–&/.:,+→%$_~#()<>'


def font_file(query):
    path, index = subprocess.run(['fc-match', '-f', '%{file}|%{index}', query], capture_output=True, text=True, check=True).stdout.split('|')
    return path, int(index)


SANS, SERIF = font_file('Barlow Condensed:bold'), font_file('Noto Serif CJK JP:weight=210')
_sans = TTFont(SANS[0])
_cmap, _hmtx, _upm = _sans.getBestCmap(), _sans['hmtx'], _sans['head'].unitsPerEm


def wide(text, size):
    return sum(_hmtx[_cmap[ord(c)]][0] for c in text) * size / _upm


def face(source, chars, family):
    """A subset as a data URI, renamed inside as the OFL asks of a modified font."""
    font = TTFont(source[0], fontNumber=source[1] if source[0].endswith('.ttc') else -1)
    o = subset.Options()
    o.flavor, o.layout_features, o.hinting, o.name_IDs, o.notdef_outline = 'woff2', ['kern'], False, [0, 1, 2, 4, 6, 13, 14], True
    s = subset.Subsetter(o)
    s.populate(text=chars)
    s.subset(font)
    for rec in list(font['name'].names):
        if rec.nameID in (1, 4, 6):
            rec.string = family.replace(' ', '') if rec.nameID == 6 else family
    if 'CFF ' in font:
        cff = font['CFF '].cff
        cff.fontNames = [family.replace(' ', '')]
        for k in ('FullName', 'FamilyName'):
            if k in cff.topDictIndex[0].rawDict:
                cff.topDictIndex[0].rawDict[k] = family
    font.flavor = 'woff2'
    b = io.BytesIO()
    font.save(b)
    return base64.b64encode(b.getvalue()).decode()


def save(name, w, h, title, body, css='', defs=''):
    latin, serif = set(LATIN), set()
    for attrs, content in re.findall(r'<text([^>]*)>(.*?)</text>', body, re.S):
        chars = html.unescape(re.sub(r'<[^>]+>', '', content))
        (serif if re.search(r'class="[^"]*\bk\b', attrs) else latin).update(chars)
    fonts = f'@font-face{{font-family:c;font-weight:700;src:url(data:font/woff2;base64,{face(SANS, "".join(sorted(latin)), "Profile Condensed")})}}'
    if serif:
        fonts += f'\n@font-face{{font-family:k;font-weight:700;src:url(data:font/woff2;base64,{face(SERIF, "".join(sorted(serif)), "Profile Serif")})}}'
    out = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">{html.escape(title)}</title>
<style>
text{{font:700 28px c,'Barlow Condensed','Arial Narrow',Arial,sans-serif;fill:{ORANGE}}}
.k{{font-family:k,'Hiragino Mincho ProN','Yu Mincho','Noto Serif CJK JP',serif}}
.m{{text-anchor:middle}}.e{{text-anchor:end}}.i{{fill:{BG}}}.t{{fill:{TEAL}}}.r{{fill:{RED}}}.c{{fill:{CREAM}}}.d{{fill:{DIM}}}
{css.strip()}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>{defs}</defs>
{body}
<style>
{fonts}
</style>
</svg>
'''
    (OUT / f'{name}.svg').write_text(out)
    print(f'{name}.svg {len(out.encode()) / 1024:.0f} KB')


def kf(name, stops):
    return f'@keyframes {name}{{' + ''.join(f'{at}%{{{css}}}' for at, css in stops.items()) + '}\n'


def timed(name, loop, stops, timing='step-end'):
    """The animation of one element, with the moments given in seconds of the loop."""
    return f'.{name}{{animation:{name} {loop}s {timing} infinite}}' + kf(name, {round(100 * at / loop, 2): css for at, css in stops.items()})


def windows(prefix, cuts):
    """Keyframes that show one element per time window; cuts are percentages from 0 to 100."""
    css = ''
    for n, (a, b) in enumerate(zip(cuts, cuts[1:]), 1):
        stops = {0: f'opacity:{int(a == 0)}'}
        if a:
            stops[a] = 'opacity:1'
        stops[b] = f'opacity:{int(b == 100)}'
        css += kf(f'{prefix}{n}', stops)
    return css


def since(at, loop):
    """The delay that starts a loop at that second, with the first turn already under way."""
    return f'animation-delay:{at - loop:.2f}s'


def hexagon(cx, cy, r):
    return 'M' + 'L'.join(f'{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}' for a in (math.pi / 6 + math.pi / 3 * k for k in range(6))) + 'Z'


HEX = '<pattern id="{id}" width="55.43" height="96" patternUnits="userSpaceOnUse"><path d="M0 16L27.71 0L55.43 16V48L27.71 64L0 48ZM27.71 64V96" fill="none" stroke="{colour}" stroke-width="1.6"/></pattern>'


def panel(w, h, art, id='h'):
    """A black panel over a faint honeycomb."""
    return f'<g clip-path="url(#all)"><rect width="{w}" height="{h}" fill="{BG}"/><rect width="{w}" height="{h}" fill="url(#{id})" opacity=".13"/>{art}</g>'


def panel_defs(w, h):
    return HEX.format(id='h', colour=ORANGE) + f'<clipPath id="all"><rect width="{w}" height="{h}" rx="10"/></clipPath>'


# ---------------------------------------------------------------- the MAGI screen: a test, from recon to fix

def magi():
    W, H, LOOP = 840, 436, 12
    dev, hum, pen = 'M288 26H552V106L508 150H332L288 106Z', 'M58 188H288L332 232V310H58Z', 'M552 188H782V310H508V232Z'
    cuts = [0, 16.67, 46.67, 61.67, 91.67, 100]            # recon, intrusion, report, fix, approved
    rnd = random.Random(13)

    def node(id, d, box, origin, start, label, x, y, still=''):
        """A node whose cells turn red one after the other, moving away from the origin."""
        (x0, y0, x1, y1), cols, rows = box, 12, 6
        cw, ch = (x1 - x0) / cols, (y1 - y0) / rows
        cells = [(x0 + c * cw, y0 + r * ch) for r in range(rows) for c in range(cols)]
        dist = lambda p: math.hypot(p[0] + cw / 2 - origin[0], p[1] + ch / 2 - origin[1])
        far, when = max(map(dist, cells)), {}
        for p in cells:
            at = start + 1.3 * min(1, max(0, dist(p) / far + rnd.uniform(-.13, .13)))
            when.setdefault(round(at, 1), []).append(f'M{p[0]:.5g} {p[1]:.5g}h{cw + .8:.4g}v{ch + .8:.4g}h-{cw + .8:.4g}z')
        red = ''.join(f'<path class="z" style="animation-delay:{at:.1f}s" d="{"".join(c)}"/>' for at, c in sorted(when.items()))
        grid = ''.join(f'M{x0 + c * cw:.5g} {y0}V{y1}' for c in range(1, cols)) + ''.join(f'M{x0} {y0 + r * ch:.5g}H{x1}' for r in range(1, rows))
        return (f'<path d="{d}" stroke="{ORANGE}" stroke-width="13"/><g clip-path="url(#{id})"><path d="{d}" fill="{TEAL}"/>{still}{red}<path d="{grid}" stroke="{BG}" stroke-opacity=".17"/></g>'
                f'<path d="{d}" fill="none" stroke="{BG}" stroke-width="7"/><text class="i m" x="{x}" y="{y}" style="font-size:43px">{label}</text>')

    def title(x, kanji):
        rules = ''.join(f'M{x - 86} {y}h172' for y in (28, 35, 91, 98))
        return f'<path d="{rules}" stroke="{ORANGE}" stroke-width="3"/><text class="k m" x="{x}" y="79" style="font-size:44px;letter-spacing:16px" dx="8">{kanji}</text>'

    status = ''
    for n, (word, colour, solid) in enumerate([('審議中', TEAL, 0), ('侵入', RED, 1), ('報告', ORANGE, 1), ('修正', TEAL, 0), ('承認', TEAL, 1)], 1):
        box = f'<path d="M612 114h168v50h-168z" fill="{colour}"/>' if solid else f'<path d="M612 114h168v50h-168zM618 120h156v38h-156z" fill="none" stroke="{colour}" stroke-width="3"/>'
        status += f'<g class="s s{n}">{box}<text class="k m" x="696" y="150" style="font-size:30px;fill:{BG if solid else colour}">{word}</text></g>'
    steps = ''
    for n, (word, colour) in enumerate([('RECON', ORANGE), ('INTRUSION', RED), ('REPORT', ORANGE), ('FIX', TEAL)]):
        x = 58 + 183 * n
        d = f'M{x} 350h160l14 21l-14 21h-160l14 -21z'
        steps += (f'<path d="{d}" fill="{BG}" stroke="{ORANGE}" stroke-opacity=".45" stroke-width="2"/><text class="m d" x="{x + 88}" y="381" style="font-size:29px">{word}</text>'
                  f'<g class="p p{n + 1}"><path d="{d}" fill="{colour}"/><text class="i m" x="{x + 88}" y="381" style="font-size:29px">{word}</text></g>')
    wires = ''.join(f'<path d="{d}" stroke="{ORANGE}" stroke-width="9"/><path class="w" style="animation-delay:{at}s" d="{d}" stroke="{RED}" stroke-width="9"/><path class="f" d="{d}" stroke="{BG}" stroke-width="3"/>'
                    for d, at in [('M534 122V212', 3.1), ('M306 122V212', 4.3), ('M508 272H332', 3.4)])
    name = ''.join(f'<text class="m {c}" x="420" y="227" style="font-size:51px">TEDDYI3</text>' for c in ('r g g1', 't g g2', ''))
    art = f'''<rect class="alarm" width="{W}" height="{H}" fill="url(#hr)"/>
<g class="tapes"><g class="tape"><rect x="-28" width="900" height="11" fill="url(#hz)"/><rect x="-28" y="{H - 11}" width="900" height="11" fill="url(#hz)"/></g></g>
{wires}
{node('a', dev, (288, 26, 552, 150), (534, 150), 3.1, 'DEVELOPER·2', 420, 103)}
{node('b', hum, (58, 188, 332, 310), (332, 240), 4.2, 'HUMAN·3', 190, 265)}
{node('c', pen, (508, 188, 782, 310), (782, 310), 2, 'PENTESTER·1', 652, 265, f'<path class="still" d="{pen}" fill="{RED}"/>')}
{name}{title(144, '提訴')}{title(696, '決議')}
<text class="m" x="144" y="131">CODE:443</text><text class="m" x="144" y="162">EX_DEV:ON</text>
{status}
{steps}
<path d="M58 412H782" stroke="{ORANGE}" stroke-opacity=".25" stroke-width="4"/><path class="run" d="M58 412H782" stroke="{ORANGE}" stroke-width="4"/>
<rect class="beam" x="-120" width="120" height="{H}" fill="url(#beam)"/>'''
    css = f'''.z,.w,.g,.s,.p,.alarm,.tapes,.still{{opacity:0}}.s5{{opacity:1}}
.z{{fill:{RED};animation:z {LOOP}s step-end infinite}}.w{{animation:w {LOOP}s step-end infinite}}
{kf('z', {0: 'opacity:1;fill:#FFE9C9', 1: f'opacity:1;fill:{RED}', 45: 'opacity:1;fill:#D6FFF7', 46.2: 'opacity:0', 100: 'opacity:0'})}{kf('w', {0: 'opacity:1', 45: 'opacity:0', 100: 'opacity:0'})}
.f{{stroke-dasharray:5 17;animation:f 1.1s linear infinite}}{kf('f', {100: 'stroke-dashoffset:-22'})}
.beam{{animation:beam {LOOP}s linear infinite}}{kf('beam', {'16,100': 'transform:translateX(970px)'}).replace('16,100%', '16%,100%')}
.alarm{{animation:alarm {LOOP}s linear infinite}}{kf('alarm', {0: 'opacity:0', 16: 'opacity:0', 20: 'opacity:.5', 46: 'opacity:.5', 58: 'opacity:0'})}
.tapes{{animation:tapes {LOOP}s step-end infinite}}{kf('tapes', {0: 'opacity:0', cuts[1]: 'opacity:1', cuts[2]: 'opacity:0'})}
.tape{{animation:tape 1s linear infinite}}{kf('tape', {100: 'transform:translateX(28px)'})}
.g1{{transform:translate(-6px,3px);animation:g {LOOP}s step-end infinite}}.g2{{transform:translate(6px,-3px);animation:g {LOOP}s .05s step-end infinite}}
{kf('g', {0: 'opacity:0', 17: 'opacity:1', 18.4: 'opacity:0', 26: 'opacity:1', 27.4: 'opacity:0', 35: 'opacity:1', 36: 'opacity:0', 43: 'opacity:1', 44.6: 'opacity:0'})}
{"".join(f".s{n}{{animation:s{n} {LOOP}s step-end infinite}}" for n in range(1, 6))}{windows('s', cuts)}
.s2 text{{animation:blink .9s step-end infinite}}{kf('blink', {60: 'opacity:.25'})}
{"".join(f".p{n}{{animation:p{n} {LOOP}s step-end infinite}}" for n in range(1, 5))}{windows('p', [0, *cuts[1:4], 100])}
.run{{transform-origin:58px 0;animation:run {LOOP}s linear infinite}}{kf('run', {0: 'transform:scaleX(0)'})}
@media (prefers-reduced-motion:reduce){{.still{{opacity:1}}}}'''
    defs = panel_defs(W, H) + HEX.format(id='hr', colour=RED) + (
        f'<pattern id="hz" width="28" height="11" patternUnits="userSpaceOnUse"><path d="M0 11L11 0H25L14 11Z" fill="{RED}"/></pattern>'
        f'<linearGradient id="beam"><stop offset="0" stop-color="{TEAL}" stop-opacity="0"/><stop offset=".96" stop-color="{TEAL}" stop-opacity=".3"/><stop offset=".97" stop-color="{CREAM}" stop-opacity=".9"/><stop offset="1" stop-color="{CREAM}" stop-opacity=".9"/></linearGradient>'
        + ''.join(f'<clipPath id="{i}"><path d="{d}"/></clipPath>' for i, d in (('a', dev), ('b', hum), ('c', pen))))
    save('magi', W, H, 'The MAGI of TeddyI3: an intrusion spreads through the three nodes, then it is reported and fixed', panel(W, H, art), css, defs)


# ---------------------------------------------------------------- the three buttons

def button(n, name, colour, motif, css):
    chevrons = ''.join(f'<path class="v" style="animation-delay:{i * .18:.2f}s" d="M713 {22 + 17 * i}l15 14l15 -14" fill="none" stroke="{colour}" stroke-width="6"/>' for i in range(3))
    save(f'node-{n}', 780, 92, f'{name} {n}', f'''<path d="M1.5 1.5H778.5V61L749 90.5H1.5Z" fill="{BG}" stroke="{colour}" stroke-width="3"/>
<path d="M0 0H338L306 92H0Z" fill="{colour}"/><text class="i" x="24" y="65" style="font-size:55px">{name}·{n}</text>
{motif}{chevrons}''', '.v{animation:v 1.6s ease-in-out infinite}' + kf('v', {0: 'opacity:.25', 35: 'opacity:1', 100: 'opacity:.25'}) + css)


def buttons():
    # 1: a port scan; what is open stands up and stays red
    ticks = f'<path d="{"".join(f"M{366 + 10.2 * i:.1f} 40v12" for i in range(32))}" stroke="{ORANGE}" stroke-opacity=".5" stroke-width="5"/>'
    rise = ''
    for i in (3, 8, 9, 16, 22, 27):
        at = .1 + i * .077
        ticks += f'<path class="o o{i}" d="M{366 + 10.2 * i:.1f} 22v48" stroke="{RED}" stroke-width="6"/>'
        rise += timed(f'o{i}', 5, {0: 'transform:scaleY(0)', at: 'transform:scaleY(0)', at + .2: 'transform:scaleY(1.2)', at + .4: 'transform:none', 4.6: 'transform:none', 4.85: 'transform:scaleY(0)', 5: 'transform:scaleY(0)'}, 'linear')
    button(1, 'PENTESTER', RED, ticks + f'<path class="scan" d="M360 12V80" stroke="{CREAM}" stroke-width="3"/>',
           '.o{transform-origin:0 46px}' + rise
           + '.scan{opacity:0;animation:scan 5s linear infinite}' + kf('scan', {0: 'opacity:1;transform:none', 50: 'opacity:1;transform:translateX(332px)', 50.1: 'opacity:0;transform:translateX(332px)', 100: 'opacity:0;transform:none'}))
    # 2: code being written
    words, typing, t = '', '', .2
    for r, row in enumerate([[(0, 46, ORANGE), (54, 88, TEAL), (150, 30, CREAM)], [(26, 70, CREAM), (104, 40, ORANGE), (152, 112, TEAL), (272, 26, CREAM)], [(26, 34, ORANGE), (68, 120, TEAL), (196, 58, CREAM)]]):
        for x, w, colour in row:
            id = f'u{r}{x}'
            words += f'<path class="{id}" style="transform-origin:{366 + x}px 0" d="M{366 + x} {25 + 21 * r}h{w}" stroke="{colour}" stroke-width="9"/>'
            typing += timed(id, 6, {0: 'transform:scaleX(0)', t: 'transform:scaleX(0)', t + .24: 'transform:none', 5.6: 'transform:none;opacity:1', 5.8: 'transform:none;opacity:0', 6: 'transform:scaleX(0);opacity:0'}, 'linear')
            t += .27
    button(2, 'DEVELOPER', TEAL, words + f'<path class="cur" d="M632 57v20" stroke="{CREAM}" stroke-width="9"/>',
           typing
           + '.cur{animation:cur 1s step-end infinite}' + kf('cur', {55: 'opacity:0'}))
    # 3: a heartbeat
    trace = 'M362 46' + 'h22l7 -9l7 9h8l5 7l9 -40l11 56l7 -23h9l9 -12l9 12' * 3 + 'h20'
    button(3, 'HUMAN', ORANGE, f'<path d="{trace}" fill="none" stroke="{ORANGE}" stroke-opacity=".28" stroke-width="3"/><path class="ecg" pathLength="100" d="{trace}" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linejoin="round"/>',
           '.ecg{animation:ecg 2.8s linear infinite}' + kf('ecg', {0: 'stroke-dasharray:26 200;stroke-dashoffset:26', 100: 'stroke-dasharray:26 200;stroke-dashoffset:-100'}))


# ---------------------------------------------------------------- pentester: the way in

def attack_path():
    W, H, LOOP, cy = 840, 452, 10, 152
    stops = [(92 + 164 * i, .5 + 1.6 * i) for i in range(5)]
    pc = lambda s: round(100 * s / LOOP, 2)
    doc = ''.join(f'<path class="l{i}" d="M-13 {y}h{w}"/>' for i, (y, w) in enumerate([(-14, 14), (-4, 26), (6, 26), (16, 18)]))
    hosts = [(27 * math.cos(a), 27 * math.sin(a)) for a in (math.pi / 3 * k for k in range(6))]
    icons = [
        '<circle r="31"/><circle r="15"/><path d="M-38 0H38M0 -38V38" stroke-width="2"/><path class="spin" d="M0 0L31 0A31 31 0 0 0 15.5 -26.8Z" fill="currentColor" fill-opacity=".55" stroke="none"/>',
        '<rect x="-36" y="-28" width="72" height="56" rx="4"/><path d="M-36 -13H36M-28 -20.5h5M-17 -20.5h5"/><path class="tick" d="M-11 -4L-21 7L-11 18M11 -4L21 7L11 18M5 -6L-5 20"/>',
        ''.join(f'<circle class="ring" style="animation-delay:{-.8 * i:.1f}s" r="38"/>' for i in range(3)) + '<circle r="6" fill="currentColor"/>',
        ''.join(f'<path d="M0 0L{x:.1f} {y:.1f}" stroke-width="3"/>' for x, y in hosts) + f'<rect x="-9" y="-9" width="18" height="18" fill="{BG}"/>'
        + ''.join(f'<path class="host y{i}" d="M{x - 7:.1f} {y - 7:.1f}h14v14h-14z" stroke-width="3"/>' for i, (x, y) in enumerate(hosts)),
        f'<path d="M-24 -34H10L24 -20V34H-24Z"/><path d="M10 -34V-20H24" stroke-width="3"/>{doc}<path class="l4" d="M-4 25l6 6l12 -14" stroke="{TEAL}" stroke-width="5"/>']
    labels = [('RECON', 'NMAP', 'RECON-NG'), ('WEB', 'BURP SUITE', 'SQLMAP'), ('PIVOT', 'SSH', 'SOCKS'), ('INTERNAL', 'METASPLOIT', 'OPENVAS'), ('REPORT', 'MD → DOCX', 'REMEDIATION')]
    art, css = '', ''
    for i, ((cx, at), icon, words) in enumerate(zip(stops, icons, labels)):
        hot, glow = (TEAL, '#0D2723') if i == 4 else (RED, '#2C0E09')
        art += (f'<path class="ping" style="{since(at, LOOP)};transform-origin:{cx}px {cy}px" d="{hexagon(cx, cy, 64)}" fill="none" stroke="{hot}" stroke-width="4"/>'
                f'<path class="x x{i}" d="{hexagon(cx, cy, 64)}" fill="{glow}" stroke="{hot}" stroke-width="5"/><g transform="translate({cx} {cy})"><g class="ic j{i}" fill="none">{icon}</g></g>'
                f'<text class="m c" x="{cx}" y="254" style="font-size:37px">{words[0]}</text><text class="m d" x="{cx}" y="285" style="font-size:27px">{words[1]}</text><text class="m d" x="{cx}" y="314" style="font-size:27px">{words[2]}</text>')
        css += (f'.x{i}{{animation:x{i} {LOOP}s step-end infinite}}' + kf(f'x{i}', {0: f'fill:#120B07;stroke:#7A4A14', pc(at): f'fill:{glow};stroke:{hot}', 95: 'fill:#120B07;stroke:#7A4A14'})
                + f'.j{i}{{animation:j{i} {LOOP}s step-end infinite}}' + kf(f'j{i}', {0: f'color:{DIM};stroke:{DIM}', pc(at): f'color:{CREAM};stroke:{CREAM}', 95: f'color:{DIM};stroke:{DIM}'}))
    x, tags = 22, ''
    for word in ('WAPT', 'ENPT', 'INPT'):
        w = wide(word, 28) + 26
        tags += f'<path d="M{x:.1f} 22h{w:.1f}v36h-{w:.1f}z" fill="{ORANGE}"/><text class="i" x="{x + 13:.1f}" y="50">{word}</text>'
        x += w + 10
    note = 'OWASP METHODOLOGY'
    tags += f'<text class="d e" x="818" y="50">{note}</text><path class="led" d="M{818 - wide(note, 28) - 26:.1f} 32h14v14h-14z" fill="{TEAL}"/>'
    rows = [['RED TEAM', 'VULN ASSESSMENT', 'GOPHISH', 'HARDENING'], ['SAST SONARQUBE', 'SCA SNYK', 'MACOS MALWARE', 'AWARENESS']]
    rnd, k = random.Random(4), 0
    for r, row in enumerate(rows):
        gap, x = 10, 22
        pad = (796 - gap * (len(row) - 1) - sum(wide(w, 28) for w in row)) / len(row)
        for word in row:
            w = wide(word, 28) + pad
            y = 344 + 48 * r
            art += (f'<path class="mod" style="animation-delay:{.9 * k:.1f}s" d="M{x:.1f} {y}h{w:.1f}v38h-{w:.1f}z" fill="{ORANGE}" fill-opacity=".07" stroke="{ORANGE}" stroke-opacity=".5" stroke-width="2"/>'
                    f'<path class="led" style="animation-duration:{rnd.uniform(1.3, 3):.1f}s" d="M{x + pad / 2 - 11:.1f} {y + 13}h12v12h-12z" fill="{TEAL}"/><text class="c" x="{x + pad / 2 + 9:.1f}" y="{y + 29}">{word}</text>')
            x += w + gap
            k += 1
    track = f'<path d="M92 {cy}H748" stroke="#7A4A14" stroke-width="7"/><path class="way" d="M92 {cy}H748" stroke="{RED}" stroke-width="7"/><g class="pkt"><path d="M46 {cy}H92" stroke="{CREAM}" stroke-opacity=".45" stroke-width="7"/><path d="M76 {cy}H96" stroke="{CREAM}" stroke-width="15" stroke-linecap="round"/></g>'
    css += (f'.ic{{stroke:{CREAM};color:{CREAM};stroke-width:4}}.way{{transform-origin:92px 0;animation:way {LOOP}s linear infinite}}' + kf('way', {0: 'transform:scaleX(0)', pc(.5): 'transform:scaleX(0)', pc(6.9): 'transform:scaleX(1)', 95: 'transform:scaleX(1);opacity:1', 95.1: 'opacity:0', 100: 'opacity:0'})
            + f'.pkt{{opacity:0;animation:pkt {LOOP}s linear infinite}}' + kf('pkt', {0: 'opacity:0', pc(.5): 'opacity:1;transform:none', pc(6.9): 'opacity:1;transform:translateX(656px)', pc(6.9) + .1: 'opacity:0'})
            + f'.ping{{opacity:0;animation:ping {LOOP}s ease-out infinite}}' + kf('ping', {0: 'opacity:1;transform:none', 9: 'opacity:0;transform:scale(1.4)', 100: 'opacity:0'})
            + '.spin{animation:spin 2.6s linear infinite}' + kf('spin', {100: 'transform:rotate(360deg)'})
            + '.ring{animation:ring 2.4s linear infinite}' + kf('ring', {0: 'transform:scale(.18);opacity:1', 80: 'opacity:.8', 100: 'transform:scale(1);opacity:0'})
            + '.tick{animation:led 1.1s step-end infinite}.led{animation:led 1.8s step-end infinite}' + kf('led', {60: 'opacity:.25'})
            + f'.host{{fill:{RED}}}' + ''.join(timed(f'y{i}', LOOP, {0: f'fill:{BG}', 5.4 + .2 * i: f'fill:{RED}', 9.5: f'fill:{BG}'}) for i in range(6))
            + ''.join(timed(f'l{i}', LOOP, {0: 'opacity:0', 7 + .25 * i + .2 * (i == 4): 'opacity:1', 9.5: 'opacity:0'}) for i in range(5))
            + '.mod{animation:mod 7.2s ease-out infinite}' + kf('mod', {0: 'fill-opacity:.45', 14: 'fill-opacity:.07'}))
    save('attack-path', W, H, 'Recon, web, pivot, internal network, report: a test moves from node to node', panel(W, H, track + art + tags), css, panel_defs(W, H))


# ---------------------------------------------------------------- pentester: the CTF, drawn from its real numbers

def ctf():
    W, H, LOOP, step = 840, 344, 9, 12
    RANK, TEAMS, SOLVED, TASKS = 58, 589, 113, 126         # 589 teams are exactly 31 × 19 dots
    dot = lambda n: (450 + step * ((n - 1) % 31), 34 + step * ((n - 1) // 31))
    rows = ''.join(f'<path class="row" style="animation-delay:{-4 + .16 * r:.2f}s" d="{"".join("M%d %dh0" % dot(n) for n in range(31 * r + 1, 31 * r + 32) if n != RANK)}"/>' for r in range(19))
    x, y = dot(RANK)
    pitch = 780 / TASKS
    bars = lambda a, b: ''.join(f'M{30 + pitch * i + 2.1:.1f} 304v24' for i in range(a, b))
    lit = ''.join(f'<path class="b{i}" d="{bars(i, min(SOLVED, i + 5))}"/>' for i in range(0, SOLVED, 5))
    art = f'''<text class="c" x="30" y="60" style="font-size:44px">HACK THE BOX</text><text class="d" x="30" y="92" style="font-size:26px">GLOBAL CYBER SKILLS BENCHMARK 2026</text>
<text class="r" x="24" y="246" style="font-size:190px">{RANK}</text><text class="c" x="{32 + wide('58', 190):.0f}" y="204" style="font-size:78px">/{TEAMS}</text><text class="d" x="{38 + wide('58', 190):.0f}" y="246" style="font-size:38px">TEAMS</text>
<g stroke="{TEAL}" stroke-width="7" stroke-linecap="round">{rows}</g>
<path class="hair" d="M432 {y}H828M{x} 18V266" stroke="{RED}" stroke-width="2"/><circle class="blip" cx="{x}" cy="{y}" r="5.5" fill="{RED}"/>
<path class="lock" style="transform-origin:{x}px {y}px" d="M{x - 17} {y - 7}v-10h10M{x + 7} {y - 17}h10v10M{x + 17} {y + 7}v10h-10M{x - 7} {y + 17}h-10v-10" fill="none" stroke="{CREAM}" stroke-width="4" vector-effect="non-scaling-stroke"/>
<text class="c" x="30" y="292" style="font-size:31px">{SOLVED}/{TASKS} CHALLENGES</text><text class="d e" x="810" y="292" style="font-size:31px">66,750 PTS</text>
<path d="{bars(0, TASKS)}" stroke="#3B2A17" stroke-width="4.2"/><g stroke="{ORANGE}" stroke-width="4.2">{lit}</g>'''
    css = (f'.row{{opacity:.6;animation:row 4s ease-in-out infinite}}' + kf('row', {0: 'opacity:.35', 30: 'opacity:.95', 60: 'opacity:.35', 100: 'opacity:.35'})
           + ''.join(timed(f'b{i}', LOOP, {0: 'opacity:0', .2 + .015 * i: 'opacity:1;stroke:#FFF', .42 + .015 * i: f'opacity:1;stroke:{ORANGE}', 8.8: 'opacity:0'}) for i in range(0, SOLVED, 5))
           + f'.lock{{animation:lock {LOOP}s ease-out infinite}}' + kf('lock', {0: 'opacity:0;transform:scale(7) rotate(-90deg)', 4: 'opacity:1', 16: 'transform:none', 20: 'transform:scale(1.25)', 24: 'transform:none', 94: 'opacity:1;transform:none', 97: 'opacity:0', 100: 'opacity:0'})
           + f'.hair{{opacity:.55;animation:hair {LOOP}s step-end infinite}}' + kf('hair', {0: 'opacity:0', 14: 'opacity:.9', 16: 'opacity:.2', 18: 'opacity:.9', 20: 'opacity:.55', 94: 'opacity:0'})
           + '.blip{animation:blip 1.2s step-end infinite}' + kf('blip', {60: 'opacity:.35'}))
    save('ctf', W, H, 'Hack The Box Global Cyber Skills Benchmark 2026: 58th of 589 teams, 113 of 126 challenges, 66,750 points', panel(W, H, art), css, panel_defs(W, H))


# ---------------------------------------------------------------- developer: one card for each project

def card(name, title, sub, art, css, alt, link=True, defs=''):
    W, H = 420, 240
    shape = 'M1.5 1.5H418.5V208L388 238.5H1.5Z'
    subs = [sub] if isinstance(sub, str) else sub
    size = min(42, 42 * 380 / wide(title, 42))
    text = f'<text class="c" x="22" y="{225 - 29 * len(subs)}" style="font-size:{size:.0f}px">{title}</text>' + ''.join(f'<text class="d" x="22" y="{224 - 29 * (len(subs) - 1 - i)}" style="font-size:25px">{html.escape(s)}</text>' for i, s in enumerate(subs))
    arrow = f'<path d="M364 226L381 209M367 209H381V223" fill="none" stroke="{ORANGE}" stroke-width="4"/>' if link else ''
    save(name, W, H, alt, f'<path d="{shape}" fill="{BG}"/><g clip-path="url(#all)">{art}</g>{text}{arrow}<path d="{shape}" fill="none" stroke="{ORANGE}" stroke-width="3"/>', css, defs + f'<clipPath id="all"><path d="{shape}"/></clipPath>')


def cards():
    # Magi: a command, three votes, a verdict
    votes = ''
    for i, (x, y, colour, at) in enumerate([(318, 50, RED, 1.9), (284, 109, RED, 2.3), (352, 109, TEAL, 2.7)]):
        mark = 'M-11 1L-3 9L12 -9' if colour == TEAL else 'M-9 -9L9 9M9 -9L-9 9'
        votes += (f'<path d="{hexagon(x, y, 35)}" fill="#1B1209" stroke="{ORANGE}" stroke-opacity=".6" stroke-width="2"/>'
                  f'<g class="on" style="{since(at, 7)}"><path d="{hexagon(x, y, 35)}" fill="{colour}"/><path transform="translate({x} {y})" d="{mark}" fill="none" stroke="{BG}" stroke-width="7"/></g>')
    w = wide('BLOCKED', 46)
    card('card-magi', 'MAGI', 'RUST · 2026', f'''<text class="d" x="22" y="56" style="font-size:38px">$</text><text class="c" x="48" y="56" style="font-size:38px">rm -rf ~/</text>
<g class="type"><path d="M46 20h200v46h-200z" fill="{BG}"/><path d="M46 25h15v35h-15z" fill="{ORANGE}"/></g>{votes}
<g class="stamp"><path d="M22 86h{w + 28:.0f}v54h-{w + 28:.0f}z" fill="{RED}"/><text class="i" x="36" y="130" style="font-size:46px">BLOCKED</text></g>''',
         '.on{animation:on 7s step-end infinite}' + kf('on', {0: 'opacity:1', 58: 'opacity:0', 100: 'opacity:0'})
         + '.type{transform:translateX(142px);animation:type 7s steps(9) infinite}' + kf('type', {0: 'transform:none', 4: 'transform:none', 20: 'transform:translateX(142px)', 95: 'transform:translateX(142px)', 95.1: 'transform:none', 100: 'transform:none'})
         + '.stamp{transform-origin:100px 113px;animation:stamp 7s ease-in infinite}' + kf('stamp', {0: 'opacity:0;transform:scale(1.7)', 44: 'opacity:0;transform:scale(1.7)', 47: 'opacity:1;transform:none', 94: 'opacity:1;transform:none', 95: 'opacity:0;transform:none', 100: 'opacity:0'}),
         'Magi, 2026, Rust: a shell where three AI models vote on risky commands')
    # NIS2 registry: three linked tables, read row by row
    art = ''
    for i, (x, y, colour) in enumerate([(22, 22, ORANGE), (158, 40, TEAL), (294, 22, ORANGE)]):
        rows = ''.join(f'M{x + 10} {y + 37 + 20 * r}h8M{x + 26} {y + 37 + 20 * r}h{[58, 40, 64, 48][(r + i) % 4]}' for r in range(4))
        art += (f'<path d="M{x} {y}h104v106h-104z" fill="{BG}" stroke="{colour}" stroke-width="3"/><path d="M{x} {y}h104v24h-104z" fill="{colour}"/>'
                f'<path class="row" style="animation-delay:{-.35 * (2 - i):.2f}s" d="M{x + 3} {y + 27}h98v20h-98z" fill="{colour}" fill-opacity=".4"/><path d="{rows}" stroke="{CREAM}" stroke-width="5"/>')
    links = 'M126 79h16v18h16M262 117h16v-18h16'
    art += f'<path d="{links}" fill="none" stroke="{ORANGE}" stroke-opacity=".4" stroke-width="4"/><path class="flow" d="{links}" fill="none" stroke="{CREAM}" stroke-width="4"/>'
    card('card-nis2', 'NIS2 REGISTRY', 'POSTGRESQL · 2026', art, '.row{animation:row 2.8s step-end infinite}' + kf('row', {0: 'transform:none', 25: 'transform:translateY(20px)', 50: 'transform:translateY(40px)', 75: 'transform:translateY(60px)'})
         + '.flow{stroke-dasharray:7 21;animation:flow 1s linear infinite}' + kf('flow', {100: 'stroke-dashoffset:-28'}), 'NIS2 registry, 2026, PostgreSQL: assets and services of entities under the EU directive', True)
    # homelab: a rack at work, and the world outside
    rnd, art = random.Random(8), ''
    for u, y in enumerate((20, 63, 106)):
        art += f'<path d="M22 {y}h232v34h-232z" fill="#140D07" stroke="{ORANGE}" stroke-width="3"/>' + ''.join(f'<path class="led" style="animation-duration:{rnd.uniform(.5, 2.4):.2f}s" d="M{34 + 15 * i} {y + 12}h9v10h-9z" fill="{[TEAL, TEAL, ORANGE][i]}"/>' for i in range(3))
        art += ''.join(f'<path class="act" style="animation-duration:{rnd.uniform(.5, 1.5):.2f}s;animation-delay:-{rnd.uniform(0, 2):.2f}s;transform-origin:0 {y + 27}px" d="M{98 + 11 * i} {y + 27}v-20" stroke="{TEAL if (i + u) % 5 else CREAM}" stroke-width="6"/>' for i in range(14))
        art += f'<path d="M254 {y + 17}H284L310 80" fill="none" stroke="{ORANGE}" stroke-opacity=".4" stroke-width="3"/><path class="flow" style="animation-delay:-{.4 * u:.1f}s" d="M254 {y + 17}H284L310 80" fill="none" stroke="{CREAM}" stroke-width="3"/>'
    art += (f'<circle cx="352" cy="80" r="42" fill="{BG}" stroke="{TEAL}" stroke-width="3"/><path d="M310 80H394M317 58H387M317 102H387" stroke="{TEAL}" stroke-width="2"/>'
            + ''.join(f'<circle class="mer" style="animation-delay:-{i * 1.5:.1f}s" cx="352" cy="80" r="42" fill="none" stroke="{TEAL}" stroke-width="2" vector-effect="non-scaling-stroke"/>' for i in range(4)))
    card('card-homelab', 'HOMELAB', 'DOCKER · CADDY · FORGEJO', art, '.led{animation:led 1.8s step-end infinite}' + kf('led', {55: 'opacity:.2'}) + '.act{animation:act 1s ease-in-out infinite alternate}' + kf('act', {0: 'transform:scaleY(.15)'})
         + '.flow{stroke-dasharray:7 21;animation:flow .9s linear infinite}' + kf('flow', {100: 'stroke-dashoffset:28'})
         + '.mer{transform-origin:352px 0;transform:scaleX(.5);animation:mer 6s ease-in-out infinite}' + kf('mer', {0: 'transform:scaleX(1)', 100: 'transform:scaleX(-1)'}), 'Homelab: a server I run myself, with Docker, Caddy, Authelia and Forgejo', False)
    # Spartans of the Galaxy: a rover on the Moon
    rnd = random.Random(21)
    stars = ''.join(f'<circle class="star" style="animation-delay:-{rnd.uniform(0, 4):.1f}s" cx="{rnd.uniform(10, 410):.0f}" cy="{rnd.uniform(8, 112):.0f}" r="{rnd.choice([1.3, 1.6, 2.4])}" fill="{CREAM}"/>' for _ in range(34))
    craters = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .3:.0f}" fill="#33291F"/>' for x, y, r in ((74, 152, 22), (150, 139, 13), (236, 146, 26), (322, 143, 14), (374, 160, 20), (188, 158, 10)))
    wheel = lambda x: f'<g transform="translate({x} 113)"><g class="wheel"><circle r="8.5" fill="{BG}" stroke="{CREAM}" stroke-width="4"/><path d="M-6 0H6M0 -6V6" stroke="{CREAM}" stroke-width="2"/></g></g>'
    rover = f'<path d="M181 105L188 92H232L240 105Z" fill="{ORANGE}"/><path d="M186 88h34v5h-34z" fill="{TEAL}"/><path d="M226 92V70M219 66h17v9h-17z" stroke="{CREAM}" stroke-width="3" fill="{CREAM}"/><path class="arm" d="M240 100L258 92L264 110" fill="none" stroke="{CREAM}" stroke-width="4"/>{wheel(186)}{wheel(210)}{wheel(234)}'
    card('card-spartans', 'SPARTANS OF THE GALAXY', 'THREE.JS · NASA SPACE APPS 2021', f'''{stars}<circle cx="346" cy="42" r="21" fill="{TEAL}"/><path d="M346 21a21 21 0 0 1 0 42a27 27 0 0 0 0 -42z" fill="#1E5A50"/><path d="M331 33q8 -6 13 1t-4 9q-8 2 -9 -10zM337 52q6 -3 9 2t-6 4z" fill="{CREAM}" fill-opacity=".75"/>
<circle cx="210" cy="452" r="330" fill="url(#moon)" stroke="#A58E73" stroke-width="3"/>{craters}<g class="rover"><g class="turn">{rover}</g></g>''', '.star{animation:star 3.4s ease-in-out infinite}' + kf('star', {50: 'opacity:.15'})
         # it drives along the ridge, digs twice, turns round and drives back; 1395 degrees is what the wheels roll in 44 degrees of Moon
         + '.rover{transform-origin:210px 452px}.turn{transform-origin:210px 0}.arm{transform-origin:240px 100px}'
         + timed('rover', 18, {0: 'transform:rotate(-22deg)', 6.8: 'transform:rotate(22deg)', 9: 'transform:rotate(22deg)', 15.8: 'transform:rotate(-22deg)', 18: 'transform:rotate(-22deg)'}, 'ease-in-out')
         + timed('wheel', 18, {0: 'transform:none', 6.8: 'transform:rotate(1395deg)', 9: 'transform:rotate(1395deg)', 15.8: 'transform:rotate(2790deg)', 18: 'transform:rotate(2790deg)'}, 'ease-in-out')
         + timed('turn', 18, {0: 'transform:none', 8.3: 'transform:none', 8.8: 'transform:scaleX(-1)', 17.3: 'transform:scaleX(-1)', 17.8: 'transform:none', 18: 'transform:none'}, 'ease-in-out')
         + timed('arm', 9, {0: 'transform:none', 6.9: 'transform:none', 7.2: 'transform:rotate(38deg)', 7.5: 'transform:rotate(8deg)', 7.8: 'transform:rotate(38deg)', 8.2: 'transform:none', 9: 'transform:none'}, 'ease-in-out'),
         'Spartans of the Galaxy, 2021, three.js: machines that mine the Moon, for the NASA Space Apps Challenge',
         defs=f'<linearGradient id="moon" gradientUnits="userSpaceOnUse" x1="0" y1="122" x2="0" y2="205"><stop stop-color="#6B5946"/><stop offset="1" stop-color="{BG}"/></linearGradient>')
    # Spectra: two sound files, one above and one below the line
    rnd, art = random.Random(5), ''
    for i in range(27):
        x, bell = 26 + 14.2 * i, .35 + .65 * abs(math.sin(i * .33 + .5)) * (1 - i / 44)
        for up, colour in ((1, ORANGE), (0, TEAL)):
            size = max(9, 74 * bell * rnd.uniform(.72, 1))
            art += f'<path class="bar" style="animation-duration:{rnd.uniform(.55, 1.3):.2f}s;animation-delay:-{rnd.uniform(0, 2):.2f}s" d="M{x:.1f} {78 if up else 84}v{-size if up else size:.0f}" stroke="{colour}" stroke-width="9"/>'
    card('card-spectra', 'SPECTRA', 'PYTHON · SCIPY · 2020–2021', art + f'<path d="M20 81H400" stroke="{CREAM}" stroke-width="2"/>', '.bar{transform-origin:0 81px;animation:bar 1s ease-in-out infinite alternate}' + kf('bar', {0: 'transform:scaleY(.22)'}),
         'Spectra, 2020–2021, Python: compares the spectra of two WAV files')
    # the stack: waves that run side by side
    def wave(amp, length):
        half, k = length / 2, .3642 * length / 2
        return f'M{-length} 68' + ''.join(f'c{k:.1f} {s * amp * 1.33:.1f} {half - k:.1f} {s * amp * 1.33:.1f} {half:.1f} 0' for s in [-1, 1] * math.ceil(420 / length + 1.01))
    art = f'<path d="{"".join(f"M{x} 10V126" for x in range(42, 420, 42))}M0 68H420" stroke="{ORANGE}" stroke-opacity=".16" stroke-width="2"/>'
    for amp, length, secs, colour, width in ((46, 420, 7, RED, 4), (34, 210, 4.4, TEAL, 5), (24, 280, 5.2, DIM, 4), (40, 280, 3.8, ORANGE, 6), (14, 140, 2.6, CREAM, 4)):
        art += f'<path class="wave w{length}" style="animation-duration:{secs}s" d="{wave(amp, length)}" fill="none" stroke="{colour}" stroke-width="{width}"/>'
    card('card-stack', 'STACK', ['C# · ASP.NET · PYTHON · RUST · SQL', 'C/C++ · BASH · POWERSHELL · OLLAMA'], art, '.wave{animation:w210 5s linear infinite}' + ''.join(f'.w{n}{{animation-name:w{n}}}' + kf(f'w{n}', {100: f'transform:translateX({n}px)'}) for n in (140, 210, 280, 420)),
         'Stack: C#, ASP.NET, Python, Rust, SQL, C/C++, Swift (basics), Bash, PowerShell, Docker, GitLab CI/CD, local models with Ollama and llama.cpp', False)


# ---------------------------------------------------------------- human: how I got here, as title cards

def episodes():
    W, H, LOOP = 840, 392, 12
    cuts = [0, 33.33, 66.67, 100]
    jobs = [('2022', '開発', 'DEVELOPER', 'SISTEMI&amp;SOLUZIONI', 'FULL-STACK DEV'), ('2024', '解析', 'ANALYST', 'BV TECH', 'ANALYST'), ('2026', '侵入', 'PENTESTER', 'SECURE NETWORK', 'PENTESTER')]
    art, css = '', '.e1,.e2{opacity:0}'
    for n, (year, kanji, role, firm, short) in enumerate(jobs, 1):
        squeeze = lambda y, size, text, k=.74: f'<g transform="translate(436 {y}) scale({k} 1)"><text class="k c" style="font-size:{size}px">{text}</text></g>'
        art += f'<g class="e{n}"><g transform="translate(24 214) scale(.94 1.06)"><text class="k c" style="font-size:204px">{kanji}</text></g>{squeeze(78, 44, "EPISODE:" + year)}{squeeze(152, 76, role)}{squeeze(208, 40, firm)}</g>'
        x = 60 + 240 * (n - 1)
        art += (f'<path d="{hexagon(x, 286, 17)}" fill="{BG}" stroke="{ORANGE}" stroke-width="4"/><path class="q q{n}" d="{hexagon(x, 286, 10)}" fill="{RED}"/>'
                f'<text class="c" x="{x - 17}" y="341" style="font-size:42px">{year}</text><text class="d" x="{x - 17}" y="371" style="font-size:28px">{short}</text>')
        css += f'.e{n}{{animation:e{n} {LOOP}s step-end infinite}}'
        css += f'.q{n}{{animation:q{n} {LOOP}s step-end infinite}}' + (kf(f'q{n}', {0: 'opacity:0', cuts[n - 1]: 'opacity:1'}) if n > 1 else '')
    line = f'<path d="M60 286H776M764 274l14 12l-14 12" fill="none" stroke="{ORANGE}" stroke-opacity=".45" stroke-width="4"/><path class="run" d="M60 286H766" stroke="{RED}" stroke-width="6"/>'
    save('episodes', W, H, '2022: developer at Sistemi&Soluzioni. 2024: analyst at BV Tech. 2026: penetration tester at Secure Network', panel(W, H, f'<rect width="{W}" height="246" fill="{BG}"/>' + line + art), css + windows('e', cuts)
         + f'.run{{transform-origin:60px 0;animation:run {LOOP}s linear infinite}}' + kf('run', {0: 'transform:scaleX(0)'}), panel_defs(W, H))


def life():
    W, H = 840, 204
    seam = lambda s: f'M{s * 34} -21Q{s * 10} 0 {s * 34} 21' + ''.join(f'M{s * (24 + abs(y) * .28):.0f} {y}l{s * -9} {-4 if y < 0 else 4}' for y in (-13, -4, 4, 13))
    log = ''.join(f'<path d="M-19 {-34 + 12 * i}h{w}" stroke="{TEAL if i % 3 else CREAM}" stroke-width="4"/>' for i, w in enumerate((30, 18, 34, 24, 12, 36, 22, 30, 16, 34, 26, 38)))
    icons = [
        (f'<path d="M-26 6V28Q0 44 26 28V6" fill="none" stroke="{ORANGE}" stroke-width="5"/><path d="M-54 -8L0 -32L54 -8L0 16Z" fill="{ORANGE}"/><g transform="translate(40 -12)"><path class="tassel" d="M0 0V34M-5 34h10v14h-10z" stroke="{CREAM}" stroke-width="4" fill="{CREAM}"/></g>', 'COMPUTER SCIENCE', 'THESIS 02/2027'),
        (f'<path d="M-56 -36H56V24H-10L-28 44V24H-56Z" fill="none" stroke="{TEAL}" stroke-width="5"/>' + ''.join(f'<path class="say" style="animation-delay:-{i * .23:.2f}s" d="M{-38 + 15.2 * i:.0f} -24V12" stroke="{CREAM}" stroke-width="7"/>' for i in range(6)), 'ENGLISH C1', 'EF SET'),
        (f'<rect x="-29" y="-50" width="58" height="98" rx="10" fill="{BG}" stroke="{ORANGE}" stroke-width="5"/><circle cy="38" r="5" fill="none" stroke="{ORANGE}" stroke-width="3"/><g clip-path="url(#screen)"><g class="log">{log}</g></g>', 'LINUX', 'ON IPHONE 8'),
        (f'<path class="fly" d="M-74 -16h22M-80 2h26M-72 20h20" stroke="{ORANGE}" stroke-width="5"/><g transform="translate(8 0)"><g class="ball"><circle r="38" fill="{CREAM}"/><path d="{seam(1)}{seam(-1)}" fill="none" stroke="{RED}" stroke-width="4"/></g></g>', 'BASEBALL', 'SERIE B')]
    art = ''
    for i, (icon, a, b) in enumerate(icons):
        x = 105 + 210 * i
        art += f'<g transform="translate({x} 74)">{icon}</g><text class="c m" x="{x}" y="160" style="font-size:27px">{a}</text><text class="d m" x="{x}" y="188" style="font-size:25px">{b}</text>'
        if i:
            art += f'<path d="M{210 * i} 24V180" stroke="{ORANGE}" stroke-opacity=".35" stroke-width="2"/>'
    save('life', W, H, 'Computer Science degree, thesis in February 2027. English C1. Linux on an iPhone 8. Baseball up to Serie B', panel(W, H, art),
         '.tassel{animation:tassel 2.4s ease-in-out infinite alternate}' + kf('tassel', {0: 'transform:rotate(-16deg)', 100: 'transform:rotate(16deg)'})
         + '.say{transform-origin:0 -6px;animation:say .9s ease-in-out infinite alternate}' + kf('say', {0: 'transform:scaleY(.2)'})
         + '.log{animation:log 6s steps(6) infinite}' + kf('log', {100: 'transform:translateY(-72px)'})
         + '.ball{animation:ball 1.6s linear infinite}' + kf('ball', {100: 'transform:rotate(360deg)'}) + '.fly{animation:fly .5s linear infinite}' + kf('fly', {0: 'transform:translateX(14px);opacity:0', 40: 'opacity:1', 100: 'transform:translateX(-14px);opacity:0'}),
         panel_defs(W, H) + '<clipPath id="screen"><path d="M-22 -40h44v70h-44z"/></clipPath>')


if __name__ == '__main__':
    todo = {f.__name__: f for f in (magi, buttons, attack_path, ctf, cards, episodes, life)}
    for name in sys.argv[1:] or todo:
        todo[name]()
