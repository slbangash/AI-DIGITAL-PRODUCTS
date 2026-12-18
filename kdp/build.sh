#!/usr/bin/env bash
# Builds the KDP upload files.
#   out/book.epub  -> Kindle eBook manuscript
#   out/book.docx  -> Paperback manuscript (set trim size in Word, export PDF for upload)
# Appendices A-D are generated from the Brief Drafting Kit, so both products stay in step.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf out && mkdir -p out/appx
kit=../products/brief-drafting-kit/src
i=0
for f in "$kit"/0[1-4]-*.md; do
  L=$(printf "\x$(printf %x $((65+i)))"); i=$((i+1))
  t=$(sed -n 's/^title: "\(.*\)"$/\1/p' "$f" | head -1 | sed 's/ — Template//')
  { echo "# Appendix $L: $t"; echo; pandoc "$f" -t markdown --shift-heading-level-by=1; } > "out/appx/$L.md"
done
chapters="book/metadata.yaml $(ls book/[0-9][0-9]-*.md | sort) $(ls out/appx/*.md | sort)"
pandoc $chapters --toc --toc-depth=1 -o out/book.epub
pandoc $chapters --toc --toc-depth=1 --reference-doc=../products/brief-drafting-kit/build/reference.docx -o out/book.docx
echo "Built: out/book.epub out/book.docx"
