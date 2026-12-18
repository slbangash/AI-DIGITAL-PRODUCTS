#!/usr/bin/env bash
# Builds the KDP upload files from the Markdown chapters in book/.
#   out/book.epub  -> Kindle eBook (upload as the manuscript)
#   out/book.docx  -> Paperback (open in Word, set trim size, export PDF for upload)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
chapters=$(ls book/[0-9][0-9]-*.md | sort)
pandoc book/metadata.yaml $chapters --toc --toc-depth=2 -o out/book.epub
pandoc book/metadata.yaml $chapters --toc --toc-depth=2 -o out/book.docx
echo "Built: out/book.epub out/book.docx"
