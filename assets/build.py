#!/usr/bin/env python3
"""Draws the pictures of the profile page the way Magi's TUI draws its council.

    python3 assets/build.py          # needs fonttools, brotli and IBM Plex Mono

Two screens made of character cells: magi.svg is 100 columns wide, magi-small.svg 48, for
phones. button-1, 2 and 3.svg are the buttons of the menus, node-1, 2 and 3.svg the small
hexagons inside them, gap.svg the empty image that keeps their panels apart. Colours and
shapes come from Magi (theme.rs, widgets.rs, council.rs in magi-system).
CSS animation only, no script, fonts embedded as subsets. With "reduce motion" on, the
screens stand still at the second STILL of the loop.
"""
import base64, html, io, subprocess
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

OUT = Path(__file__).parent
CW, CH, LOOP, STILL = 10, 21, 19, 15
BG, PANEL, RULE, INK = '#080809', '#0E0C0B', '#3E3022', '#120A02'
AMBER, RED, TEAL, VIOLET = '#FF9A1F', '#FF5A3C', '#7FE3D0', '#B79CFF'
TEXT, SOFT, DIM = '#ECE6D8', '#CBC3B3', '#968B79'

# what each node is, and how it votes the two times
NODES = {
    'dev': ('DEVELOPER', 2, VIOLET, 'builds it', 'C#, Python, Rust'),
    'pen': ('PENTESTER', 1, AMBER, 'breaks it', 'web, networks'),
    'hum': ('HUMAN', 3, TEAL, 'explains it', 'plain words'),
}
VERDICTS = {'yes': ('APPROVES', TEAL), 'no': ('DENIES', RED), 'if': ('CONDITIONAL', AMBER)}
FIRST, SECOND = 'deploy shop.example', 'fix sessions && retest && deploy'
ENTER, AGAIN, REST = 2.9, 10.8, 18.4
VOTES = [(4.1, 'dev', 'yes', 'it works, the tests pass'), (5.2, 'pen', 'no', 'sessions never expire'), (6.3, 'hum', 'if', 'report it with the fix')]
OUTCOME = 7
REVOTES, DONE = [(12, 'pen'), (12.6, 'dev'), (13.2, 'hum')], 13.7

# large writing made of pixels, two per cell, as Magi writes its verdicts
PIXELS = {
    'T': '######/..##../..##../..##../..##../..##../..##..',
    'e': '....../....../.####./##..##/######/##..../.####.',
    'd': '....##/....##/.#####/##..##/##..##/##..##/.#####',
    'y': '....../....../##..##/##..##/##..##/##..##/.#####/....##/.####.',
    'I': '####/.##./.##./.##./.##./.##./####',
    '3': '.####./##..##/....##/..###./....##/##..##/.####.',
}


def mix(base, over, amount):
    part = lambda c, i: int(c[i:i + 2], 16)
    return '#' + ''.join(f'{round(part(base, i) + (part(over, i) - part(base, i)) * amount):02X}' for i in (1, 3, 5))


def font_face(weight, chars):
    """A subset as a data URI, renamed inside as the OFL asks of a modified font."""
    path = subprocess.run(['fc-match', '-f', '%{file}', f'IBM Plex Mono:{weight}'], capture_output=True, text=True, check=True).stdout
    font, o = TTFont(path, recalcTimestamp=False), subset.Options()
    o.flavor, o.layout_features, o.hinting, o.name_IDs, o.notdef_outline = 'woff2', [], False, [0, 1, 2, 4, 6, 13, 14], True
    s = subset.Subsetter(o)
    s.populate(text=chars)
    s.subset(font)
    for rec in font['name'].names:
        if rec.nameID in (1, 4, 6):
            rec.string = 'ProfileMono' if rec.nameID == 6 else 'Profile Mono'
    font.flavor, b = 'woff2', io.BytesIO()
    font.save(b)
    return f'@font-face{{font-family:m;font-weight:{dict(regular=400, bold=700)[weight]};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()})}}'


