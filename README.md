# AI Digital Products

Two sales channels for legal reference products aimed at Pakistan.

## 1. Shop website (`site/`)
A static one-page shop. Buyers order by WhatsApp and pay in PKR by bank transfer or JazzCash/Easypaisa.

- Edit **`site/config.js`** for the brand, WhatsApp number, email, payment details and products.
- Open `site/index.html` in a browser to preview it.
- Host free on GitHub Pages, Netlify or Cloudflare Pages.

The three products listed are examples: replace them with the products you actually make.

## 2. Amazon KDP book (`kdp/`)
- Write chapters as Markdown files in `kdp/book/` (`01-…md`, `02-…md`, …). Set title and author in `kdp/book/metadata.yaml`.
- Run `kdp/build.sh` to produce `kdp/out/book.epub` (Kindle) and `kdp/out/book.docx` (paperback).

## Before launch
Read `docs/bar-council-check.md`.
