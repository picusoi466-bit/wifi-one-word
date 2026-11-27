"""One word for your Wi-Fi: writes one word to /output/entry.txt."""

import os

LINE = "Schrödinger"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert len(LINE.split()) == 1, "entry must be exactly one word"
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