class Screen:
    def __init__(self, name, cols, rows):
        self.name, self.w, self.h = name, cols * CW, rows * CH
        self.out, self.css, self.known, self.chars = [], [], {}, {400: set(), 700: set()}

    # ── time ──
    def at(self, stops, fade=0, timing='linear'):
        """A class that takes these values at these seconds of the loop, [(second, css), …]."""
        key = str((stops, fade, timing))
        if key not in self.known:
            name = self.known[key] = f't{len(self.known)}'
            still = [css for t, css in stops if t <= STILL][-1]
            frames = []
            for i, (t, css) in enumerate(stops):
                if fade and i:
                    frames.append((t, stops[i - 1][1]))
                frames.append((t + (fade if i else 0), css))
            body = ''.join(f'{100 * t / LOOP:.3g}%{{{css}}}' if 100 * t / LOOP < 10 else f'{100 * t / LOOP:.4g}%{{{css}}}' for t, css in frames)
            end = f'100%{{{frames[-1][1]}}}' if fade else ''
            self.css.append(f'.{name}{{{still};animation:{name} {LOOP}s {timing if fade else "step-end"} infinite}}@keyframes {name}{{{body}{end}}}')
        return self.known[key]

    def during(self, *windows):
        """A class that is visible only in these windows of the loop."""
        stops = [] if windows[0][0] == 0 else [(0, 'opacity:0')]
        for a, b in windows:
            stops += [(a, 'opacity:1')] + ([(b, 'opacity:0')] if b < LOOP else [])
        return self.at(stops)

    # ── cells ──
    def add(self, *parts):
        self.out += parts

    def text(self, col, row, s, color=TEXT, bold=False, middle=False, cls=''):
        self.chars[700 if bold else 400].update(s)
        name = ' '.join(filter(None, ['b' if bold else '', 'm' if middle else '', cls]))
        self.add(f'<text x="{col * CW:g}" y="{row * CH + 15.6:g}" fill="{color}"{f" class={chr(34)}{name}{chr(34)}" if name else ""}>{html.escape(s)}</text>')

    def rect(self, col, row, w, h, color, cls=''):
        self.add(f'<path d="M{col * CW:g} {row * CH:g}h{w * CW:g}v{h * CH:g}h{-w * CW:g}z" fill="{color}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}/>')

    def badge(self, col, row, s, color):
        self.rect(col, row, len(s) + 2, 1, color)
        self.text(col + 1, row, s, INK, True)
        return col + len(s) + 3

    def box(self, col, row, w, h, title, color=RULE):
        x, y, r, b, gap = (col + .5) * CW, (row + .5) * CH, (col + w - .5) * CW, (row + h - .5) * CH, (col + 2) * CW
        self.add(f'<path d="M{gap} {y}H{x}V{b}H{r}V{y}H{gap + (len(title) + 1) * CW:g}" fill="none" stroke="{color}" stroke-width="1.4"/>')
        self.text(col + 2.5, row, title, DIM)

    def icon(self, kind, col, row, color):
        x, y = (col + .5) * CW, (row + .5) * CH
        self.add({
            'idle': f'<circle cx="{x:g}" cy="{y:g}" r="3.8" fill="none" stroke="{color}" stroke-width="1.4"/>',
            'busy': f'<g transform="translate({x:g} {y:g})"><g class="spin"><circle r="4.2" fill="none" stroke="{color}" stroke-width="1.4"/><path d="M0 -4.2a4.2 4.2 0 0 0 0 8.4z" fill="{color}"/></g></g>',
            'yes': f'<path d="M{x - 4.4:g} {y:g}l3.2 3.6l5.6 -7.6" fill="none" stroke="{color}" stroke-width="2.2"/>',
            'no': f'<path d="M{x - 3.8:g} {y - 3.8:g}l7.6 7.6m0 -7.6l-7.6 7.6" stroke="{color}" stroke-width="2.2"/>',
            'if': f'<path d="M{x:g} {y - 5:g}l5 5l-5 5l-5 -5z" fill="none" stroke="{color}" stroke-width="1.8"/>',
            'arrow': f'<path d="M{x - 3:g} {y - 6:g}l5.4 6l-5.4 6" fill="none" stroke="{color}" stroke-width="2.6"/>',
        }[kind])

    # ── the pieces of the TUI ──
    def wordmark(self, x, y, size, gap):
        d = ''
        for c in 'TeddyI3':
            rows = PIXELS[c].split('/')
            for j, row in enumerate(rows):
                i = 0
                while i < len(row):
                    n = len(row[i:]) - len(row[i:].lstrip('#'))
                    if n:
                        d += f'M{x + i * size:g} {y + j * size * 1.05:g}h{n * size:g}v{size * 1.05 + .3:g}h{-n * size:g}z'
                    i += n or 1
            x += (len(rows[0]) + gap) * size
        self.add(f'<path d="{d}" fill="{AMBER}"/>')

    def hexagon(self, col, row, w, h, who):
        """widgets.rs, hexagon(): corners at the sides, one column of slant per row."""
        name, number, own, role, tools = NODES[who]
        first = next((t, v) for t, n, v, _ in VOTES if n == who)
        again = next(t for t, n in REVOTES if n == who)
        point = lambda x, y: f'{(col + x) * CW:g} {(row + y) * CH:g}'
        shape = lambda pts: 'M' + 'L'.join(point(*p) for p in pts) + 'Z'
        k, i = h / 2, h / 2 + .65
        ring = shape([(k, 0), (w - k, 0), (w, k), (w - k, h), (k, h), (0, k)])
        inside = shape([(i, .35), (w - i, .35), (w - 1, k), (w - i, h - .35), (i, h - .35), (1, k)])
        color = VERDICTS[first[1]][1]
        life = lambda rest, busy, voted: self.at([(0, f'fill:{rest}'), (ENTER, f'fill:{busy}'), (first[0], f'fill:{voted(color)}'), (AGAIN, f'fill:{busy}'), (again, f'fill:{voted(TEAL)}'), (REST, f'fill:{rest}')])
        self.add(f'<path class="{life(mix(PANEL, own, .7), own, lambda c: c)}" d="{ring}"/><path class="{life(mix(PANEL, own, .05), mix(PANEL, own, .1), lambda c: mix(PANEL, c, .11))}" d="{inside}"/>')
        busy = self.during((ENTER, first[0]), (AGAIN, again))
        self.add(f'<g class="{busy}"><g class="pulse"><path d="{ring}" fill="{mix(own, TEXT, .55)}"/><path d="{inside}" fill="{mix(PANEL, own, .2)}"/></g></g>')
        for t, c in ((first[0], color), (again, TEAL)):
            self.add(f'<path class="{self.at([(0, "opacity:0"), (t, "opacity:.35"), (t + .6, "opacity:0")], .05)}" d="{inside}" fill="{c}"/>')
        middle, top = col + w / 2, row + (h - (4 if h > 6 else 3)) / 2
        self.text(middle, top, f'{name} · {number}', own, True, True)
        self.text(middle, top + 1, role, SOFT, False, True)
        if h > 6:
            self.text(middle, top + 3, tools, DIM, False, True)
        for kind, label, c, when in (
            ('idle', 'STANDBY', DIM, [(0, ENTER), (REST, LOOP)]), ('busy', 'VOTING', TEXT, [(ENTER, first[0]), (AGAIN, again)]),
            (first[1], *VERDICTS[first[1]], [(first[0], AGAIN)]), ('yes', *VERDICTS['yes'], [(again, REST)]),
        ):
            start = middle - (len(label) + 2) / 2
            self.add(f'<g class="{self.during(*when)}">')
            self.icon(kind, start, top + 2, c)
            self.text(start + 2, top + 2, label, c, True)
            self.add('</g>')

    def council(self, col, row, w, h):
        half = (w - 1) // 2
        self.text(col, row, 'C O U N C I L', AMBER, True)
        self.text(col + w - 18, row, '3 nodes · 1 person', DIM)
        self.hexagon(col + (w - half) / 2, row + 2, half, h, 'dev')
        self.hexagon(col, row + 3 + h, half, h, 'hum')
        self.hexagon(col + w - half, row + 3 + h, half, h, 'pen')

    def session(self, col, row):
        """What has been typed and what the council said, line by line."""
        def line(t, r, draw):
            self.add(f'<g class="{self.during((t, REST))}">')
            draw(r)
            self.add('</g>')

        def command(s):
            return lambda r: (self.icon('arrow', col, r, AMBER), self.text(col + 2, r, s, TEXT, True))

        def vote(who, verdict, reason):
            name, number, own, *_ = NODES[who]
            return lambda r: (self.icon(verdict, col, r, VERDICTS[verdict][1]), self.text(col + 2, r, f'{name}-{number}', own, True), self.text(col + 15, r, reason, SOFT))

        def outcome(s, color, note):
            return lambda r: self.text(self.badge(col, r, s, color), r, note, SOFT)

        line(ENTER, row, command(FIRST))
        for i, (t, who, verdict, reason) in enumerate(VOTES):
            line(t, row + 1 + i, vote(who, verdict, reason))
        line(OUTCOME, row + 4, outcome('BLOCKED 1/3', RED, 'safer: fix, then deploy'))
        line(AGAIN, row + 6, command(SECOND))
        line(DONE, row + 7, outcome('APPROVED 3/3', TEAL, 'found, fixed, retested'))

    def prompt(self, col, row, w):
        """The command line: its frame says what Enter will do, as you type."""
        x, y, r, b, k = (col + .5) * CW, (row + .5) * CH, (col + w - .5) * CW, (row + 2.5) * CH, 5
        risky, waits = [(1.7, ENTER), (9.7, AGAIN)], [(ENTER, OUTCOME), (AGAIN, DONE)]
        stops = sorted([(0, RULE), (OUTCOME, RULE), (DONE, RULE)] + [(a, RED) for a, _ in risky] + [(a, AMBER) for a, _ in waits])
        frame = self.at([(t, f'stroke:{c}') for t, c in stops])
        self.add(f'<path class="{frame}" d="M{x + k} {y}H{r - k}q{k} 0 {k} {k}V{b - k}q0 {k} {-k} {k}H{x + k}q{-k} 0 {-k} {-k}V{y + k}q0 {-k} {k} {-k}z" fill="none" stroke-width="1.4"/>')

        def title(s, color, when, icon=None):
            wide = len(s) + 2 + 2 * bool(icon)
            self.add(f'<g class="{self.during(*when)}">')
            self.rect(col + 2, row, wide, 1, BG)
            if icon:
                self.icon(icon, col + 3, row, color)
            self.text(col + 3 + 2 * bool(icon), row, s, color)
            self.add('</g>')

        title('the council will vote · goes live', RED, risky)
        first, second = [t for t, *_ in VOTES], [t for t, _ in REVOTES]
        counts = [ENTER, *first, OUTCOME], [AGAIN, *second, DONE]
        for n in range(4):
            title(f'waiting for the votes · {n}/3', AMBER, [(c[n], c[n + 1]) for c in counts], 'busy')
        self.icon('arrow', col + 2, row + 1, AMBER)
        start, clip = col + 4, f'p{self.name}'
        self.add(f'<clipPath id="{clip}"><path d="M{start * CW} {(row + 1) * CH}H{r - 6}v{CH}H{start * CW}z"/></clipPath><g clip-path="url(#{clip})">')
        self.text(start + 2, row + 1, 'a command, or ?? and what you want', DIM, cls=self.during((0, 1), (OUTCOME, 8.6), (DONE, LOOP)))
        for s, a, b, end in ((FIRST, 1, 2.3, ENTER), (SECOND, 8.6, 10.2, AGAIN)):
            here, there = 'transform:none', f'transform:translateX({len(s) * CW}px)'
            name = f'type{len(self.css)}'
            pct = lambda t: f'{100 * t / LOOP:.4g}%'
            self.css.append(f'.{name}{{{there};animation:{name} {LOOP}s steps({len(s)}) infinite}}@keyframes {name}{{0%,{pct(a)}{{{here}}}{pct(b)},100%{{{there}}}}}')
            self.add(f'<g class="{self.during((a, end))}">')
            self.text(start, row + 1, s, TEXT, True)
            self.add(f'<g class="{name}">')
            self.rect(start, row + 1, w, 1, BG)
            self.rect(start, row + 1.08, 1, .84, AMBER)
            self.add('</g></g>')
        self.add(f'<g class="{self.during((0, 1), (OUTCOME, 8.6), (DONE, LOOP))}">')
        self.rect(start, row + 1.08, 1, .84, AMBER, 'blink')
        self.add('</g></g>')

    def bars(self, col, row, w):
        self.box(col, row, w, 4, 'HACK THE BOX 2026 · team')
        for i, (label, share, note) in enumerate((('Rank', 1 - 57 / 589, '58th of 589'), ('Solved', 113 / 126, '113 of 126'))):
            y, a, b = (row + 1.5 + i) * CH, (col + 10) * CW, (col + w - 14) * CW
            self.text(col + 2, row + 1 + i, label, SOFT)
            self.add(f'<path d="M{a} {y}H{b}" stroke="{mix(PANEL, TEXT, .14)}" stroke-width="3"/><path d="M{a} {y}H{a + (b - a) * share:.1f}" stroke="{[AMBER, TEAL][i]}" stroke-width="3"/>')
            self.text(col + w - 2 - len(note), row + 1 + i, note, SOFT)

    def log(self, col, row):
        for i, (year, what, where) in enumerate((('2022', 'developer', 'Sistemi&Soluzioni'), ('2024', 'analyst', 'BV Tech'), ('2026', 'pentester', 'Secure Network'))):
            now = i == 2
            self.text(col, row + i, year, AMBER if now else DIM, now)
            self.text(col + 6, row + i, what, TEXT if now else SOFT, now)
            self.text(col + 17, row + i, where, SOFT if now else DIM)

    def bar(self, row, cols, keys, note):
        """The strip at the bottom: keys on the left, a note on the right."""
        self.rect(0, row, cols, 1, PANEL)
        col = 2
        for k, label in keys:
            self.text(col, row, k, AMBER, True)
            self.text(col + len(k) + 1, row, label, SOFT)
            col += len(k) + len(label) + 4
        if note:
            self.text(cols - 2 - len(note), row, note, DIM)

    def head(self, cols, note):
        self.rect(0, 0, cols, 1, PANEL)
        self.text(self.badge(0, 0, 'MAGI', AMBER), 0, 'council of three', AMBER, True)
        self.text(cols - 2 - len(note), 0, note, SOFT)

    def save(self, title):
        fonts = '\n'.join(font_face(n, ''.join(sorted(self.chars[w]))) for n, w in (('regular', 400), ('bold', 700)))
        body = '\n'.join(self.out)
        out = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="t" xml:space="preserve">
