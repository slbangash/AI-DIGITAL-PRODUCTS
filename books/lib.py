"""Shared helpers for building print-ready books and printables.

Every product script builds its pages as HTML/SVG strings and calls `render()`.
Paperbacks get a wrap-around cover from `cover()`.
"""
import html, math, os, random, subprocess
import weasyprint

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
FONTS = os.path.join(ROOT, "fonts")
AUTHOR = "YOUR NAME"          # pen name or publisher brand shown on covers
PAPER_IN_PER_PAGE = 0.002252  # KDP white paper; check KDP's cover calculator
BLEED = 0.125

FONT_CSS = f"""
@font-face {{ font-family: Fredoka; src: url(file://{FONTS}/Fredoka.ttf); }}
@font-face {{ font-family: Nastaliq; src: url(file://{FONTS}/NotoNastaliqUrdu.ttf); }}
@font-face {{ font-family: Lora; src: url(file://{FONTS}/Lora.ttf); }}
@font-face {{ font-family: Lora; font-style: italic; src: url(file://{FONTS}/Lora-Italic.ttf); }}
"""

esc = html.escape


def render(pages, out_name, size=(8.5, 11), margin=0.6, css="", page_numbers=False):
    """Render a list of page HTML strings, one per printed page, to out/<out_name>.pdf."""
    w, h = size
    num = "@bottom-center { content: counter(page); font: 9pt Fredoka; color: #555; }" if page_numbers else ""
    base = f"""{FONT_CSS}
    @page {{ size: {w}in {h}in; margin: {margin}in; {num} }}
    @page nonum {{ @bottom-center {{ content: none; }} }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: Fredoka, sans-serif; color: #111; }}
    .page {{ width: {w - 2 * margin}in; height: {h - 2 * margin - 0.01}in; position: relative;
             break-after: page; overflow: hidden; }}
    .page:last-child {{ break-after: auto; }}
    .nonum {{ page: nonum; }}
    .center {{ display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }}
    svg {{ display: block; }}
    {css}"""
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{base}</style></head><body>{"".join(pages)}</body></html>'
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, out_name + ".pdf")
    weasyprint.HTML(string=doc, base_url=ROOT).write_pdf(path)
    return path


def page(inner, cls=""):
    return f'<div class="page {cls}">{inner}</div>'


def blank():
    return page("", "nonum")


def svg(w, h, body, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" {extra}>{body}</svg>'


def page_count(pdf):
    out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    return int([l for l in out.splitlines() if l.startswith("Pages")][0].split()[-1])


def cover(out_name, interior_pdf, trim, front_html, back_html, bg="#173f33", fg="#f4efe3", css=""):
    """Full wrap paperback cover (back + spine + front) with bleed, sized from the interior page count."""
    pages = page_count(interior_pdf)
    tw, th = trim
    spine = pages * PAPER_IN_PER_PAGE
    W, H = 2 * BLEED + 2 * tw + spine, 2 * BLEED + th
    base = f"""{FONT_CSS}
    @page {{ size: {W}in {H}in; margin: 0; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; width: {W}in; height: {H}in; position: relative; background: {bg}; color: {fg};
            font-family: Fredoka, sans-serif; overflow: hidden; }}
    .panel {{ position: absolute; top: {BLEED}in; width: {tw}in; height: {th}in; overflow: hidden; }}
    .back {{ left: {BLEED}in; }} .front {{ left: {BLEED + tw + spine}in; }}
    .barcode {{ position: absolute; right: .5in; bottom: .5in; width: 2.1in; height: 1.3in; background: #fff; }}
    {css}"""
    doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{base}</style></head><body>
    <div class="panel back">{back_html}<div class="barcode"></div></div>
    <div class="panel front">{front_html}</div></body></html>"""
    path = os.path.join(OUT, out_name + ".pdf")
    weasyprint.HTML(string=doc, base_url=ROOT).write_pdf(path)
    return path, pages, spine, (W, H)


def preview(pdf, png, first=1, last=8, res=30, cols=8):
    """Contact sheet of pages, for checking layouts."""
    from PIL import Image
    import glob, tempfile
    d = tempfile.mkdtemp()
    subprocess.run(["pdftoppm", "-r", str(res), "-png", "-f", str(first), "-l", str(last), pdf, f"{d}/p"], check=True)
    ims = [Image.open(f) for f in sorted(glob.glob(f"{d}/p-*.png"))]
    w, h = ims[0].size
    rows = math.ceil(len(ims) / cols)
    sheet = Image.new("RGB", (w * min(cols, len(ims)), h * rows), "#888")
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * w, (i // cols) * h))
    sheet.save(png)


# ---------- drawing helpers (all black line art, suitable for colouring) ----------

def polar(cx, cy, r, a):
    return cx + r * math.cos(a), cy + r * math.sin(a)


def petal_path(cx, cy, r0, r1, a, width):
    """A petal from radius r0 to r1 at angle a."""
    x0, y0 = polar(cx, cy, r0, a)
    x1, y1 = polar(cx, cy, r1, a)
    xl, yl = polar(cx, cy, (r0 + r1) / 2, a - width)
    xr, yr = polar(cx, cy, (r0 + r1) / 2, a + width)
    return f'M{x0:.1f},{y0:.1f} Q{xl:.1f},{yl:.1f} {x1:.1f},{y1:.1f} Q{xr:.1f},{yr:.1f} {x0:.1f},{y0:.1f}Z'


def flower(cx, cy, r, n=8, layers=3, rng=None, sw=2.2, fat=1.0):
    """Layered radial flower: the basic motif for pattern colouring pages."""
    rng = rng or random.Random(0)
    parts = []
    radii = sorted([r * f for f in (1.0, 0.72, 0.46)][:layers], reverse=True)
    for li, rr in enumerate(radii):
        k = n * (1 if li % 2 == 0 else 1)
        off = (math.pi / k) * (li % 2)
        width = fat * 0.55 * math.pi / k * (1.3 if li == 0 else 1)
        for i in range(k):
            a = off + 2 * math.pi * i / k
            parts.append(f'<path d="{petal_path(cx, cy, rr * 0.25, rr, a, width)}"/>')
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 0.12:.1f}"/>')
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 0.05:.1f}"/>')
    return f'<g fill="none" stroke="#000" stroke-width="{sw}" stroke-linejoin="round">{"".join(parts)}</g>'
