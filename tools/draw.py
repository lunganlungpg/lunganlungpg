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
    "light": dict(ink="#1F2328", soft="#59636E", line="#D1D9E0", green="#1A7F4B", straw="#D9A514",
                  poor="#F6E3A1", rich="#6DB680", letter="#14261A", ring="#14261A"),
    "dark": dict(ink="#F0F6FC", soft="#9198A1", line="#3D444D", green="#4CC27F", straw="#E3B73B",
                 poor="#57470F", rich="#2B8551", letter="#FBF7E6", ring="#FBF7E6"),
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


def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {n(h)}" width="{w}" height="{n(h)}" '
            f'font-family="{SANS}">' + (f"<style>{style}</style>" if style else "") + "".join(body) + "</svg>\n")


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


def hero(c, w, font):
    phone = w < 500
    y = soil()
    layouts, swaps = search(y)
    name, rise = outline(font, "Lunganlung P. G.", w if phone else 560)
    top = rise + (38 if phone else 46)
    pw, ph, gap = (w + 2) / COLS if phone else 48, 28 if phone else 36, 2
    body = [f'<path transform="translate(0 {n(rise)})" fill="{c["ink"]}" d="{name}"/>']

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
        left, right, y0, dy = 610, w, top + 50, 28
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
    return svg(w, h, body, "".join(css) + "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")


def dates(c, w):
    """Five flights on the days found in SpatioTemporal example 2A, over growth curves."""
    phone = w < 500
    x0, x1, top, base = 6, w - 6, 26, 156 if phone else 176
    X = lambda d: x0 + (x1 - x0) * d / 150
    body = [f'<path d="M0 {base}H{w}" stroke="{c["line"]}" stroke-width="1.5"/>']
    for mid, rate, top_share in [(58, 11, 1), (66, 12, .84), (75, 14, .7)]:
        d = np.linspace(0, 150, 61)
        g = top_share / (1 + np.exp(-(d - mid) / rate))
        body.append('<path fill="none" stroke-width="2.5" stroke-linecap="round" stroke="%s" d="M%s"/>' % (
            c["green"], "L".join(f"{n(X(a))} {n(base - (base - top - 12) * b)}" for a, b in zip(d, g))))
    for day in range(20, 101, 20):
        body.append(f'<path d="M{n(X(day))} {base - 5}V{base + 5}" stroke="{c["soft"]}" stroke-width="1.5"/>')
    for day in (40, 60, 70, 90, 140):
        body.append(f'<path d="M{n(X(day))} {top}V{base}" stroke="{c["straw"]}" stroke-width="2"/>')
        body.append(f'<circle cx="{n(X(day))}" cy="{top}" r="4.5" fill="{c["straw"]}"/>')
        body.append(text(X(day), top - 11, day, 13, c["ink"], "middle", 600))
    body.append(text(0, base + 22, "day 0", 13, c["soft"]))
    body.append(text(w, base + 22, "day 150", 13, c["soft"], "end"))
    return svg(w, base + 28, body)


SEEDS = [("Untreated control", 3), ("Hydro-priming", 1), ("Bio-priming", 2), ("Fungicide dressing", 1), ("Integrated", 1)]


def seeds(c, w):
    """480 seeds shared equally and by the max-min rule: in proportion to the comparisons."""
    phone = w < 500
    label, row = (0, 44) if phone else (170, 30)
    unit = (w - label - 44) / 180
    body = []
    for k, (name, degree) in enumerate(SEEDS):
        y = k * row + (18 if phone else 4)
        count = 480 * degree // sum(d for _, d in SEEDS)
        body.append(text(0, y - 5 if phone else y + 15, name, 13 if phone else 14, c["ink"]))
        body.append(f'<rect x="{label}" y="{y}" width="{n(count * unit)}" height="18" rx="2" fill="{c["green"]}"/>')
        body.append(text(label + count * unit + 8, y + 14, count, 14, c["ink"], weight=600))
    end = len(SEEDS) * row
    x = label + 96 * unit
    body.append(f'<path d="M{n(x)} 0V{end}" stroke="{c["straw"]}" stroke-width="2"/>')
    body.append(text(x, end + 16, "equal shares, 96 each", 13, c["soft"], "middle"))
    return svg(w, end + 22, body)


def main(font):
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    for theme, c in THEMES.items():
        for size, w in (("", 846), ("-phone", 360)):
            (out / f"field{size}-{theme}.svg").write_text(hero(c, w, font))
            (out / f"dates{size}-{theme}.svg").write_text(dates(c, w))
            (out / f"seeds{size}-{theme}.svg").write_text(seeds(c, w))
    y = soil()
    layouts, swaps = search(y)
    print("plots", y.min().round(2), "to", y.max().round(2), "swaps", len(swaps))
    print(advantage(layouts[0], y).round(2), "->", advantage(layouts[-1], y).round(2))


if __name__ == "__main__":
    main(sys.argv[1])
