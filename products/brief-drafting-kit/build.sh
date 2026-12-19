#!/usr/bin/env bash
# Builds the Brief Drafting Kit: one Word file per document plus a combined PDF.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf out && mkdir -p out/word
for f in src/[0-9][0-9]-*.md; do
  n=$(basename "$f" .md)
  pandoc "$f" --reference-doc=build/reference.docx -o "out/word/$n.docx"
done
soffice --headless --convert-to pdf --outdir out/pdf out/word/*.docx >/dev/null 2>&1
python3 -I - <<'PY'
import glob, subprocess
files=sorted(glob.glob('out/pdf/*.pdf'))
subprocess.run(['pdfunite',*files,'out/Brief-Drafting-Kit.pdf'],check=True)
PY
rm -rf out/pdf
(cd out && zip -q -r Brief-Drafting-Kit.zip word Brief-Drafting-Kit.pdf)
echo "Built: out/word/*.docx, out/Brief-Drafting-Kit.pdf, out/Brief-Drafting-Kit.zip"
