"""Product 3: Truck Art Patterns: A Colouring Book for Adults. 8.5 x 11 in, single-sided designs."""
from lib import *
import lib
_flower = lib.flower
def flower(*a, **k):
    k.setdefault('fat', 2.1)
    return _flower(*a, **k)


W, H = 600, 780
SW = 2.0


def S(sw=SW):
    return f'fill="none" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"'


# ---------- motifs ----------

def teardrop(cx, cy, size, angle):
    """Paisley-like teardrop pointing outward along angle."""
    tip = polar(cx, cy, size, angle)
    l = polar(cx, cy, size * 0.75, angle - 1.35)
    r = polar(cx, cy, size * 0.75, angle + 1.35)
    back = polar(cx, cy, size * 0.55, angle + math.pi)
    return (f'<path d="M{tip[0]:.1f},{tip[1]:.1f} Q{l[0]:.1f},{l[1]:.1f} {back[0]:.1f},{back[1]:.1f} '
            f'Q{r[0]:.1f},{r[1]:.1f} {tip[0]:.1f},{tip[1]:.1f}Z" {S()}/>'
            f'<circle cx="{(cx + back[0]) / 2:.1f}" cy="{(cy + back[1]) / 2:.1f}" r="{size * 0.16:.1f}" {S(1.4)}/>')


def heart(cx, cy, s, angle=0):
    d = (f"M0,{0.35 * s:.1f} C{-0.05 * s:.1f},{0.1 * s:.1f} {-0.5 * s:.1f},{0.05 * s:.1f} {-0.5 * s:.1f},{-0.2 * s:.1f} "
         f"C{-0.5 * s:.1f},{-0.45 * s:.1f} {-0.1 * s:.1f},{-0.5 * s:.1f} 0,{-0.25 * s:.1f} "
         f"C{0.1 * s:.1f},{-0.5 * s:.1f} {0.5 * s:.1f},{-0.45 * s:.1f} {0.5 * s:.1f},{-0.2 * s:.1f} "
         f"C{0.5 * s:.1f},{0.05 * s:.1f} {0.05 * s:.1f},{0.1 * s:.1f} 0,{0.35 * s:.1f}Z")
    inner = d.replace(f"{s:.1f}", f"{s:.1f}")
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({math.degrees(angle):.1f})">'
            f'<path d="{d}" {S()}/><g transform="scale(.55)"><path d="{d}" {S(2.5)}/></g></g>')


def leaf(cx, cy, size, angle):
    tip = polar(cx, cy, size, angle)
    base = polar(cx, cy, -size * 0.2, angle)
    l = polar(cx, cy, size * 0.45, angle - 0.6)
    r = polar(cx, cy, size * 0.45, angle + 0.6)
    return (f'<path d="M{base[0]:.1f},{base[1]:.1f} Q{l[0]:.1f},{l[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} '
            f'Q{r[0]:.1f},{r[1]:.1f} {base[0]:.1f},{base[1]:.1f}Z M{base[0]:.1f},{base[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f}" {S(1.5)}/>')


def ring(cx, cy, r, n, kind, size, rng, offset=0.0):
    out = []
    for i in range(n):
        a = offset + 2 * math.pi * i / n
        x, y = polar(cx, cy, r, a)
        if kind == "tear":
            out.append(teardrop(x, y, size, a))
        elif kind == "heart":
            out.append(heart(x, y, size, a + math.pi / 2))
        elif kind == "dot":
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size / 2:.1f}" {S()}/><circle cx="{x:.1f}" cy="{y:.1f}" r="{size / 5:.1f}" {S(1.3)}/>')
        elif kind == "leaf":
            out.append(leaf(x, y, size, a))
        elif kind == "flower":
            out.append(flower(x, y, size, n=rng.choice([6, 8]), layers=2, rng=rng, sw=1.6))
    return "".join(out)


