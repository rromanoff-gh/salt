from PIL import Image, ImageDraw

p = "/mnt/c/Users/rommi/.grok/agent-host-daemon/projects/wsl-localhost-Ubuntu-home-rmx-www-salt/assets/image-bb4f1fb5-cced-47b4-b6c6-c0f9ba2fb36d.png"
im = Image.open(p).convert("RGB")
w, h = im.size
print("size", w, h, "ratio", round(w / h, 3))


def lum(x, y):
    r, g, b = im.getpixel((x, y))
    return (r + g + b) // 3


def is_or(rgb):
    r, g, b = rgb
    return r > 180 and g < 120 and b < 80


# Bottom border candidate
mid = w // 2 + 40
bot_y = None
for y in range(h - 1, h // 2, -1):
    L = lum(mid, y)
    if L > 90:
        x0 = mid
        while x0 > 0 and lum(x0, y) > 50:
            x0 -= 1
        x1 = mid
        while x1 < w - 1 and lum(x1, y) > 50:
            x1 += 1
        if x1 - x0 > 100:
            print(f"bot y={y} x={x0}..{x1} w={x1 - x0}")
            bot_y = y
            break

# Right border
my = h * 2 // 3
right_x = None
for x in range(w - 1, w // 2, -1):
    if lum(x, my) > 90:
        y0 = my
        while y0 > 0 and lum(x, y0) > 40:
            y0 -= 1
        y1 = my
        while y1 < h - 1 and lum(x, y1) > 40:
            y1 += 1
        print(f"right x={x} yspan={y0}..{y1} h={y1 - y0}")
        right_x = x
        break

# Top candidates
for y in range(0, h // 2):
    bright = sum(1 for x in range(w // 3, w) if lum(x, y) > 100)
    if bright > 30:
        xs = [x for x in range(w) if lum(x, y) > 90]
        if xs and max(xs) - min(xs) > 80:
            print(f"top y={y} x={min(xs)}..{max(xs)} span={max(xs) - min(xs)}")

# Crosshair cluster
or_pts = [(x, y) for y in range(h) for x in range(w) if is_or(im.getpixel((x, y)))]
br = [p for p in or_pts if p[0] > w * 0.55 and p[1] > h * 0.55 and p[0] < w * 0.95]
print("BR orange", len(br))
if br:
    print(
        "BR orange bbox",
        min(p[0] for p in br),
        min(p[1] for p in br),
        max(p[0] for p in br),
        max(p[1] for p in br),
    )

# Visual proportions from reading the mock (563x507):
# Main card is landscape-ish panel filling most of frame, side peek left ~10%
# Card aspect ~ closer to 1.15–1.35 (w/h), NOT portrait 0.8
# AB short top ~ 12–18% of card width
# F cut ~ 8–12% of card height from top

card_w_pct = 0.78  # of viewport in mock composition
card_aspect = 1.22  # width/height estimate from visual
ab_pct = 0.14  # AB / card_w
f_pct = 0.10  # F drop / card_h

# For our mobile card target width ~ min(78vw, 300px)
target_w = 300
target_h = round(target_w / card_aspect)
ab_px = round(target_w * ab_pct)
f_px = round(target_h * f_pct)

print("--- target geometry ---")
print(f"card {target_w}x{target_h} aspect {target_w/target_h:.3f}")
print(f"AB {ab_px}px ({ab_pct*100:.0f}% width)")
print(f"F drop {f_px}px ({f_pct*100:.0f}% height)")
print(f"stroke 1px")
