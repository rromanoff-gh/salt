"""Crop menu card photos from the user's mock for pixel-accurate visuals."""
from PIL import Image

mock = "/mnt/c/Users/rommi/.grok/agent-host-daemon/projects/wsl-localhost-Ubuntu-home-rmx-www-salt/assets/image-e3edb60e-6604-4842-9edc-6ed4cee77c56.png"
# Close-up of center card (better cocktail)
closeup = "/mnt/c/Users/rommi/.grok/agent-host-daemon/projects/wsl-localhost-Ubuntu-home-rmx-www-salt/assets/image-bb4f1fb5-cced-47b4-b6c6-c0f9ba2fb36d.png"
out_dir = "/home/rmx/www/salt/public/images"

im = Image.open(mock).convert("RGB")
w, h = im.size
print("mock", w, h)

# Approximate card regions from coverflow mock (1032x642)
# Left peek crowd, center cocktail, right disco
crops = {
    "menu-crowd.jpg": (90, 80, 280, 560),
    "menu-disco.jpg": (740, 80, 950, 560),
}
for name, box in crops.items():
    c = im.crop(box)
    path = f"{out_dir}/{name}"
    c.save(path, quality=90)
    print("saved", name, c.size)

# Better center from close-up — crop the cocktail panel interior
cu = Image.open(closeup).convert("RGB")
cw, ch = cu.size
print("closeup", cw, ch)
# Main panel roughly center-right of closeup
# Use most of the image excluding left strip and top header text area
center = cu.crop((int(cw * 0.12), int(ch * 0.08), int(cw * 0.95), int(ch * 0.98)))
center.save(f"{out_dir}/menu-cocktail.jpg", quality=92)
print("saved menu-cocktail.jpg", center.size)
