"""My Big Feelings: a kids' emotions workbook (ages 5-10), 8.5 x 11 in paperback.
Run: python3 feelings_workbook.py -> out/feelings-workbook-interior.pdf, out/feelings-workbook-cover.pdf"""
import math
from lib import render, page, blank, cover, svg, AUTHOR, esc

S = 'fill="none" stroke="#000" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'


def face(kind, cx=150, cy=150, r=120, stroke=S):
    """Simple line-art face for each feeling (eyes, brows, mouth vary)."""
    p = [f'<circle cx="{cx}" cy="{cy}" r="{r}" {stroke}/>']
    ex, ey, er = r * 0.38, cy - r * 0.18, r * 0.09
    eyes = lambda rr=er: "".join(f'<circle cx="{cx + s * ex}" cy="{ey}" r="{rr}" fill="#000"/>' for s in (-1, 1))
    my = cy + r * 0.38
    m = r * 0.45
    if kind == "happy":
        p += [eyes(), f'<path d="M{cx - m},{my - 15} Q{cx},{my + 45} {cx + m},{my - 15}" {stroke}/>']
    elif kind == "sad":
        p += [eyes(), f'<path d="M{cx - m},{my + 20} Q{cx},{my - 30} {cx + m},{my + 20}" {stroke}/>',
              f'<path d="M{cx + ex},{ey + 25} q-10,25 0,32 q10,-7 0,-32Z" {stroke}/>']
    elif kind == "angry":
        p += [eyes(), *(f'<line x1="{cx + s * (ex + 28)}" y1="{ey - 40}" x2="{cx + s * (ex - 25)}" y2="{ey - 18}" {stroke}/>' for s in (-1, 1)),
              f'<path d="M{cx - m},{my + 10} Q{cx},{my - 25} {cx + m},{my + 10}" {stroke}/>']
    elif kind == "scared":
        p += [eyes(er * 1.6), *(f'<path d="M{cx + s * ex - 22},{ey - 38} Q{cx + s * ex},{ey - 52} {cx + s * ex + 22},{ey - 38}" {stroke}/>' for s in (-1, 1)),
              f'<path d="M{cx - m},{my} q{m / 4},-15 {m / 2},0 t{m / 2},0 t{m / 2},0 t{m / 2},0" {stroke}/>']
    elif kind == "surprised":
        p += [eyes(er * 1.5), *(f'<path d="M{cx + s * ex - 22},{ey - 45} Q{cx + s * ex},{ey - 62} {cx + s * ex + 22},{ey - 45}" {stroke}/>' for s in (-1, 1)),
              f'<ellipse cx="{cx}" cy="{my}" rx="{r * 0.16}" ry="{r * 0.22}" {stroke}/>']
    elif kind == "worried":
        p += [eyes(), *(f'<line x1="{cx + s * (ex - 25)}" y1="{ey - 42}" x2="{cx + s * (ex + 25)}" y2="{ey - 30}" {stroke}/>' for s in (-1, 1)),
              f'<path d="M{cx - m},{my + 5} q{m / 2},-18 {m},0 t{m},0" {stroke}/>']
    elif kind == "calm":
        p += [*(f'<path d="M{cx + s * ex - 18},{ey} Q{cx + s * ex},{ey + 14} {cx + s * ex + 18},{ey}" {stroke}/>' for s in (-1, 1)),
              f'<path d="M{cx - m * .7},{my - 5} Q{cx},{my + 22} {cx + m * .7},{my - 5}" {stroke}/>']
    elif kind == "excited":
        p += [*(f'<path d="M{cx + s * ex - 18},{ey + 8} L{cx + s * ex},{ey - 12} L{cx + s * ex + 18},{ey + 8}" {stroke}/>' for s in (-1, 1)),
              f'<path d="M{cx - m},{my - 20} Q{cx},{my + 60} {cx + m},{my - 20}Z" {stroke}/>']
    elif kind == "blank":
        pass
    return "".join(p)


FEELINGS = [
    ("happy", "Happy", "#f7c948", "Happy feels light and warm, like sunshine inside."),
    ("sad", "Sad", "#5b8def", "Sad can feel heavy. It is OK to cry and to ask for a hug."),
    ("angry", "Angry", "#e5534b", "Angry can feel hot and fast. Angry is OK; hurting is not."),
    ("scared", "Scared", "#8e6bd8", "Scared is your body trying to keep you safe."),
    ("worried", "Worried", "#3fb0a8", "Worried is when your mind keeps asking 'what if?'"),
    ("surprised", "Surprised", "#f28c38", "Surprised happens when something unexpected pops up!"),
    ("calm", "Calm", "#6cc070", "Calm feels slow and peaceful, like a quiet lake."),
    ("excited", "Excited", "#ef6fa8", "Excited is bubbly energy, when something fun is coming."),
]

