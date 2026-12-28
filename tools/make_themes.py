"""Draws the theme sprite sheets. Needs Pillow: python tools/make_themes.py

Each sheet holds three layers side by side: fill (tinted with the key colour),
art (drawn as is) and light (tinted with the lighting colour). One HUD unit is 4 px.
The folder themes has the smooth HD sheets, the folder pixel the 2D ones, where one drawn pixel takes 2 x 2 px.
"""
import math
import os
import random
from PIL import Image

import frames
import pets
import scenes
from pen import Pen, PixelPen, WHITE, sparkle, spin

LAYER = 336
MARGIN = 8  # room around every key for the pixels that stick out
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                   'src', 'main', 'resources', 'assets', 'hudartcps', 'textures', 'themes')
# name: (u, v, width, height), the same cells as in Key.java; the margin is not included in the size
CELLS = {
    'W': (0, 0, 76, 76), 'A': (92, 0, 76, 76), 'S': (184, 0, 76, 76), 'D': (0, 388, 76, 76),
    'LMB': (0, 92, 116, 76), 'RMB': (132, 92, 116, 76), 'SPACE': (0, 184, 236, 44),
    'FPS': (0, 244, 236, 56), 'CPS': (0, 316, 236, 56),
}
# sides that face free space, there a pixel may stick out further than between two keys
OUTER = {'W': 'tlr', 'A': 'tl', 'S': '', 'D': 'r', 'LMB': 'l', 'RMB': 'r', 'SPACE': 'lbr', 'FPS': 'tb', 'CPS': 'tb'}
CLEAN = ('professional',)



# ---------------------------------------------------------------- anime
def petal(p, x, y, size, angle, color):
    shape = [(0, 0), (-.34, -.35), (-.4, -.7), (-.2, -1), (0, -.84), (.2, -1), (.4, -.7), (.34, -.35)]
    p.poly(spin(x, y, shape, angle, size), color)


def blossom(p, x, y, size, turn=0.0):
    for i in range(5):
        petal(p, x, y, size, turn + i * math.tau / 5, (255, 183 + 8 * (i % 2), 217, 255))
    for i in range(5):
        a = turn + i * math.tau / 5
        p.dot(x + math.sin(a) * size * .34, y - math.cos(a) * size * .34, size * .06, (226, 70, 130, 255))
    p.dot(x, y, size * .16, (255, 226, 120, 255))


def eye(p, x, y, color):
    p.oval(x, y, 3.7, 4.9, (48, 24, 66, 255))
    p.oval(x, y + 1.2, 2.8, 3.3, color)
    p.dot(x - 1.1, y - 1.8, 1.5, WHITE)
    p.dot(x + 1.3, y + 2.2, .8, WHITE)


def chibi(p, x, y):
    hair, shade, skin = (146, 104, 232, 255), (112, 74, 196, 255), (255, 226, 208, 255)
    p.oval(x, y, 21, 21, shade)
    p.poly([(x - 21, y), (x - 24, y + 24), (x - 9, y + 20)], shade)
    p.poly([(x + 21, y), (x + 24, y + 24), (x + 9, y + 20)], shade)
    p.oval(x, y + 4, 15.5, 14.5, skin)
    p.poly([(x - 18, y + 6), (x - 17, y - 10), (x - 6, y - 19), (x + 6, y - 19), (x + 17, y - 10), (x + 18, y + 6),
            (x + 12, y - 3), (x + 8, y + 1), (x + 3, y - 5), (x - 2, y + 1), (x - 7, y - 4), (x - 12, y + 1)], hair)
    eye(p, x - 7, y + 6, (240, 92, 160, 255))
    eye(p, x + 7, y + 6, (240, 92, 160, 255))
    p.oval(x - 11.5, y + 12, 2.6, 1.4, (255, 140, 150, 190))
    p.oval(x + 11.5, y + 12, 2.6, 1.4, (255, 140, 150, 190))
    p.arc(x, y + 12, 2.6, 2, 10, 170, (150, 50, 70, 255), 1)
    blossom(p, x + 14, y - 12, 8, .3)


