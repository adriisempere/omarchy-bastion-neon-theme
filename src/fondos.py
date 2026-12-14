#!/usr/bin/env python3
# python3 fondos.py [01 02 03 04]
import math
import random
import sys
import zlib
from pathlib import Path

W, H = 1920, 1080
OUT = Path(__file__).resolve().parent

OBSIDIANA = "#0b0e14"
SOMBRA = "#080a0f"
PIZARRA = "#242b3a"
NIEBLA = "#6e7789"
PERGAMINO = "#c9c5b8"
NIEVE = "#f2eddc"
ORO = "#e6c14a"
CIAN = "#35d0de"
CARMESI = "#e5435c"
MAGENTA = "#b57bd6"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def pts(points):
    return " ".join(f"{f(x)},{f(y)}" for x, y in points)


def svg(body, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}">\n<defs>\n{defs}\n</defs>\n{body}\n</svg>\n'
    )


def glow_filter(fid, std):
    return (
        f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
        f'<feGaussianBlur stdDeviation="{std}"/></filter>'
    )


def vignette():
    return (
        '<radialGradient id="vig" cx="50%" cy="50%" r="75%">'
        '<stop offset="60%" stop-color="#000" stop-opacity="0"/>'
        '<stop offset="100%" stop-color="#000" stop-opacity="0.55"/>'
        "</radialGradient>"
    )


def midpoint_ridge(ctrl, depth, rough, rng):
    line = list(ctrl)
    amp = rough
    for _ in range(depth):
        nxt = []
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            nxt.append((x0, y0))
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            nxt.append((mx, my + rng.uniform(-amp, amp)))
        nxt.append(line[-1])
        line = nxt
        amp *= 0.5
    return line


