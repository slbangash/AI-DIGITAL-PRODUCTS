"""Builds the print-ready paperback interior: kdp/out/paperback-interior.pdf (6 x 9 in)."""
import glob, html, os, re, subprocess
import weasyprint

KDP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(KDP)
subprocess.run(["./build.sh"], check=True, stdout=subprocess.DEVNULL)  # refreshes out/appx from the kit

meta = open("book/metadata.yaml", encoding="utf-8").read()
field = lambda k: html.escape(re.search(rf'^{k}: "(.*)"$', meta, re.M).group(1))
title, subtitle, author, rights = (field(k) for k in ("title", "subtitle", "author", "rights"))

files = sorted(glob.glob("book/[0-9][0-9]-*.md")) + sorted(glob.glob("out/appx/*.md"))
files = [f for f in files if not f.endswith("00-front.md")]  # notice moves to the copyright page
preface = subprocess.run(["pandoc", "book/00-front.md", "--section-divs"], capture_output=True, text=True, check=True).stdout
preface = re.sub(r'<section id="notice".*?</section>', "", preface, flags=re.S)
body = subprocess.run(["pandoc", *files, "--section-divs", "--toc", "--toc-depth=1", "-s", "--template=print/body.html"],
                      capture_output=True, text=True, check=True).stdout

doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title></head><body>
<div class="titlepage"><h1>{title}</h1><div class="subtitle">{subtitle}</div><div class="author">{author}</div></div>
<div class="copyright">
<p>{rights}</p>
<p>No part of this book may be reproduced without the written permission of the author, except for brief quotations in reviews and legal writing.</p>
<p>ISBN: [assigned by KDP]</p>
<p>This book is an educational publication. It is not legal advice and does not create a lawyer–client relationship. Statutes are amended and precedents are overruled: verify every provision, citation and template against current law, and against the rules of the court concerned, before relying on it. The parties and facts in the worked example are invented.</p>
</div>
{re.sub(r'(<div class="tocpage">.*?</div>)', lambda m: m.group(1) + preface, body, count=1, flags=re.S)}
</body></html>"""
open("out/paperback.html", "w", encoding="utf-8").write(doc)
weasyprint.HTML("out/paperback.html").write_pdf("out/paperback-interior.pdf",
    stylesheets=[weasyprint.CSS("print/print.css")])
print("Built: kdp/out/paperback-interior.pdf")
