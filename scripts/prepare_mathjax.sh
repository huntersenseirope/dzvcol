#!/usr/bin/env bash
# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
# Serve the same pinned MathJax version from our site, including its CHTML fonts.
# Run this from the repository root before a standalone MkDocs build.
set -euo pipefail
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
npm pack --silent --ignore-scripts --pack-destination "$tmp" mathjax@3.2.2
tar -xzf "$tmp/mathjax-3.2.2.tgz" -C "$tmp"
test -s "$tmp/package/es5/tex-mml-chtml.js"
test -s "$tmp/package/LICENSE"
for lang in en fa; do
  target="learning/$lang/assets/mathjax"
  mkdir -p "$target/es5"
  cp -R "$tmp/package/es5/." "$target/es5/"
  cp "$tmp/package/LICENSE" "$target/LICENSE"
done
