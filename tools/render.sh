#!/usr/bin/env bash
# Render poster.svg to entry.png (1024x1024) with headless Chromium, and write a 300 px proof beside it.
# Usage: tools/render.sh <poster.svg> <entry.png> [proof-300.png]
set -euo pipefail
svg="$(realpath "$1")"
out="$(realpath -m "$2")"
proof="${3:-}"
chrome="${CHROME:-$HOME/.cache/ms-playwright/chromium-1148/chrome-linux/chrome}"
"$chrome" --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=1024,1300 \
  --screenshot="$out" "file://$svg" >/dev/null 2>&1
python3 - "$out" "$proof" <<'PY'
import os, sys
from PIL import Image
path, proof = sys.argv[1], sys.argv[2]
im = Image.open(path).convert("RGB").crop((0, 0, 1024, 1024))   # the window is taller than the poster
im.save(path, optimize=True)
if proof:
    im.resize((300, 300), Image.LANCZOS).save(proof)
size = os.path.getsize(path)
assert size <= 1048576, size
print(path, im.size, size, "bytes")
PY