def fortaleza():
    rng = random.Random(1201)
    hz = 660  # línea del horizonte / orilla del lago

    defs = [
        vignette(),
        '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#04060a"/>'
        f'<stop offset="0.75" stop-color="{OBSIDIANA}"/>'
        f'<stop offset="1" stop-color="#121826"/></linearGradient>',
        '<linearGradient id="lago" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#0a0d14"/>'
        f'<stop offset="1" stop-color="#040508"/></linearGradient>',
        '<linearGradient id="bruma" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{PIZARRA}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{PIZARRA}" stop-opacity="0.35"/></linearGradient>',
        '<radialGradient id="halo"><stop offset="0" stop-color="#f2eddc" stop-opacity="0.10"/>'
        '<stop offset="1" stop-color="#f2eddc" stop-opacity="0"/></radialGradient>',
        glow_filter("g4", 4),
        glow_filter("g14", 14),
    ]
    body = [f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>']

    for _ in range(170):
        x, y = rng.uniform(0, W), rng.uniform(0, hz - 200)
        r = rng.choice([0.6, 0.7, 0.8, 1.0, 1.3])
        c = rng.choices([NIEVE, CIAN, ORO], [0.86, 0.08, 0.06])[0]
        body.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{c}" '
                    f'opacity="{f(rng.uniform(0.15, 0.7))}"/>')

    mx, my, mr = 1510, 175, 34
    defs.append(
        f'<mask id="creciente"><rect width="{W}" height="{H}" fill="#000"/>'
        f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="#fff"/>'
        f'<circle cx="{mx + 14}" cy="{my - 8}" r="{mr - 2}" fill="#000"/></mask>')
    body.append(f'<circle cx="{mx}" cy="{my}" r="160" fill="url(#halo)"/>')
    body.append(f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="{NIEVE}" opacity="0.9" mask="url(#creciente)"/>')

    scene = []

    def range_layer(ctrl, fill, snow_y, snow_col, snow_op, seed, rough):
        r = random.Random(seed)
        ridge = midpoint_ridge(ctrl, 7, rough, r)
        poly = ridge + [(ctrl[-1][0], hz + 2), (ctrl[0][0], hz + 2)]
        cid = f"m{seed}"
        defs.append(f'<clipPath id="{cid}"><polygon points="{pts(poly)}"/></clipPath>')
        out = [f'<polygon points="{pts(poly)}" fill="{fill}"/>']
        # la nieve sigue la cresta; más gruesa en los picos altos
        bottom = []
        for x, y in ridge:
            extra = snow_y - y
            if extra <= 0:
                bottom.append((x, y))
                continue
            ondas = 9 * math.sin(x / 17 + seed) + 6 * math.sin(x / 6.3 + 2 * seed) + 3 * math.sin(x / 2.1)
            depth = max(2, 4 + 0.5 * extra + ondas)
            bottom.append((x, y + min(depth, extra + 14)))
        snow = ridge + bottom[::-1]
        out.append(f'<polygon points="{pts(snow)}" fill="{snow_col}" opacity="{snow_op}" clip-path="url(#{cid})"/>')
        out.append(f'<polyline points="{pts(ridge)}" fill="none" stroke="{snow_col}" '
                   f'stroke-width="1" opacity="{snow_op * 0.6}"/>')
        return out

    lejanas = [(-30, 560), (140, 420), (300, 500), (460, 360), (640, 470), (800, 560),
               (960, 600), (1120, 560), (1300, 400), (1470, 470), (1660, 330),
               (1820, 430), (1950, 470)]
    cercanas = [(-30, 610), (110, 530), (250, 600), (360, 575), (470, 548), (580, 560),
                (700, 625), (900, 650), (1100, 640), (1300, 615), (1470, 560),
                (1620, 590), (1790, 545), (1950, 590)]
    scene += range_layer(lejanas, "#121824", 418, "#8a93a6", 0.55, 11, 34)
    scene += range_layer(cercanas, "#0d1119", 556, "#4a5468", 0.5, 12, 18)

    C = "#07090e"
    castle = []

    def merlons(x0, x1, y, w=6, gap=5, h=6):
        out, x = [], x0
        while x + w <= x1:
            out.append(f'<rect x="{f(x)}" y="{f(y - h)}" width="{w}" height="{h}" fill="{C}"/>')
            x += w + gap
        return out

    roca = midpoint_ridge([(330, 655), (372, 610), (392, 590), (418, 566), (440, 552), (520, 549), (595, 552),
                           (612, 570), (640, 594), (668, 622), (720, 655)], 4, 9, random.Random(7))
    castle.append(f'<polygon points="{pts(roca)}" fill="{C}"/>')
    castle.append(f'<rect x="420" y="512" width="165" height="42" fill="{C}"/>')  # muralla
    castle += merlons(420, 585, 512)
    castle.append(f'<rect x="408" y="474" width="28" height="80" fill="{C}"/>')  # torre izq.
    castle.append(f'<polygon points="404,476 422,440 440,476" fill="{C}"/>')
    castle.append(f'<rect x="470" y="452" width="52" height="62" fill="{C}"/>')  # torre del homenaje
    castle += merlons(470, 522, 452, w=7, gap=5, h=7)
    castle.append(f'<rect x="530" y="420" width="15" height="95" fill="{C}"/>')  # atalaya
    castle.append(f'<polygon points="526,422 537.5,386 549,422" fill="{C}"/>')
    castle.append(f'<line x1="537.5" y1="386" x2="537.5" y2="372" stroke="{C}" stroke-width="1.5"/>')
    castle.append(f'<rect x="566" y="482" width="24" height="72" fill="{C}"/>')  # torre der.
    castle += merlons(566, 590, 482, w=5, gap=4, h=5)
    for x, y in [(419, 490), (488, 470), (500, 470), (577, 500), (450, 528), (548, 532)]:
        castle.append(f'<rect x="{x}" y="{y}" width="2.4" height="4.5" fill="{ORO}" opacity="0.85"/>')
    castle.append(f'<rect x="536.3" y="432" width="2.4" height="5" fill="{CIAN}"/>')
    scene += castle

    body += scene
    body.append(f'<rect x="0" y="{hz - 90}" width="{W}" height="92" fill="url(#bruma)"/>')

    body.append(f'<rect x="0" y="{hz}" width="{W}" height="{H - hz}" fill="url(#lago)"/>')

    rip = [f'<mask id="ondas" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
           f'<rect width="{W}" height="{H}" fill="#000"/>']
    y = hz
    while y < H:
        t = (y - hz) / (H - hz)
        x = rng.uniform(-50, 0)
        while x < W:
            seg = rng.uniform(40, 400) * (1 - 0.7 * t)
            op = max(0.0, 1 - t * 1.2) * rng.uniform(0.6, 1)
            rip.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(seg)}" height="{1.6 + t * 2}" '
                       f'fill="#fff" opacity="{f(op)}"/>')
            x += seg + rng.uniform(4, 30) * (0.3 + 2.5 * t)
        y += 2 + t * 7
    rip.append("</mask>")
    defs.append("".join(rip))
    body.append(f'<g mask="url(#ondas)" opacity="0.32"><g transform="translate(0,{2 * hz}) scale(1,-1)">'
                + "".join(scene) + "</g></g>")

    for i in range(16):
        yy = hz + 14 + i * 9 + rng.uniform(-2, 2)
        w = rng.uniform(10, 40) * (1 - i / 22)
        body.append(f'<rect x="{f(mx - w / 2 + rng.uniform(-6, 6))}" y="{f(yy)}" width="{f(w)}" height="1.4" '
                    f'fill="{NIEVE}" opacity="{f(0.35 * (1 - i / 16))}"/>')

    body.append(f'<line x1="0" y1="{hz}" x2="{W}" y2="{hz}" stroke="#2a3242" stroke-width="1" opacity="0.6"/>')

    ny = hz + 78
    segs, x = [], 250.0
    while x < 1680:
        w = rng.uniform(60, 260)
        w = min(w, 1680 - x)
        segs.append((x, w))
        x += w + rng.uniform(3, 14)
    neon = "".join(f'<line x1="{f(a)}" y1="{ny}" x2="{f(a + w)}" y2="{ny}"/>' for a, w in segs)
    body.append(f'<g stroke="{CIAN}" stroke-width="6" opacity="0.4" filter="url(#g14)">{neon}</g>')
    body.append(f'<g stroke="{CIAN}" stroke-width="2.5" opacity="0.55" filter="url(#g4)">{neon}</g>')
    body.append(f'<g stroke="#bdf6fb" stroke-width="1.2" opacity="0.95">{neon}</g>')
    x = 520.0
    while x < 1400:
        w = rng.uniform(20, 90)
        body.append(f'<line x1="{f(x)}" y1="{ny + 16}" x2="{f(x + w)}" y2="{ny + 16}" '
                    f'stroke="{CIAN}" stroke-width="1" opacity="0.28"/>')
        x += w + rng.uniform(15, 60)

    body.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    return svg("\n".join(body), "\n".join(defs))