<title id="t">{html.escape(title)}</title>
<style>
{fonts}
text{{font:400 {CW / .6:.3f}px m,'IBM Plex Mono','DejaVu Sans Mono',Menlo,Consolas,monospace;white-space:pre}}
.b{{font-weight:700}}.m{{text-anchor:middle}}
.spin{{animation:spin .8s steps(4) infinite}}@keyframes spin{{100%{{transform:rotate(360deg)}}}}
.pulse{{animation:pulse 1.1s ease-in-out infinite alternate}}@keyframes pulse{{0%{{opacity:0}}}}
.blink{{animation:blink 1.1s step-end infinite}}@keyframes blink{{55%{{opacity:0}}}}
{chr(10).join(self.css)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<clipPath id="all"><path d="M8 0H{self.w - 8}q8 0 8 8V{self.h - 8}q0 8 -8 8H8q-8 0 -8 -8V8q0 -8 8 -8z"/></clipPath>
<g clip-path="url(#all)"><path d="M0 0H{self.w}V{self.h}H0z" fill="{BG}"/>
{body}
</g>
</svg>
'''
        (OUT / f'{self.name}.svg').write_text(out)
        print(f'{self.name}.svg {len(out) // 1024} KB')


def button(who):
    """widgets.rs, button(): `[s] Safer version`. Here it is the closed menu of a node."""
    name, number, own, *_ = NODES[who]
    s = Screen(f'button-{number}', 17, 2)
    s.add(f'<rect x=".8" y=".8" width="{s.w - 1.6}" height="{s.h - 1.6}" rx="7.2" fill="none" stroke="{own}" stroke-width="1.6"/>')
    label = f'[{number}] {name}'
    s.text((17 - len(label)) / 2, .5, label, own, True)
    s.save(name)


def mark(who):
    """The node's hexagon, small: it opens the title of every panel in a menu."""
    _, number, own, *_ = NODES[who]
    (OUT / f'node-{number}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 18 16"><path d="M5.2 1.2h7.6L16.8 8l-4 6.8H5.2L1.2 8z" fill="{BG}" stroke="{own}" stroke-width="2"/></svg>\n')


TITLE = ("Magi's terminal: a command is typed, three nodes vote on it, pentester 1, developer 2 and human 3. "
         'The first vote blocks it, the fix gets it approved.')

KEYS = (('1', 'pentester'), ('2', 'developer'), ('3', 'human'))

s = Screen('magi', 100, 28)
s.head(100, 'Rome, Italy')
s.wordmark(20, 2 * CH, 7, 2)
s.text(2, 6, 'Federico Tedeschi', TEXT, True)
s.text(20, 6, '· penetration tester', SOFT)
s.log(2, 8)
s.session(2, 13)
s.prompt(0, 24, 47)
s.rect(47, 1, 53, 26, PANEL)
s.add(f'<path d="M{47.5 * CW} {CH}V{27 * CH}" stroke="{RULE}" stroke-width="1.4"/>')
s.council(49, 2, 50, 8)
s.bars(49, 22, 50)
s.bar(27, 100, KEYS, 'open a node below')
s.save(TITLE)

s = Screen('magi-small', 48, 38)
s.head(48, 'Rome, Italy')
s.wordmark(20, 2 * CH, 7, 2)
s.text(2, 6, 'Federico Tedeschi', TEXT, True)
s.text(20, 6, '· penetration tester', SOFT)
s.rect(0, 8, 48, 17, PANEL)
s.council(2, 9, 44, 6)
s.session(2, 26)
s.prompt(0, 34, 48)
s.bar(37, 48, KEYS, '')
s.save(TITLE)

for who in NODES:
    button(who)
    mark(who)
# no size of its own: in the pages it takes the one written in the tag
(OUT / 'gap.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>\n')
