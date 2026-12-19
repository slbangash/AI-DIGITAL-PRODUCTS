"""Product 2: My Ramadan & Eid Activity Book (ages 5-9). 8.5 x 11 in paperback / printable."""
from lib import *

S = 'fill="none" stroke="#000" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
W, H = 600, 760   # drawing box for a full-page picture (px units inside the SVG)

CSS = """
h2 { font-size: 26pt; margin: 0 0 6px; text-align: center; }
.sub { text-align: center; font-size: 13pt; margin: 0 0 12px; color: #333; }
.art { width: 100%; height: 8.4in; }
table.tracker { width: 100%; border-collapse: collapse; font-size: 11pt; }
table.tracker td, table.tracker th { border: 2px solid #000; height: .52in; text-align: center; }
table.tracker th { background: #eee; height: .4in; }
.ws { margin: 0 auto; border-collapse: collapse; font-size: 17pt; font-weight: 600; }
.ws td { width: .44in; height: .44in; text-align: center; }
.words { columns: 3; font-size: 13pt; margin-top: 16px; text-align: center; }
.ws.ans { font-size: 9pt; } .ws.ans td { width: .2in; height: .2in; }
.lines div { border-bottom: 2px solid #999; height: .55in; }
"""


# ---------- pictures ----------

def star(cx, cy, r, n=5, inner=0.45, rot=-math.pi / 2):
    pts = []
    for i in range(2 * n):
        rr = r if i % 2 == 0 else r * inner
        pts.append(polar(cx, cy, rr, rot + math.pi * i / n))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"


def crescent(cx, cy, r, cut=0.78, shift=0.38):
    """Crescent from two circular arcs."""
    r2 = r * cut
    ox = cx + r * shift
    # intersection points of the two circles
    d = ox - cx
    a = (r * r - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r * r - a * a, 0))
    x = cx + a
    return f"M{x:.1f},{cy - h:.1f} A{r},{r} 0 1 0 {x:.1f},{cy + h:.1f} A{r2},{r2} 0 1 1 {x:.1f},{cy - h:.1f}Z"


def lantern(x, y, s=1.0):
    """A hanging lantern (fanoos) with its top at (x, y)."""
    def P(px, py): return f"{x + px * s:.1f},{y + py * s:.1f}"
    p = [f'<line x1="{x}" y1="{y - 60 * s}" x2="{x}" y2="{y}" stroke="#000" stroke-width="3"/>',
         f'<path d="M{P(-12, 0)} L{P(12, 0)} L{P(30, 30)} L{P(-30, 30)}Z" {S}/>',
         f'<path d="M{P(-30, 30)} L{P(30, 30)} L{P(40, 60)} L{P(40, 120)} L{P(30, 150)} L{P(-30, 150)} L{P(-40, 120)} L{P(-40, 60)}Z" {S}/>',
         f'<path d="M{P(-20, 45)} Q{P(0, 30)} {P(20, 45)} L{P(22, 120)} Q{P(0, 135)} {P(-22, 120)}Z" {S}/>',
         f'<path d="{star(x, y + 85 * s, 13 * s)}" {S}/>',
         f'<path d="M{P(-30, 150)} L{P(30, 150)} L{P(18, 170)} L{P(-18, 170)}Z" {S}/>',
         f'<circle cx="{x}" cy="{y + 180 * s:.1f}" r="{7 * s:.1f}" {S}/>']
    return "".join(p)


def dome(cx, base, w, h):
    return f"M{cx - w / 2:.1f},{base} C{cx - w / 2:.1f},{base - h * .7:.1f} {cx - w * .1:.1f},{base - h * .8:.1f} {cx},{base - h} " \
           f"C{cx + w * .1:.1f},{base - h * .8:.1f} {cx + w / 2:.1f},{base - h * .7:.1f} {cx + w / 2:.1f},{base}Z"


