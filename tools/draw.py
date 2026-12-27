"""Draws the pictures of the profile page: a sown field in which the crop makes the picture.

Every picture is a field seen from above. Plants stand in drill rows. Where a shape lies,
another variety is sown and flowers in another colour, as in Japanese rice-paddy art.

    pip install pillow==13.0.0.post1 numpy==2.5.3 fonttools==4.67.0 brotli==1.2.1
    npm pack @fontsource/barlow-condensed@6.0.1 && tar xzf fontsource-*.tgz
    python tools/draw.py package/files

Letters are written as outlines, so the page needs no font. Same input, same files.
"""

import io
import json
import math
import sys
from pathlib import Path

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
S = 4  # the shapes are drawn four times as large, then read at the place of each plant

# ground, leaves, flowers
BUD = "#A8CB6A"
CROPS = {
    "mustard": ("#143B2B", "#3E8452", "#FFD21F"),
    "linseed": ("#1B2A66", "#4A66C4", "#DCE6FF"),
    "amaranth": ("#4A1238", "#A33A7C", "#FFB3D1"),
}


# ---- type -------------------------------------------------------------------------------
class Face:
    def __init__(self, folder, weight):
        f = TTFont(next(Path(folder).glob(f"barlow-condensed-latin-{weight}-normal.woff2")))
        f.flavor = None
        self.raw = io.BytesIO()
        f.save(self.raw)
        self.font, self.glyphs, self.cmap = f, f.getGlyphSet(), f.getBestCmap()
        self.upm = f["head"].unitsPerEm

    def pil(self, size):
        self.raw.seek(0)
        return ImageFont.truetype(self.raw, size)

    def width(self, text, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in text) * size / self.upm

    def outline(self, text, x, y, size):
        k, pen = size / self.upm, SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        for c in text:
            g = self.glyphs[self.cmap[ord(c)]]
            g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += g.width * k
        return pen.getCommands()


# ---- sowing -----------------------------------------------------------------------------
def sow(mask, w, h, row, gap, rng, bend=0.0, top=0.0):
    """Positions of the plants: (x, y, flowers?). Rows follow a gentle contour line."""
    plants = []
    a = np.asarray(mask)
    for r in range(int((h + 2 * abs(bend)) / row) + 2):
        y0 = r * row - abs(bend)
        shift = rng.uniform(0, gap)
        for c in range(int(w / gap) + 1):
            x = c * gap + shift + rng.normal(0, gap * 0.07)
            y = y0 + bend * math.sin(math.pi * x / w) + rng.normal(0, row * 0.05)
            if not (2 < x < w - 2 and 2 < y < h - 2):
                continue
            on = a[min(int(y * S), a.shape[0] - 1), min(int(x * S), a.shape[1] - 1)] > 127
            plants.append((x, y + top, on))
    return plants


def leaves(plants, rng, size):
    out = []
    for x, y, on in plants:
        if on:
            continue
        t = rng.normal(0, 0.55)
        dx, dy = size * math.cos(t), size * math.sin(t)
        out.append(f"M{x - dx / 2:.1f} {y - dy / 2:.1f}l{dx:.1f} {dy:.1f}")
    return "".join(out)


def flowers(plants):
    return "".join(f"M{x:.1f} {y:.1f}h0" for x, y, on in plants if on)


# ---- the name ---------------------------------------------------------------------------
def hero(face, lines, w, h, leading, row, gap, seed, name):
    rng = np.random.default_rng(seed)
    size = (w - 76) / max(face.width(t, 1) for t in lines)
    leading *= size
    m = Image.new("L", (w * S, h * S))
    d, f = ImageDraw.Draw(m), face.pil(size * S)
    block = leading * (len(lines) - 1) + size * 0.70
    y = (h - block) / 2 + size * 0.70 - size * 0.05
    for line in lines:
        d.text(((w - face.width(line, size)) / 2 * S, y * S), line, font=f, fill=255, anchor="ls")
        y += leading
    ground, leaf, bloom = CROPS["mustard"]
    plants = sow(m, w, h, row, gap, rng, bend=row * 0.9)
    bands = 14  # buds open from left to right, once; the name can be read from the start
    parts = [[] for _ in range(bands)]
    for p in plants:
        if p[2]:
            parts[min(bands - 1, int(p[0] / w * bands))].append(p)
    wide = row * 0.98
    css = (
        f".b{{fill:none;stroke:{bloom};stroke-width:{wide:.1f};stroke-linecap:round}}"
        "@media (prefers-reduced-motion:no-preference){.b{animation:o .9s cubic-bezier(.2,.8,.3,1.2) backwards}"
        + "".join(f".b:nth-of-type({i + 2}){{animation-delay:{0.6 + i * 0.1:.2f}s}}" for i in range(bands))
        + f"@keyframes o{{from{{stroke-width:{wide * 0.5:.1f};stroke:{BUD}}}}}}}"
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Lunganlung P. G.">'
        f"<style>{css}</style><rect width=\"{w}\" height=\"{h}\" fill=\"{ground}\"/>"
        f'<path fill="none" stroke="{leaf}" stroke-width="{row * 0.3:.1f}" stroke-linecap="round" d="{leaves(plants, rng, gap * 0.72)}"/>'
        + "".join(f'<path class="b" d="{flowers(p)}"/>' for p in parts)
        + "</svg>\n"
    )
    (ROOT / "assets" / name).write_text(svg)


