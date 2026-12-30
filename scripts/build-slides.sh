#!/usr/bin/env bash
# Build the Marp decks to HTML and PDF in dist/ (needs Node.js and a Chromium-based browser for PDF).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
# marpit 3.2.4 (30 Dec 2026) moved to markdown-it 15 and breaks marp-cli 4.5.1: "utils.assign is not a function".
# Keep 3.2.3 until marp-cli has a release that works with it.
marp="npx --yes -p @marp-team/marp-cli@4 -p @marp-team/marpit@3.2.3 marp"
for lang in vi en; do
  $marp "slides/$lang/workshop.md" -o "dist/workshop-$lang.html"
  $marp "slides/$lang/workshop.md" --pdf -o "dist/workshop-$lang.pdf"
done
ls -l dist
