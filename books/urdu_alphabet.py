"""Product 1: My First Urdu Alphabet: Trace & Colour (ages 3-6). 8.5 x 11 in paperback / printable."""
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from lib import *

FONT = os.path.join(FONTS, "NotoNastaliqUrdu.ttf")
_face = hb.Face(hb.Blob.from_file_path(FONT))
_font = hb.Font(_face)
_tt = TTFont(FONT)
_gs = _tt.getGlyphSet()

# letter, name (English transliteration), name in Urdu, example word, meaning, position of letter in word
LETTERS = [
    ("ا", "Alif", "الف", "انار", "pomegranate", "starts"),
    ("ب", "Bay", "بے", "بلی", "cat", "starts"),
    ("پ", "Pay", "پے", "پتنگ", "kite", "starts"),
    ("ت", "Tay", "تے", "تتلی", "butterfly", "starts"),
    ("ٹ", "Ttay", "ٹے", "ٹماٹر", "tomato", "starts"),
    ("ث", "Say", "ثے", "ثمر", "fruit", "starts"),
    ("ج", "Jeem", "جیم", "جہاز", "ship", "starts"),
    ("چ", "Chay", "چے", "چاند", "moon", "starts"),
    ("ح", "Hay", "حے", "حلوہ", "halwa", "starts"),
    ("خ", "Khay", "خے", "خرگوش", "rabbit", "starts"),
    ("د", "Daal", "دال", "دروازہ", "door", "starts"),
    ("ڈ", "Ddaal", "ڈال", "ڈبہ", "box", "starts"),
    ("ذ", "Zaal", "ذال", "ذائقہ", "taste", "starts"),
    ("ر", "Ray", "رے", "ریل", "train", "starts"),
    ("ڑ", "Rray", "ڑے", "پہاڑ", "mountain", "ends"),
    ("ز", "Zay", "زے", "زرافہ", "giraffe", "starts"),
    ("ژ", "Zhay", "ژے", "ژالہ", "hail", "starts"),
    ("س", "Seen", "سین", "سیب", "apple", "starts"),
    ("ش", "Sheen", "شین", "شیر", "lion", "starts"),
    ("ص", "Suaad", "صاد", "صابن", "soap", "starts"),
    ("ض", "Zuaad", "ضاد", "ضعیف", "old person", "starts"),
    ("ط", "Toay", "طوئے", "طوطا", "parrot", "starts"),
    ("ظ", "Zoay", "ظوئے", "ظروف", "dishes", "starts"),
    ("ع", "Ain", "عین", "عینک", "glasses", "starts"),
    ("غ", "Ghain", "غین", "غبارہ", "balloon", "starts"),
    ("ف", "Fay", "فے", "فاختہ", "dove", "starts"),
    ("ق", "Qaaf", "قاف", "قلم", "pen", "starts"),
    ("ک", "Kaaf", "کاف", "کتاب", "book", "starts"),
    ("گ", "Gaaf", "گاف", "گائے", "cow", "starts"),
    ("ل", "Laam", "لام", "لڈو", "laddoo", "starts"),
    ("م", "Meem", "میم", "مچھلی", "fish", "starts"),
    ("ن", "Noon", "نون", "ناریل", "coconut", "starts"),
    ("و", "Wao", "واؤ", "وردی", "uniform", "starts"),
    ("ہ", "Choti Hay", "چھوٹی ہے", "ہاتھی", "elephant", "starts"),
    ("ھ", "Do-chashmi Hay", "دو چشمی ہے", "بھالو", "bear", "inside"),
    ("ی", "Choti Yay", "چھوٹی یے", "یاقوت", "ruby", "starts"),
    ("ے", "Bari Yay", "بڑی یے", "پتے", "leaves", "ends"),
]


def shape(text):
    """Return (svg path d, bounds) for text, in font units with y flipped for SVG."""
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(_font, buf)
    pen = SVGPathPen(_gs)
    bp = BoundsPen(_gs)
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = _tt.getGlyphName(info.codepoint)
        t = (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)
        _gs[name].draw(TransformPen(pen, t))
        _gs[name].draw(TransformPen(bp, t))
        x += pos.x_advance
    return pen.getCommands(), bp.bounds