# ---- the shapes -------------------------------------------------------------------------
W, H = 276, 172  # the sown part of a plot


class Pen:
    """A small set of drawing tools in the coordinates of a plot."""

    def __init__(self):
        self.im = Image.new("L", (W * S, H * S))
        self.d = ImageDraw.Draw(self.im)

    def _p(self, pts):
        return [(x * S, y * S) for x, y in pts]

    def line(self, pts, w=13, on=255):
        q = self._p(pts)
        self.d.line(q, fill=on, width=int(w * S), joint="curve")
        for x, y in q:
            r = w * S / 2
            self.d.ellipse((x - r, y - r, x + r, y + r), fill=on)

    def poly(self, pts, on=255):
        self.d.polygon(self._p(pts), fill=on)

    def disc(self, x, y, r, on=255):
        self.d.ellipse([v * S for v in (x - r, y - r, x + r, y + r)], fill=on)

    def ring(self, x, y, r, w=12):
        self.disc(x, y, r)
        self.disc(x, y, r - w, 0)

    def box(self, x0, y0, x1, y1, on=255):
        self.d.rectangle([v * S for v in (x0, y0, x1, y1)], fill=on)

    def arc(self, x, y, r, a, b, w=12):
        self.line([(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t)))
                   for t in np.linspace(a, b, 40)], w)

    def curve(self, f, x0, x1, w=13):
        self.line([(x, f(x)) for x in np.linspace(x0, x1, 80)], w)


def hail(p):
    for x, y, r in ((98, 74, 30), (138, 58, 38), (180, 76, 28)):
        p.disc(x, y, r)
    p.box(96, 74, 182, 103)
    for x, y in ((98, 126), (138, 126), (178, 126), (118, 150), (158, 150)):
        p.disc(x, y, 8)


def magnifier(p):
    p.ring(122, 74, 50, 15)
    p.line([(160, 112), (200, 150)], 20)


def tea(p):
    p.poly([(70, 62), (182, 62), (170, 122), (150, 138), (102, 138), (82, 122)])
    p.ring(188, 90, 26, 12)
    p.box(120, 66, 170, 116)
    p.box(58, 148, 196, 160)
    for x in (100, 126, 152):
        p.curve(lambda y, x=x: x, x, x, 1)
        p.line([(x + 6 * math.sin(t / 5), 50 - t) for t in range(0, 34, 2)], 8)


def plots(p):
    keep = "1011 0110 1101".split()
    for r, line in enumerate(keep):
        for c, v in enumerate(line):
            x, y = 46 + c * 48, 18 + r * 48
            p.box(x, y, x + 38, y + 38)
            if v == "0":
                p.box(x + 11, y + 11, x + 27, y + 27, 0)


def spline(p):
    p.curve(lambda x: 86 - 48 * math.sin((x - 34) / 208 * 2 * math.pi), 34, 242, 13)
    for x, y in ((34, 86), (86, 38), (138, 86), (190, 134), (242, 86)):
        p.disc(x, y, 15)
        p.disc(x, y, 6, 0)


def trees(p):
    for x, k in ((58, 0.55), (126, 0.8), (210, 1.12)):
        b = 154
        p.box(x - 6 * k, b - 34 * k, x + 6 * k, b)
        for dy, w in ((26, 44), (58, 34), (88, 23)):
            p.poly([(x - w * k, b - dy * k), (x + w * k, b - dy * k), (x, b - (dy + 44) * k)])