def cat(p, x, y):
    fur, line = (255, 246, 250, 255), (88, 50, 96, 255)
    for side in (-1, 1):
        p.poly([(x + side * 18, y - 1), (x + side * 17, y - 21), (x + side * 4, y - 12)], fur)
        p.poly([(x + side * 15, y - 7), (x + side * 14.5, y - 16), (x + side * 8, y - 11)], (255, 160, 196, 255))
    p.oval(x, y + 3, 20, 16.5, fur)
    eye(p, x - 8, y + 2, (90, 190, 240, 255))
    eye(p, x + 8, y + 2, (90, 190, 240, 255))
    p.poly([(x - 1.6, y + 7), (x + 1.6, y + 7), (x, y + 9)], (255, 120, 160, 255))
    p.arc(x - 2, y + 9, 2, 2, 0, 180, line, 1)
    p.arc(x + 2, y + 9, 2, 2, 0, 180, line, 1)
    p.oval(x - 14, y + 9, 2.8, 1.5, (255, 150, 180, 200))
    p.oval(x + 14, y + 9, 2.8, 1.5, (255, 150, 180, 200))


def anime(name, fill, art, light, rng):
    w, h = fill.w, fill.h
    fill.rect(0, 0, w, h, WHITE, 14)
    if name == 'FPS':
        chibi(art, 28, 29)
        petal(art, 216, 44, 9, 1, (255, 190, 220, 230))
    elif name == 'CPS':
        cat(art, 28, 30)
        petal(art, 214, 18, 9, 2.4, (255, 190, 220, 230))
    elif name == 'SPACE':
        blossom(art, 18, 24, 15, .2)
        blossom(art, 218, 20, 15, .6)
        for x, y, a in ((48, 32, 1), (72, 16, 2.4), (168, 34, 4), (192, 14, .5)):
            petal(art, x, y, 9, a, (255, 190, 220, 220))
    else:
        right = name in ('D', 'RMB', 'W')
        blossom(art, w - 14 if right else 14, 14, 16, rng.random())
        blossom(art, 12 if right else w - 12, h - 12, 11, rng.random())
        petal(art, 16 if right else w - 16, 20, 8, rng.random() * 6, (255, 190, 220, 210))
        sparkle(art, w - 14 if right else 14, h - 17, 6, (255, 240, 250, 230))
    light.frame(1.5, WHITE, 2.5, 13)
    light.glow(4, .9)


# ------------------------------------------------------------ halloween
def web(p, x, y, dx, dy, size):
    color = (214, 200, 226, 170)
    ends = [(math.cos(a), math.sin(a)) for a in (0, math.pi / 6, math.pi / 3, math.pi / 2)]
    for cx, cy in ends:
        p.line([(x, y), (x + dx * cx * size, y + dy * cy * size)], color, 1)
    for ring in (.35, .62, .88):
        points = []
        for i, (cx, cy) in enumerate(ends):
            points.append((x + dx * cx * size * ring, y + dy * cy * size * ring))
            if i < 3:
                mx, my = (cx + ends[i + 1][0]) / 2, (cy + ends[i + 1][1]) / 2
                points.append((x + dx * mx * size * ring * .86, y + dy * my * size * ring * .86))
        p.line(points, color, 1)


def bat(p, x, y, size, color=(126, 74, 176, 255)):
    half = [(0, -.25), (.12, -.5), (.2, -.2), (.55, -.5), (1, -.35), (.86, .2), (.62, .05), (.42, .34), (.22, .12), (0, .5)]
    p.poly([(x + a * size, y + b * size) for a, b in half] + [(x - a * size, y + b * size) for a, b in reversed(half)], color)
    p.dot(x - size * .07, y - size * .12, size * .045, (255, 220, 90, 255))
    p.dot(x + size * .07, y - size * .12, size * .045, (255, 220, 90, 255))


