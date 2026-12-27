"""Draws the name and the six figures of the profile page.

Every figure shows something real: measured data from data/ (sources in data/SOURCES.md)
or a result that can be recomputed with the repository it stands for.

    pip install numpy==2.5.3 contourpy==1.4.0 fonttools==4.67.0 brotli==1.2.1
    npm pack @fontsource/eczar@6.0.0 && tar xzf fontsource-eczar-6.0.0.tgz
    python tools/draw.py package/files

Letters are written as outlines, so the page needs no font. Same input, same files.
"""

import csv
import json
import math
import sys
from pathlib import Path

import numpy as np
from contourpy import contour_generator
from fontTools.misc.transform import Transform
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
INK = "#2B1240"
DEEP = "#452362"
# from the poorest to the best plot
RAMP = ["#A48CCB", "#D993B8", "#F6A48D", "#F9C770", "#FAF0A0"]


# ---- colour ----------------------------------------------------------------------------
def _oklab(h):
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    m = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]])
    n = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]])
    return n @ np.cbrt(m @ c)


def _hex(lab):
    n = np.array([[1, .3963377774, .2158037573], [1, -.1055613458, -.0638541728], [1, -.0894841775, -1.2914855480]])
    m = np.array([[4.0767416621, -3.3077115913, .2309699292], [-1.2684380046, 2.6097574011, -.3413193965], [-.0041960863, -.7034186147, 1.7076147010]])
    c = np.clip(m @ (n @ lab) ** 3, 0, 1)
    c = np.where(c <= 0.0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(float(x) * 255):02X}" for x in c)


def ramp(t):
    """Colour for t between 0 (poor) and 1 (good), even steps to the eye."""
    k = min(max(t, 0), 1) * (len(RAMP) - 1)
    i = min(int(k), len(RAMP) - 2)
    return _hex(_oklab(RAMP[i]) * (1 - k + i) + _oklab(RAMP[i + 1]) * (k - i))


# ---- letters ---------------------------------------------------------------------------
class Face:
    def __init__(self, path):
        self.font = TTFont(path)
        self.cmap, self.glyphs = self.font.getBestCmap(), self.font.getGlyphSet()
        self.em = self.font["head"].unitsPerEm

    def width(self, text, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in text) * size / self.em

    def path(self, text, x, y, size, anchor="start"):
        x -= self.width(text, size) * {"start": 0, "middle": 0.5, "end": 1}[anchor]
        s, out = size / self.em, []
        for c in text:
            g = self.glyphs[self.cmap[ord(c)]]
            pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            g.draw(TransformPen(pen, Transform(s, 0, 0, -s, x, y)))
            out.append(pen.getCommands())
            x += g.width * s
        return "".join(out)


# ---- the name on the wheat map ---------------------------------------------------------
def smooth(z, nx, ny, sd=1.05):
    """Weighted mean of the plots around a point; weights fall off as a normal curve (sd in plots)."""
    rows, cols = z.shape
    gx, gy = np.linspace(0, cols, nx), np.linspace(0, rows, ny)
    wx = np.exp(-(((gx[:, None] - np.arange(cols) - 0.5) / sd) ** 2) / 2)
    wy = np.exp(-(((gy[:, None] - np.arange(rows) - 0.5) / sd) ** 2) / 2)
    return (wy @ z @ wx.T) / (wy.sum(1)[:, None] * wx.sum(1)[None])


def area(polygons, sx, sy):
    d = ""
    for points, codes in polygons:
        cuts = [i for i, c in enumerate(codes) if c == 1] + [len(points)]
        for a, b in zip(cuts, cuts[1:]):
            p = points[a:b - 1]
            if len(p) > 5:
                d += "M" + "L".join(f"{x * sx:.0f} {y * sy:.0f}" for x, y in p) + "Z"
    return d


def name(face, lines, w, h, file, leading=0.86, side=56, bands=11):
    z = smooth(np.loadtxt(ROOT / "data/wheat-1910.csv", delimiter=","), 251, 201)
    k = 10  # tenths, so that whole numbers are fine enough
    xs, ys = np.linspace(0, w, z.shape[1]), np.linspace(0, h, z.shape[0])
    cut = np.linspace(z.min(), z.max() + 1e-9, bands + 1)
    gen = contour_generator(xs, ys, z, fill_type="OuterCode")
    out = [f'<rect width="{w * k}" height="{h * k}" fill="{ramp(0)}"/>']
    for i in range(1, bands):
        polys = list(zip(*gen.filled(cut[i], np.inf)))
        out.append(f'<path fill="{ramp(i / (bands - 1))}" stroke="{INK}" stroke-opacity=".38" stroke-width="9" d="{area(polys, k, k)}"/>')
    size = (w - 2 * side) / max(face.width(t, 1) for t in lines)
    cap = 0.64 * size
    y = (h - cap - leading * size * (len(lines) - 1)) / 2 + cap
    letters = "".join(face.path(t, w / 2, y + i * leading * size, size, "middle") for i, t in enumerate(lines))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{" ".join(lines)}">'
           f'<g transform="scale({1 / k})" fill-rule="evenodd" stroke-linejoin="round">{"".join(out)}</g>'
           f'<path fill="{INK}" d="{letters}"/></svg>\n')
    (ROOT / "assets" / file).write_text(svg)