def scallop_ring(cx, cy, r, n, depth):
    pts = []
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        x0, y0 = polar(cx, cy, r, a0)
        x1, y1 = polar(cx, cy, r, a1)
        mx, my = polar(cx, cy, r + depth, (a0 + a1) / 2)
        pts.append(f"{'M' if i == 0 else 'L'}{x0:.1f},{y0:.1f} Q{mx:.1f},{my:.1f} {x1:.1f},{y1:.1f}")
    return f'<path d="{" ".join(pts)}Z" {S()}/>'


def medallion(cx, cy, R, rng):
    """Concentric rings of truck-art motifs around a central flower."""
    parts = [flower(cx, cy, R * 0.38, n=rng.choice([8, 10, 12]), layers=3, rng=rng)]
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R * 0.42:.1f}" {S()}/>')
    parts.append(scallop_ring(cx, cy, R * 0.42, rng.choice([12, 16, 20]), R * 0.08))
    kinds = rng.sample(["tear", "heart", "dot", "leaf"], 2)
    parts.append(ring(cx, cy, R * 0.62, rng.choice([10, 12]), kinds[0], R * 0.2, rng))
    parts.append(ring(cx, cy, R * 0.62, rng.choice([10, 12]), "dot", R * 0.07, rng, offset=math.pi / 11))
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R * 0.82:.1f}" {S()}/>')
    parts.append(ring(cx, cy, R * 0.91, rng.choice([16, 18, 20]), kinds[1], R * 0.11, rng, offset=0.1))
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R:.1f}" {S()}/>')
    return "".join(parts)


def frame_band(x0, y0, x1, y1, band, kind, rng):
    """Decorated border band between the outer and inner rectangles."""
    out = [f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" {S(2.6)}/>',
           f'<rect x="{x0 + band}" y="{y0 + band}" width="{x1 - x0 - 2 * band}" height="{y1 - y0 - 2 * band}" {S(2.6)}/>']
    step = band
    edges = [((x0, y0 + band / 2), (x1, y0 + band / 2)), ((x1 - band / 2, y0), (x1 - band / 2, y1)),
             ((x1, y1 - band / 2), (x0, y1 - band / 2)), ((x0 + band / 2, y1), (x0 + band / 2, y0))]
    for (ax, ay), (bx, by) in edges:
        length = math.hypot(bx - ax, by - ay)
        n = int(length // step)
        ang = math.atan2(by - ay, bx - ax)
        for i in range(1, n):
            t = i / n
            x, y = ax + (bx - ax) * t, ay + (by - ay) * t
            if kind == "scallop":
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{band * 0.42:.1f}" {S(1.6)}/>'
                           f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{band * 0.16:.1f}" {S(1.4)}/>')
            elif kind == "triangle":
                p1 = polar(x, y, band * 0.42, ang + math.pi / 2)
                p2 = polar(x, y, band * 0.42, ang - math.pi / 2 + 0.6)
                p3 = polar(x, y, band * 0.42, ang - math.pi / 2 - 0.6)
                out.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} L{p3[0]:.1f},{p3[1]:.1f}Z" {S(1.6)}/>')
            elif kind == "leafchain":
                out.append(leaf(x, y, band * 0.45, ang + (0.5 if i % 2 else -0.5) + math.pi / 2))
            elif kind == "heart":
                out.append(heart(x, y, band * 0.7, ang))
    for (cx, cy) in [(x0 + band / 2, y0 + band / 2), (x1 - band / 2, y0 + band / 2), (x1 - band / 2, y1 - band / 2), (x0 + band / 2, y1 - band / 2)]:
        out.append(f'<rect x="{cx - band / 2}" y="{cy - band / 2}" width="{band}" height="{band}" fill="#fff" stroke="#000" stroke-width="2"/>')
        out.append(flower(cx, cy, band * 0.45, n=8, layers=2, rng=rng, sw=1.4))
    return "".join(out)