def classes(p):
    p.ring(138, 86, 70, 11)
    for x, y in ((138, 60), (116, 92), (160, 94), (138, 118)):
        p.disc(x, y, 12)
    for x, y in ((34, 34), (28, 92), (44, 146), (240, 28), (250, 84), (234, 142)):
        p.box(x - 10, y - 10, x + 10, y + 10)


def band(p):
    f = lambda x: 88 - 30 * math.sin((x - 20) / 236 * 2 * math.pi)
    g = lambda x: 9 + 34 * abs(math.sin((x - 20) / 236 * 3 * math.pi))
    xs = np.linspace(14, 262, 90)
    p.poly([(x, f(x) - g(x)) for x in xs] + [(x, f(x) + g(x)) for x in xs[::-1]])
    p.line([(x, f(x)) for x in xs], 9, 0)
    for x in (98.7, 177.3):
        p.disc(x, f(x), 14)


def latin(p):
    for r in range(4):
        for c in range(4):
            x, y, k = 58 + c * 41, 5 + r * 41, (r + c) % 4
            if k == 0:
                p.box(x, y, x + 35, y + 35)
            elif k == 1:
                p.ring(x + 17.5, y + 17.5, 17.5, 8)
            elif k == 2:
                p.poly([(x, y + 35), (x + 35, y + 35), (x + 17.5, y)])
            else:
                p.box(x + 11, y, x + 24, y + 35)


def fold(p):
    top = [(44, 48), (138, 8), (232, 48), (138, 88)]
    for dy in (76, 38, 0):
        q = [(x, y + dy) for x, y in top]
        p.poly([(x, y + 13) for x, y in q], 0)
        p.poly(q)
        if dy == 0:
            p.line([(91, 28), (185, 68)], 7, 0)
            p.line([(185, 28), (91, 68)], 7, 0)


def rupee(p):
    p.box(84, 26, 192, 40)
    p.box(84, 58, 192, 72)
    p.d.pieslice([v * S for v in (72, 26, 164, 106)], -90, 90, fill=255)
    p.d.pieslice([v * S for v in (72, 41, 148, 91)], -90, 90, fill=0)
    p.box(72, 26, 118, 106, 0)
    p.box(84, 26, 192, 40)
    p.box(84, 58, 192, 72)
    p.box(84, 92, 120, 106)
    p.line([(98, 100), (158, 152)], 15)


def paper(p):
    p.poly([(82, 12), (160, 12), (194, 46), (194, 160), (82, 160)])
    p.poly([(160, 12), (194, 46), (160, 46)], 0)
    for y, x in ((66, 172), (90, 172), (114, 172), (138, 138)):
        p.box(100, y - 5, x, y + 5, 0)


def bell(p):
    f = lambda x: 136 - 112 * math.exp(-((x - 138) / 36) ** 2 / 2)
    p.curve(f, 22, 254, 13)
    p.box(20, 146, 256, 158)
    xs = np.linspace(106, 170, 40)
    p.poly([(x, f(x) + 20) for x in xs] + [(170, 134), (106, 134)])


def steps(p):
    x, y, pts = 30, 26, [(30, 26)]
    for dx, dy in ((44, 26), (40, 34), (52, 22), (46, 36), (34, 0)):
        x += dx
        pts.append((x, y))
        y += dy
        pts.append((x, y))
    p.line(pts, 14)
    p.disc(50, 146, 9), p.disc(94, 146, 9), p.disc(138, 146, 9)


def drone(p):
    for x, y in ((80, 38), (196, 38), (80, 134), (196, 134)):
        p.line([(138, 86), (x, y)], 13)
        p.disc(x, y, 34, 0)
        p.ring(x, y, 31, 10)
        p.disc(x, y, 9)
        p.line([(138 + (x - 138) * 0.62, 86 + (y - 86) * 0.62), (x, y)], 11)
    p.box(112, 64, 164, 108)


def field(p):
    q = [(34, 66), (104, 14), (170, 40), (244, 18), (228, 112), (168, 158), (100, 132), (54, 154)]
    p.poly(q)
    for a, b in (((104, 14), (100, 132)), ((170, 40), (168, 158)), ((34, 88), (250, 78))):
        p.line([a, b], 9, 0)


def loaf(p):
    p.d.pieslice([v * S for v in (40, 34, 236, 214)], 180, 360, fill=255)
    p.box(40, 122, 236, 146)
    p.disc(46, 134, 12), p.disc(230, 134, 12)
    for x in (92, 138, 184):
        p.line([(x - 14, 98), (x + 14, 62)], 11, 0)


