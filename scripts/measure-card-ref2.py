from PIL import Image, ImageDraw

paths = [
    "/mnt/c/Users/rommi/.grok/agent-host-daemon/projects/wsl-localhost-Ubuntu-home-rmx-www-salt/assets/image-bb4f1fb5-cced-47b4-b6c6-c0f9ba2fb36d.png",
    "/mnt/c/Users/rommi/.grok/agent-host-daemon/projects/wsl-localhost-Ubuntu-home-rmx-www-salt/assets/image-a5daa33b-5924-41d5-911c-d2eeced9aefe.png",
]

for p in paths:
    im = Image.open(p).convert("RGB")
    w, h = im.size
    print("\n===", p.split("/")[-1], w, h, "aspect", round(w / h, 3))

    def lum(x, y):
        r, g, b = im.getpixel((min(x, w - 1), min(y, h - 1)))
        return (r + g + b) // 3

    # Find thin bright border: look for local max thin lines
    # Sample columns from right — find first strong edge column
    def col_edge_score(x):
        s = 0
        for y in range(h):
            L = lum(x, y)
            Ln = lum(x - 1, y) if x else L
            if L > 70 and Ln < 45:
                s += 1
        return s

    best_r = max(range(w // 2, w), key=col_edge_score)
    print("best right edge x", best_r, "score", col_edge_score(best_r))

    def row_edge_score(y):
        s = 0
        for x in range(w):
            L = lum(x, y)
            La = lum(x, y - 1) if y else L
            if L > 70 and La < 45:
                s += 1
        return s

    best_t = max(range(0, h // 2), key=row_edge_score)
    best_b = max(range(h // 2, h), key=row_edge_score)
    print("best top y", best_t, "score", row_edge_score(best_t))
    print("best bot y", best_b, "score", row_edge_score(best_b))

    # Left edge of main card: scan mid-height for dark->light near left-center
    mid_y = (best_t + best_b) // 2
    left_x = None
    for x in range(0, w // 2):
        if lum(x, mid_y) > 55 and lum(max(0, x - 2), mid_y) < 40:
            left_x = x
            break
    print("left mid edge", left_x, "at y", mid_y)

    if left_x and best_r and best_t is not None:
        cw = best_r - left_x
        ch = best_b - best_t
        print(f"card box ~ {cw}x{ch} aspect {cw/max(ch,1):.3f}")

        # Top edge: find leftmost bright on top row vs rightmost
        top_xs = [x for x in range(w) if lum(x, best_t) > 80]
        if top_xs:
            print(f"top stroke x {min(top_xs)}..{max(top_xs)} len {max(top_xs)-min(top_xs)}")
            # AB = short segment on right of top — find where continuous top starts from right
            # Walk left from best_r along top until gap
            x = best_r
            while x > 0 and lum(x, best_t) > 50:
                x -= 1
            ab = best_r - x
            print(f"AB continuous from right ~ {ab}px ({ab/cw*100:.1f}% of card w)")

        # F: along left edge, find top of left vertical segment
        # Walk up left_x from mid until dark
        y = mid_y
        while y > 0 and lum(left_x, y) > 40:
            y -= 1
        f_y = y + 1
        f_drop = f_y - best_t
        print(f"F y ~ {f_y}, drop from top {f_drop}px ({f_drop/ch*100:.1f}% of card h)")

        out = im.copy()
        dr = ImageDraw.Draw(out)
        pts = {
            "B": (best_r, best_t),
            "C": (best_r, best_b),
            "D": (left_x, best_b),
            "F": (left_x, f_y),
            "A": (best_r - max(ab, 1) if top_xs else best_r - 40, best_t),
        }
        for name, (x, y) in pts.items():
            dr.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 100, 0))
            dr.text((x + 8, y - 10), name, fill=(255, 220, 0))
        out_path = f"/mnt/c/Users/rommi/AppData/Local/Temp/cursor/screenshots/measured-{p.split('/')[-1]}"
        out.save(out_path)
        print("saved", out_path)
