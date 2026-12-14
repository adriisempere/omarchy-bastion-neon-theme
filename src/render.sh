#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p ../backgrounds
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

python3 fondos.py "$@" | while read -r svg; do
  name=$(basename "$svg" .svg)
  rsvg-convert -w 1920 -h 1080 -b '#0b0e14' "$svg" -o "$tmp/$name.png"
  # sin submuestreo de croma, si no las líneas finas se ensucian
  magick "$tmp/$name.png" -sampling-factor 1x1 -quality 95 "../backgrounds/$name.jpg"
  echo "backgrounds/$name.jpg"
done