def _crc(*vals):
    return zlib.crc32(repr(vals).encode())


def _clip_halfplane(poly, m, n):
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        da = (a[0] - m[0]) * n[0] + (a[1] - m[1]) * n[1]
        db = (b[0] - m[0]) * n[0] + (b[1] - m[1]) * n[1]
        if da <= 0:
            out.append(a)
        if (da < 0) != (db < 0) and da != db:
            t = da / (da - db)
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out


def _inside(pt, poly):
    x, y = pt
    c = False
    for i in range(len(poly)):
        (x0, y0), (x1, y1) = poly[i], poly[i - 1]
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            c = not c
    return c


def _blob(cx, cy, rx, ry, seed, n=48):
    r = random.Random(seed)
    harm = [(k, r.uniform(0.05, 0.22) / k ** 0.6, r.uniform(0, 6.28)) for k in range(2, 7)]
    ring = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + sum(amp * math.sin(h * a + ph) for h, amp, ph in harm)
        ring.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    amp = 0.06 * (rx + ry) / 2
    for _ in range(4):
        nxt = []
        for i in range(len(ring)):
            a, b = ring[i], ring[(i + 1) % len(ring)]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dy = b[0] - a[0], b[1] - a[1]
            ln = math.hypot(dx, dy) or 1
            d = r.uniform(-amp, amp)
            nxt += [a, (mx - dy / ln * d, my + dx / ln * d)]
        ring = nxt
        amp *= 0.5
    return ring


def _jitter(a, b, amp_frac=0.10):
    ka, kb = (round(a[0], 1), round(a[1], 1)), (round(b[0], 1), round(b[1], 1))
    flip = ka > kb
    p0, p1 = (kb, ka) if flip else (ka, kb)
    r = random.Random(_crc(p0, p1))
    line = [p0, p1]
    amp = amp_frac * math.dist(p0, p1)
    for _ in range(3):
        nxt = []
        for u, v in zip(line, line[1:]):
            dx, dy = v[0] - u[0], v[1] - u[1]
            ln = math.hypot(dx, dy) or 1
            d = r.uniform(-amp, amp)
            nxt += [u, ((u[0] + v[0]) / 2 - dy / ln * d, (u[1] + v[1]) / 2 + dx / ln * d)]
        nxt.append(line[-1])
        line = nxt
        amp *= 0.5
    return line[::-1] if flip else line


