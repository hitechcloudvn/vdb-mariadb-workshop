#!/usr/bin/env bash
# Build the Marp decks to HTML and PDF in dist/ (needs Node.js and a Chromium-based browser for PDF).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
marp="npx --yes @marp-team/marp-cli@4"
for lang in vi en; do
  $marp "slides/$lang/workshop.md" -o "dist/workshop-$lang.html"
  $marp "slides/$lang/workshop.md" --pdf -o "dist/workshop-$lang.pdf"
done
ls -l dist