# ---- the six figures -------------------------------------------------------------------
W, H = 820, 540


class Sheet:
    def __init__(self, faces, ground, ink):
        self.bold, self.text = faces
        self.ground, self.ink, self.parts = ground, ink, []

    def add(self, s):
        self.parts.append(s)

    def path(self, d, fill="none", stroke=None, width=4, opacity=1, cap="round"):
        line = f' stroke="{stroke}" stroke-width="{width}" stroke-linecap="{cap}" stroke-linejoin="round"' if stroke else ""
        self.add(f'<path d="{d}" fill="{fill}"{line}' + (f' opacity="{opacity}"' if opacity < 1 else "") + "/>")

    def dots(self, points, r, colour):
        d = "".join(f"M{x:.1f} {y:.1f}h0" for x, y in points)
        self.path(d, stroke=colour, width=f"{2 * r:g}")

    def ring(self, x, y, r, width, colour, fill="none"):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:g}" fill="{fill}" stroke="{colour}" stroke-width="{width:g}"/>')

    def write(self, text, x, y, size, colour=None, anchor="start", bold=False):
        face = self.bold if bold else self.text
        w = face.width(text, size)
        left = x - w * {"start": 0, "middle": 0.5, "end": 1}[anchor]
        assert left > 12 and left + w < W - 12, (text, round(left), round(left + w))
        self.path(face.path(text, x, y, size, anchor), fill=colour or self.ink)

    def heading(self, title, line):
        self.write(title, 40, 74, 58, bold=True)
        self.write(line, 40, 122, 34)

    def save(self, file, label):
        (ROOT / "assets" / file).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">'
            f'<rect width="{W}" height="{H}" fill="{self.ground}"/>{"".join(self.parts)}</svg>\n')


def curve(xs, ys):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in zip(xs, ys))


def game(faces):
    """A field of the game: the left half as you sow it, the right half after the harvest."""
    s = Sheet(faces, INK, "#FFFFFF")
    s.heading("Field Season", "A game: sow on soil you cannot see")
    d = json.loads((ROOT / "data/game-field.json").read_text())
    soil, variety = np.array(d["soil"]), d["variety"]
    t = (soil - soil.min()) / np.ptp(soil)
    a, gap = 86, 7
    for r in range(4):
        for c in range(8):
            x, y = 40 + c * (a + gap), 156 + r * (a + gap)
            known = c >= 4
            s.add(f'<rect x="{x}" y="{y}" width="{a}" height="{a}" fill="{ramp(t[r, c]) if known else DEEP}"/>')
            s.write("ABCD"[variety[r][c]], x + a / 2, y + 61, 54, INK if known else "#CDB9E4", "middle", bold=True)
    s.save("field-season.svg", "Field Season")