def imperio():
    rng = random.Random(1202)
    tierras = [
        _blob(150, 560, 560, 620, 21),     # continente oeste
        _blob(1830, 360, 500, 470, 22),    # continente este
        _blob(1560, 1130, 420, 230, 23),   # costa sur
        _blob(930, 905, 62, 40, 24),       # islas
        _blob(1075, 170, 44, 28, 25),
        _blob(770, 160, 30, 22, 26),
        _blob(1225, 960, 34, 22, 27),
        _blob(1290, 1000, 20, 14, 28),
    ]

    seeds = []
    tries = 0
    while tries < 20000 and len(seeds) < 170:
        tries += 1
        p = (rng.uniform(-60, W + 60), rng.uniform(-60, H + 60))
        if not any(_inside(p, t) for t in tierras[:3]):
            continue
        if all(math.dist(p, q) > 82 for q in seeds):
            seeds.append(p)
    for t in tierras[3:]:
        seeds.append((sum(x for x, _ in t) / len(t), sum(y for _, y in t) / len(t)))

    caps = [(130, 250), (420, 520), (200, 880), (520, 840), (1500, 170), (1780, 560),
            (1420, 430), (1560, 1010), (1890, 960)]

    def realm_of(p):
        return min(range(len(caps)), key=lambda k: math.dist(p, caps[k]) * (1 + 0.25 * math.sin(p[0] / 70 + k) * math.cos(p[1] / 60 - k)))
    realm = [realm_of(p) for p in seeds]

    # voronoi por recorte de semiplanos
    box = [(-200, -200), (W + 200, -200), (W + 200, H + 200), (-200, H + 200)]
    cells = []
    for i, si in enumerate(seeds):
        poly = box
        for j, sj in enumerate(seeds):
            if i == j:
                continue
            m = ((si[0] + sj[0]) / 2, (si[1] + sj[1]) / 2)
            poly = _clip_halfplane(poly, m, (sj[0] - si[0], sj[1] - si[1]))
        cells.append(poly)

    def neighbour(i, a, b):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ox, oy = mx - seeds[i][0], my - seeds[i][1]
        ln = math.hypot(ox, oy) or 1
        q = (mx + ox / ln * 2, my + oy / ln * 2)
        return min((k for k in range(len(seeds)) if k != i), key=lambda k: math.dist(q, seeds[k]))

    tintes = ["#121722", "#151a24", "#10141d", "#171c26", "#131a22", "#141823", "#11161f", "#161b25", "#12171f"]
    land_clip = "".join(f'<polygon points="{pts(t)}"/>' for t in tierras)

    defs = [vignette(), f'<clipPath id="tierra">{land_clip}</clipPath>',
            '<radialGradient id="mar" cx="50%" cy="50%" r="70%">'
            f'<stop offset="0" stop-color="#0d1119"/><stop offset="1" stop-color="{SOMBRA}"/></radialGradient>',
            glow_filter("g3", 3)]
    body = [f'<rect width="{W}" height="{H}" fill="url(#mar)"/>']

    for x in range(80, W, 160):
        body.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{PIZARRA}" stroke-width="1" stroke-dasharray="2 6" opacity="0.7"/>')
    for y in range(60, H, 160):
        body.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{PIZARRA}" stroke-width="1" stroke-dasharray="2 6" opacity="0.7"/>')

    for wdt, op in [(110, 0.18), (70, 0.28), (36, 0.4)]:
        for t in tierras:
            body.append(f'<polygon points="{pts(t)}" fill="none" stroke="#1c2331" stroke-width="{wdt}" '
                        f'stroke-linejoin="round"/>')
            body.append(f'<polygon points="{pts(t)}" fill="none" stroke="#0c1018" stroke-width="{wdt - 2.5}" '
                        f'stroke-linejoin="round"/>')

    fills, prov, front = [], [], []
    for i, poly in enumerate(cells):
        path = []
        for k in range(len(poly)):
            a, b = poly[k], poly[(k + 1) % len(poly)]
            seg = _jitter(a, b)
            path += seg[:-1]
            j = neighbour(i, a, b)
            if j > i:
                d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in seg)
                (front if realm[j] != realm[i] else prov).append(d)
        fills.append(f'<polygon points="{pts(path)}" fill="{tintes[realm[i]]}"/>')
    body.append('<g clip-path="url(#tierra)">' + "".join(fills))
    for cx, cy, n in [(300, 400, 7), (1650, 300, 8), (1700, 700, 5), (560, 960, 5), (1480, 1040, 4)]:
        for k in range(n):
            x = cx + k * 16 + rng.uniform(-4, 4)
            y = cy + math.sin(k * 0.9) * 10 + rng.uniform(-3, 3)
            body.append(f'<polyline points="{f(x - 7)},{f(y + 6)} {f(x)},{f(y - 5)} {f(x + 7)},{f(y + 6)}" '
                        f'fill="none" stroke="{NIEBLA}" stroke-width="1" opacity="0.55"/>')
    body.append(f'<path d="{" ".join(prov)}" fill="none" stroke="{ORO}" stroke-width="0.7" opacity="0.28"/>')
    body.append(f'<path d="{" ".join(front)}" fill="none" stroke="{ORO}" stroke-width="1.6" opacity="0.8" stroke-linejoin="round"/>')
    body.append("</g>")

    for t in tierras:
        body.append(f'<polygon points="{pts(t)}" fill="none" stroke="{PERGAMINO}" stroke-width="1.1" opacity="0.55" stroke-linejoin="round"/>')

    for x, y in caps:
        if not any(_inside((x, y), t) for t in tierras):
            continue
        body.append(f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{ORO}" stroke-width="1" opacity="0.7"/>')
        body.append(f'<polygon points="{x},{y - 3.5} {x + 3.5},{y} {x},{y + 3.5} {x - 3.5},{y}" fill="{ORO}"/>')
    for sx, sy in seeds[::3]:
        body.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="1.6" fill="{PERGAMINO}" opacity="0.45"/>')

    route = f"M{caps[1][0] + 140},{caps[1][1] + 60} C 820,640 1060,300 1300,{caps[6][1] + 30}"
    body.append(f'<path d="{route}" fill="none" stroke="{CIAN}" stroke-width="3" opacity="0.45" filter="url(#g3)" stroke-dasharray="10 8"/>')
    body.append(f'<path d="{route}" fill="none" stroke="#bdf6fb" stroke-width="1.2" stroke-dasharray="10 8"/>')

    cx, cy, R = 1210, 800, 46
    rose = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ORO}" stroke-width="0.8" opacity="0.5"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{R - 6}" fill="none" stroke="{ORO}" stroke-width="0.5" opacity="0.35"/>']
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2
        L = R + 14 if k % 2 == 0 else R - 14
        tip = (cx + L * math.cos(a), cy + L * math.sin(a))
        l1 = (cx + 6 * math.cos(a - math.pi / 2), cy + 6 * math.sin(a - math.pi / 2))
        l2 = (cx + 6 * math.cos(a + math.pi / 2), cy + 6 * math.sin(a + math.pi / 2))
        fill = ORO if k == 0 else "none"
        rose.append(f'<polygon points="{pts([l1, tip, l2, (cx, cy)])}" fill="{fill}" stroke="{ORO}" stroke-width="0.8" opacity="0.75"/>')
    body += rose

    for inset, op in [(26, 0.35), (32, 0.18)]:
        body.append(f'<rect x="{inset}" y="{inset}" width="{W - 2 * inset}" height="{H - 2 * inset}" fill="none" stroke="{ORO}" stroke-width="1" opacity="{op}"/>')
    for x in range(26 + 80, W - 26, 160):
        body.append(f'<line x1="{x}" y1="26" x2="{x}" y2="32" stroke="{ORO}" opacity="0.4"/>')
        body.append(f'<line x1="{x}" y1="{H - 32}" x2="{x}" y2="{H - 26}" stroke="{ORO}" opacity="0.4"/>')

    body.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    return svg("\n".join(body), "\n".join(defs))


