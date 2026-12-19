"""Builds the KDP paperback cover (full wrap with bleed) and the Kindle eBook cover.

  kdp/out/paperback-cover.pdf   upload as the paperback cover
  kdp/out/kindle-cover.jpg      upload as the Kindle eBook cover (1600 x 2560 px)

Set PAGES to the interior page count and check the spine against KDP's cover calculator.
"""
import html, os, re, subprocess
import weasyprint

PAGES = 43
PAPER_IN_PER_PAGE = 0.002252          # KDP white paper (verify in KDP's cover calculator)
TRIM_W, TRIM_H, BLEED = 6.0, 9.0, 0.125

KDP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(KDP)
meta = open("book/metadata.yaml", encoding="utf-8").read()
field = lambda k: html.escape(re.search(rf'^{k}: "(.*)"$', meta, re.M).group(1))
title, subtitle, author = field("title"), field("subtitle"), field("author")

# Title line breaks: set by hand so no word is left alone on a line
title_html = title.replace("Drafting Written Arguments in Pakistani Courts",
                           "Drafting Written<br>Arguments in<br>Pakistani Courts")
spine = PAGES * PAPER_IN_PER_PAGE
W = 2 * BLEED + 2 * TRIM_W + spine
H = 2 * BLEED + TRIM_H
front_x = BLEED + TRIM_W + spine       # left edge of the front panel (trim line)

css = f"""
@page {{ size: {W}in {H}in; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; width: {W}in; height: {H}in; position: relative; background: #173f33; color: #f4efe3;
        font-family: "Liberation Serif", serif; }}
.panel {{ position: absolute; top: {BLEED}in; width: {TRIM_W}in; height: {TRIM_H}in; }}
.front {{ left: {front_x}in; }}
.back  {{ left: {BLEED}in; }}
/* frame inset from trim */
.frame {{ position: absolute; inset: 0.45in; border: 1pt solid #c9a65a; }}
.frame::after {{ content: ""; position: absolute; inset: 5pt; border: .5pt solid rgba(201,166,90,.55); }}
.front .content {{ position: absolute; left: .85in; right: .85in; top: 1.55in; text-align: center; }}
.kicker {{ font: 9.5pt "Liberation Sans", sans-serif; letter-spacing: .28em; text-transform: uppercase; color: #c9a65a; }}
h1 {{ font-size: 31pt; line-height: 1.12; font-weight: bold; margin: .42in 0 .3in; }}
.rule {{ width: 1.1in; height: 1.5pt; background: #c9a65a; margin: 0 auto .3in; }}
.subtitle {{ font-size: 13pt; font-style: italic; line-height: 1.4; color: #e8e0cc; }}
.author {{ position: absolute; left: 0; right: 0; bottom: 1.15in; text-align: center;
          font-size: 14pt; letter-spacing: .18em; text-transform: uppercase; }}
.back .content {{ position: absolute; left: .85in; right: .85in; top: 1.0in; font-size: 11pt; line-height: 1.5; }}
.back h2 {{ font-size: 15pt; line-height: 1.25; margin: 0 0 .18in; color: #fff; }}
.back p {{ margin: 0 0 .14in; text-align: justify; }}
.back ul {{ margin: 0 0 .16in; padding-left: .2in; }}
.back li {{ margin-bottom: .05in; }}
.back .small {{ font-size: 8.5pt; color: #d9d1bd; }}
/* KDP prints the barcode in the lower right of the back cover: keep this area clear */
.barcode {{ position: absolute; right: .55in; bottom: .55in; width: 2.1in; height: 1.3in; }}
"""

back = """
<div class="content">
  <h2>Most cases are won or lost on paper.</h2>
  <p>This practical handbook gives advocates and law students a dependable method for turning a file into persuasive written arguments for Pakistani courts: decide the issues first, then argue each one in the same order: answer, law, authority, application, reply.</p>
  <ul>
    <li>Framing issues the court must decide</li>
    <li>Choosing binding authorities, and citing them correctly</li>
    <li>Citing PLD, SCMR, CLC, YLR, MLD and PCr.LJ</li>
    <li>A worked example, from the file to a finished brief</li>
    <li>Templates, a pre-filing checklist and a drafting worksheet</li>
  </ul>
  <p class="small">An educational publication. Not legal advice.</p>
</div>
<div class="barcode"></div>
"""

front = f"""
<div class="frame"></div>
<div class="content">
  <div class="kicker">For Advocates and Law Students</div>
  <h1>{title_html}</h1>
  <div class="rule"></div>
  <div class="subtitle">{subtitle}</div>
</div>
<div class="author">{author}</div>
"""

page = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>' \
       f'<div class="panel back">{back}</div><div class="panel front">{front}</div></body></html>'
os.makedirs("out", exist_ok=True)
weasyprint.HTML(string=page).write_pdf("out/paperback-cover.pdf")

# Kindle cover: the front panel alone, 1600 x 2560 px (5 x 8 in at 320 dpi)
kcss = css.replace(f"size: {W}in {H}in", "size: 5in 8in") \
          .replace(f"width: {W}in; height: {H}in;", "width: 5in; height: 8in;")
kcss += """ .panel.front { left: 0; top: 0; width: 5in; height: 8in; }
 .front .content { left: .6in; right: .6in; top: 1.45in; } h1 { font-size: 27pt; }
 .frame { inset: .35in; } .author { bottom: 1in; } """
kpage = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{kcss}</style></head><body>' \
        f'<div class="panel front">{front}</div></body></html>'
weasyprint.HTML(string=kpage).write_pdf("out/kindle-cover.pdf")
subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=92", "-scale-to-x", "1600", "-scale-to-y", "2560",
                "-singlefile", "out/kindle-cover.pdf", "out/kindle-cover"], check=True)
os.remove("out/kindle-cover.pdf")
print(f"Built: kdp/out/paperback-cover.pdf ({W:.3f} x {H:.3f} in, spine {spine:.3f} in) and kdp/out/kindle-cover.jpg")