def cross(p):
    p.line([(40, 46), (92, 46), (184, 126), (216, 126)], 14)
    p.line([(40, 126), (92, 126), (184, 46), (216, 46)], 14)
    for y in (46, 126):
        p.poly([(206, y - 26), (206, y + 26), (244, y)])


def speech(p):
    p.box(48, 14, 228, 118)
    p.poly([(84, 112), (136, 112), (84, 158)])
    p.box(68, 34, 208, 50, 0)
    p.box(68, 58, 118, 74, 0), p.box(134, 58, 208, 74, 0)
    p.box(68, 82, 168, 98, 0)


def bowl(p):
    p.d.pieslice([v * S for v in (56, 18, 220, 160)], 0, 180, fill=255)
    p.box(56, 78, 220, 90)
    p.box(108, 152, 168, 162)
    for x in (100, 138, 176):
        p.line([(x + 7 * math.sin(t / 6), 64 - t) for t in range(0, 46, 2)], 9)


def spin(p):
    for i, x in enumerate((62, 112, 164, 214)):
        up = i % 2 == 0
        a, b = (146, 60) if up else (26, 112)
        p.line([(x, a), (x, b)], 13)
        t = 22 if up else 150
        p.poly([(x - 22, b), (x + 22, b), (x, t)])


def net(p):
    a = [(48, 40), (48, 86), (48, 132)]
    b = [(228, 40), (228, 86), (228, 132)]
    for u in a:
        for v in b:
            if abs(u[1] - v[1]) < 60:
                p.line([u, v], 7)
    for x, y in a + b:
        p.disc(x, y, 17)


def slope(p):
    p.poly([(24, 40), (74, 118), (118, 128), (164, 118), (252, 24), (252, 160), (24, 160)])
    p.disc(118, 108, 21, 0)
    p.disc(118, 100, 17)


def swap(p):
    p.box(40, 60, 92, 112), p.box(184, 60, 236, 112)
    p.arc(138, 86, 66, 215, 318, 11)
    p.arc(138, 86, 66, 35, 138, 11)
    p.poly([(172, 30), (206, 24), (200, 60)])
    p.poly([(104, 142), (70, 148), (76, 112)])


def causes(p):
    n = {"a": (56, 34), "b": (56, 138), "c": (142, 86), "d": (228, 86)}
    for u, v in ("ac", "bc", "cd"):
        (x0, y0), (x1, y1) = n[u], n[v]
        t = math.atan2(y1 - y0, x1 - x0)
        ex, ey = x1 - 24 * math.cos(t), y1 - 24 * math.sin(t)
        p.line([(x0, y0), (ex - 12 * math.cos(t), ey - 12 * math.sin(t))], 10)
        p.poly([(ex, ey)] + [(ex - 26 * math.cos(t + s), ey - 26 * math.sin(t + s)) for s in (0.6, -0.6)])
    for x, y in n.values():
        p.disc(x, y, 20)


def table(p):
    p.box(48, 18, 228, 154)
    for x in (92, 137, 182):
        p.box(x - 4, 18, x + 4, 154, 0)
    for y in (50, 86, 120):
        p.box(48, y - 4, 228, y + 4, 0)
    p.box(186, 124, 228, 154, 0)
    p.disc(207, 140, 12)


def tick(p):
    p.box(66, 14, 210, 158)
    p.box(82, 30, 194, 142, 0)
    p.line([(104, 88), (130, 114), (176, 58)], 17)


def dice(p):
    p.box(70, 18, 206, 154)
    for x, y in ((102, 50), (174, 50), (138, 86), (102, 122), (174, 122)):
        p.disc(x, y, 14, 0)


def note(p):
    p.disc(98, 130, 25), p.disc(184, 114, 25)
    p.box(111, 34, 123, 132), p.box(197, 18, 209, 116)
    p.poly([(111, 34), (209, 14), (209, 42), (111, 62)])


def pawn(p):
    p.disc(138, 44, 30)
    p.box(106, 74, 170, 86)
    p.poly([(122, 84), (154, 84), (174, 136), (102, 136)])
    p.box(84, 140, 192, 160)


def peg(p):
    p.ring(138, 86, 74, 14)
    p.box(100, 48, 176, 124)


