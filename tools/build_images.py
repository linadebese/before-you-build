"""Build the mountain images for the Before You Build visual from Lina's frozen Nanda Devi render.
The render itself is never redrawn: this only scales it, places it in a frame, adds the two
front ranges (same method and seeds as the site's hero_band.py) and cuts an alpenglow mask
from the lit snow. Usage: python3 tools/build_images.py
Writes assets/mountain-wide.png, mountain-tall.png, glow-wide.png, glow-tall.png, coords.json
"""
import json, random, os
from PIL import Image, ImageDraw
import numpy as np

# The source render is not in this repository. Point MOUNTAIN_RENDER at it to rebuild the images.
SRC = os.environ.get('MOUNTAIN_RENDER', 'nandadevi.png')
PEAK = (1164, 205)
# camps in render coordinates; 3 to 6 sit on the real ridge line (y is set from the skyline)
CAMPS = [(808, 815), (852, 665), (878, None), (975, None), (1042, None), (1110, None)]
FRAMES = {  # name: (W, H, scale, summit x, summit y, valley base, valley amp, deep base, deep amp)
    'wide': (1600, 900, 0.90, 1040, 250, 0.935, 0.055, 0.985, 0.035),
    'tall': (1080, 1350, 0.90, 690, 540, 0.905, 0.05, 0.975, 0.035),
}

def crag(a, b, depth, rough, r):
    pts = [a, b]
    for _ in range(depth):
        out = [pts[0]]
        for p, q in zip(pts, pts[1:]):
            dx, dy = q[0] - p[0], q[1] - p[1]
            L = (dx * dx + dy * dy) ** .5 or 1
            off = (r.random() - .5) * rough * L
            out += [((p[0] + q[0]) / 2 - dy / L * off, (p[1] + q[1]) / 2 + dx / L * off), q]
        pts = out
        rough *= .6
    return pts

def ridge(W, base, amp, step, seed):
    r = random.Random(seed)
    A, x, up = [(-40, base)], -40, True
    while x < W + 40:
        x += step * (.55 + r.random() * .9)
        A.append((x, base - amp * (.45 + r.random() * .55) if up else base - amp * r.random() * .18))
        up = not up
    S = [A[0]]
    for a, b in zip(A, A[1:]):
        S += crag(a, b, 3, .14, r)[1:]
    return S

def main():
    im = Image.open(SRC).convert('RGBA')
    alpha = np.array(im)[:, :, 3]
    def sky(x):
        return int(np.nonzero(alpha[:, x] > 128)[0][0])
    camps = [(x, y if y is not None else sky(x) + 7) for x, y in CAMPS]
    out = {}
    for name, (W, H, s, sx, sy, vb, va, db, da) in FRAMES.items():
        scaled = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        frame = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ox, oy = round(sx - PEAK[0] * s), round(sy - PEAK[1] * s)
        frame.alpha_composite(scaled, (max(ox, 0), max(oy, 0)), (max(-ox, 0), max(-oy, 0)))
        # the render ends at its bottom edge: fill below it with Valley so nothing shows a cut
        bottom = oy + scaled.height
        if bottom < H:
            ImageDraw.Draw(frame).rectangle([0, bottom - 2, W, H], fill=(28, 50, 131, 255))
        # alpenglow mask: lit snow only, before the front ranges go on
        a = np.array(frame).astype(int)
        lit = (abs(a[:, :, 0] - 243) < 14) & (abs(a[:, :, 1] - 241) < 14) & (abs(a[:, :, 2] - 235) < 14) & (a[:, :, 3] > 200)
        k = 2
        big = frame.resize((W * k, H * k), Image.LANCZOS)
        cover = Image.new('L', (W * k, H * k), 0)
        d, dc = ImageDraw.Draw(big), ImageDraw.Draw(cover)
        for base, amp, step, seed, col in [(vb, va, 0.10, 5, (28, 50, 131, 255)), (db, da, 0.085, 9, (22, 37, 95, 255))]:
            pts = ridge(W * k, base * H * k, amp * H * k, step * W * k, seed)
            poly = pts + [(W * k + 60, H * k + 60), (-60, H * k + 60)]
            d.polygon(poly, fill=col); dc.polygon(poly, fill=255)
        frame = big.resize((W, H), Image.LANCZOS)
        cover = np.array(cover.resize((W, H), Image.LANCZOS)) > 40
        glow = np.zeros((H, W, 4), dtype=np.uint8)
        glow[lit & ~cover] = (239, 165, 133, 255)
        frame.save(f'assets/mountain-{name}.png', optimize=True)
        Image.fromarray(glow).save(f'assets/glow-{name}.png', optimize=True)
        tf = lambda p: (round((p[0] - PEAK[0]) * s + sx, 1), round((p[1] - PEAK[1]) * s + sy, 1))
        out[name] = {'W': W, 'H': H, 'camps': [tf(c) for c in camps], 'summit': tf(PEAK),
                     'east': tf((1520, 275)), 'start': tf((806, 935)),
                     'skyline': [tf((x, sky(x))) for x in range(max(0, int((0 - sx) / s + PEAK[0])), min(2799, int((W - sx) / s + PEAK[0])), 16)]}
        print(name, out[name]['camps'], out[name]['summit'], os.path.getsize(f'assets/mountain-{name}.png') // 1024, 'KB')
    json.dump(out, open('assets/coords.json', 'w'))

if __name__ == '__main__':
    main()
