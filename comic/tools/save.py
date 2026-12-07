"""Save a generated image into comic/ as JPEG under the right name.

  python3 comic/tools/save.py ~/Downloads/<file>.png elevator-pitch   # -> comic/elevator-pitch.jpg
  python3 comic/tools/save.py ~/Downloads/<file>.png cast             # -> comic/cast.jpg

Converts to RGB JPEG at quality 90, replaces the old file in place, and prints the size, hash, and
dimensions so you can confirm the new image really landed. The download itself is left alone.
"""
import sys, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image
from common import image_name, CAST_SHEET
from catalog import load
P, _ = load()
COMIC = os.path.dirname(HERE)
src, which = sys.argv[1], sys.argv[2]
if which == "cast": name = CAST_SHEET
else:
    p = {p["slug"]: p for p in P}.get(which) or sys.exit(f"no page {which!r} in tools/pages_*.py")
    name = image_name(p["slug"])
dst = os.path.join(COMIC, name)
old = hashlib.md5(open(dst, "rb").read()).hexdigest() if os.path.exists(dst) else None
im = Image.open(src); im.convert("RGB").save(dst, quality=90, optimize=True, progressive=True)
new = hashlib.md5(open(dst, "rb").read()).hexdigest()
w, h = im.size
print(f"{name}: {w}x{h} (ratio {w/h:.3f}, 16:9 = 1.778), {os.path.getsize(dst)//1024} KB, md5 {new}")
if new == old: print("WARNING: identical to the previous file; was the right download used?")
