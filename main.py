# make.fun one-liner entry: writes the entry text to /output/entry.txt.
# No network; deterministic.
# Gate: 1-120 chars; this text is 110 chars.
import os
TEXT = "Food late, doors closed, laptop is my bed now, 3 a.m. zoomies are your problem. Two stars — the heating works."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, "entry.txt")
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(p, 0o644)
