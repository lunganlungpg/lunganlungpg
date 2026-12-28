"""Draws the figures of the profile page: light and dark, desktop and phone.

    pip install numpy fonttools brotli
    npm pack @fontsource/young-serif@6.0.1 && tar xzf fontsource-young-serif-6.0.1.tgz
    python tools/draw.py package/files/young-serif-latin-400-normal.woff2

The name is written as outlines, so the page needs no font. Same input, same files.
Sources of the numbers: data/SOURCES.md
"""

import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    # day
    "light": dict(ink="#17352F", soft="#4C6B62", panel=("#E3F1EE", "#F7F3D6"), line="#17352F",
                  green="#2F8F5B", leaf="#4FA765", straw="#E0A21B", ear="#D8941A",
                  poor="#F5DC86", rich="#63B178", letter="#14261A", ring="#14261A",
                  sky=("#5DB3C9", "#A9D9D3", "#FBE7A8"), title="#0E3038", sun="#FFF6D0",
                  hills=("#8FC3BC", "#5FA596", "#3C8571"), soil="#8A6A35", path="#E9D79A",
                  crop=("#D9AE3C", "#4E9E55"), blade=("#B98318", "#2C7A40")),
    # night
    "dark": dict(ink="#EAF3E6", soft="#9DB8B4", panel=("#101E33", "#17363B"), line="#EAF3E6",
                 green="#58C48A", leaf="#4FB07A", straw="#F0BE4A", ear="#F0BE4A",
                 poor="#6B5A1C", rich="#2B8A5C", letter="#FBF7E6", ring="#FBF7E6",
                 sky=("#0B1430", "#1B2F57", "#3F6373"), title="#FDF3CF", sun="#FDF3CF",
                 hills=("#27475C", "#1C3A4A", "#132C38"), soil="#1B1A1E", path="#39492F",
                 crop=("#8C7428", "#24664A"), blade=("#D2AC48", "#4FA672")),
}
VARIETIES = "ABCD"
ROWS, COLS = 5, 12


# ---- the field ---------------------------------------------------------------------------
def soil():
    """Yield of 60 plots, each the mean of 4 x 2 neighbouring plots of the 1910 wheat field."""
    wheat = np.array([[float(v) for v in r] for r in csv.reader((ROOT / "data/wheat-1910.csv").open())])
    return wheat[:, :2 * COLS].reshape(ROWS, 4, COLS, 2).mean(axis=(1, 3)).ravel()


def advantage(layout, y):
    """How much better or worse than the field the soil under each variety is, in percent."""
    return np.array([y[layout == v].mean() / y.mean() - 1 for v in range(4)]) * 100


def spread(layout, y):
    return float((advantage(layout, y) ** 2).sum())


