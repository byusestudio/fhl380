"""Turn a generated poster image into print files at a given paper size.

  python3 comic/poster/make_print.py <image> [width_in height_in [dpi [name]]]

  python3 comic/poster/make_print.py ~/Downloads/poster.png                         # 15 x 26.67 (9:16), 150 DPI, "poster"
  python3 comic/poster/make_print.py ~/Downloads/wide.png 24 36 150 poster-24x36    # 24 x 36 (2:3)

Writes, next to this script:
  <name>.jpg        the original art, center-cropped to exactly the paper's aspect ratio
  <name>-print.jpg  resized to the paper size at the given DPI
  <name>-print.pdf  one page, exactly the paper size
"""
import os, sys
from PIL import Image, ImageFilter

a = sys.argv[1:]
src = a[0]
W_IN = float(a[1]) if len(a) > 1 else 15.0
H_IN = float(a[2]) if len(a) > 2 else W_IN * 16 / 9
dpi = int(a[3]) if len(a) > 3 else 150
name = a[4] if len(a) > 4 else "poster"
out = os.path.dirname(os.path.abspath(__file__))
ratio = W_IN / H_IN

im = Image.open(src).convert("RGB")
w, h = im.size
# center-crop to exactly the paper's aspect ratio
if w / h > ratio:
    nw = round(h * ratio); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
else:
    nh = round(w / ratio); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
im.save(os.path.join(out, f"{name}.jpg"), quality=90, optimize=True)

pw, ph = round(W_IN * dpi), round(H_IN * dpi)
big = im.resize((pw, ph), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
big.save(os.path.join(out, f"{name}-print.jpg"), quality=95, dpi=(dpi, dpi))
big.save(os.path.join(out, f"{name}-print.pdf"), resolution=dpi, quality=95)

print(f"source {w}x{h} -> cropped {im.size[0]}x{im.size[1]} -> print {pw}x{ph} px "
      f"= {pw/dpi:.2f}\" x {ph/dpi:.2f}\" at {dpi} DPI (upscale x{pw/im.size[0]:.2f})")