def glyph_svg(text, box_w, box_h, style, pad=0.08):
    d, (x0, y0, x1, y1) = shape(text)
    gw, gh = x1 - x0, y1 - y0
    s = min(box_w * (1 - 2 * pad) / gw, box_h * (1 - 2 * pad) / gh)
    tx = (box_w - gw * s) / 2 - x0 * s
    ty = (box_h - gh * s) / 2 - y0 * s
    import re
    style = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m.group(1)) / s:.1f}"', style)
    style = re.sub(r'stroke-dasharray="([\d. ]+)"',
                   lambda m: 'stroke-dasharray="' + " ".join(f"{float(v) / s:.1f}" for v in m.group(1).split()) + '"', style)
    return f'<g transform="translate({tx:.1f},{ty:.1f}) scale({s:.4f})"><path d="{d}" {style}/></g>'


OUTLINE = 'fill="none" stroke="#000" stroke-width="3.5" stroke-linejoin="round"'
DOTTED = 'fill="none" stroke="#666" stroke-width="2.2" stroke-dasharray="3 5" stroke-linecap="round"'

CSS = """
.top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2.5px solid #000; padding-bottom: 6px; }
.name { font-size: 30pt; font-weight: 600; }
.uname { font-family: Nastaliq; font-size: 26pt; line-height: 1.6; direction: rtl; }
.big { margin: 10px auto 0; width: 5.4in; height: 3.9in; }
.trace { display: flex; gap: 6px; margin-top: 10px; direction: rtl; }
.trace div { flex: 1; height: 1.05in; border-bottom: 1.5px solid #bbb; }
.word { display: flex; gap: 18px; margin-top: 16px; align-items: stretch; height: 2.75in; }
.word .w { display: flex; flex-direction: column; justify-content: center; }
.word .w { flex: 1; text-align: center; border: 2px solid #000; border-radius: 14px; padding: 6px; }
.word .u { font-family: Nastaliq; font-size: 44pt; line-height: 1.9; direction: rtl; }
.word .e { font-size: 14pt; }
.word .draw { flex: 1.2; border: 2px dashed #000; border-radius: 14px; padding: 8px; font-size: 12pt; color: #444; }
.title h1 { font-size: 40pt; margin: 0 0 10px; } .title .u { font-family: Nastaliq; font-size: 40pt; line-height: 2; }
.note { font-size: 12.5pt; line-height: 1.55; text-align: left; } .note h2 { font-size: 22pt; margin: 0 0 12px; }
.chart { display: grid; grid-template-columns: repeat(6, 1fr); gap: 8px; margin-top: 12px; }
.chart div { border: 2px solid #000; border-radius: 10px; text-align: center; font-family: Nastaliq; font-size: 30pt; line-height: 1.9; }
.cert { border: 8px double #000; border-radius: 24px; padding: 40px; }
.cert h1 { font-size: 36pt; margin: 0; } .cert .line { border-bottom: 2px solid #000; width: 70%; margin: 40px auto 6px; }
"""


DRAW = {"ذ": "Draw a food you love the taste of", "ظ": "Draw some dishes", "ض": "Draw an old person here"}


def letter_page(L):
    ch, name, uname, word, meaning, pos = L
    big = svg(540, 390, glyph_svg(ch, 540, 390, OUTLINE, pad=0.06))
    traces = "".join(f'<div>{svg(110, 105, glyph_svg(ch, 110, 105, DOTTED, pad=0.12))}</div>' for _ in range(6))
    hint = {"starts": f"starts with {name}", "ends": f"ends with {name}", "inside": f"has {name} inside"}[pos]
    return page(f"""
    <div class="top"><div class="name">{esc(name)}</div><div class="uname">{esc(uname)}</div></div>
    <div class="big">{big}</div>
    <div class="trace">{traces}</div>
    <div class="trace">{traces}</div>
    <div class="word">
      <div class="w"><div class="u">{esc(word)}</div><div class="e">{esc(meaning)} · {hint}</div></div>
      <div class="draw">{esc(DRAW.get(ch) or f"Draw a {meaning} here")}</div>
    </div>""")


