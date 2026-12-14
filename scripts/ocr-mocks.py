from pathlib import Path

assets = Path("/mnt/c/Users/rommi/.grok/agent-host-daemon/projects/wsl-localhost-Ubuntu-home-rmx-www-salt/assets")
for p in sorted(assets.glob("image-*")):
    print(p.name, p.stat().st_size)

try:
    import pytesseract
    from PIL import Image
except Exception as e:
    print("import err", e)
    raise SystemExit(1)

names = [
    "image-e3edb60e-6604-4842-9edc-6ed4cee77c56.png",
    "image-495a1b0e-4e23-4eac-8a39-879306ee98ff.jpg",
    "image-a5daa33b-5924-41d5-911c-d2eeced9aefe.png",
    "image-bb4f1fb5-cced-47b4-b6c6-c0f9ba2fb36d.png",
    "image-217d6403-f4a8-4164-b949-0674990921b7.png",
]
for name in names:
    p = assets / name
    if not p.exists():
        print("missing", name)
        continue
    im = Image.open(p)
    print("====", name, im.size)
    try:
        print(pytesseract.image_to_string(im, lang="rus+eng")[:1200])
    except Exception as e:
        print("ocr fail", e)
        print(pytesseract.image_to_string(im)[:1200])
