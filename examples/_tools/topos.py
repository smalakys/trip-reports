"""Hand-drawn style route schemes for the examples (drawn here; no guidebook material)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from pathlib import Path

FONTS = Path(__file__).resolve().parents[2] / "src" / "tripreports" / "assets" / "fonts"
for f in FONTS.glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "Barlow", "font.size": 11})
INK, RED, GREY, SNOW = "#222222", "#d9481c", "#8a8f98", "#eef2f6"

def _save(fig, path):
    fig.savefig(path, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.15); plt.close(fig)

def badile(path):
    """UIAA-style topo of a long rock ridge: pitches, stances, grades, abseil line."""
    fig, ax = plt.subplots(figsize=(6.2, 9.0)); ax.set_xlim(0, 10); ax.set_ylim(0, 26); ax.axis("off")
    rng = np.random.default_rng(4)
    # ridge outline (left skyline) and slabs to the right
    y = np.linspace(0.5, 25, 200); x = 4.2 + 0.5 * np.sin(y / 2.1) + rng.normal(0, 0.05, 200).cumsum() * 0.05
    ax.plot(x - 1.4, y, color=INK, lw=1.6)
    ax.fill_betweenx(y, x - 1.4, 9.6, color="#f3f1ec")
    for k in range(18):
        yy = rng.uniform(1, 24.5); ax.plot([x[int(yy / 25 * 199)] - 1.2, x[int(yy / 25 * 199)] + rng.uniform(0.6, 2.5)],
                                         [yy, yy - rng.uniform(0.2, 0.8)], color=GREY, lw=0.6)
    pitches = [("IV", 40), ("IV-", 45), ("IV", 35), ("III+", 50), ("IV+", 35), ("IV", 45), ("IV+", 30),
               ("IV", 40), ("III+", 55), ("III", 60), ("III+", 50), ("III", 55), ("III-", 60), ("II", 60)]
    stance_y = np.linspace(1.2, 24.2, len(pitches) + 1)
    rx = [x[int(s / 25 * 199)] - 0.6 + 0.35 * np.sin(i * 1.3) for i, s in enumerate(stance_y)]
    ax.plot(rx, stance_y, color=RED, lw=2.0, zorder=3)
    for i, (sx, sy) in enumerate(zip(rx, stance_y)):
        ax.plot([sx], [sy], "o", ms=8, mfc="white", mec=INK, mew=1.2, zorder=4)
        if i < len(pitches):
            g, m = pitches[i]; my = (sy + stance_y[i + 1]) / 2
            ax.text(sx + 0.55, my, g, fontsize=12, fontweight="bold", va="center", color=INK)
            ax.text(sx + 1.75, my, f"{m} m", fontsize=9, va="center", color=GREY)
            ax.text(sx - 0.55, sy + 0.05, f"S{i}", fontsize=7, ha="right", va="center", color=GREY)
        if i % 3 == 1:   # pitons along the way
            ax.text(sx + 0.15, sy + 0.8, "×", fontsize=9, color=INK, ha="center", va="center")
    # abseil line on the other side of the crest
    ax.plot([v - 1.25 for v in rx], stance_y, color=INK, lw=1.0, ls=(0, (4, 3)))
    ax.text(rx[0] - 2.4, 6, "nusileidimas\nvirve", fontsize=8, color=INK, rotation=90, va="center")
    ax.annotate("Piz Badile\n3308 m", (rx[-1], 25.2), ha="center", fontsize=11, fontweight="bold")
    ax.annotate("Įlipimas, ~2520 m", (rx[0] + 0.4, 0.3), fontsize=9)
    ly = [3.6 - i * 0.8 for i in range(4)]
    ax.plot([7.2], [ly[0] + 0.1], "o", ms=8, mfc="white", mec=INK, mew=1.2)
    ax.text(7.2, ly[1] + 0.1, "×", fontsize=11, color=INK, ha="center", va="center")
    ax.plot([6.9, 7.5], [ly[2] + 0.1] * 2, color=RED, lw=2)
    ax.plot([6.9, 7.5], [ly[3] + 0.1] * 2, color=INK, lw=1, ls=(0, (4, 3)))
    for y0, lab in zip(ly, ["stotis", "kablys", "maršrutas", "nusileidimas virve"]):
        ax.text(7.8, y0 + 0.1, lab, fontsize=10, va="center")
    _save(fig, path)

def peak_with_route(path, outline, route, labels, title=None, descent=None, snow_from=0.55, figsize=(8, 6)):
    """A drawn mountain with the route marked: outline [(x, y)], route [(x, y)], labels [(x, y, text, ha)]."""
    fig, ax = plt.subplots(figsize=figsize); ax.set_xlim(0, 10); ax.set_ylim(0, 7.5); ax.axis("off")
    xs, ys = zip(*outline)
    poly = ax.fill(list(xs) + [10, 0], list(ys) + [0, 0], color="#d8dce2")[0]
    top = max(ys)
    snow = ax.axhspan(top * snow_from, 8, color=SNOW, zorder=1)
    snow.set_clip_path(poly)
    rng = np.random.default_rng(2)
    for _ in range(40):   # rock ribs
        x0 = rng.uniform(1, 9); y0 = np.interp(x0, xs, ys) - rng.uniform(0.2, 2.5)
        if y0 > 0.3:
            r = ax.plot([x0, x0 + rng.uniform(-0.3, 0.3)], [y0, y0 - rng.uniform(0.3, 1.0)], color=GREY, lw=0.6, zorder=2)[0]
            r.set_clip_path(poly)
    ax.plot(xs, ys, color=INK, lw=1.4, zorder=2)
    rx, ry = zip(*route)
    ax.plot(rx, ry, color=RED, lw=2.4, zorder=3)
    if descent:
        dx, dy = zip(*descent); ax.plot(dx, dy, color=INK, lw=1.3, ls=(0, (4, 3)), zorder=3)
    for x, y, t, ha in labels:
        ax.plot([x], [y], "o", ms=4, color=INK, zorder=4)
        ax.text(x + (0.15 if ha == "left" else -0.15), y, t, fontsize=10, ha=ha, va="center", zorder=5,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
    if title:
        ax.set_title(title, fontsize=12, fontweight="bold", loc="left")
    _save(fig, path)

def matterhorn(path):
    outline = [(0, 1.0), (2.0, 1.6), (3.4, 2.6), (4.3, 4.6), (4.9, 6.9), (5.15, 7.05), (5.5, 6.5),
               (6.4, 4.8), (7.6, 3.4), (8.8, 2.2), (10, 1.6)]
    route = [(8.6, 2.15), (8.0, 2.9), (7.6, 3.4), (7.0, 4.1), (6.4, 4.8), (5.95, 5.6), (5.6, 6.35), (5.15, 7.05)]
    labels = [(8.6, 2.15, "Hörnlihütte 3260 m", "left"), (6.95, 4.15, "Solvay 4003 m", "left"),
              (5.95, 5.6, "Schulter ~4200 m", "left"), (5.6, 6.4, "fiksuotos virvės", "left"),
              (5.15, 7.05, "Matterhorn 4478 m", "right")]
    peak_with_route(path, outline, route, labels, snow_from=0.6)

def chere(path):
    outline = [(0, 1.2), (1.5, 2.0), (3.2, 4.2), (4.8, 6.8), (5.2, 7.1), (6.0, 6.2), (7.6, 4.0), (9.0, 2.4), (10, 1.8)]
    route = [(5.6, 1.6), (5.55, 2.2), (5.4, 3.0), (5.35, 3.8), (5.25, 4.6), (5.2, 5.4), (5.3, 6.15)]
    labels = [(5.6, 1.6, "pakraštinis plyšys ~3560 m", "left"), (5.4, 3.0, "WI3", "left"),
              (5.35, 3.8, "WI4: siauriausia vieta", "left"), (5.2, 5.4, "WI3+", "left"),
              (5.3, 6.15, "išėjimas ~3790 m", "left"), (5.2, 7.1, "Triangle du Tacul 3970 m", "right")]
    fig_path = path
    peak_with_route(fig_path, outline, route, labels, descent=[(5.15, 6.1), (5.05, 4.6), (5.15, 3.0), (5.45, 1.6)],
                    snow_from=0.2)

def lenin(path):
    """Camps on the route as an altitude profile."""
    pts = [("Bazinė stovykla\nAchik-Tash", 0, 3600), ("Putešestvennikų\nperėja", 6, 4130), ("C1", 11, 4400),
           ("C2", 20, 5300), ("C3", 25, 6100), ("Lenino viršūnė", 33, 7134)]
    fig, ax = plt.subplots(figsize=(8, 4.6))
    xs = np.linspace(0, 33, 300)
    px, pz = [p[1] for p in pts], [p[2] for p in pts]
    z = np.interp(xs, px, pz)
    z[(xs > 25) & (xs < 26.5)] -= 60 * np.sin((xs[(xs > 25) & (xs < 26.5)] - 25) / 1.5 * np.pi)   # down to the saddle
    ax.fill_between(xs, 3000, z, color="#e9edf2"); ax.plot(xs, z, color=RED, lw=2.2)
    for name, x, a in pts:
        ax.plot([x], [a], "o", color=INK, ms=5)
        ax.text(x, a + 140, f"{name}\n{a} m", ha="center", va="bottom", fontsize=9)
    ax.set_ylim(3000, 7900); ax.set_xlim(-2, 35)
    ax.set_ylabel("Aukštis, m"); ax.set_xlabel("Atstumas nuo bazinės stovyklos, km")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(axis="y", color="#dddddd", lw=0.6)
    fig.tight_layout(); _save(fig, path)