CSS = """
h1 { font-size: 30pt; font-weight: 600; margin: 0 0 6px; text-align: center; }
h2 { font-size: 22pt; font-weight: 600; margin: 0 0 6px; }
.sub { font-size: 14pt; text-align: center; margin: 0 0 14px; }
.q { font-size: 15pt; font-weight: 500; margin: 16px 0 4px; }
.ln { border-bottom: 2px dashed #888; height: 38px; }
.box { border: 3px solid #222; border-radius: 18px; padding: 12px 16px; }
.grid { display: flex; flex-wrap: wrap; justify-content: space-around; }
.chip { width: 31%; border: 3px solid #222; border-radius: 16px; padding: 10px; margin: 6px 0; font-size: 13pt; text-align: center; height: 1.55in; display: flex; align-items: center; justify-content: center; }
p { font-size: 14pt; line-height: 1.5; }
"""


def lines(n):
    return '<div class="ln"></div>' * n


def feeling_pages(kind, name, col, blurb):
    p1 = page(f"""<h1>{name}</h1><p class="sub">{esc(blurb)}</p>
      <div style="display:flex;justify-content:center">{svg(300, 300, face(kind), 'width="4.6in"')}</div>
      <p class="sub" style="margin-top:14px">Colour this {name.lower()} face. What colour is {name.lower()} for you?</p>""")
    p2 = page(f"""<h2>When I feel {name.lower()}…</h2>
      <div class="q">I feel {name.lower()} when</div>{lines(3)}
      <div class="q">In my body, {name.lower()} feels like (tummy, hands, face, heart…)</div>{lines(2)}
      <div class="q">Draw a time you felt {name.lower()}:</div>
      <div class="box" style="height:3.1in"></div>
      <div class="q">Something that helps when I feel {name.lower()}:</div>{lines(1)}""")
    return [p1, p2]


