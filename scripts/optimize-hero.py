"""Build responsive hero variants (WebP + JPEG) from the source PNG."""

from pathlib import Path

from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
SRC_CANDIDATES = [
    Path("/mnt/c/Users/rommi/Downloads/background.png"),
    ROOT / "public/images/hero-src.png",
]
OUT = ROOT / "public/images/hero"
FALLBACK = ROOT / "public/images/hero-club.jpg"

# Full-bleed hero: phone 1x/2x, tablet, 1080p, 1440p-ish
WIDTHS = (900, 1200, 1600, 1920, 2560)


def source_path() -> Path:
    for path in SRC_CANDIDATES:
        if path.exists():
            return path
    raise SystemExit("source PNG not found")


def main() -> None:
    src = Image.open(source_path()).convert("RGB")
    src = ImageEnhance.Contrast(src).enhance(1.03)
    OUT.mkdir(parents=True, exist_ok=True)

    w0, h0 = src.size
    print(f"source {w0}x{h0}")

    for width in WIDTHS:
        height = int(h0 * width / w0)
        resized = src.resize((width, height), Image.Resampling.LANCZOS)

        webp = OUT / f"hero-{width}.webp"
        jpeg = OUT / f"hero-{width}.jpg"
        resized.save(webp, "WEBP", quality=80, method=6)
        resized.save(jpeg, "JPEG", quality=82, optimize=True, progressive=True, subsampling=1)

        print(f"  {width}w  webp {webp.stat().st_size // 1024}KB  jpg {jpeg.stat().st_size // 1024}KB")

        if width == 1600:
            resized.save(FALLBACK, "JPEG", quality=82, optimize=True, progressive=True, subsampling=1)

    leftover = ROOT / "public/images/hero-src.png"
    if leftover.exists():
        leftover.unlink()
        print("removed public/images/hero-src.png")


if __name__ == "__main__":
    main()