def mosque():
    g = []
    gy = 700
    g.append(f'<path d="M40,{gy} L560,{gy}" {S}/>')
    # main hall
    g.append(f'<rect x="150" y="420" width="300" height="{gy - 420}" {S}/>')
    g.append(f'<path d="{dome(300, 420, 220, 190)}" {S}/>')
    g.append(f'<path d="M300,230 L300,195" {S}/><path d="{crescent(300, 180, 16)}" {S}/>')
    # side domes
    for cx in (195, 405):
        g.append(f'<path d="{dome(cx, 420, 70, 70)}" {S}/>')
    # arched door and windows
    g.append(f'<path d="M265,{gy} L265,580 Q300,520 335,580 L335,{gy}" {S}/>')
    for x in (180, 380):
        g.append(f'<path d="M{x},540 L{x},490 Q{x + 20},460 {x + 40},490 L{x + 40},540Z" {S}/>')
    # minarets
    for mx in (85, 515):
        g.append(f'<rect x="{mx - 22}" y="260" width="44" height="{gy - 260}" {S}/>')
        g.append(f'<rect x="{mx - 32}" y="360" width="64" height="18" {S}/>')
        g.append(f'<rect x="{mx - 32}" y="260" width="64" height="18" {S}/>')
        g.append(f'<path d="{dome(mx, 260, 44, 70)}" {S}/>')
        g.append(f'<path d="M{mx},190 L{mx},170" {S}/>')
    # stars and moon in the sky
    g.append(f'<path d="{crescent(500, 110, 45)}" {S}/>')
    for (x, y, r) in [(120, 90, 18), (220, 140, 12), (400, 80, 14), (560, 210, 10), (40, 190, 12)]:
        g.append(f'<path d="{star(x, y, r)}" {S}/>')
    return svg(W, H, "".join(g), 'height="100%"')


def lanterns_page():
    g = [f'<path d="M0,40 Q150,90 300,40 Q450,-10 600,40" {S}/>']
    for i, (x, s) in enumerate([(70, 1.0), (190, 1.3), (300, 1.6), (410, 1.3), (530, 1.0)]):
        g.append(lantern(x, 130 + (i % 2) * 40, s))
    g.append(f'<path d="{crescent(300, 620, 90)}" {S}/>')
    for (x, y, r) in [(120, 560, 22), (480, 560, 22), (180, 690, 14), (420, 690, 14)]:
        g.append(f'<path d="{star(x, y, r)}" {S}/>')
    return svg(W, H, "".join(g), 'height="100%"')


def geometric_page(seed=1):
    """Eight-point star tiling: a classic Islamic geometric pattern."""
    g = []
    step = 150
    for row in range(-1, 7):
        for col in range(-1, 5):
            cx, cy = col * step + 75, row * step + 60
            r = 64
            sq1 = " L".join(f"{polar(cx, cy, r, math.pi / 4 * k)[0]:.1f},{polar(cx, cy, r, math.pi / 4 * k)[1]:.1f}" for k in (0, 2, 4, 6))
            sq2 = " L".join(f"{polar(cx, cy, r, math.pi / 4 * k + math.pi / 4)[0]:.1f},{polar(cx, cy, r, math.pi / 4 * k + math.pi / 4)[1]:.1f}" for k in (0, 2, 4, 6))
            g.append(f'<path d="M{sq1}Z" {S}/><path d="M{sq2}Z" {S}/><circle cx="{cx}" cy="{cy}" r="22" {S}/>')
            g.append(f'<path d="{star(cx, cy, 16, 8, 0.6)}" {S}/>')
            if row >= 0 and col >= 0:
                g.append(f'<path d="{star(cx + 75, cy + 75, 26, 4, 0.45, 0)}" {S}/>')
    return svg(W, H, f'<clipPath id="c{seed}"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath>'
                      f'<g clip-path="url(#c{seed})">{"".join(g)}</g><rect x="2" y="2" width="{W - 4}" height="{H - 4}" {S}/>', 'height="100%"')


