# AI Digital Products

Two sales channels and an offline checking tool for legal reference products aimed at Pakistan.

## 1. Shop website (`site/`)
A static one-page shop. Buyers order by WhatsApp and pay in PKR by bank transfer or JazzCash/Easypaisa.

- Edit **`site/config.js`** for the brand, WhatsApp number, email, payment details and products.
- Open `site/index.html` in a browser to preview it.
- Host free on GitHub Pages, Netlify or Cloudflare Pages.

The three products listed are examples: replace them with the products you actually make.

## 2. Amazon KDP book (`kdp/`)
- Write chapters as Markdown files in `kdp/book/` (`01-…md`, `02-…md`, …). Set title and author in `kdp/book/metadata.yaml`.
- Run `kdp/build.sh` to produce `kdp/out/book.epub` (Kindle eBook).
- Run `python3 kdp/print/build_print.py` to produce `kdp/out/paperback-interior.pdf`: the print-ready 6 x 9 in paperback interior (needs `pip install weasyprint`).
- Run `python3 kdp/cover/build_cover.py` to produce `kdp/out/paperback-cover.pdf` (full wrap with bleed) and `kdp/out/kindle-cover.jpg` (1600 x 2560). Update `PAGES` in the script if the page count changes.
- Appendices A–D are generated from `products/brief-drafting-kit/src`, so the kit and the book stay in step.

## 3. Legal Draft Checker (`tools/draft-checker/`)
An offline app (one HTML file) that checks written arguments, plaints, legal notices, affidavits and letters before they go out: required contents, citation format, dates and a checklist for each type. Documents never leave the buyer's computer. It also runs as an installable web app: `.github/workflows/pages.yml` publishes the shop and the checker (at `/checker/`) to GitHub Pages. See `tools/draft-checker/README.md`.

## Before launch
Read `docs/bar-council-check.md`.
