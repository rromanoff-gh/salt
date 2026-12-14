"""
Композит неона «СОЛЬ» на hero-фото с перспективой.

Четыырёхугольник TARGET_QUAD — углы вывески в пикселях исходника (hero-club.original.jpg).
Подгоняйте углы, пока не совпадут с плоскостью зала (см. brief/hero-neon-geometry.md).
"""

from __future__ import annotations

from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps
except ImportError:
    import subprocess
    import sys

    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow", "numpy", "-q"])
    from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PHOTO = ROOT / "public/images/hero-club.original.jpg"
LOGO = ROOT / "brief/logo-sol.png"
OUT = ROOT / "public/images/hero-club-neon.jpg"
NEON_ASSET = ROOT / "public/images/logo-sol-neon.png"

# 438×1024 — исходник. Плоскость: вертикальная табличка под балкой, VP ~ (55% ширины, 38% высоты).
# Верх уже низа (камера смотрит снизу вверх), бока сходятся к точке схода справа по центру.
TARGET_QUAD = [
    (128, 92),   # верх-лево
    (310, 88),   # верх-право
    (328, 162),  # низ-право
    (112, 166),  # низ-лево
]

# Чуть шире — убрать ореол старого ИИ-неона
ERASE_QUAD = [
    (108, 72),
    (332, 68),
    (348, 182),
    (92, 186),
]

NEON_RGB = (255, 106, 0)
DARKEN_UNDER = 0.82


def find_coeffs(source_coords, target_coords):
    matrix = []
    for s, t in zip(source_coords, target_coords):
        matrix.append([t[0], t[1], 1, 0, 0, 0, -s[0] * t[0], -s[0] * t[1]])
        matrix.append([0, 0, 0, t[0], t[1], 1, -s[1] * t[0], -s[1] * t[1]])
    a = np.array(matrix, dtype=float)
    b = np.array(source_coords, dtype=float).reshape(8)
    return np.linalg.solve(a, b).tolist()


def logo_rgba(path: Path) -> Image.Image:
    raw = Image.open(path).convert("RGB")
    gray = raw.convert("L")
    # Белые фигуры логотипа на чёрном
    alpha = gray.point(lambda p: 255 if p > 40 else 0)
    colored = Image.new("RGB", raw.size, NEON_RGB)
    return Image.merge("RGBA", (*colored.split(), alpha))


def build_neon_layer(logo: Image.Image, size: tuple[int, int]) -> Image.Image:
    w, h = size
    pad = int(max(logo.size) * 0.35)
    base = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    lx = (base.width - logo.width) // 2
    ly = (base.height - logo.height) // 2
    base.paste(logo, (lx, ly), logo)

    core = base
    bloom = base.filter(ImageFilter.GaussianBlur(radius=6))
    bloom2 = base.filter(ImageFilter.GaussianBlur(radius=14))
    out = Image.new("RGBA", base.size, (0, 0, 0, 0))
    out = Image.alpha_composite(out, Image.merge("RGBA", (*bloom2.split()[0:3], bloom2.split()[3].point(lambda a: int(a * 0.35)))))
    out = Image.alpha_composite(out, Image.merge("RGBA", (*bloom.split()[0:3], bloom.split()[3].point(lambda a: int(a * 0.55)))))
    out = Image.alpha_composite(out, core)
    return out


def darken_quad(photo: Image.Image, quad: list[tuple[int, int]], strength: float) -> Image.Image:
    if strength <= 0:
        return photo
    mask = Image.new("L", photo.size, 0)
    from PIL import ImageDraw

    draw = ImageDraw.Draw(mask)
    draw.polygon(quad, fill=int(255 * min(1.0, strength + 0.2)))
    mask = mask.filter(ImageFilter.GaussianBlur(radius=12))
    dark = ImageEnhance.Brightness(photo).enhance(1.0 - strength * 0.45)
    return Image.composite(dark, photo, mask)


def perspective_warp(layer: Image.Image, quad: list[tuple[int, int]]) -> Image.Image:
    w, h = layer.size
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    coeffs = find_coeffs(src, quad)
    return layer.transform(layer.size, Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)


def screen_blend(base: Image.Image, layer: Image.Image) -> Image.Image:
    base_rgba = base.convert("RGBA")
    out = Image.new("RGBA", base_rgba.size, (0, 0, 0, 0))
    out.paste(layer, (0, 0), layer)
    return ImageChops.screen(base_rgba, out).convert("RGB")


def quad_bounds(quad: list[tuple[int, int]]) -> tuple[int, int, int, int]:
    xs = [p[0] for p in quad]
    ys = [p[1] for p in quad]
    return min(xs), min(ys), max(xs), max(ys)


def main() -> None:
    photo = Image.open(PHOTO).convert("RGB")
    pw, ph = photo.size

    quad = [(int(x), int(y)) for x, y in TARGET_QUAD]
    erase = [(int(x), int(y)) for x, y in ERASE_QUAD]
    photo = darken_quad(photo, erase, DARKEN_UNDER)

    logo = logo_rgba(LOGO)
    x0, y0, x1, y1 = quad_bounds(quad)
    target_w = x1 - x0
    scale = (target_w * 0.88) / logo.width
    logo = logo.resize((int(logo.width * scale), int(logo.height * scale)), Image.Resampling.LANCZOS)

    neon_full = build_neon_layer(logo, logo.size)
    lw, lh = neon_full.size
    src = [(0, 0), (lw, 0), (lw, lh), (0, lh)]
    coeffs = find_coeffs(src, quad)
    warped = neon_full.transform(
        (pw, ph),
        Image.Transform.PERSPECTIVE,
        coeffs,
        resample=Image.Resampling.BICUBIC,
        fillcolor=(0, 0, 0, 0),
    )

    result = screen_blend(photo, warped)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    result.save(OUT, quality=93, optimize=True)
    print(f"saved {OUT} ({result.size})")

    # Плоский неон-ассет для CSS-оверлея (без перспективы)
    flat = build_neon_layer(logo_rgba(LOGO), logo_rgba(LOGO).size)
    bbox = flat.getbbox()
    if bbox:
        flat = flat.crop(bbox)
    flat.save(NEON_ASSET, optimize=True)
    print(f"saved {NEON_ASSET}")


if __name__ == "__main__":
    main()