def star_breath():
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = 230 if i % 2 == 0 else 95
        pts.append((300 + r * math.cos(a), 280 + r * math.sin(a)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
    labels = "".join(f'<text x="{x + (14 if x > 300 else -14):.0f}" y="{y + (-12 if y < 280 else 26):.0f}" font-size="18" text-anchor="{"start" if x > 300 else "end"}" font-family="Fredoka">{"in" if i % 2 == 0 else "out"}</text>'
                     for i, (x, y) in enumerate(pts) if False)
    return svg(600, 560, f'<path d="{d}" fill="none" stroke="#000" stroke-width="4" stroke-dasharray="14 10"/>{labels}<circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="10" fill="#000"/>', 'width="6in"')


def box_breath():
    lab = [("Breathe in 1-2-3-4", 300, 50, 0), ("Hold 1-2-3-4", 560, 300, 90), ("Breathe out 1-2-3-4", 300, 560, 0), ("Hold 1-2-3-4", 40, 300, -90)]
    t = "".join(f'<text x="{x}" y="{y}" font-size="24" text-anchor="middle" font-family="Fredoka" transform="rotate({r} {x} {y})">{s}</text>' for s, x, y, r in lab)
    return svg(600, 600, f'<rect x="90" y="90" width="420" height="420" fill="none" stroke="#000" stroke-width="4" stroke-dasharray="16 10" rx="8"/><circle cx="90" cy="510" r="12" fill="#000"/>{t}', 'width="5.8in"')


def flower_breath():
    from lib import flower
    import random
    return svg(600, 600, flower(300, 300, 240, n=8, layers=2, rng=random.Random(4), sw=4), 'width="5in"')


def thermometer():
    levels = ["Calm and ready", "A little bit upset", "Upset", "Very upset", "Too big to handle!"]
    bars = "".join(f'<rect x="200" y="{60 + i * 100}" width="140" height="100" fill="none" stroke="#000" stroke-width="4"/>'
                   f'<text x="370" y="{118 + i * 100}" font-size="24" font-family="Fredoka">{5 - i}  {levels[4 - i]}</text>' for i in range(5))
    return svg(700, 680, bars + '<circle cx="270" cy="610" r="55" fill="none" stroke="#000" stroke-width="4"/>', 'width="6.6in"')


def checkin(n):
    faces = "".join(f'<div style="text-align:center;width:24%">{svg(300, 300, face(k), "width=1.15in")}<div style="font-size:11pt">{nm}</div></div>' for k, nm, *_ in FEELINGS)
    return page(f"""<h2>Daily Feelings Check-in {n}</h2>
      <div style="font-size:13pt">Day: ________________  Date: ________________</div>
      <div class="q">Circle how you feel today:</div>
      <div class="grid">{faces}</div>
      <div class="q">Why do I feel this way?</div>{lines(2)}
      <div class="q">One thing that went well today:</div>{lines(1)}
      <div class="q">What I can do to help myself or someone else:</div>{lines(1)}""")


def build():
    pages = [
        page(f"""<div class="center" style="height:100%">{svg(300, 300, face("happy"), 'width="2.6in"')}
            <h1 style="font-size:40pt;margin-top:18px">My Big Feelings</h1><p class="sub">A workbook for understanding and calming big emotions</p>
            <p class="sub" style="margin-top:50px">This book belongs to</p><div class="ln" style="width:4in"></div></div>""", "nonum"),
        page(f'<div style="position:absolute;bottom:0;font-size:10pt;line-height:1.5">© {AUTHOR}. All rights reserved.<br>'
             'For grown-ups: this workbook is for learning and play. It is not therapy and does not replace help from a doctor, counsellor or teacher. '
             'If a child\'s feelings seem too big for too long, please ask a professional for support.</div>', "nonum"),
        page("""<h2>For grown-ups</h2>
          <p>All feelings are allowed. Children who can <b>name</b> a feeling find it easier to <b>handle</b> it.</p>
          <p>Work through this book together, a page or two at a time. Let your child colour, draw and talk. There are no wrong answers.</p>
          <p>The breathing pages are best practised when your child is calm, so the skill is ready when a big feeling arrives.</p>
          <p>The daily check-in pages at the back can be used at bedtime: they take about five minutes.</p>"""),
        page(f"""<h1>All About Me</h1>
          <div class="q">My name is</div>{lines(1)}<div class="q">I am ____ years old.</div>
          <div class="q">Things I love:</div>{lines(2)}<div class="q">People who care about me:</div>{lines(2)}
          <div class="q">Draw yourself!</div><div class="box" style="height:3.3in"></div>"""),
        page(f"""<h1>Feelings Faces</h1><p class="sub">Everyone has lots of feelings. Can you colour each one?</p>
          <div class="grid">{"".join(f'<div style="text-align:center;width:23%;margin:30px 1% 10px">{svg(300, 300, face(k), "width=1.45in")}<div style="font-size:16pt">{nm}</div></div>' for k, nm, *_ in FEELINGS)}</div>"""),
    ]
    for f in FEELINGS:
        pages += feeling_pages(*f)
    pages += [
        page(f"""<h1>Draw Your Own Feeling</h1><p class="sub">Is there a feeling that wasn't in this book? Draw its face and give it a name.</p>
          <div style="display:flex;justify-content:center">{svg(300, 300, face("blank"), 'width="4.4in"')}</div>
          <div class="q">This feeling is called</div>{lines(1)}<div class="q">I feel it when</div>{lines(2)}"""),
        page(f"""<h1>My Feelings Thermometer</h1><p class="sub">Colour up to how big your feeling is. Which number are you now?</p>
          <div style="display:flex;justify-content:center">{thermometer()}</div>"""),
        page(f"""<h1>Star Breathing</h1><p class="sub">Trace the star with your finger. Breathe in going up, out going down.</p>
          <div style="display:flex;justify-content:center">{star_breath()}</div>"""),
        page(f"""<h1>Box Breathing</h1><p class="sub">Start at the dot. Trace each side slowly while you count to 4.</p>
          <div style="display:flex;justify-content:center">{box_breath()}</div>"""),
        page(f"""<h1>Smell the Flower</h1><p class="sub">Breathe in slowly through your nose as if smelling a flower… then blow out gently. Colour it in!</p>
          <div style="display:flex;justify-content:center">{flower_breath()}</div>"""),
        page("""<h1>My Calm-Down Toolbox</h1><p class="sub">Tick the ideas that help you. Add your own in the empty boxes!</p>
          <div class="grid">""" + "".join(f'<div class="chip">☐ {t}</div>' for t in [
              "Take 5 slow breaths", "Hug someone I love", "Drink some water", "Squeeze a pillow", "Count to 10",
              "Draw or colour", "Talk to a grown-up", "Go for a walk", "Listen to quiet sounds", "Make dua", "Read a book",
              "Stretch like a cat", "", "", ""]) + "</div>"),
        page(f"""<h1>My Calm-Down Plan</h1>
          <div class="q">When I start to feel upset, my body tells me by</div>{lines(2)}
          <div class="q">First, I will</div>{lines(1)}<div class="q">Then, I will</div>{lines(1)}
          <div class="q">A grown-up I can talk to is</div>{lines(1)}<div class="q">A calm place I can go is</div>{lines(1)}
          <div class="q">Something kind I can say to myself:</div>{lines(2)}"""),
        page(f"""<h1>Worry Jar</h1><p class="sub">Write or draw your worries inside the jar. Putting worries on paper makes them smaller.</p>
          <div style="display:flex;justify-content:center">{svg(500, 600, '<path d="M150,70 h200 v40 q90,40 90,140 v260 q0,60 -60,60 h-260 q-60,0 -60,-60 v-260 q0,-100 90,-140Z" ' + S + '/><rect x="135" y="30" width="230" height="40" rx="10" ' + S + '/>', 'width="5.2in"')}</div>"""),
        page(f"""<h1>Kind Words for Me</h1><p class="sub">Colour the words, then say them out loud!</p>
          <div class="grid" style="margin-top:20px">""" + "".join(
            f'<div class="chip" style="font-size:20pt;font-weight:600;height:1.6in;width:47%">{t}</div>' for t in
            ["I can do hard things", "My feelings are OK", "I am loved", "I can try again", "I can ask for help", "I am brave"]) + "</div>"),
    ]
    for i in range(1, 15):
        pages.append(checkin(i))
    pages.append(page(f"""<div class="center" style="height:100%"><h1>Well Done!</h1>
        {svg(300, 300, face("excited"), 'width="3in"')}<p class="sub" style="font-size:18pt;margin-top:20px">You learned so much about your big feelings.</p>
        <div class="ln" style="width:4.5in;margin-top:40px"></div><p>Name</p><div class="ln" style="width:4.5in"></div><p>Date</p></div>"""))
    pdf = render(pages, "feelings-workbook-interior", css=CSS, page_numbers=False)

    bubbles = "".join(f'<g transform="translate({x},{y}) scale({s})">{face(k, stroke=f"fill=\"{c}\" stroke=\"#222\" stroke-width=\"6\"")}</g>'
                      for (k, _, c, _), (x, y, s) in zip(FEELINGS, [(30, 30, .6), (235, 70, .48), (420, 25, .58), (40, 430, .5),
                                                                       (250, 440, .42), (440, 440, .5), (60, 610, .42), (430, 615, .42)]))
    front = f"""<div style="position:absolute;inset:0">{svg(612, 792, bubbles, 'height="100%"')}</div>
      <div style="position:absolute;left:.4in;right:.4in;top:3.95in;background:#fff;border-radius:28px;padding:18px;text-align:center;border:5px solid #222">
        <div style="font-size:46pt;font-weight:700;line-height:1">My Big Feelings</div>
        <div style="font-size:16pt;margin-top:8px">A Kids' Workbook for Naming, Understanding<br>and Calming Big Emotions</div>
        <div style="font-size:13pt;margin-top:6px;color:#555">Ages 5–10</div></div>
      <div style="position:absolute;left:0;right:0;bottom:.5in;text-align:center;font-size:13pt;letter-spacing:.1em">{AUTHOR}</div>"""
    back = """<div style="padding:.9in .8in;font-size:14pt;line-height:1.5">
      <div style="font-size:22pt;font-weight:600;margin-bottom:12px">Big feelings are easier when you can name them.</div>
      <p>Children explore eight feelings, colouring each face, drawing when they feel it, and finding what helps.</p>
      <ul><li>8 feelings, 2 pages each</li><li>Star, box and flower breathing</li><li>Feelings thermometer and calm-down plan</li>
      <li>Calm-down toolbox and worry jar</li><li>14 daily check-in pages</li></ul>
      <p style="font-size:11pt">For learning and play. Not a substitute for professional support.</p></div>"""
    cov = cover("feelings-workbook-cover", pdf, (8.5, 11), front, back, bg="#fdf3d8", fg="#222")
    return pdf, cov


if __name__ == "__main__":
    pdf, (c, n, spine, size) = build()
    print(pdf, n, "pages; cover", c, f"{size[0]:.3f}x{size[1]:.3f}in spine {spine:.3f}")
