import os
ENTRY = "Out of office: my human is on vacation, I've claimed their chair, knocked their mug off the desk for morale, and will review your email after my 3pm nap — urgent matters may be meowed at the door."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
