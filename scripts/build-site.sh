#!/usr/bin/env bash
# Builds the public website: shop at the root, Legal Draft Checker at /checker/.
# Usage: scripts/build-site.sh [output-dir]   (default: _site)
set -euo pipefail
cd "$(dirname "$0")/.."
OUT="${1:-_site}"
rm -rf "$OUT"
mkdir -p "$OUT/checker"
cp site/index.html site/styles.css site/config.js "$OUT/"
cp tools/draft-checker/index.html tools/draft-checker/manifest.webmanifest tools/draft-checker/sw.js "$OUT/checker/"
cp -r tools/draft-checker/icons "$OUT/checker/"
touch "$OUT/.nojekyll"
echo "Built $OUT: shop at /, checker at /checker/"
