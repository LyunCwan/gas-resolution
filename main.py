# Flashlight Charger: writes the one judged line to /output/entry.txt.
import os
LINE = 'My resolution was no phone in bed. At 12:03 a.m. I used it as a flashlight to find my charger, then stayed to watch a man restore a rug.'
assert 1 <= len(LINE) <= 160
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