def filler(box, taken, rng, tries=8000):
    """Pack small motifs into the empty space inside box, avoiding circles in taken."""
    x0, y0, x1, y1 = box
    out = []
    for _ in range(tries):
        r = rng.uniform(11, 34)
        x, y = rng.uniform(x0 + r, x1 - r), rng.uniform(y0 + r, y1 - r)
        if any(math.hypot(x - a, y - b) < r + c + 2 for a, b, c in taken):
            continue
        taken.append((x, y, r))
        k = rng.random()
        if k < 0.45:
            out.append(flower(x, y, r, n=rng.choice([5, 6, 8]), layers=2, rng=rng, sw=1.5))
        elif k < 0.65:
            out.append(heart(x, y, r * 1.5, rng.uniform(-0.4, 0.4)))
        elif k < 0.85:
            out.append(leaf(x - r * 0.3, y, r * 1.2, rng.uniform(0, 2 * math.pi)))
        else:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.7:.1f}" {S(1.6)}/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.3:.1f}" {S(1.4)}/>')
    return "".join(out)


def design(seed):
    rng = random.Random(seed)
    layout = ["single", "single", "quad", "mandala", "trio"][seed % 5]
    band = rng.choice([44, 50, 56])
    g = [frame_band(6, 6, W - 6, H - 6, band, rng.choice(["scallop", "triangle", "leafchain", "heart"]), rng)]
    taken = []
    ix0, iy0, ix1, iy1 = 6 + band, 6 + band, W - 6 - band, H - 6 - band
    cx, cy = W / 2, H / 2
    if layout == "single":
        R = (ix1 - ix0) / 2 - 18
        g.append(medallion(cx, cy, R, rng)); taken.append((cx, cy, R + 4))
        for (x, y) in [(ix0 + 50, iy0 + 50), (ix1 - 50, iy0 + 50), (ix0 + 50, iy1 - 50), (ix1 - 50, iy1 - 50)]:
            g.append(flower(x, y, 42, n=rng.choice([6, 8]), layers=3, rng=rng)); taken.append((x, y, 44))
        for (x, y) in [(cx, iy0 + 50), (cx, iy1 - 50)]:
            g.append(heart(x, y, 70)); taken.append((x, y, 40))
    elif layout == "quad":
        R = (ix1 - ix0) / 4 - 10
        for (x, y) in [(ix0 + R + 6, iy0 + R + 30), (ix1 - R - 6, iy0 + R + 30), (ix0 + R + 6, iy1 - R - 30), (ix1 - R - 6, iy1 - R - 30)]:
            g.append(medallion(x, y, R, rng)); taken.append((x, y, R + 4))
        g.append(flower(cx, cy, 52, n=12, layers=3, rng=rng)); taken.append((cx, cy, 56))
    elif layout == "mandala":
        R = (ix1 - ix0) / 2 - 10
        g.append(medallion(cx, cy, R * 0.62, rng))
        g.append(scallop_ring(cx, cy, R * 0.62, 24, R * 0.07))
        g.append(ring(cx, cy, R * 0.82, 16, "tear", R * 0.1, rng))
        g.append(f'<circle cx="{cx}" cy="{cy}" r="{R * 0.95:.1f}" {S()}/>')
        g.append(ring(cx, cy, R * 0.95, 32, "dot", R * 0.045, rng)); taken.append((cx, cy, R * 0.95 + 14))
        for (x, y) in [(ix0 + 44, iy0 + 44), (ix1 - 44, iy0 + 44), (ix0 + 44, iy1 - 44), (ix1 - 44, iy1 - 44)]:
            g.append(flower(x, y, 38, n=8, layers=3, rng=rng)); taken.append((x, y, 40))
    else:  # trio
        R = (iy1 - iy0) / 6 - 8
        for k in range(3):
            y = iy0 + R + 8 + k * (2 * R + 8)
            g.append(medallion(cx, y, R, rng)); taken.append((cx, y, R + 4))
            for x in (ix0 + 50, ix1 - 50):
                g.append(flower(x, y, 38, n=rng.choice([6, 8]), layers=3, rng=rng)); taken.append((x, y, 40))
    g.append(filler((ix0 + 4, iy0 + 4, ix1 - 4, iy1 - 4), taken, rng))
    return svg(W, H, "".join(g), 'height="100%"')