def tea(faces):
    """All 70 ways to choose four of eight cups. Only one is right."""
    s = Sheet(faces, RAMP[4], INK)
    s.heading("Old trials, replayed", "The tea test: one right answer in 70")
    ways = [w for w in range(256) if bin(w).count("1") == 4]
    right = ways.index(0b10010110)
    for i, w in enumerate(ways):
        x, y = 47 + (i % 10) * 75.6, 166 + (i // 10) * 52
        if i == right:
            s.add(f'<rect x="{x - 13:.1f}" y="{y - 13}" width="71" height="43" fill="{INK}"/>')
        ink = RAMP[4] if i == right else INK
        cups = [(x + (j % 4) * 15, y + (j // 4) * 17) for j in range(8)]
        s.dots([p for j, p in enumerate(cups) if w >> j & 1], 6.6, ink)
        for j, (cx, cy) in enumerate(cups):
            if not w >> j & 1:
                s.ring(cx, cy, 5.4, 2, ink)
    s.save("old-trials.svg", "Old trials, replayed")


def flights(faces):
    """Canopy cover of six genotypes and the five flight days of SpatioTemporal, example 2A."""
    s = Sheet(faces, RAMP[3], INK)
    s.heading("Trials in space and time", "Five flights that suit six varieties")
    X = lambda t: 40 + (t - 15) / 135 * 740
    Y = lambda c: 470 - c / 0.95 * 300
    t = np.linspace(15, 150, 90)
    days = np.array([40, 60, 70, 90, 140])
    cover = lambda u, t0: 0.95 / (1 + np.exp(-0.08 * (u - t0)))
    for d in days:
        s.path(f"M{X(d):.1f} 150V470", stroke=INK, width=3, cap="butt")
        s.write(str(d), X(d), 514, 34, anchor="middle")
    s.write("day", 40, 514, 34)
    for i, t0 in enumerate(np.linspace(50, 75, 6)):
        s.path(curve(X(t), Y(cover(t, t0))), stroke=_hex(_oklab("#7B3FA0") * (1 - i / 5) + _oklab("#D8506B") * i / 5), width=5)
        s.dots(zip(X(days), Y(cover(days, t0))), 8, INK)
    s.save("space-and-time.svg", "Trials in space and time")


def splines(faces):
    """Seven cubic B-splines, each times its weight, and their sum."""
    s = Sheet(faces, RAMP[1], INK)
    s.heading("Splines", "Small humps add up to a smooth curve")
    weights = [0.35, 1.15, 0.85, 0.3, 0.75, 1.5, 1.05, 0.55, 0.8]
    n = len(weights)

    def hump(u):  # cubic B-spline on [-2, 2]
        u = np.abs(u)
        return np.where(u < 1, 2 / 3 - u ** 2 + u ** 3 / 2, np.where(u < 2, (2 - u) ** 3 / 6, 0))

    u = np.linspace(1, n - 2, 141)
    X = lambda v: (v - 1) / (n - 3) * W
    Y = lambda v: 506 - v * 262
    total = 0
    for i, w in enumerate(weights):
        b = w * hump(u - i)
        total = total + b
        on = b > 1e-6
        s.path(curve(X(u[on]), Y(b[on])) + f"L{X(u[on][-1]):.1f} {Y(0):.0f}L{X(u[on][0]):.1f} {Y(0):.0f}Z",
               fill=[RAMP[4], RAMP[3], RAMP[0]][i % 3], stroke=INK, width=2.5, opacity=0.82)
    s.path(curve(X(u), Y(total)), stroke=INK, width=11)
    s.save("splines.svg", "Splines")


def biplot(faces):
    """AMMI biplot of ten barleys at six Minnesota sites in 1931 and 1932."""
    s = Sheet(faces, INK, "#FFFFFF")
    s.heading("agristat for R", "See which barley suits which place")
    rows = list(csv.reader((ROOT / "data/barley-1931.csv").open()))
    places, sorts = rows[0][1:], [r[0] for r in rows[1:]]
    y = np.array([[float(v) for v in r[1:]] for r in rows[1:]])
    inter = y - y.mean(1, keepdims=True) - y.mean(0) + y.mean()
    u, d, v = np.linalg.svd(inter, full_matrices=False)
    if u[sorts.index("Peatland"), 0] < 0:
        u[:, 0], v[0] = -u[:, 0], -v[0]
    if v[1, places.index("University Farm 1931")] < 0:
        u[:, 1], v[1] = -u[:, 1], -v[1]
    G, E = u[:, :2] * np.sqrt(d[:2]), v[:2].T * np.sqrt(d[:2])
    P = lambda p: (410 + p[0] * 112, 352 - p[1] * 54)
    s.path("M20 352H800M410 146V524", stroke=RAMP[0], width=2, opacity=0.6, cap="butt")
    for p in E:
        x, yy = P(p)
        s.path(f"M410 352L{x:.1f} {yy:.1f}", stroke=RAMP[3], width=4)
    s.dots([P(p) for p in E], 9, RAMP[3])
    s.dots([P(p) for p in G], 12, RAMP[1])
    at = {k: P(p) for k, p in list(zip(sorts, G)) + list(zip(places, E))}
    for key, text, dx, dy, a in (("Trebi", "Trebi", 0, 46, "middle"), ("Peatland", "Peatland", 0, 46, "middle"),
                                 ("Waseca 1931", "Waseca", 0, -24, "middle"), ("Grand Rapids 1931", "Grand Rapids", -52, -24, "start")):
        x, yy = at[key]
        s.write(text, x + dx, yy + dy, 34, RAMP[3] if key in places else RAMP[1], a)
    s.save("agristat.svg", "agristat for R")


def seeds(faces):
    """480 seeds shared out for the comparisons of Max-min-Design, graph (b)."""
    s = Sheet(faces, RAMP[2], INK)
    s.heading("Max-min design", "480 seeds: 90% power instead of 76%")
    where = {0: (322, 350), 2: (574, 258), 3: (110, 238), 4: (116, 448), 1: (724, 422)}
    share = {0: 180, 1: 60, 2: 120, 3: 60, 4: 60}
    for a, b in ((0, 2), (0, 3), (0, 4), (1, 2)):
        (x1, y1), (x2, y2) = where[a], where[b]
        s.path(f"M{x1} {y1}L{x2} {y2}", stroke=INK, width=5)
    for k, (x, y) in where.items():
        n = share[k]
        r = 9.0 * math.sqrt(n) + 6
        s.add(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{RAMP[2]}"/>')
        s.dots([(x + 9.0 * math.sqrt(i + 0.5) * math.cos(i * 2.399963), y + 9.0 * math.sqrt(i + 0.5) * math.sin(i * 2.399963)) for i in range(n)], 5.6, INK)
    s.save("max-min-design.svg", "Max-min design")


def main(folder):
    bold, text = (Face(Path(folder) / f"eczar-latin-{w}-normal.woff2") for w in (800, 500))
    (ROOT / "assets").mkdir(exist_ok=True)
    name(bold, ["Lunganlung P. G."], 1240, 440, "name.svg")
    name(bold, ["Lunganlung", "P. G."], 640, 540, "name-phone.svg", leading=1.04, side=36)
    for figure in (game, tea, flights, splines, seeds, biplot):
        figure((bold, text))


if __name__ == "__main__":
    main(sys.argv[1])
