"""Drawn pictures for the example reports: no photographs, no real people.
A scene is sky + layered ridges (snow above a line) + optional foreground: climbers, tents, hut, flag."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

PAL = {   # sky top, sky bottom, far ridge, near rock, snow, light
 "dawn":  ((40, 52, 92), (240, 170, 120), (120, 110, 140), (60, 55, 70), (250, 220, 210), (255, 200, 150)),
 "day":   ((40, 100, 180), (170, 205, 235), (120, 140, 170), (70, 75, 85), (245, 248, 252), (255, 255, 240)),
 "dusk":  ((30, 30, 70), (230, 120, 90), (110, 80, 110), (50, 40, 55), (240, 190, 180), (255, 160, 110)),
 "cloud": ((150, 155, 165), (205, 208, 214), (165, 170, 180), (110, 112, 120), (232, 234, 238), (230, 230, 230)),
 "night": ((8, 12, 30), (40, 50, 90), (50, 60, 90), (25, 28, 40), (150, 160, 190), (200, 210, 255)),
 "green": ((55, 120, 190), (185, 215, 240), (120, 150, 165), (70, 100, 70), (245, 248, 252), (255, 255, 235)),
}

def lerp(a, b, f):
    return tuple(int(a[i] + (b[i]-a[i])*f) for i in range(3))

def ridge(rng, w, base, amp, rough=0.55, peak=None, sharp=1.0):
    n = 1 << int(math.ceil(math.log2(w)))
    h = np.zeros(n+1); h[0], h[-1] = rng.uniform(-1, 1, 2)
    step, scale = n, 1.0
    while step > 1:
        half = step // 2
        for i in range(half, n, step):
            h[i] = (h[i-half] + h[i+half]) / 2 + rng.normal(0, scale)
        step, scale = half, scale * rough
    h = h[:w]; h = (h - h.min()) / (np.ptp(h) or 1)
    if peak is not None:   # a dominant summit at x = peak (fraction), shape sharpness
        x = np.linspace(0, 1, w)
        bump = np.clip(1 - np.abs(x - peak) * (2.2 * sharp), 0, 1) ** (1.6 / sharp)
        fine = ridge(rng, w, 0, -1, rough=0.62)        # high-frequency rock texture on the summit
        h = 0.3 * h + 1.0 * bump + 0.12 * fine * (0.3 + bump)
        h = (h - h.min()) / (np.ptp(h) or 1)
    return base - h * amp

def scene(path, size=(2400, 1600), mood="day", seed=1, peak=0.5, sharp=1.0, snowline=0.55, layers=4,
          figures=(), tents=(), hut=None, flag=None, ground="snow", rope=False, sun=None, stars=False):
    rng = np.random.default_rng(seed)
    W, H = size
    top, bot, far, near, snow, light = PAL[mood]
    img = Image.new("RGB", size)
    d = ImageDraw.Draw(img)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp(top, bot, (y / H) ** 0.8))
    if stars:
        for _ in range(500):
            x, y = rng.integers(0, W), rng.integers(0, int(H * 0.5))
            v = int(rng.integers(150, 255)); d.point((x, y), fill=(v, v, v))
    if sun:
        sx, sy, r = int(sun[0] * W), int(sun[1] * H), int(sun[2] * W)
        glow = Image.new("L", size, 0); gd = ImageDraw.Draw(glow)
        gd.ellipse([sx - 4*r, sy - 4*r, sx + 4*r, sy + 4*r], fill=90)
        glow = glow.filter(ImageFilter.GaussianBlur(r * 1.5))
        img = Image.composite(Image.new("RGB", size, light), img, glow)
        d = ImageDraw.Draw(img)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=light)
    for k in range(layers):
        f = k / max(1, layers - 1)            # 0 far .. 1 near
        base = H * (0.55 + 0.28 * f)
        amp = H * (0.42 - 0.18 * f) if k < layers - 1 else H * 0.18
        pk = peak if k == layers - 2 else None
        hs = ridge(rng, W, base, amp * (1.25 if pk is not None else 1), peak=pk, sharp=sharp)
        col = lerp(lerp(far, bot, 0.45 * (1 - f)), near, f)
        mask = Image.new("L", size, 0); md = ImageDraw.Draw(mask)
        md.polygon([(0, H)] + [(x, int(hs[x])) for x in range(W)] + [(W, H)], fill=255)
        layer = Image.new("RGB", size, col)
        # snow caps: above the snow line of this ridge, with a ragged edge
        sline = base - amp * snowline + ridge(rng, W, 0, -H * 0.07, rough=0.6) - H * 0.035
        smask = Image.new("L", size, 0); sd = ImageDraw.Draw(smask)
        sd.polygon([(x, int(min(sline[x], H))) for x in range(W)] + [(W, 0), (0, 0)], fill=255)
        for _ in range(int(W / 400)):          # snow gullies: wedges running down from the caps
            cx = int(rng.integers(20, W - 20)); cw = int(rng.integers(6, 18)); depth = rng.uniform(0.02, 0.08) * H
            y0 = sline[cx] - 2
            sd.polygon([(cx - cw, y0), (cx + cw, y0), (cx + rng.integers(-8, 9), y0 + depth)], fill=255)
        scol = lerp(snow, bot, 0.35 * (1 - f))
        if not (ground == "meadow" and k == layers - 1):
            layer = Image.composite(Image.new("RGB", size, scol), layer, smask)
        # light on the left faces, shade on the right: a vertical gradient band
        # a little darker towards the foot of each ridge
        top_y = int(hs.min()); grad = np.clip((np.arange(H) - top_y) / max(1, (H - top_y)), 0, 1) ** 1.3
        g = Image.fromarray((np.tile(grad[:, None], (1, W)) * 110).astype("uint8"))
        layer = Image.composite(Image.new("RGB", size, lerp(col, (0, 0, 0), 0.4)), layer, g)
        img = Image.composite(layer, img, mask)
    d = ImageDraw.Draw(img)
    # foreground
    if ground in ("snow", "meadow", "rock"):
        gcol = {"snow": lerp(snow, (255, 255, 255), 0.4), "meadow": (95, 140, 75), "rock": lerp(near, (120, 110, 100), 0.5)}[ground]
        gh = ridge(rng, W, H * 0.97, H * 0.12, rough=0.45)
        d.polygon([(0, H)] + [(x, int(gh[x])) for x in range(W)] + [(W, H)], fill=gcol)
        if ground == "meadow":
            for _ in range(900):
                x = int(rng.integers(0, W)); y = int(rng.uniform(gh[x], H))
                d.line([(x, y), (x + rng.integers(-3, 4), y - rng.integers(5, 16))], fill=(70, 115, 55), width=2)
    if rope and len(figures) >= 2:
        pts = [(int(fx * W), int(fy * H) - int(0.03 * H * fs)) for fx, fy, fs in figures]
        d.line(pts, fill=(230, 90, 40), width=max(2, W // 600))
    for fx, fy, fs in figures:
        climber(d, int(fx * W), int(fy * H), fs * H * 0.09, rng)
    for tx, ty, ts, tc in tents:
        x, y, s = int(tx * W), int(ty * H), ts * H * 0.08
        d.polygon([(x - s, y), (x, y - s * 0.8), (x + s, y)], fill=tc)
        d.polygon([(x - s * 0.15, y), (x, y - s * 0.5), (x + s * 0.15, y)], fill=lerp(tc, (0, 0, 0), 0.5))
    if hut:
        x, y, s = int(hut[0] * W), int(hut[1] * H), hut[2] * H * 0.1
        d.rectangle([x - s, y - s * 0.7, x + s, y], fill=(150, 120, 90))
        d.polygon([(x - s * 1.2, y - s * 0.65), (x, y - s * 1.35), (x + s * 1.2, y - s * 0.65)], fill=(90, 60, 50))
        for i in (-0.55, 0, 0.55):
            d.rectangle([x + i * s - s * 0.12, y - s * 0.45, x + i * s + s * 0.12, y - s * 0.2], fill=(250, 220, 140))
    if flag:
        x, y, s = int(flag[0] * W), int(flag[1] * H), flag[2] * H * 0.1
        d.line([(x, y), (x, y - s * 1.4)], fill=(60, 60, 60), width=max(2, W // 700))
        for i, c in enumerate([(253, 185, 19), (0, 106, 68), (193, 39, 45)]):
            d.rectangle([x, y - s * 1.4 + i * s * 0.2, x + s * 0.9, y - s * 1.4 + (i + 1) * s * 0.2], fill=c)
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    img.save(path, quality=88)

def climber(d, x, y, s, rng):
    jacket = [(220, 70, 40), (40, 110, 190), (240, 180, 30), (60, 150, 80)][int(rng.integers(0, 4))]
    lw = max(2, int(s * 0.08))
    d.line([(x, y), (x - s * 0.15, y - s * 0.45)], fill=(40, 40, 45), width=lw)          # legs
    d.line([(x, y - s * 0.05), (x + s * 0.12, y - s * 0.45)], fill=(40, 40, 45), width=lw)
    d.rounded_rectangle([x - s * 0.18, y - s * 0.85, x + s * 0.16, y - s * 0.42], radius=int(s * 0.06), fill=jacket)
    d.rounded_rectangle([x - s * 0.3, y - s * 0.82, x - s * 0.12, y - s * 0.5], radius=int(s * 0.05), fill=(70, 70, 80))  # pack
    d.ellipse([x - s * 0.1, y - s * 1.05, x + s * 0.1, y - s * 0.85], fill=(230, 200, 170))
    d.pieslice([x - s * 0.11, y - s * 1.07, x + s * 0.11, y - s * 0.87], 180, 360, fill=(230, 230, 235))   # helmet
    d.line([(x + s * 0.12, y - s * 0.75), (x + s * 0.32, y - s * 0.3)], fill=(90, 90, 95), width=max(1, lw // 2))  # axe/pole
