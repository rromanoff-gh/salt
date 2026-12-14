from PIL import Image

im = Image.open("/home/rmx/www/salt/public/images/wifi-mark.png").convert("RGBA")
w, h = im.size
px = im.load()
xs, ys = [], []
for y in range(h):
    for x in range(231):
        if px[x, y][3] > 40:
            xs.append(x)
            ys.append(y)
print(min(xs), min(ys), max(xs), max(ys))
print("aspect", (max(xs) - min(xs) + 1) / (max(ys) - min(ys) + 1))