def sun(p):
    p.disc(108, 72, 32)
    for t in range(0, 360, 45):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        p.line([(108 + 46 * c, 72 + 46 * s), (108 + 60 * c, 72 + 60 * s)], 10)
    for x, y, r in ((160, 124, 22), (190, 106, 30), (222, 126, 20)):
        p.disc(x, y, r + 8, 0)
    for x, y, r in ((160, 124, 22), (190, 106, 30), (222, 126, 20)):
        p.disc(x, y, r)
    p.box(160, 122, 222, 146)


def intervals(p):
    p.box(24, 82, 252, 88)
    for x, a, b in ((60, 36, 116), (112, 58, 150), (164, 22, 108), (216, 46, 134)):
        p.box(x - 22, a - 10, x + 22, b + 10, 0)
        p.box(x - 6, a, x + 6, b)
        p.box(x - 19, a - 6, x + 19, a + 6), p.box(x - 19, b - 6, x + 19, b + 6)
        p.disc(x, (a + b) / 2 + 3, 16)


def ripple(p):
    p.disc(138, 86, 78)
    for r, on in ((66, 0), (52, 255), (39, 0), (24, 255)):
        p.disc(138, 86, r, on)


def flood(p):
    p.line([(138, 112), (138, 54)], 13)
    p.poly([(138, 74), (150, 34), (214, 10), (196, 58)])
    p.poly([(138, 84), (124, 50), (66, 32), (84, 78)])
    for y in (124, 152):
        p.curve(lambda x, y=y: y + 8 * math.sin(x / 13), 24, 252, 12)


def alias(p):
    p.ring(108, 86, 62, 14)
    k = Image.new("L", p.im.size)
    d = ImageDraw.Draw(k)
    d.ellipse([v * S for v in (106, 24, 230, 148)], fill=255)
    d.ellipse([v * S for v in (120, 38, 216, 134)], fill=0)
    p.im.paste(255, (0, 0), k)
    p.d = ImageDraw.Draw(p.im)
    p.disc(138, 86, 13)


def bridge(p):
    p.line([(18, 118), (258, 118)], 13)
    for x in (82, 194):
        p.box(x - 7, 30, x + 7, 154)
    p.curve(lambda x: 34 + 66 * (1 - ((x - 138) / 56) ** 2), 82, 194, 9)
    p.line([(82, 34), (22, 112)], 9)
    p.line([(194, 34), (254, 112)], 9)
    for x in (110, 138, 166):
        p.box(x - 4, 34 + 66 * (1 - ((x - 138) / 56) ** 2), x + 4, 118)


# ---- the plots --------------------------------------------------------------------------
def plot(face, slug, shape, crop, lines, seed):
    m, label, size = 6, 84, 32
    w, h = W + 2 * m, H + label + 2 * m
    pen = Pen()
    globals()[shape](pen)
    ground, leaf, bloom = CROPS[crop]
    rng = np.random.default_rng(seed)
    plants = [(x + m, y + m, on) for x, y, on in sow(pen.im, W, H, 6.7, 6.4, rng, bend=2.5, top=2)]
    for line in lines:
        assert face.width(line, size) <= W - 22, f"{slug}: '{line}' is too wide"
    text = "".join(f'<path d="{face.outline(t, m + 13, m + H + 32 + i * 33, size)}"/>' for i, t in enumerate(lines))
    (ROOT / "assets" / "plots" / f"{slug}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{" ".join(lines)}">'
        f'<path fill="{ground}" d="M{m} {m}h{W}v{H + label}h-{W}z"/>'
        f'<path fill="none" stroke="{leaf}" stroke-width="2" stroke-linecap="round" d="{leaves(plants, rng, 4.8)}"/>'
        f'<path fill="none" stroke="{bloom}" stroke-width="6.5" stroke-linecap="round" d="{flowers(plants)}"/>'
        f'<g fill="#fff">{text}</g></svg>\n')


def main(folder):
    bold, label = Face(folder, 800), Face(folder, 600)
    (ROOT / "assets" / "plots").mkdir(parents=True, exist_ok=True)
    hero(bold, ["Lunganlung P. G."], 1240, 300, 0, 6.2, 5.9, 1, "name.svg")
    hero(bold, ["Lunganlung", "P. G."], 640, 392, 0.93, 6.2, 5.9, 1, "name-phone.svg")
    seed = 100
    for f in json.loads((ROOT / "fields.json").read_text())["fields"]:
        for p in f["plots"]:
            seed += 1
            plot(label, p["slug"], p["shape"], f["crop"], p["label"], seed)


if __name__ == "__main__":
    main(sys.argv[1])
