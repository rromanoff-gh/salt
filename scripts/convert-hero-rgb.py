from pathlib import Path

from PIL import Image, ImageEnhance

src = Path("/home/rmx/www/salt/public/images/hero-club.jpg")
img = Image.open(src)
print("in", img.size, img.mode)
img = img.convert("RGB")
w, h = img.size
max_w = 1800
if w > max_w:
    nh = int(h * max_w / w)
    img = img.resize((max_w, nh), Image.Resampling.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(1.04)
img.save(src, quality=90, optimize=True, subsampling=1)
print("out", img.size, src.stat().st_size)
