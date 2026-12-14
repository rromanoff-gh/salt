from pathlib import Path

from PIL import Image, ImageEnhance

src = Path("/home/rmx/www/salt/public/images/menu-restaurant.jpg")
img = Image.open(src).convert("RGB")
img = ImageEnhance.Brightness(img).enhance(1.22)
img = ImageEnhance.Contrast(img).enhance(1.06)
img.save(src, quality=88, optimize=True, progressive=True)
print("saved", src, img.size)