def brecha():
    rng = random.Random(1203)
    cols, rows = 28, 22
    x0, y0, dx, dy = 96, 74, 64, 40
    FONT = "JetBrainsMono Nerd Font, JetBrains Mono, monospace"
    grid = [[f"{rng.randrange(256):02X}" for _ in range(cols)] for _ in range(rows)]

    def cxy(c, r):
        return x0 + c * dx, y0 + r * dy

    # la ruta alterna fila y columna
    ruta = [(3, 0), (3, 4), (23, 4), (23, 17), (14, 17), (14, 21)]
    recorridas = set()
    for (c0, r0), (c1, r1) in zip(ruta, ruta[1:]):
        for c in range(min(c0, c1), max(c0, c1) + 1):
            for r in range(min(r0, r1), max(r0, r1) + 1):
                recorridas.add((c, r))

    defs = [vignette(), glow_filter("g3", 3), glow_filter("g10", 10),
            '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
            '<rect width="4" height="1" fill="#000" opacity="0.18"/></pattern>']
    body = [f'<rect width="{W}" height="{H}" fill="{OBSIDIANA}"/>']

    bx, _ = cxy(ruta[-1][0], 0)
    body.append(f'<rect x="{bx - 26}" y="{y0 - 24}" width="52" height="{rows * dy + 8}" fill="{CIAN}" opacity="0.03"/>')

    cx0, cy0 = W / 2, H / 2
    txt, encima = [], []
    for r in range(rows):
        for c in range(cols):
            x, y = cxy(c, r)
            if (c, r) in ruta:
                continue
            d = math.hypot((x - cx0) / 1.4, y - cy0)
            op = (0.07 + 0.13 * min(1, d / 520)) * rng.uniform(0.75, 1.15)
            if (c, r) in recorridas:
                encima.append(f'<rect x="{x - 17}" y="{y - 11}" width="34" height="22" fill="{OBSIDIANA}"/>'
                              f'<text x="{x}" y="{y}" fill="{CIAN}" opacity="0.4">{grid[r][c]}</text>')
                continue
            col = NIEBLA
            if rng.random() < 0.006:
                col, op = CARMESI, 0.35
            txt.append(f'<text x="{x}" y="{y}" fill="{col}" opacity="{f(op)}">{grid[r][c]}</text>')
    body.append(f'<g font-family="{FONT}" font-size="19" text-anchor="middle" dominant-baseline="central">'
                + "".join(txt) + "</g>")

    line = " ".join(f"{cxy(c, r)[0]},{cxy(c, r)[1]}" for c, r in ruta)
    body.append(f'<polyline points="{line}" fill="none" stroke="{CIAN}" stroke-width="5" opacity="0.25" filter="url(#g10)"/>')
    body.append(f'<polyline points="{line}" fill="none" stroke="{CIAN}" stroke-width="1.3" opacity="0.8"/>')
    body.append(f'<g font-family="{FONT}" font-size="19" text-anchor="middle" dominant-baseline="central">'
                + "".join(encima) + "</g>")

    elegidas = []
    for k, (c, r) in enumerate(ruta):
        x, y = cxy(c, r)
        col = ORO if k == len(ruta) - 1 else CIAN
        body.append(f'<rect x="{x - 25}" y="{y - 15}" width="50" height="30" fill="{OBSIDIANA}"/>')
        body.append(f'<rect x="{x - 25}" y="{y - 15}" width="50" height="30" fill="{col}" fill-opacity="0.1" '
                    f'stroke="{col}" stroke-width="1.2"/>')
        body.append(f'<rect x="{x - 25}" y="{y - 15}" width="50" height="30" fill="none" stroke="{col}" '
                    f'stroke-width="3" opacity="0.35" filter="url(#g3)"/>')
        body.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="19" font-weight="bold" fill="{col}" '
                    f'text-anchor="middle" dominant-baseline="central">{grid[r][c]}</text>')
        elegidas.append(grid[r][c])

    by = 990
    body.append(f'<text x="{x0 - 25}" y="{by}" font-family="{FONT}" font-size="13" fill="{NIEBLA}" '
                f'dominant-baseline="central" letter-spacing="2">BUFFER</text>')
    for k, b in enumerate(elegidas):
        x = x0 + 70 + k * 46
        col = ORO if k == len(elegidas) - 1 else CIAN
        body.append(f'<rect x="{x}" y="{by - 14}" width="38" height="28" fill="none" stroke="{col}" stroke-width="1" opacity="0.8"/>')
        body.append(f'<text x="{x + 19}" y="{by}" font-family="{FONT}" font-size="15" fill="{col}" '
                    f'text-anchor="middle" dominant-baseline="central">{b}</text>')
    body.append(f'<text x="{W - x0 + 25}" y="{by}" font-family="{FONT}" font-size="13" fill="{ORO}" opacity="0.8" '
                f'text-anchor="end" dominant-baseline="central" letter-spacing="2">ACCESO CONCEDIDO ▮</text>')
    body.append(f'<line x1="{x0 - 25}" y1="{by - 34}" x2="{W - x0 + 25}" y2="{by - 34}" stroke="{PIZARRA}" stroke-width="1"/>')

    body.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    body.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    return svg("\n".join(body), "\n".join(defs))


