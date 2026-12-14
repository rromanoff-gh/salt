from PIL import Image
from pathlib import Path

assets = Path("/mnt/c/Users/rommi/.grok/agent-host-daemon/projects/wsl-localhost-Ubuntu-home-rmx-www-salt/assets")
out = Path("/home/rmx/www/salt/public/images")

yard = Image.open(assets / "image-94fdfeef-9c98-481d-865e-21a0dc95fb88.png").convert("RGB")
marat = Image.open(assets / "image-6f00be01-a834-4d23-b0b1-e577be4b0266.jpg").convert("RGB")


def save_web(img: Image.Image, path: Path, max_side: int = 1600) -> None:
    w, h = img.size
    scale = min(1.0, max_side / max(w, h))
    if scale < 1:
        img = img.resize((int(w * scale), int(h * scale)), Image.Resampling.LANCZOS)
    img.save(path, quality=88, optimize=True, progressive=True)
    print(path.name, img.size, path.stat().st_size)


save_web(yard, out / "menu-yard.jpg")
save_web(marat, out / "menu-marat.jpg")