def search(y, draws=1001):
    """Start from the typical random layout (median spread of 1001), then make the best swap
    until every variety is within a tenth of a percent of the field."""
    rng = np.random.default_rng(1910)
    pool = [rng.permutation(np.repeat(np.arange(4), len(y) // 4)) for _ in range(draws)]
    pool.sort(key=lambda l: spread(l, y))
    layouts, swaps = [pool[draws // 2]], []
    while np.abs(advantage(layouts[-1], y)).max() > 0.1:
        best = None
        for i in range(len(y)):
            for j in range(i):
                if layouts[-1][i] != layouts[-1][j]:
                    new = layouts[-1].copy()
                    new[[i, j]] = new[[j, i]]
                    s = spread(new, y)
                    if best is None or s < best[0]:
                        best = (s, new, (i, j))
        if best[0] >= spread(layouts[-1], y):
            break
        layouts.append(best[1])
        swaps.append(best[2])
    return layouts, swaps


# ---- drawing -----------------------------------------------------------------------------
def mix(a, b, t):
    pair = [(int(a[i:i + 2], 16), int(b[i:i + 2], 16)) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(p + (q - p) * t):02X}" for p, q in pair)


def n(x):
    return f"{x:.2f}".rstrip("0").rstrip(".").replace("-0", "0") if abs(x) < 0.005 else f"{x:.2f}".rstrip("0").rstrip(".")


def text(x, y, s, size, fill, anchor="start", weight=400, extra=""):
    return (f'<text x="{n(x)}" y="{n(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{extra}>{s}</text>')


STILL = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


def panel(c, w, h, body, style="", pad=20):
    """A figure on a softly lit, rounded ground."""
    a, b = c["panel"]
    ground = (f'<defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/>'
              f'</linearGradient></defs><rect width="{w}" height="{n(h + 2 * pad)}" rx="16" fill="url(#g)"/>')
    return svg(w, h + 2 * pad, [ground, f'<g transform="translate({pad} {pad})">', *body, "</g>"], style)


def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {n(h)}" width="{w}" height="{n(h)}" '
            f'font-family="{SANS}">' + (f"<style>{style}{STILL}</style>" if style else "") + "".join(body) + "</svg>\n")


def outline(font_path, words, width):
    """The words as one path, scaled to the given width. Returns path, height above the baseline."""
    from fontTools.misc.transform import Transform
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont

    font = TTFont(font_path)
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()

    def write(pen, k=1.0, left=0.0):
        x = 0
        for ch in words:
            g = glyphs[cmap[ord(ch)]]
            g.draw(TransformPen(pen, Transform(k, 0, 0, -k, k * x - left, 0)))
            x += g.width
        return pen

    x0, y0, x1, _ = write(BoundsPen(glyphs)).bounds
    k = width / (x1 - x0)
    return write(SVGPathPen(glyphs, ntos=lambda v: n(v)), k, x0 * k).getCommands(), -y0 * k


def layout(c, width):
    phone = width < 500
    w = width - 40
    y = soil()
    layouts, swaps = search(y)
    top = 0
    pw, ph, gap = (w + 2) / COLS if phone else 45, 28 if phone else 36, 2
    body = []

    lead, step = 1.6, 1.3
    total = lead + step * len(swaps)
    pct = lambda s: f"{100 * s / total:.2f}%"
    css, ease = [], "cubic-bezier(.6,0,.3,1)"

    def at(plot):
        return (plot % COLS) * pw + (pw - gap) / 2, top + (plot // COLS) * ph + (ph - gap) / 2

    for p, v in enumerate(y):
        cx, cy = at(p)
        t = (v - y.min()) / (y.max() - y.min())
        body.append(f'<rect x="{n(cx - (pw - gap) / 2)}" y="{n(cy - (ph - gap) / 2)}" width="{n(pw - gap)}" '
                    f'height="{ph - gap}" rx="3" fill="{mix(c["poor"], c["rich"], t)}"/>')
    # a ring on the two plots of each swap; hidden in the still picture
    for k, pair in enumerate(swaps):
        a, b = lead + step * k - 0.35, lead + step * k + 0.85
        css.append(f"@keyframes r{k}{{0%,{pct(a)}{{opacity:0}}{pct(a + .15)},{pct(b)}{{opacity:1}}{pct(b + .15)},100%{{opacity:0}}}}"
                   f".r{k}{{animation:r{k} {total:.1f}s both}}")
        for p in pair:
            cx, cy = at(p)
            body.append(f'<rect class="r{k}" opacity="0" x="{n(cx - (pw - gap) / 2 + 1)}" y="{n(cy - (ph - gap) / 2 + 1)}" '
                        f'width="{n(pw - gap - 2)}" height="{ph - gap - 2}" rx="2.5" fill="none" stroke="{c["ring"]}" stroke-width="2"/>')
    # follow every letter from its first plot to its last
    home = list(range(len(y)))
    paths = [[p] for p in home]
    for i, j in swaps:
        home[i], home[j] = home[j], home[i]
        for p, letter in enumerate(home):
            paths[letter].append(p)
    for k, path in enumerate(paths):
        cx, cy = at(path[-1])
        cls = ""
        if len(set(path)) > 1:
            cls = f' class="m{k}"'
            frames = []
            for s, p in enumerate(path):
                x, yy = at(p)
                begin = 0 if s == 0 else lead + step * (s - 1) + 0.7
                end = total if s == len(path) - 1 else lead + step * s
                frames.append(f"{pct(begin)},{pct(end)}{{transform:translate({n(x - cx)}px,{n(yy - cy)}px)}}")
            css.append(f"@keyframes m{k}{{{''.join(frames)}}}.m{k}{{animation:m{k} {total:.1f}s {ease} both}}")
        size = 13 if phone else 15
        body.append(text(cx, cy + size * .36, VARIETIES[layouts[0][k]], size, c["letter"], "middle", 600, cls))

    # soil under each variety, before (outline) and after (solid)
    adv = np.array([advantage(l, y) for l in layouts])
    if phone:
        left, right, y0, dy = 0, w, top + ROWS * ph + 52, 26
        body.append(text(0, y0 - 26, "Soil under each variety in the first random draw", 13, c["soft"]))
    else:
        left, right, y0, dy = 572, w, top + 50, 28
        body.append(text(left, top + 13, "Soil under each variety", 14, c["soft"]))
        body.append(text(left, top + 32, "in the first random draw", 14, c["soft"]))
    axis = (left + 24 + right) / 2
    unit = (right - left - 24 - 100) / 2 / np.abs(adv).max()
    for v in range(4):
        yy = y0 + v * dy
        first, last = adv[0, v], adv[-1, v]
        body.append(text(left, yy + 13, VARIETIES[v], 15, c["ink"], weight=600))
        body.append(f'<rect x="{n(axis + min(0, first * unit))}" y="{yy}" width="{n(abs(first) * unit)}" height="16" '
                    f'fill="none" stroke="{c["soft"]}" stroke-dasharray="3 3"/>')
        side = 1 if first > 0 else -1
        label = f"{'+' if first > 0 else '−'}{abs(first):.1f}%"
        body.append(text(axis + first * unit + side * 6, yy + 13, label, 13, c["soft"], "start" if side > 0 else "end"))
        frames = []
        for s in range(len(layouts)):
            begin = 0 if s == 0 else lead + step * (s - 1) + 0.7
            end = total if s == len(layouts) - 1 else lead + step * s
            frames.append(f"{pct(begin)},{pct(end)}{{transform:scaleX({adv[s, v] / first:.4f})}}")
        css.append(f"@keyframes b{v}{{{''.join(frames)}}}.b{v}{{animation:b{v} {total:.1f}s {ease} both}}")
        body.append(f'<g transform="translate({n(axis)} {yy})"><g transform="scale({side} 1)">'
                    f'<rect class="b{v}" width="{n(abs(first) * unit)}" height="16" fill="{c["green"]}" '
                    f'transform="scale({last / first:.4f} 1)"/></g></g>')
    foot = y0 + 4 * dy - (dy - 16)
    body.append(f'<path d="M{n(axis)} {n(y0 - 7)}V{n(foot + 7)}" stroke="{c["ink"]}" stroke-width="1.5"/>')
    css.append(f"@keyframes z{{0%,{pct(total - .4)}{{opacity:0}}100%{{opacity:1}}}}.z{{animation:z {total:.1f}s both}}")
    done = f"After {('no', 'one', 'two', 'three', 'four', 'five')[len(swaps)]} swaps: all within 0.1%"
    body.append(text(left, foot + 28, done, 13 if phone else 14, c["green"], weight=600, extra=' class="z"'))
    h = max(foot + 34, top + ROWS * ph)
    return panel(c, width, h, body, "".join(css))


def lerp(a, b, t):
    return a + (b - a) * t


# ---- the banner --------------------------------------------------------------------------
def banner(c, w, font, night):
    """The 1910 field in perspective. Colour and height of the crop follow the yield of each plot."""
    phone = w < 500
    h, horizon = (440, 214) if phone else (440, 220)
    rng = np.random.default_rng(1910)
    a, m, b = c["sky"]
    body = [f'<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="18"/></clipPath>'
            f'<linearGradient id="s" x2="0" y2="1"><stop stop-color="{a}"/><stop offset=".6" stop-color="{m}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
            f'<radialGradient id="h"><stop stop-color="{c["sun"]}" stop-opacity="{.4 if night else .75}"/><stop offset=".45" stop-color="{c["sun"]}" stop-opacity="{.1 if night else .3}"/><stop offset="1" stop-color="{c["sun"]}" stop-opacity="0"/></radialGradient></defs>'
            f'<g clip-path="url(#c)"><rect width="{w}" height="{horizon + 20}" fill="url(#s)"/>']
    css = []
    sx, sy = (w * .8, 150) if phone else (w * .83, 104)
    if night:
        for k in range(46 if phone else 90):
            x, y, r = rng.uniform(0, w), rng.uniform(4, horizon - 50), rng.choice([.7, .9, 1.3])
            if x < (w if phone else 580) and 36 < y < 150:
                continue  # keep the name clear
            body.append(f'<circle class="t{k % 3}" cx="{n(x)}" cy="{n(y)}" r="{r}" fill="{c["sun"]}" opacity=".8"/>')
        css.append("@keyframes t{50%{opacity:.25}}.t0{animation:t 5s infinite}.t1{animation:t 7s 2s infinite}")
    body.append(f'<circle cx="{n(sx)}" cy="{sy}" r="{90 if phone else 130}" fill="url(#h)"/>')
    body.append(f'<circle cx="{n(sx)}" cy="{sy}" r="{24 if phone else 32}" fill="{c["sun"]}"/>')
    for k, colour in enumerate(c["hills"]):
        x = np.linspace(0, w, 60)
        z = x / 846 * 2 * np.pi
        y = horizon - (46 - 15 * k) - (24 - 6 * k) * (np.sin(z * (1.3 + .5 * k) + 2.1 * k + .6) * .6 + np.sin(z * (2.9 + k) + k) * .4)
        body.append(f'<path fill="{colour}" d="M0 {h}L' + "L".join(f"{n(p)} {n(q)}" for p, q in zip(x, y)) + f'L{w} {h}Z"/>')
    body.append(f'<rect y="{horizon}" width="{w}" height="{h - horizon}" fill="{c["path"]}"/>')

    # ground (u across, v from 0 near to 1 far) to picture
    near, far, reach = (1.5, .62, 3.2) if phone else (1.32, .72, 3.0)

    def spot(u, v):
        d = 1 + (reach - 1) * v
        s = 1 / d
        y = horizon + 8 + (h + 26 - horizon - 8) * (s - 1 / reach) / (1 - 1 / reach)
        return w / 2 + (u - .5) * w * near * lerp(far / near, 1, (s - 1 / reach) / (1 - 1 / reach)), y, s

    y = soil()
    t = (y - y.min()) / (y.max() - y.min())
    for row in range(ROWS):  # far to near
        v1, v0 = 1 - row / ROWS, 1 - (row + 1) / ROWS
        v0, v1 = v0 + .018, v1 - .018
        blades = []
        for col in range(COLS):
            k = t[row * COLS + col]
            u0, u1 = col / COLS + .005, (col + 1) / COLS - .005
            quad = [spot(u, v)[:2] for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
            body.append(f'<path fill="{mix(c["crop"][0], c["crop"][1], k)}" d="M' + "L".join(f"{n(p)} {n(q)}" for p, q in quad) + 'Z"/>')
            for line in range(5):
                d, count = "", 9
                for i in range(count):
                    # denser lines nearer the front
                    x, q, s = spot(lerp(u0, u1, (i + .5) / count + rng.uniform(-.03, .03)), lerp(v1, v0, (line + .6) / 5))
                    tall = s * lerp(13, 25, k) * rng.uniform(.88, 1.1)
                    d += f"M{x:.1f} {q:.1f}q{s * .6:.1f} {-tall * .6:.1f} {rng.uniform(.5, 3) * s:.1f} {-tall:.1f}"
                blades.append((line, col, f'<path stroke="{mix(c["blade"][0], c["blade"][1], k * (.75 + .25 * (line % 2)))}" stroke-width="{n(max(.8, 2.6 * s))}" d="{d}"/>'))
        blades.sort(key=lambda b: b[:2])
        for line in range(5):
            body.append(f'<g class="w{(row + line) % 3}" fill="none" stroke-linecap="round">' + "".join(b for l, _, b in blades if l == line) + "</g>")
    css.append("@keyframes w{50%{transform:translateX(1.6px)}}" + "".join(
        f".w{k}{{animation:w {4 + k * .7}s {k * .6}s ease-in-out infinite}}" for k in range(3)))
    name, rise = outline(font, "Lunganlung P. G.", w - 48 if phone else 520)
    left, base = (24, 78) if phone else (40, 46 + rise)
    body.append(f'<path transform="translate({left} {n(base)})" fill="{c["title"]}" d="{name}"/>')
    lines = ["Agricultural statistics", "and experimental design"] if phone else ["Agricultural statistics and experimental design"]
    for k, words in enumerate(lines):
        d, _ = outline(font, words, len(words) * (7.6 if phone else 8.6))
        body.append(f'<path transform="translate({left + 1} {n(base + (30 if phone else 38) + 21 * k)})" fill="{c["title"]}" d="{d}"/>')
    body.append("</g>")
    return svg(w, h, body, "".join(css))


# ---- section figures ---------------------------------------------------------------------
def plant(x, base, tall, ripe, c):
    """A wheat plant: stem, leaves that shrink as it ripens, and an ear."""
    stem = mix(c["leaf"], c["ear"], ripe)
    out = [f'<g transform="translate({n(x)} {n(base)})" stroke="{stem}" fill="{stem}" stroke-linecap="round">']
    for dx, share in ((-9, .84), (9, .9), (0, 1)):
        H = tall * share
        out.append(f'<path fill="none" stroke-width="2.4" d="M{dx * .25:.1f} 0Q{dx * .3:.1f} {-H * .6:.1f} {dx} {-H:.1f}"/>')
        for f, side in ((.28, -1), (.45, 1), (.62, -1)):
            L = (20 + tall * .1) * (1 - .45 * ripe) * min(1, tall / 60)
            px, py = dx * (.25 + .5 * f), -H * f
            out.append(f'<path stroke="none" d="M{px:.1f} {py:.1f}q{side * L * .5:.1f} {-L * .75:.1f} {side * L:.1f} {-L * .3 + ripe * 8:.1f}q{-side * L * .5:.1f} {-L * .1:.1f} {-side * L:.1f} {L * .3 - ripe * 8 + 4:.1f}z"/>')
        if tall > 75:
            ear = c["ear"] if ripe > .4 else mix(c["leaf"], c["ear"], .35)
            for g in range(6):
                for side in (-1, 1):
                    out.append(f'<ellipse stroke="none" fill="{ear}" cx="{dx + side * 3.1:.1f}" cy="{-H - 1 - g * 5.4:.1f}" rx="2.5" ry="4.4" transform="rotate({side * 24} {dx + side * 3.1:.1f} {-H - 1 - g * 5.4:.1f})"/>')
            for a in (-7, -3, 0, 3, 7):
                out.append(f'<path stroke="{ear}" stroke-width=".9" d="M{dx} {-H - 28:.1f}l{a} -17"/>')
    return "".join(out) + "</g>"


def dates(c, width):
    """One plant drawn on each of the five flight days of SpatioTemporal example 2A."""
    phone = width < 500
    w = width - 40
    base = 196
    X = lambda d: (w - 90) * (d - 40) / 100 + 40
    body = []
    if phone:  # five equal steps, so that the plants do not touch
        X = lambda d: 22 + (w - 44) * (40, 60, 70, 90, 140).index(d) / 4
    for day in (40, 60, 70, 90, 140):
        tall = 128 / (1 + np.exp(-(day - 60) / 11))
        x = X(day)
        body.append(f'<path d="M{n(x)} 6V{n(base - tall - (50 if tall > 75 else 14))}" stroke="{c["soft"]}" stroke-width="1.5" stroke-dasharray="1 5" stroke-linecap="round"/>')
        # a drone
        body.append(f'<g transform="translate({n(x)} 5)" fill="{c["ink"]}"><rect x="-6" y="-3" width="12" height="6" rx="3"/>'
                    '<path d="M-13 -4h26v1.6h-26z"/><path d="M-18 -6.5h11v1.8h-11zM7 -6.5h11v1.8h-11z"/></g>')
        body.append(plant(x, base, max(tall, 20), max(0, min(1, (day - 80) / 50)), c))
        body.append(text(x, base + 24, f"{day}" if phone else f"day {day}", 14, c["ink"], "middle", 600))
    body.insert(0, f'<path d="M0 {base}H{w}" stroke="{c["soft"]}" stroke-width="2" stroke-linecap="round"/>')
    if phone:
        body.append(text(w / 2, base + 46, "days after sowing", 13, c["soft"], "middle"))
    return panel(c, width, base + (50 if phone else 28), body)


SEEDS = [("Control", 3), ("Hydro-priming", 1), ("Bio-priming", 2), ("Fungicide", 1), ("Integrated", 1)]


def seeds(c, width):
    """480 seeds, one dot each, shared in proportion to the comparisons. Every head is a sunflower spiral."""
    phone = width < 500
    w = width - 40
    gap = 5.0 if phone else 5.6
    if phone:
        spots = [(w * .27, 70), (w * .15, 246), (w * .77, 70), (w * .5, 246), (w * .85, 246)]
        h = 330
    else:
        spots = [(w * .115, 74), (w * .335, 74), (w * .545, 74), (w * .745, 74), (w * .91, 74)]
        h = 204
    body = []
    for (name, degree), (x, y) in zip(SEEDS, spots):
        count = 60 * degree
        k = np.arange(count) + .5
        r, angle = gap * np.sqrt(k), k * np.pi * (3 - 5 ** .5)
        dots = "".join(f"M{n(x + a)} {n(y + b)}h0" for a, b in zip(r * np.cos(angle), r * np.sin(angle)))
        body.append(f'<path d="{dots}" stroke="{c["straw"] if degree > 1 else c["green"]}" stroke-width="{gap * 1.25:.1f}" stroke-linecap="round"/>')
        low = (174 if y < 100 else h - 24) if phone else h - 20
        body.append(text(x, low, count, 18, c["ink"], "middle", 600))
        body.append(text(x, low + 18, name, 13, c["soft"], "middle"))
    return panel(c, width, h, body)


def grains(c, width):
    """All 500 yields of 1910, one grain per plot, stacked where they fall."""
    phone = width < 500
    w = width - 40
    wheat = sorted(float(v) for r in csv.reader((ROOT / "data/wheat-1910.csv").open()) for v in r)
    bins = 26 if phone else 44
    lo, hi = 2.6, 5.3
    where = [int((v - lo) / (hi - lo) * bins) for v in wheat]
    most = max(where.count(b) for b in range(bins))
    dy = 4.3 if phone else 6.2
    base = 14 + most * dy
    rx = w / bins * .42
    body = []
    mean = sum(wheat) / len(wheat)
    for b in range(bins):
        x = (b + .5) * w / bins
        shade = mix(c["green"], c["straw"], min(1, abs(lo + (b + .5) * (hi - lo) / bins - mean) / .95))
        body.append(f'<g fill="{shade}">' + "".join(
            f'<ellipse cx="{n(x)}" cy="{n(base - (k + .5) * dy)}" rx="{n(rx)}" ry="{n(dy * .4)}"/>' for k in range(where.count(b))) + "</g>")
    body.append(f'<path d="M0 {n(base + 4)}H{w}" stroke="{c["soft"]}" stroke-width="2" stroke-linecap="round"/>')
    for v in (3, 4, 5):
        body.append(text((v - lo) / (hi - lo) * w, base + 24, f"{v} lb", 14, c["ink"], "middle", 600))
    return panel(c, width, base + 28, body)


# ---- tiles -------------------------------------------------------------------------------
def tile(c, kind):
    """Square pictures for three browser pages; they carry no words."""
    body = []
    if kind == "season":  # half the field still hides its soil
        y = soil().reshape(ROWS, COLS)
        t = (y - y.min()) / (y.max() - y.min())
        for r in range(5):
            for k in range(5):
                known = r + k < 5
                fill = mix(c["poor"], c["rich"], t[r, k + 4]) if known else c["ink"]
                body.append(f'<rect x="{30 + k * 49}" y="{30 + r * 49}" width="44" height="44" rx="7" fill="{fill}" opacity="{1 if known else .16}"/>')
                if known:
                    X, Y = 52 + k * 49, 68 + r * 49
                    body.append(f'<path fill="none" stroke="{c["letter"]}" stroke-width="3" stroke-linecap="round" d="M{X} {Y}v-20m0 9q-10 0 -11 -11m11 5q10 0 11 -11"/>')
    if kind == "wrong":  # a bell curve whose tail is taken for a discovery
        x = np.linspace(-3.2, 3.2, 81)
        X, Y = 150 + x * 40, 226 - 158 * np.exp(-x * x / 2)
        line = lambda keep: "L".join(f"{n(a)} {n(b)}" for a, b, q in zip(X, Y, x) if keep(q))
        body.append(f'<path fill="{c["green"]}" opacity=".9" d="M{n(X[0])} 226L{line(lambda q: True)}L{n(X[-1])} 226Z"/>')
        body.append(f'<path fill="{c["straw"]}" d="M{n(150 + 1.6 * 40)} 226L{line(lambda q: q >= 1.6)}L{n(X[-1])} 226Z"/>')
        body.append(f'<path d="M22 228H278" stroke="{c["ink"]}" stroke-width="4" stroke-linecap="round"/>')
        for k in range(3):
            cx, cy = 208 + k * 28, 110
            pts = [(cx + (11 if i % 2 == 0 else 4.6) * np.sin(i * np.pi / 5), cy - (11 if i % 2 == 0 else 4.6) * np.cos(i * np.pi / 5)) for i in range(10)]
            body.append(f'<path fill="{c["straw"]}" d="M' + "L".join(f"{n(a)} {n(b)}" for a, b in pts) + 'Z"/>')
    if kind == "machine":  # a 5 x 5 Latin square, the design Fisher made famous
        tones = [c["green"], c["straw"], mix(c["green"], c["ink"], .55), mix(c["straw"], c["green"], .5), mix(c["straw"], c["panel"][1], .55)]
        for r in range(5):
            for k in range(5):
                x, y = 30 + k * 49, 30 + r * 49
                f = tones[(k + 2 * r) % 5]
                body.append(f'<path fill="{f}" d="M{x} {y + 44}V{y + 22}a22 22 0 0 1 44 0v22z"/>')
    return panel(c, 300, 300, body, pad=0)


def main(font):
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    for old in out.glob("*.svg"):
        old.unlink()
    for theme, c in THEMES.items():
        for size, w in (("", 846), ("-phone", 360)):
            (out / f"banner{size}-{theme}.svg").write_text(banner(c, w, font, theme == "dark"))
            for draw in (layout, dates, seeds, grains):
                (out / f"{draw.__name__}{size}-{theme}.svg").write_text(draw(c, w))
        for kind in ("season", "wrong", "machine"):
            (out / f"tile-{kind}-{theme}.svg").write_text(tile(c, kind))
    y = soil()
    layouts, swaps = search(y)
    print("plots", y.min().round(2), "to", y.max().round(2), "swaps", len(swaps))
    print(advantage(layouts[0], y).round(2), "->", advantage(layouts[-1], y).round(2))


if __name__ == "__main__":
    main(sys.argv[1])