def hex_pattern(seed=2):
    """Six-point stars on a triangular grid."""
    g = []
    step = 110
    for row in range(-1, 9):
        for col in range(-1, 7):
            cx = col * step + (step / 2 if row % 2 else 0) + 20
            cy = row * step * 0.866 + 40
            g.append(f'<path d="{star(cx, cy, 52, 6, 0.58)}" {S}/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="14" {S}/>')
            g.append(f'<path d="{star(cx, cy, 30, 6, 0.6, 0)}" {S}/>')
    return svg(W, H, f'<clipPath id="h{seed}"><rect width="{W}" height="{H}"/></clipPath><g clip-path="url(#h{seed})">{"".join(g)}</g>'
                      f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" {S}/>', 'height="100%"')


def big_lantern():
    return svg(W, H, lantern(300, 110, 3.3), 'height="100%"')


def moon_chart():
    cells = "".join(f'<g><circle cx="{70 + (i % 6) * 92}" cy="{70 + (i // 6) * 130}" r="36" {S}/>'
                    f'<text x="{70 + (i % 6) * 92}" y="{128 + (i // 6) * 130}" text-anchor="middle" font-family="Fredoka" font-size="17">Night {i + 1}</text></g>'
                    for i in range(30))
    return svg(W, 680, cells, 'height="7.6in"')


def kindness_jar():
    g = f'<path d="M170,140 L430,140 L430,190 Q520,230 520,330 L520,640 Q520,700 460,700 L140,700 Q80,700 80,640 L80,330 Q80,230 170,190Z" {S}/>' \
        f'<rect x="150" y="90" width="300" height="50" rx="10" {S}/>'
    return svg(W, H, g, 'height="100%"')


def gifts_page():
    g = []
    for (x, y, w, h) in [(60, 470, 200, 200), (290, 520, 150, 150), (460, 440, 110, 230)]:
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {S}/><rect x="{x - 8}" y="{y}" width="{w + 16}" height="40" {S}/>')
        g.append(f'<path d="M{x + w / 2},{y} L{x + w / 2},{y + h}" {S}/>')
        g.append(f'<path d="M{x + w / 2},{y} C{x + w / 2 - 50},{y - 60} {x + w / 2 - 70},{y} {x + w / 2},{y}" {S}/>')
        g.append(f'<path d="M{x + w / 2},{y} C{x + w / 2 + 50},{y - 60} {x + w / 2 + 70},{y} {x + w / 2},{y}" {S}/>')
    for (x, y) in [(120, 120), (240, 80), (380, 130), (500, 90)]:
        g.append(f'<ellipse cx="{x}" cy="{y}" rx="48" ry="60" {S}/><path d="M{x},{y + 60} q-10,40 12,80 q16,40 -8,90" {S}/>')
    g.append(f'<text x="300" y="400" text-anchor="middle" font-family="Fredoka" font-size="68" font-weight="700" fill="none" stroke="#000" stroke-width="2.5">Eid Mubarak!</text>')
    return svg(W, H, "".join(g), 'height="100%"')


# ---------- puzzles ----------

def maze(cols, rows, seed, start_label="Start", end_label="Mosque"):
    rng = random.Random(seed)
    walls = {(c, r): {"N", "S", "E", "W"} for c in range(cols) for r in range(rows)}
    stack, seen = [(0, 0)], {(0, 0)}
    D = {"N": (0, -1, "S"), "S": (0, 1, "N"), "E": (1, 0, "W"), "W": (-1, 0, "E")}
    while stack:
        c, r = stack[-1]
        opts = [(d, c + dx, r + dy, o) for d, (dx, dy, o) in D.items() if (c + dx, r + dy) in walls and (c + dx, r + dy) not in seen]
        if not opts:
            stack.pop(); continue
        d, nc, nr, o = rng.choice(opts)
        walls[(c, r)].discard(d); walls[(nc, nr)].discard(o)
        seen.add((nc, nr)); stack.append((nc, nr))
    walls[(0, 0)].discard("W"); walls[(cols - 1, rows - 1)].discard("E")
    cs = min(560 / cols, 640 / rows)
    ox, oy = (W - cols * cs) / 2, 60
    segs = []
    for (c, r), ws in walls.items():
        x, y = ox + c * cs, oy + r * cs
        if "N" in ws: segs.append(f"M{x:.1f},{y:.1f}h{cs:.1f}")
        if "S" in ws: segs.append(f"M{x:.1f},{y + cs:.1f}h{cs:.1f}")
        if "W" in ws: segs.append(f"M{x:.1f},{y:.1f}v{cs:.1f}")
        if "E" in ws: segs.append(f"M{x + cs:.1f},{y:.1f}v{cs:.1f}")
    body = f'<path d="{" ".join(segs)}" fill="none" stroke="#000" stroke-width="4" stroke-linecap="square"/>'
    body += f'<text x="{ox - 6}" y="{oy - 14}" font-family="Fredoka" font-size="22">{start_label} ↓</text>'
    body += f'<text x="{ox + cols * cs + 4}" y="{oy + rows * cs + 30}" font-family="Fredoka" font-size="22" text-anchor="end">↑ {end_label}</text>'
    return svg(W, H, body, 'height="100%"')


def word_search(words, n, seed):
    rng = random.Random(seed)
    grid = [[None] * n for _ in range(n)]
    dirs = [(1, 0), (0, 1), (1, 1)]  # right, down, diagonal: right for young readers
    placed = []
    for w in sorted(words, key=len, reverse=True):
        for _ in range(500):
            dx, dy = rng.choice(dirs)
            x = rng.randrange(0, n - (len(w) - 1) * dx)
            y = rng.randrange(0, n - (len(w) - 1) * dy)
            if all(grid[y + i * dy][x + i * dx] in (None, ch) for i, ch in enumerate(w)):
                for i, ch in enumerate(w):
                    grid[y + i * dy][x + i * dx] = ch
                placed.append((w, x, y, dx, dy))
                break
        else:
            raise RuntimeError(f"could not place {w}")
    letters = "ABCDEFGHIJKLMNOPRSTUWY"
    filled = [[c or rng.choice(letters) for c in row] for row in grid]
    return filled, placed


def ws_table(grid, placed=None):
    hit = set()
    for (w, x, y, dx, dy) in placed or []:
        for i in range(len(w)):
            hit.add((x + i * dx, y + i * dy))
    rows = "".join("<tr>" + "".join(
        f'<td style="{"background:#ccc;" if (x, y) in hit else ""}">{ch}</td>' for x, ch in enumerate(row)) + "</tr>"
        for y, row in enumerate(grid))
    return f'<table class="ws">{rows}</table>'


def dot_to_dot(path_pts, title):
    pts = path_pts
    body = []
    for i, (x, y) in enumerate(pts, 1):
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#000"/>')
        body.append(f'<text x="{x + 8:.1f}" y="{y - 8:.1f}" font-family="Fredoka" font-size="15">{i}</text>')
    return svg(W, H, "".join(body), 'height="100%"')


def dome_points():
    """Outline of a mosque with an onion dome and an arched door, as a dot-to-dot."""
    left = [(150, 440), (118, 405), (110, 360), (118, 315), (145, 270), (185, 232), (230, 200), (270, 175)]
    right = [(600 - x, y) for x, y in reversed(left)]
    return [(150, 660)] + left + [(300, 140)] + right + [
        (450, 660), (350, 660), (350, 575), (300, 530), (250, 575), (250, 660)]


def star_points():
    pts = []
    for i in range(10):
        rr = 300 if i % 2 == 0 else 125
        a = -math.pi / 2 + math.pi * i / 5
        x0, y0 = polar(300, 400, rr, a)
        rr2 = 125 if i % 2 == 0 else 300
        x1, y1 = polar(300, 400, rr2, a + math.pi / 5)
        pts += [(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2)]
    return pts


# ---------- build ----------

WORDS_1 = ["RAMADAN", "IFTAR", "SUHOOR", "DATES", "MOON", "PRAYER", "QURAN", "FAST", "EID", "MOSQUE"]
WORDS_2 = ["CHARITY", "KINDNESS", "PATIENCE", "FAMILY", "SHARING", "LANTERN", "STARS", "THANKS", "GIFTS", "SMILE"]
WORDS_3 = ["ZAKAT", "TARAWEEH", "GRATITUDE", "NEIGHBOUR", "HELPING", "WATER", "FRIENDS", "DUA", "CRESCENT", "JOY"]
WORDS_4 = ["SUNSET", "SUNRISE", "MORNING", "NIGHT", "PLATE", "SAMOSA", "PAKORA", "JUICE", "DATES", "SOUP"]
WORDS_5 = ["MUBARAK", "CLOTHES", "HENNA", "VISIT", "COUSINS", "SWEETS", "SEWAIYAN", "PRESENT", "HUG", "HAPPY"]
ANSWER_SETS = ((WORDS_1, 11, 5), (WORDS_2, 12, 9), (WORDS_3, 13, 21), (WORDS_4, 12, 33), (WORDS_5, 12, 41))
GOOD_DEEDS = ["Helped at home", "Shared with someone", "Said something kind", "Read or listened to Quran",
              "Prayed", "Gave in charity", "Was patient", "Said thank you"]


def colour_page(title, art):
    return page(f'<h2>{title}</h2><div class="art">{art}</div>')


def build():
    pages = [
        page('<div style="margin-top:2.4in"><div style="font-size:42pt;font-weight:700;line-height:1.1">My Ramadan<br>&amp; Eid Activity Book</div>'
             '<p style="font-size:18pt">Colouring · Mazes · Word Search · Dot-to-Dot · Trackers</p><p style="font-size:15pt">Ages 5–9</p></div>', "center nonum"),
        page('<div style="margin-top:3in;font-size:20pt">This book belongs to:<div style="border-bottom:2px solid #000;width:5in;height:.8in;margin:auto"></div></div>', "center nonum"),
        page(f'<div style="position:absolute;bottom:0;font-size:10pt;line-height:1.6">My Ramadan &amp; Eid Activity Book<br>© {AUTHOR}. All rights reserved.<br>'
             'No part of this book may be reproduced without written permission, except that parents and teachers may copy pages for use with their own children or class.<br>'
             'Answers to the word searches are at the back of the book.<br>First edition.</div>', "nonum"),
    ]
    # tracker
    header = "<tr><th>Day</th>" + "".join(f"<th style='font-size:8.5pt'>{d}</th>" for d in GOOD_DEEDS) + "</tr>"
    for part, days in ((1, range(1, 16)), (2, range(16, 31))):
        rows = "".join(f"<tr><td>{d}</td>" + "<td></td>" * len(GOOD_DEEDS) + "</tr>" for d in days)
        pages.append(page(f'<h2>My Good Deeds Tracker</h2><p class="sub">Colour a box for each good deed. Days {days[0]}–{days[-1]}</p>'
                          f'<table class="tracker">{header}{rows}</table>'))
    pages.append(page('<h2>My Ramadan Goals</h2><p class="sub">This Ramadan I want to…</p><div class="lines">' + "<div></div>" * 13 + "</div>"))
    def ws_page(title, words, n, seed):
        return page(f'<h2>{title}</h2><p class="sub">Find the words across, down and diagonally.</p>'
                    f'{ws_table(word_search(words, n, seed)[0])}<div class="words">{"<br>".join(words)}</div>')
    pages += [colour_page("Colour the Mosque", mosque()), blank(),
              page('<h2>Help me find the way to the mosque!</h2>' + maze(8, 10, 3)),
              ws_page("Ramadan Word Search", WORDS_1, 11, 5),
              colour_page("Colour the Lanterns", lanterns_page()), blank(),
              page('<h2>Join the dots: what will you find?</h2>' + dot_to_dot(dome_points(), "")),
              page('<h2>Moon Watch</h2><p class="sub">Look at the moon each night and draw its shape.</p>' + moon_chart()),
              page('<h2>A Tricky Maze</h2>' + maze(12, 15, 11, "Start", "Iftar!")),
              ws_page("Kindness Word Search", WORDS_2, 12, 9),
              colour_page("Colour the Star Pattern", geometric_page()), blank(),
              page('<h2>My Kindness Jar</h2><p class="sub">Each time you do something kind, write it in the jar.</p>' + kindness_jar()),
              page('<h2>Join the dots to make a star</h2>' + dot_to_dot(star_points(), "")),
              ws_page("Iftar Word Search", WORDS_4, 12, 33),
              page('<h2>Find the way to the dates!</h2>' + maze(14, 17, 27, "Start", "Dates")),
              colour_page("Colour the Hexagon Stars", hex_pattern()), blank(),
              page('<h2>Design Your Own Lantern</h2><p class="sub">Decorate the lantern with patterns and colours.</p><div class="art" style="height:8in">' + big_lantern() + '</div>'),
              ws_page("Big Word Search", WORDS_3, 13, 21),
              page('<h2>The Biggest Maze!</h2>' + maze(18, 22, 17, "Start", "Eid!")),
              page('<h2>Iftar with My Family</h2><p class="sub">Draw your family sharing iftar.</p><div style="border:3px solid #000;border-radius:16px;height:8.2in"></div>'),
              ws_page("Eid Word Search", WORDS_5, 12, 41),
              page('<h2>Super Maze</h2>' + maze(20, 25, 51, "Start", "Mosque")),
              ]
    pages.append(page('<h2>My Iftar Plate</h2><p class="sub">Draw your favourite iftar foods on the plate.</p>'
                      + svg(W, 640, f'<circle cx="300" cy="320" r="280" {S}/><circle cx="300" cy="320" r="220" {S}/>', 'height="7.4in"')))
    pages.append(colour_page("Eid Mubarak!", gifts_page()))
    pages.append(blank())
    pages.append(page('<h2>My Eid Day</h2><p class="sub">Draw a picture of your Eid day, then write about it.</p>'
                      '<div style="border:3px solid #000;border-radius:16px;height:4.6in"></div><div class="lines" style="margin-top:10px">' + "<div></div>" * 5 + "</div>"))
    card = svg(W, 330, f'<rect x="10" y="10" width="580" height="310" rx="20" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="10 8"/>'
                       f'<path d="{crescent(140, 165, 80)}" {S}/><path d="{star(230, 110, 22)}" {S}/>'
                       f'<text x="390" y="150" text-anchor="middle" font-family="Fredoka" font-size="50" font-weight="700">Eid</text>'
                       f'<text x="390" y="210" text-anchor="middle" font-family="Fredoka" font-size="50" font-weight="700">Mubarak!</text>'
                       f'<text x="390" y="270" text-anchor="middle" font-family="Fredoka" font-size="18">To: ________________</text>')
    pages.append(page(f'<h2>Make an Eid Card</h2><p class="sub">Colour it, cut along the dotted line, and give it to someone you love.</p>{card}<div style="height:20px"></div>{card}'))
    pages.append(blank())
    # answers
    sols = "".join('<div style="display:inline-block;vertical-align:top;margin:6px 10px">' + ws_table(*word_search(w, n, s)).replace('class="ws"', 'class="ws ans"') + '</div>'
                   for w, n, s in ANSWER_SETS)
    pages.append(page(f'<h2>Word Search Answers</h2>{sols}'))
    pdf = render(pages, "ramadan-activity-interior", css=CSS, page_numbers=False)

    art = f'{lantern(90, 120, 1.2).replace(S, S.replace("#000", "#ffd66b"))}{lantern(486, 120, 1.2).replace(S, S.replace("#000", "#ffd66b"))}' \
          f'<path d="{crescent(288, 230, 95)}" fill="#ffd66b"/>' + "".join(
              f'<path d="{star(x, y, r)}" fill="#ffd66b"/>' for x, y, r in [(170, 110, 14), (420, 300, 12), (60, 420, 10), (520, 470, 12), (300, 80, 9)])
    front = f"""<div style="position:absolute;inset:0">{svg(612, 792, art, 'height="100%"').replace('stroke="#000"', 'stroke="#ffd66b"')}</div>
      <div style="position:absolute;left:0;right:0;top:4.4in;text-align:center">
        <div style="font-size:44pt;font-weight:700;line-height:1.05">My Ramadan<br>&amp; Eid</div>
        <div style="font-size:30pt;font-weight:600;color:#ffd66b">Activity Book</div>
        <div style="font-size:16pt;margin-top:16px">Colouring · Mazes · Word Search · Dot-to-Dot</div>
        <div style="font-size:14pt;margin-top:8px">Ages 5–9</div></div>
      <div style="position:absolute;left:0;right:0;bottom:.55in;text-align:center;font-size:13pt;letter-spacing:.1em">{AUTHOR}</div>"""
    back = """<div style="padding:.9in .8in;font-size:14pt;line-height:1.5">
      <div style="font-size:21pt;font-weight:600;margin-bottom:14px">A month of fun, kindness and colour.</div>
      <ul><li>30-day good deeds tracker</li><li>Colouring pages: mosque, lanterns, star pattern, Eid gifts</li>
      <li>Mazes from easy to tricky</li><li>Word searches, with answers</li><li>Dot-to-dot pictures</li>
      <li>Ramadan goals, iftar plate and "My Eid Day" pages</li><li>A cut-out Eid card to give away</li></ul></div>"""
    cov = cover("ramadan-activity-cover", pdf, (8.5, 11), front, back, bg="#2b2d6e", fg="#fff")
    return pdf, cov


if __name__ == "__main__":
    pdf, (c, n, spine, size) = build()
    print(pdf, n, "pages; cover", c, f"{size[0]:.3f}x{size[1]:.3f}in spine {spine:.3f}")