def build():
    pages = [
        page(f'<div class="title" style="margin-top:2.2in"><h1>My First Urdu Alphabet</h1>'
             f'<div class="u">حروفِ تہجی</div><p style="font-size:18pt">Trace &amp; Colour · Ages 3–6</p></div>', "center nonum"),
        page(f'<div style="position:absolute;bottom:0;font-size:10pt;line-height:1.6">My First Urdu Alphabet<br>© {AUTHOR}. All rights reserved.<br>'
             'No part of this book may be reproduced without written permission, except that parents and teachers may copy pages for use with their own children or class.<br>'
             'First edition.</div>', "nonum"),
        page("""<div class="note"><h2>For parents and teachers</h2>
        <p>Each letter has its own page. Your child can:</p>
        <ul><li><b>Colour</b> the big letter. Talk about its name as they colour.</li>
        <li><b>Trace</b> the dotted letters, starting from the right, as Urdu is written.</li>
        <li><b>Say</b> the example word and <b>draw</b> it in the box.</li></ul>
        <p>Pages are printed on one side only, so markers and crayons won't spoil the next letter.</p>
        <p>Letters such as ڑ, ھ and ے never begin a word, so their example words show the letter at the end or in the middle.</p>
        <p style="margin-top:30px">This page belongs to: ______________________________</p></div>""", "nonum"),
        blank(),
    ]
    for L in LETTERS:
        pages += [letter_page(L), blank()]
    cells = [f"<div>{esc(L[0])}</div>" for L in LETTERS]
    rows = [cells[i:i + 6] for i in range(0, len(cells), 6)]
    rows[-1] = rows[-1] + ['<div style="visibility:hidden">.</div>'] * (6 - len(rows[-1]))
    chart = "".join("".join(reversed(r)) for r in rows)  # right-to-left order, as Urdu is read
    pages += [page(f'<div class="note"><h2>The whole alphabet</h2><p>Colour each letter when you know it!</p></div><div class="chart">{chart}</div>'),
              blank(),
              page('<div class="cert center" style="height:100%"><h1>Well Done!</h1><p style="font-size:18pt">This certificate is awarded to</p>'
                   '<div class="line"></div><p style="font-size:16pt">for learning the Urdu alphabet</p><div class="line" style="width:40%"></div><p>Date</p></div>')]
    pdf = render(pages, "urdu-alphabet-interior", css=CSS)

    letters_art = "".join(
        f'<g transform="translate({x},{y})">{glyph_svg(ch, 120, 120, f"fill=\"{c}\" stroke=\"#fff\" stroke-width=\"2\"", pad=0.1)}</g>'
        for (ch, x, y, c) in [("ا", 30, 40, "#ffcf3f"), ("ب", 380, 20, "#ff7a59"), ("پ", 60, 560, "#5ed0c6"),
                              ("ت", 400, 560, "#b58cff"), ("ج", 420, 290, "#ffcf3f"), ("ک", 10, 300, "#ff7a59")])
    front = f"""<div style="position:absolute;inset:0">{svg(576, 864, letters_art, 'height="100%"')}</div>
      <div style="position:absolute;left:0;right:0;top:2.6in;text-align:center">
        <div style="font-size:36pt;font-weight:700;line-height:1.05">My First<br>Urdu Alphabet</div>
        <div style="font-family:Nastaliq;font-size:34pt;line-height:2">حروفِ تہجی</div>
        <div style="font-size:17pt;background:#fff;color:#1d3a8a;display:inline-block;padding:6px 18px;border-radius:30px">Trace · Colour · Learn</div>
        <div style="font-size:14pt;margin-top:14px">Ages 3–6</div></div>
      <div style="position:absolute;left:0;right:0;bottom:.55in;text-align:center;font-size:13pt;letter-spacing:.1em">{AUTHOR}</div>"""
    back = """<div style="padding:.9in .8in;font-size:13pt;line-height:1.5">
      <div style="font-size:20pt;font-weight:600;margin-bottom:14px">Learn all 37 Urdu letters, one page at a time.</div>
      <p>Made for young children growing up with Urdu at home or abroad.</p>
      <ul><li>A big letter to colour on every page</li><li>Dotted letters to trace, right to left</li>
      <li>An example word in Urdu with its English meaning</li><li>A box to draw the word</li>
      <li>Single-sided pages: no bleed-through</li><li>Alphabet chart and certificate at the end</li></ul></div>"""
    cov = cover("urdu-alphabet-cover", pdf, (8.5, 11), front, back, bg="#1d3a8a", fg="#fff")
    return pdf, cov


if __name__ == "__main__":
    pdf, (c, n, spine, size) = build()
    print(pdf, n, "pages; cover", c, f"{size[0]:.3f}x{size[1]:.3f}in spine {spine:.3f}")