def pumpkin(p, x, y, s=1.0):
    p.rect(x - 3 * s, y - 22 * s, x + 3 * s, y - 12 * s, (92, 140, 62, 255), 2)
    for off, color in ((-11, (214, 96, 16, 255)), (11, (214, 96, 16, 255)), (-5, (238, 120, 24, 255)),
                       (5, (238, 120, 24, 255)), (0, (255, 142, 38, 255))):
        p.oval(x + off * s, y + 2 * s, 10 * s, 16 * s, color)
    glow = (255, 232, 110, 255)
    for side in (-1, 1):
        p.poly([(x + side * 4 * s, y), (x + side * 13 * s, y + s), (x + side * 9 * s, y - 7 * s)], glow)
    p.poly([(x + a * s, y + b * s) for a, b in ((-14, 5), (-8, 8), (-5, 5.5), (-2, 9), (2, 9), (5, 5.5), (8, 8), (14, 5),
                                               (9, 13), (4, 15), (2, 12), (-2, 12), (-4, 15), (-9, 13))], glow)


def ghost(p, x, y, s=1.0):
    body = (240, 236, 250, 235)
    p.oval(x, y - 4 * s, 9 * s, 10 * s, body)
    p.poly([(x + a * s, y + b * s) for a, b in ((-9, -4), (9, -4), (10, 11), (6, 8), (3, 12), (0, 8), (-3, 12), (-6, 8), (-10, 11))], body)
    p.oval(x - 3.4 * s, y - 4 * s, 1.7 * s, 2.4 * s, (40, 20, 54, 255))
    p.oval(x + 3.4 * s, y - 4 * s, 1.7 * s, 2.4 * s, (40, 20, 54, 255))
    p.oval(x, y + 1.6 * s, 1.6 * s, 2 * s, (40, 20, 54, 255))


def halloween(name, fill, art, light, rng):
    w, h = fill.w, fill.h
    fill.rect(0, 0, w, h, WHITE, 5)
    if name == 'FPS':
        pumpkin(art, 27, 30)
        web(art, w - 2, 2, -1, 1, 34)
    elif name == 'CPS':
        bat(art, 30, 30, 23)
        web(art, w - 2, 2, -1, 1, 34)
    elif name == 'SPACE':
        pumpkin(art, 20, 25, .78)
        ghost(art, 217, 24, 1.05)
        bat(art, 58, 28, 12)
        bat(art, 178, 28, 12)
    elif name in ('W', 'LMB'):
        web(art, 2, 2, 1, 1, 34)
        bat(art, w - 15, h - 13, 12)
    elif name in ('D', 'A'):
        web(art, w - 2, 2, -1, 1, 34)
        (ghost if name == 'D' else pumpkin)(art, 14, h - 15, .8 if name == 'D' else .55)
    else:
        web(art, w - 2, 2, -1, 1, 34)
        bat(art, 15, h - 13, 12)
    # slime dripping from the top edge
    light.frame(.5, WHITE, 2, 5)
    light.rect(1, 0, w - 1, 4, WHITE, 2)
    x = 8.0
    while x < w - 8:
        length = rng.choice((6, 8, 11, 14)) if h > 60 else rng.choice((5, 7, 9))
        light.rect(x, 0, x + 4, length, WHITE, 2)
        x += rng.uniform(9, 17)
    light.glow(3, .6)


# ------------------------------------------------------------- new year
def flake(p, x, y, r, color=(226, 244, 255, 220)):
    for i in range(6):
        a = i * math.pi / 3 + .26
        cx, cy = math.cos(a), math.sin(a)
        p.line([(x, y), (x + cx * r, y + cy * r)], color, max(1, r * .13))
        for side in (-1, 1):
            b = a + side * .8
            p.line([(x + cx * r * .55, y + cy * r * .55),
                    (x + cx * r * .55 + math.cos(b) * r * .36, y + cy * r * .55 + math.sin(b) * r * .36)],
                   color, max(1, r * .1))


def snowcap(p, w, depth, rng):
    x = 0.0
    p.rect(0, 0, w, depth * .55, (190, 218, 240, 255), 3)
    while x < w:
        r = rng.uniform(4, 9)
        drop = rng.uniform(.5, 1) * depth
        p.oval(min(w - 3, x + r / 2), drop * .35 + 1.5, r, drop * .65, (190, 218, 240, 255))
        p.oval(min(w - 3, x + r / 2), drop * .35, r, drop * .6, (250, 253, 255, 255))
        x += r * 1.1
    p.rect(0, 0, w, depth * .45, (250, 253, 255, 255), 3)