def biomecanica():
    rng = random.Random(1204)
    defs = [vignette(), glow_filter("g6", 6),
            '<radialGradient id="aura" cx="0.5" cy="0.5" r="0.5">'
            f'<stop offset="0" stop-color="{MAGENTA}" stop-opacity="0.10"/>'
            f'<stop offset="1" stop-color="{MAGENTA}" stop-opacity="0"/></radialGradient>']
    body = [f'<rect width="{W}" height="{H}" fill="{OBSIDIANA}"/>',
            f'<circle cx="1470" cy="600" r="520" fill="url(#aura)"/>']

    cuerpo = ("M -38,-140 C -50,-190 -90,-240 -122,-236 C -165,-232 -186,-130 -152,-62 "
              "C -128,-14 -196,40 -176,112 C -160,196 -80,236 0,231 C 92,226 178,188 172,118 "
              "C 166,56 124,18 142,-30 C 158,-88 134,-192 96,-186 C 66,-180 44,-162 38,-140 Z")
    cabeza = "M -21,-620 L -27,-700 C -30,-740 -16,-778 6,-780 L 34,-770 C 40,-740 30,-700 21,-620 Z"
    g = []

    buses = [((150, 40), (1, 0), (1, 1), 4, 120, 260),
             ((120, 180), (1, 1), (0, 1), 3, 90, 220),
             ((-40, 228), (0, 1), (-1, 1), 4, 80, 160),
             ((-170, 120), (-1, 0), (-1, 1), 3, 70, 120),
             ((140, -100), (1, 0), (1, -1), 3, 110, 200),
             ((20, -400), (1, 0), (1, -1), 3, 70, 150)]
    for (ox, oy), (d1x, d1y), (d2x, d2y), n, L1, L2 in buses:
        n1, n2 = math.hypot(d1x, d1y), math.hypot(d2x, d2y)
        u1, u2 = (d1x / n1, d1y / n1), (d2x / n2, d2y / n2)
        nx, ny = -u1[1], u1[0]
        cross = lambda a, b: a[0] * b[1] - a[1] * b[0]
        cn, c12 = cross((nx, ny), u2), cross(u1, u2)
        for k in range(n):
            o = (k - (n - 1) / 2) * 9
            sx, sy = ox + nx * o, oy + ny * o
            # desplaza el codo para que las pistas sigan paralelas tras el giro
            t = math.copysign(1, cn) if cn else 1
            sh = o * (t - cn) / c12
            m = (sx + u1[0] * (L1 + sh), sy + u1[1] * (L1 + sh))
            e = (m[0] + u2[0] * (L2 - sh), m[1] + u2[1] * (L2 - sh))
            g.append(f'<polyline points="{pts([(sx, sy), m, e])}" fill="none" stroke="{CIAN}" '
                     f'stroke-width="1" opacity="0.4"/>')
            col = ORO if k == 0 else CIAN
            g.append(f'<circle cx="{f(e[0])}" cy="{f(e[1])}" r="3" fill="{OBSIDIANA}" stroke="{col}" '
                     f'stroke-width="1.1" opacity="0.85"/>')

    for k in range(4):
        off = k * 18
        g.append(f'<path d="M {-190 - off},{60 + off} C {-260 - off},{260 + off} {40},{330 + off * 1.4} {220 + off},{170 + off * 0.3} '
                 f'C {300 + off},{90} {260 + off},{-90 - off} {170 + off * 0.6},{-150 - off}" fill="none" '
                 f'stroke="{MAGENTA}" stroke-width="{1.4 - k * 0.15:.2f}" opacity="{0.35 - k * 0.04:.2f}"/>')

    g.append(f'<path d="{cuerpo}" fill="#0f131b" stroke="{MAGENTA}" stroke-width="6" opacity="0.35" filter="url(#g6)"/>')
    g.append(f'<path d="{cuerpo}" fill="#0f131b" stroke="{MAGENTA}" stroke-width="1.6"/>')
    g.append(f'<path d="{cuerpo}" fill="none" stroke="{MAGENTA}" stroke-width="0.8" opacity="0.4" '
             f'transform="scale(0.9)" stroke-dasharray="3 5"/>')
    for k in range(6):
        y = -40 + k * 32
        w = 120 - abs(k - 2.5) * 14
        g.append(f'<path d="M {-w},{y + 18} Q 0,{y - 16} {w},{y + 18}" fill="none" stroke="{NIEBLA}" stroke-width="1" opacity="0.35"/>')

    g.append(f'<path d="M -22,-140 L -20,-620 L 20,-620 L 22,-140 Z" fill="#0d1118" stroke="{PERGAMINO}" stroke-width="1" opacity="0.9"/>')
    escala = 770
    for n in range(1, 23):
        y = -620 + escala * (1 - 2 ** (-n / 12))
        if y > -140:
            break
        g.append(f'<line x1="-20" y1="{f(y)}" x2="20" y2="{f(y)}" stroke="{NIEBLA}" stroke-width="1"/>')
        L = 18 + 30 * (y + 620) / 480
        for sgn in (-1, 1):
            g.append(f'<path d="M {sgn * 22},{f(y)} Q {f(sgn * (22 + L))},{f(y - L * 0.15)} {f(sgn * (22 + L * 0.8))},{f(y + L * 0.55)}" '
                     f'fill="none" stroke="{MAGENTA}" stroke-width="1" opacity="0.45"/>')
    for n in (3, 5, 7, 9, 12, 15):
        y = -620 + escala * (1 - 2 ** (-(n - 0.5) / 12))
        g.append(f'<circle cx="0" cy="{f(y)}" r="2.2" fill="{ORO}" opacity="0.8"/>')

    g.append(f'<path d="{cabeza}" fill="#0f131b" stroke="{MAGENTA}" stroke-width="1.4"/>')
    for k in range(6):
        y = -640 - k * 22
        g.append(f'<circle cx="38" cy="{y}" r="5" fill="none" stroke="{PERGAMINO}" stroke-width="1" opacity="0.7"/>')
        g.append(f'<line x1="22" y1="{y}" x2="33" y2="{y}" stroke="{PERGAMINO}" stroke-width="1" opacity="0.5"/>')

    for py in (20, 95):
        g.append(f'<rect x="-44" y="{py - 13}" width="88" height="26" rx="3" fill="#0b0e14" stroke="{CIAN}" stroke-width="1.2"/>')
        g.append(f'<rect x="-44" y="{py - 13}" width="88" height="26" rx="3" fill="none" stroke="{CIAN}" stroke-width="4" opacity="0.3" filter="url(#g6)"/>')
        for k in range(6):
            g.append(f'<circle cx="{-30 + k * 12}" cy="{py}" r="2" fill="{CIAN}" opacity="0.8"/>')
    g.append(f'<rect x="-36" y="142" width="72" height="16" rx="2" fill="#0b0e14" stroke="{PERGAMINO}" stroke-width="1" opacity="0.8"/>')
    for cx, cy in ((98, 118), (116, 166), (72, 186)):
        g.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#0b0e14" stroke="{ORO}" stroke-width="1"/>')
        g.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 7}" stroke="{ORO}" stroke-width="1"/>')

    for k in range(6):
        xn, xb = -15 + k * 6, -25 + k * 10
        g.append(f'<line x1="{xn}" y1="-620" x2="{xb}" y2="150" stroke="{NIEVE}" stroke-width="{0.5 + (5 - k) * 0.12:.2f}" opacity="0.55"/>')

    body.append('<g transform="translate(1450,640) rotate(-28) scale(0.86)">' + "".join(g) + "</g>")

    for _ in range(60):
        x, y = rng.uniform(1000, W), rng.uniform(0, H)
        body.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{rng.choice([0.8, 1, 1.4])}" '
                    f'fill="{rng.choice([CIAN, MAGENTA, NIEBLA])}" opacity="{f(rng.uniform(0.15, 0.5))}"/>')

    body.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    return svg("\n".join(body), "\n".join(defs))


FONDOS = {
    "01": ("01-fortaleza", fortaleza),
    "02": ("02-imperio", imperio),
    "03": ("03-brecha", brecha),
    "04": ("04-biomecanica", biomecanica),
}

if __name__ == "__main__":
    for key in sys.argv[1:] or sorted(FONDOS):
        name, fn = FONDOS[key]
        (OUT / f"{name}.svg").write_text(fn())
        print(OUT / f"{name}.svg")