CSS = ".art { width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; }"
N_DESIGNS = 30


def build():
    pages = [
        page('<div style="margin-top:2.6in"><div style="font-size:40pt;font-weight:700;line-height:1.1">Truck Art Patterns</div>'
             '<p style="font-size:18pt">A Colouring Book for Adults</p><p style="font-size:14pt">30 designs inspired by the hand-painted trucks of Pakistan</p></div>', "center nonum"),
        blank(),
        page('<div style="font-size:13pt;line-height:1.6;text-align:left"><h2 style="font-size:22pt">About this book</h2>'
             '<p>Across Pakistan, trucks and buses are painted by hand with flowers, hearts, birds and bright borders. '
             'The patterns in this book are inspired by that tradition: layered flowers, teardrops, hearts and decorated frames.</p>'
             '<p>Every design is printed on one side of the page, so you can use markers without spoiling the next one. '
             'Slip a sheet of card behind the page you are colouring for extra protection.</p>'
             '<p><b>Colour tip:</b> truck art uses bold, saturated colours side by side: hot pink, turquoise, yellow, orange, '
             'emerald and red, often with a dark background inside the frame.</p>'
             '<h2 style="font-size:18pt;margin-top:30px">Colour test page</h2>'
             '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px">' + '<div style="border:2px solid #000;height:.7in;border-radius:8px"></div>' * 24 + '</div></div>', "nonum"),
        blank(),
    ]
    for s in range(N_DESIGNS):
        pages += [page(f'<div class="art">{design(s + 100)}</div>'), blank()]
    pdf = render(pages, "truck-art-interior", css=CSS, margin=0.5)

    rng = random.Random(7)
    art = medallion(306, 300, 200, rng)
    colored = art.replace('stroke="#000"', 'stroke="#fff"')
    front = f"""<div style="position:absolute;inset:0;background:
        repeating-linear-gradient(45deg,#ff2d87 0 18px,#ffd400 18px 36px,#00b7a8 36px 54px,#ff7a00 54px 72px);"></div>
      <div style="position:absolute;inset:.35in;background:#141414;border-radius:14px"></div>
      <div style="position:absolute;left:0;right:0;top:.6in">{svg(612, 600, colored, 'height="6.2in"')}</div>
      <div style="position:absolute;left:0;right:0;top:6.9in;text-align:center;color:#fff">
        <div style="font-size:46pt;font-weight:700;line-height:1;color:#ffd400">Truck Art</div>
        <div style="font-size:30pt;font-weight:600;color:#ff2d87">Patterns</div>
        <div style="font-size:15pt;margin-top:10px">A Colouring Book for Adults · 30 Designs</div></div>
      <div style="position:absolute;left:0;right:0;bottom:.55in;text-align:center;font-size:12pt;letter-spacing:.1em;color:#fff">{AUTHOR}</div>"""
    back = """<div style="padding:.9in .8in;font-size:14pt;line-height:1.5;color:#fff">
      <div style="font-size:22pt;font-weight:600;margin-bottom:14px;color:#ffd400">Bring the colours of Pakistan's painted trucks to life.</div>
      <p>Thirty original designs inspired by truck art: layered flowers, hearts, teardrops and decorated borders.</p>
      <ul><li>30 designs, from single medallions to full-page mandalas</li><li>Printed on one side only: no bleed-through</li>
      <li>Colour test page and colour tips</li><li>Relaxing, detailed, and full of tradition</li></ul></div>"""
    cov = cover("truck-art-cover", pdf, (8.5, 11), front, back, bg="#141414", fg="#fff")
    return pdf, cov


if __name__ == "__main__":
    pdf, (c, n, spine, size) = build()
    print(pdf, n, "pages; cover", c, f"{size[0]:.3f}x{size[1]:.3f}in spine {spine:.3f}")