def tree(p, x, y, s=1.0):
    p.rect(x - 3 * s, y + 14 * s, x + 3 * s, y + 22 * s, (120, 76, 44, 255))
    for top, half, bottom, color in ((0, 17, 16, (28, 112, 66, 255)), (-9, 14, 6, (36, 132, 78, 255)),
                                     (-18, 10, -4, (48, 152, 92, 255))):
        p.poly([(x, y + top * s), (x + half * s, y + bottom * s), (x - half * s, y + bottom * s)], color)
    for bx, by, color in ((-8, 12, (255, 84, 84, 255)), (5, 9, (255, 214, 82, 255)), (-3, 2, (104, 196, 255, 255)),
                          (7, 1, (255, 84, 84, 255)), (0, -8, (255, 214, 82, 255)), (10, 14, (104, 196, 255, 255))):
        p.dot(x + bx * s, y + by * s, 2 * s, color)
    star = [(math.sin(i * math.pi / 5) * (5 if i % 2 == 0 else 2.2), -math.cos(i * math.pi / 5) * (5 if i % 2 == 0 else 2.2))
            for i in range(10)]
    p.poly(spin(x, y - 18 * s, star, 0, s), (255, 224, 92, 255))


def bauble(p, x, y, r, color):
    p.rect(x - r * .22, y - r * 1.3, x + r * .22, y - r * .85, (240, 204, 96, 255), 1)
    p.dot(x, y, r, color)
    p.oval(x, y + r * .1, r * .98, r * .2, (255, 255, 255, 120))
    p.oval(x - r * .35, y - r * .4, r * .22, r * .3, (255, 255, 255, 220))


def new_year(name, fill, art, light, rng):
    w, h = fill.w, fill.h
    fill.rect(0, 0, w, h, WHITE, 8)
    if name == 'FPS':
        tree(art, 28, 31)
    elif name == 'CPS':
        bauble(art, 28, 36, 14, (222, 52, 64, 255))
    elif name == 'SPACE':
        bauble(art, 18, 29, 9, (222, 52, 64, 255))
        bauble(art, 218, 29, 9, (240, 186, 62, 255))
        flake(art, 50, 27, 9)
        flake(art, 186, 27, 9)
    else:
        left = name in ('A', 'LMB', 'S')
        flake(art, 14 if left else w - 14, h - 21, 11)
        flake(art, w - 11 if left else 11, 28, 7)
    snowcap(art, w, 13 if h > 60 else 9, rng)
    # garland along the bottom edge, the bulbs take the lighting colour
    light.frame(.75, WHITE, 1.5, 8)
    count = max(4, round(w / 19))
    for i in range(count):
        x = (i + .5) * w / count
        light.oval(x, h - 6 - 2 * math.sin(i * 2.1), 2.7, 3.7, WHITE)
    light.glow(3.5, 1.0)


# ------------------------------------------------------------ star wars
def saber(p, light, x0, y, x1, blade):
    """Energy sword lying from x0 to x1. The blade is tinted by the lighting when blade is None."""
    step = 1 if x1 > x0 else -1
    a, b = sorted((x0, x0 + step * 20))
    p.rect(a, y - 2.6, b, y + 2.6, (150, 156, 168, 255), 1)
    for i in range(3):
        gx = x0 + step * (4 + i * 4)
        p.rect(gx - .9, y - 2.6, gx + .9, y + 2.6, (52, 56, 66, 255))
    p.rect(min(x0 + step * 17, x0 + step * 20), y - 3.6, max(x0 + step * 17, x0 + step * 20), y + 3.6, (206, 210, 220, 255), 1)
    a, b = sorted((x0 + step * 21, x1))
    if blade is None:
        light.rect(a, y - 2, b, y + 2, WHITE, 2)
        return
    for grow, alpha in ((4, 40), (3, 70), (2, 130), (1, 220)):
        p.rect(a - grow / 2, y - 1.4 - grow, b + grow, y + 1.4 + grow, blade + (alpha,), 1.4 + grow)
    p.rect(a, y - 1.4, b, y + 1.4, WHITE, 1.4)


