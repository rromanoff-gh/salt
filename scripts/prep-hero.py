from pathlib import Path

try:
    from PIL import Image, ImageEnhance
except ImportError:
    import subprocess
    import sys

    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow", "-q"])
    from PIL import Image, ImageEnhance


def find_coeffs(source_coords, target_coords):
    import numpy as np

    matrix = []
    for s, t in zip(source_coords, target_coords):
        matrix.append([t[0], t[1], 1, 0, 0, 0, -s[0] * t[0], -s[0] * t[1]])
        matrix.append([0, 0, 0, t[0], t[1], 1, -s[1] * t[0], -s[1] * t[1]])
    a = np.array(matrix, dtype=float)
    b = np.array(source_coords, dtype=float).reshape(8)
    res = np.linalg.solve(a, b)
    return res.tolist()


src = Path("/home/rmx/www/salt/public/images/hero-club.jpg")
backup = Path("/home/rmx/www/salt/public/images/hero-club.original.jpg")

base = backup if backup.exists() else src
img = Image.open(base).convert("RGB")
if not backup.exists():
    img.save(backup, quality=95)

w, h = img.size

# Focus on upper club volume with the neon
img = img.crop((int(w * 0.03), 0, int(w * 0.97), int(h * 0.56)))
w, h = img.size

# Level the slight clockwise lean of the neon / beams
img = img.rotate(-2.2, resample=Image.Resampling.BICUBIC, expand=True, fillcolor=(5, 5, 5))
w, h = img.size

# Soft keystone correction: expand the top so verticals / sign sit flatter
try:
    import numpy as np  # noqa: F401

    inset = int(w * 0.045)
    drop = int(h * 0.02)
    coeffs = find_coeffs(
        [(0, 0), (w, 0), (w, h), (0, h)],
        [(inset, drop), (w - inset, drop), (w + inset // 2, h), (0 - inset // 2, h)],
    )
    img = img.transform(
        (w, h),
        Image.Transform.PERSPECTIVE,
        coeffs,
        resample=Image.Resampling.BICUBIC,
        fillcolor=(5, 5, 5),
    )
except Exception as exc:
    print("perspective skipped:", exc)

# Center crop to hero ratio, neon kept near top third
rw, rh = img.size
target_ratio = 9 / 14
if rw / rh > target_ratio:
    nw = int(rh * target_ratio)
    x0 = (rw - nw) // 2
    framed = img.crop((x0, 0, x0 + nw, rh))
else:
    nh = int(rw / target_ratio)
    y0 = max(0, int((rh - nh) * 0.05))
    framed = img.crop((0, y0, rw, min(rh, y0 + nh)))

out = framed.resize((900, 1400), Image.Resampling.LANCZOS)
out = ImageEnhance.Contrast(out).enhance(1.1)
out = ImageEnhance.Color(out).enhance(1.05)
out.save(src, quality=92, optimize=True)
print(f"saved {src} {out.size}")