def planet(p, x, y, r):
    p.arc(x, y, r * 1.75, r * .5, 180, 360, (190, 164, 122, 255), 2.4)
    p.dot(x, y, r, (196, 122, 74, 255))
    p.oval(x, y - r * .3, r * .93, r * .16, (226, 164, 110, 255))
    p.oval(x, y + r * .32, r * .92, r * .14, (158, 88, 56, 255))
    p.oval(x - r * .35, y - r * .45, r * .25, r * .2, (255, 214, 170, 150))
    p.arc(x, y, r * 1.75, r * .5, 0, 180, (226, 202, 158, 255), 2.4)


def ship(p, x, y):
    p.poly([(x + 22, y), (x - 8, y - 5), (x - 14, y), (x - 8, y + 5)], (196, 202, 214, 255))
    p.poly([(x + 4, y - 3), (x - 12, y - 18), (x - 17, y - 18), (x - 9, y - 3)], (134, 142, 160, 255))
    p.poly([(x + 4, y + 3), (x - 12, y + 18), (x - 17, y + 18), (x - 9, y + 3)], (134, 142, 160, 255))
    p.oval(x + 4, y, 5, 2.4, (92, 190, 250, 255))
    p.oval(x - 17, y, 5, 2.6, (255, 150, 60, 230))
    p.oval(x - 16, y, 2.6, 1.4, (255, 240, 190, 255))


def star_wars(name, fill, art, light, rng):
    w, h = fill.w, fill.h
    cut = 9
    shape = [(cut, 0), (w, 0), (w, h - cut), (w - cut, h), (0, h), (0, cut)]
    fill.poly(shape, WHITE)
    for _ in range(w * h // 330):
        art.dot(rng.uniform(4, w - 4), rng.uniform(4, h - 4), rng.choice((.6, .8, 1.2)),
                (255, 255, 255, rng.randint(110, 240)))
    if name == 'FPS':
        planet(art, 30, 28, 14)
    elif name == 'CPS':
        ship(art, 30, 28)
    elif name == 'LMB':
        saber(art, light, 14, h - 11, w - 14, (60, 150, 255))
    elif name == 'RMB':
        saber(art, light, w - 14, h - 11, 14, (255, 50, 50))
    elif name == 'SPACE':
        saber(art, light, 14, 32, w - 14, (70, 220, 90) if art.ss < 1 else None)
    else:
        sparkle(art, w - 13, 14, 6, (190, 220, 255, 240))
    inner = [(cut + .5, 1), (w - 1, 1), (w - 1, h - cut - .5), (w - cut - .5, h - 1), (1, h - 1), (1, cut + .5)]
    light.line(inner + inner[:2], WHITE, 2)
    light.glow(4, .9)


def smooth(path):
    with open(path + '.mcmeta', 'w', newline='\n') as meta:
        meta.write('{"texture": {"blur": true, "clamp": true}}\n')


def shift_edge(layers, side, start, length, depth, w, h):
    """Moves a piece of the edge out (or in when depth is negative) together with its border."""
    band = 12
    dx, dy = {'t': (0, -1), 'b': (0, 1), 'l': (-1, 0), 'r': (1, 0)}[side]
    near = {'t': MARGIN, 'b': MARGIN + h - band, 'l': MARGIN, 'r': MARGIN + w - band}[side]
    box = (start, near, start + length, near + band) if side in 'tb' else (near, start, near + band, start + length)
    half = band // 2
    edge = {'t': (0, 0, length, half), 'b': (0, half, length, band),
            'l': (0, 0, half, length), 'r': (half, 0, band, length)}[side]
    for layer in layers:
        piece = layer.crop(box)
        if depth > 0:
            layer.paste(piece, (box[0] + dx * depth, box[1] + dy * depth))
            continue
        border = piece.crop(edge)
        layer.paste((255, 255, 255, 0), (box[0] + edge[0], box[1] + edge[1], box[0] + edge[2], box[1] + edge[3]))
        layer.paste(border, (box[0] + edge[0] + dx * depth, box[1] + edge[1] + dy * depth))


def roughen(layers, key, w, h, rng):
    """Breaks the straight outline: steps, notches and a few loose pixels."""
    outer = OUTER[key]
    for side in 'tblr':
        along = w if side in 'tb' else h
        free = side in outer
        count = max(1, round(along / (34 if free else 52) + rng.uniform(-.6, .6)))
        for i in range(count):  # one piece per section keeps them apart
            length = rng.choice((4, 6, 8, 10, 14))
            low = 12 + (along - 24) * i / count
            high = 12 + (along - 24) * (i + 1) / count - length
            if high <= low:
                continue
            start = int(rng.uniform(low, high)) // 2 * 2 + MARGIN
            if rng.random() < .3:
                shift_edge(layers, side, start, length, -rng.choice((2, 2, 4)), w, h)
                continue
            depth = rng.choice((2, 4, 4)) if free else 2
            shift_edge(layers, side, start, length, depth, w, h)
            if free and length >= 8 and rng.random() < .6:  # second, narrower step
                shift_edge(layers, side, start + 2 * rng.choice((0, 1, 2)), length - 4, depth + 2, w, h)
    for side in outer:  # loose pixels flying off
        along = w if side in 'tb' else h
        for _ in range(rng.choice((0, 1, 1, 2)) + (along > 200)):
            size = rng.choice((2, 2, 4))
            offset = MARGIN + rng.randrange(8, along - 12, 2)
            gap = 2 if size == 4 else rng.choice((2, 4))
            x, y = {'t': (offset, MARGIN - gap - size), 'b': (offset, MARGIN + h + gap),
                    'l': (MARGIN - gap - size, offset), 'r': (MARGIN + w + gap, offset)}[side]
            for layer in (layers[0], layers[2]):
                layer.paste((255, 255, 255, 210), (x, y, x + size, y + size))


def build(name, paint):
    sheet = Image.new('RGBA', (1024, 512), (255, 255, 255, 0))
    for key, (u, v, w, h) in CELLS.items():
        rng = random.Random(name + key)
        fill, art, light = Pen(w, h), Pen(w, h), Pen(w, h)
        paint(key, fill, art, light, rng)
        mask = fill.img.getchannel('A')
        art.clip(mask)
        light.clip(mask)
        layers = []
        for index, pen in enumerate((fill, art, light)):
            image = pen.done()
            if index != 1:  # tinted layers stay pure white, only the alpha matters
                white = Image.new('RGBA', image.size, (255, 255, 255, 0))
                white.putalpha(image.getchannel('A'))
                image = white
            framed = Image.new('RGBA', (w + 2 * MARGIN, h + 2 * MARGIN), (255, 255, 255, 0))
            framed.paste(image, (MARGIN, MARGIN))
            layers.append(framed)
        if name not in CLEAN:
            roughen(layers, key, w, h, random.Random(key + name))
        for index, layer in enumerate(layers):
            sheet.paste(layer, (u + index * LAYER, v))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + '.png')
    sheet.save(path, optimize=True)
    smooth(path)


def build_framed(name, paint):
    sheet = Image.new('RGBA', (1024, 512), (0, 0, 0, 0))
    for key, (u, v, w, h) in CELLS.items():
        fill, art, light = PixelPen(w, h), PixelPen(w, h), PixelPen(w, h)
        paint(key, fill, art, light, random.Random(name + key))
        for index, layer in enumerate(frames.layers(name, key, art.done())):
            sheet.paste(layer.resize((layer.width * 2, layer.height * 2), Image.NEAREST), (u + index * LAYER, v))
    folder = os.path.join(OUT, '..', 'pixel')
    os.makedirs(folder, exist_ok=True)
    sheet.save(os.path.join(folder, name + '.png'), optimize=True)


if __name__ == '__main__':
    for theme in (anime, halloween, new_year, star_wars):
        build(theme.__name__, theme)
        build_framed(theme.__name__, theme)
    for scene in scenes.FRAMED:
        build(scene.__name__, scenes.painter(scene))
        build_framed(scene.__name__, scenes.painter(scene))
    build('professional', scenes.painter(scenes.professional))
    folder = os.path.join(OUT, '..', 'pets')
    os.makedirs(folder, exist_ok=True)
    for name in pets.PETS:
        pets.sheet(name).save(os.path.join(folder, name + '.png'), optimize=True)
