"""Styles painted as one picture that continues across all the keys.

A scene is a function (part, art, light, rng). For part 'KEYS' the canvas covers the whole
keyboard block, for 'FPS' and 'CPS' it is a single counter with an icon at the left end.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

from pen import WHITE, spin

PLACES = {'W': (80, 0), 'A': (0, 80), 'S': (80, 80), 'D': (160, 80), 'LMB': (0, 160), 'RMB': (120, 160), 'SPACE': (0, 240)}
WIDTH, HEIGHT = 236, 284
IX, IY = 28, 28  # icon centre in the counters


def fade(p, y0, y1, color, a0, a1):
    """Vertical gradient of one colour with changing opacity."""
    layer = Image.new('RGBA', p.img.size, color + (0,))
    draw = ImageDraw.Draw(layer)
    for y in range(int(y0 * p.ss), int(y1 * p.ss)):
        k = (y / p.ss - y0) / (y1 - y0)
        draw.line([(0, y), (p.w * p.ss, y)], fill=color + (int(a0 + (a1 - a0) * k),))
    p.img.alpha_composite(layer)


def halo(p, x, y, r, color, strength=150):
    layer = Image.new('RGBA', p.img.size, color + (0,))
    ImageDraw.Draw(layer).ellipse([(x - r * .55) * p.ss, (y - r * .55) * p.ss, (x + r * .55) * p.ss, (y + r * .55) * p.ss],
                                  fill=color + (strength,))
    p.img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(r * .28 * p.ss)))


def painter(scene):
    cache = {}

    def paint(key, fill, art, light, rng):
        w, h = fill.w, fill.h
        scene.shape(fill)
        if key in PLACES:
            if 'art' not in cache:
                cache['art'] = type(fill)(WIDTH, HEIGHT)
                cache['light'] = type(fill)(WIDTH, HEIGHT)
                scene('KEYS', cache['art'], cache['light'], random.Random(scene.__name__))
            x, y = PLACES[key]
            box = tuple(int(v * fill.ss) for v in (x, y, x + w, y + h))
            art.img = cache['art'].img.crop(box)
            light.img = cache['light'].img.crop(box)
        else:
            scene(key, art, light, rng)
        scene.border(light, rng)
    return paint


def style(shape, border):
    def wrap(scene):
        scene.shape, scene.border = shape, border
        return scene
    return wrap


def rounded(r):
    return lambda p: p.rect(0, 0, p.w, p.h, WHITE, r)


# --------------------------------------------------------- neon city
def city_shape(p):
    p.poly([(0, 0), (p.w - 12, 0), (p.w, 12), (p.w, p.h), (12, p.h), (0, p.h - 12)], WHITE)


def city_border(p, rng):
    pts = [(1, 1), (p.w - 12.5, 1), (p.w - 1, 12.5), (p.w - 1, p.h - 1), (12.5, p.h - 1), (1, p.h - 12.5)]
    p.line(pts + pts[:2], WHITE, 1.6)
    p.line([(1, 2), (22, 2)], WHITE, 3)
    p.line([(p.w - 22, p.h - 2), (p.w - 1, p.h - 2)], WHITE, 3)
    p.glow(4, 1)


@style(city_shape, city_border)
def neon_city(part, art, light, rng):
    if part != 'KEYS':
        fade(art, 10, 56, (190, 30, 140), 0, 110)
        x = 60
        while x < 236:
            w, top = rng.randint(10, 22), rng.randint(24, 46)
            art.rect(x, top, x + w, 56, (22, 14, 48, 255))
            for wy in range(top + 4, 54, 6):
                for wx in range(x + 3, x + w - 3, 5):
                    if rng.random() < .4:
                        art.rect(wx, wy, wx + 2, wy + 2.5, rng.choice([(70, 230, 255, 170), (255, 90, 190, 170)]))
            x += w + 2
        if part == 'FPS':  # noodles to go
            art.line([(32, 26), (46, 6)], (255, 214, 120, 255), 2)
            art.line([(37, 27), (50, 10)], (255, 214, 120, 255), 2)
            for i in range(4):
                art.arc(14 + i * 9, 27, 6, 6, 180, 360, (255, 224, 140, 255), 2.4)
            art.oval(20, 24, 5, 4, (255, 246, 230, 255))
            art.oval(20, 24, 2.4, 2, (255, 170, 40, 255))
            art.poly([(8, 27), (48, 27), (42, 45), (14, 45)], (255, 56, 120, 255))
            art.rect(6, 26, 50, 30, (255, 120, 170, 255), 2)
            art.rect(18, 45, 38, 48, (190, 30, 90, 255), 1)
            art.line([(14, 37), (20, 34), (26, 38), (32, 34), (42, 37)], (90, 240, 255, 255), 1.8)
        else:  # chip
            for i in range(4):
                o = 17 + i * 7.3
                for a, b in (((o, 8), (o, 48)), ((8, o - .5), (48, o - .5))):
                    art.line([a, b], (90, 240, 255, 255), 2)
            art.rect(13, 13, 43, 43, (28, 20, 62, 255), 4)
            art.rect(17, 17, 39, 39, (255, 70, 170, 255), 3)
            art.rect(19.5, 19.5, 36.5, 36.5, (40, 18, 70, 255), 2)
            art.poly([(30, 20), (22, 30), (27.5, 30), (25, 37), (34, 26.5), (28.5, 26.5)], (255, 236, 110, 255))
        return
    fade(art, 60, 284, (200, 30, 140), 0, 150)
    halo(art, 190, 104, 46, (255, 80, 180), 170)
    art.dot(190, 104, 24, (255, 120, 190, 150))
    for color, low, high, seed_step in (((48, 24, 88, 255), 96, 170, 0), ((22, 14, 48, 255), 150, 214, 1)):
        x = -4
        while x < WIDTH:
            w, top = rng.randint(18, 34), rng.randint(low, high)
            art.rect(x, top, x + w, HEIGHT, color)
            if rng.random() < .5:
                art.line([(x + w / 2, top), (x + w / 2, top - 12)], color, 1.5)
                art.dot(x + w / 2, top - 12, 1.5, (255, 70, 90, 255))
            for wy in range(top + 5, 236, 7):
                for wx in range(x + 4, x + w - 4, 6):
                    if rng.random() < (.22 if seed_step else .3):
                        art.rect(wx, wy, wx + 2.5, wy + 3, rng.choice(
                            [(70, 230, 255, 150), (255, 90, 190, 150), (255, 220, 120, 140)]))
            x += w + rng.randint(1, 6)
    # the tall tower under W
    art.poly([(110, 80), (114, 26), (122, 26), (126, 80)], (48, 24, 88, 255))
    art.rect(104, 60, 132, 66, (48, 24, 88, 255), 2)
    art.line([(118, 26), (118, 8)], (110, 70, 170, 255), 2)
    halo(art, 118, 9, 9, (255, 60, 90), 255)
    art.dot(118, 9, 2, (255, 170, 180, 255))
    # signs
    for x, y, color in ((6, 166, (255, 70, 170)), (222, 166, (70, 230, 255)), (6, 86, (70, 230, 255))):
        halo(art, x + 4, y + 14, 20, color, 170)
        art.rect(x, y, x + 9, y + 32, (18, 10, 34, 255), 2)
        for i in range(4):
            art.rect(x + 2, y + 3 + i * 7, x + 7, y + 7 + i * 7, color + (255,), 1)
    # wet road
    art.rect(0, 240, WIDTH, HEIGHT, (14, 10, 34, 255))
    for _ in range(60):
        x, y = rng.uniform(0, WIDTH), rng.uniform(262, 282)
        art.rect(x, y, x + rng.uniform(5, 22), y + 1.4, rng.choice([(70, 230, 255), (255, 80, 180), (255, 200, 110)]) + (120,), .6)
    for _ in range(110):
        x, y = rng.uniform(0, 240), rng.uniform(-8, 280)
        art.line([(x, y), (x - 2.5, y + 9)], (180, 220, 255, 70), .8)


# --------------------------------------------------------------- ink
def ink_border(p, rng):
    for corners in ([(3, 3), (p.w - 3, 2.5)], [(p.w - 3, 2), (p.w - 2.5, p.h - 3)],
                    [(p.w - 2, p.h - 3), (3, p.h - 2.5)], [(2.5, p.h - 2), (3, 3)]):
        (x0, y0), (x1, y1) = corners
        n = int(math.hypot(x1 - x0, y1 - y0) / 1.5)
        for i in range(n + 1):
            k = i / n
            p.dot(x0 + (x1 - x0) * k + rng.uniform(-.4, .4), y0 + (y1 - y0) * k + rng.uniform(-.4, .4),
                  1.7 - k * .9 + rng.uniform(-.25, .25), WHITE)


def range_of_hills(p, base, height, color, rng, bottom):
    points, y = [(0, bottom)], base
    for x in range(0, WIDTH + 8, 8):
        y = base - height * (.5 + .5 * math.sin(x * .031 + base)) * (.75 + .25 * math.sin(x * .11 + height)) + rng.uniform(-3, 3)
        points.append((x, y))
    p.poly(points + [(WIDTH, bottom)], color)


@style(rounded(3), ink_border)
def ink(part, art, light, rng):
    black, red = (30, 27, 30, 255), (204, 48, 40, 255)
    if part != 'KEYS':
        for i in range(5):
            art.oval(150 + i * 18, 52 - i % 2 * 4, 22, 9, (60, 60, 70, 34))
        if part == 'FPS':  # paper lantern
            art.line([(28, 2), (28, 9)], black, 1.6)
            art.oval(28, 27, 16, 17, red)
            for dx in (5, 11):
                art.arc(28, 27, dx, 17, 0, 360, (150, 26, 24, 255), 1)
            art.rect(20, 8, 36, 12, black, 1)
            art.rect(20, 42, 36, 46, black, 1)
            art.line([(28, 46), (28, 53)], (214, 160, 60, 255), 2)
        else:  # brush circle
            for i in range(150):
                a = -1.9 + i / 150 * 5.8
                art.dot(28 + math.cos(a) * 17, 28 + math.sin(a) * 17, 3.4 * (1 - i / 175) + rng.uniform(-.3, .3), black)
            art.dot(28, 28, 5.5, red)
        return
    art.dot(140, 22, 17, (214, 58, 46, 235))
    range_of_hills(art, 150, 62, (90, 96, 110, 70), rng, 240)
    range_of_hills(art, 180, 60, (70, 74, 86, 90), rng, 240)
    range_of_hills(art, 222, 44, (44, 46, 56, 130), rng, 250)
    fade(art, 188, 236, (239, 230, 210), 0, 200)
    # pine branch
    art.line([(-4, 92), (16, 90), (34, 97), (56, 92)], black, 3)
    art.line([(16, 90), (26, 84)], black, 2)
    for x, y in ((12, 88), (26, 84), (36, 95), (52, 91)):
        for i in range(13):
            a = math.pi + math.pi * i / 12
            art.line([(x, y), (x + math.cos(a) * 9, y + math.sin(a) * 8)], (36, 52, 46, 255), .9)
    for x, y, s in ((92, 14, 5), (104, 22, 4), (180, 90, 5), (194, 96, 4)):
        art.arc(x - s, y, s, s * .7, 200, 340, black, 1.3)
        art.arc(x + s, y, s, s * .7, 200, 340, black, 1.3)
    # bamboo
    for x, top in ((226, 162), (214, 176)):
        y = 240
        while y > top:
            art.rect(x - 2.2, y - 17, x + 2.2, y - 1, (54, 74, 62, 255), 1.5)
            y -= 18
        for dy, d in ((4, -1), (18, 1), (30, -1)):
            art.poly([(x, top + dy), (x + d * 13, top + dy + 6), (x + d * 5, top + dy + 7)], (44, 62, 52, 255))
    # water strokes, boat and seal
    for y in (264, 270, 276):
        x = rng.uniform(0, 14)
        while x < 200:
            w = rng.uniform(14, 40)
            art.line([(x, y), (x + w, y)], (60, 66, 80, 120), 1.2)
            x += w + rng.uniform(8, 20)
    art.poly([(22, 262), (64, 262), (56, 270), (30, 270)], black)
    art.poly([(42, 246), (42, 261), (58, 261)], (120, 110, 100, 255))
    art.rect(208, 253, 228, 273, red, 2)
    for a, b in (((212, 258), (224, 258)), ((218, 257), (218, 269)), ((212, 264), (224, 264)), ((213, 269), (223, 269))):
        art.line([a, b], (250, 236, 220, 255), 1.5)


# --------------------------------------------------------- synthwave
def synth_border(p, rng):
    p.frame(1, WHITE, 1.4, 2)
    p.rect(1, p.h - 4, p.w - 1, p.h - 1, WHITE, 1)
    p.glow(5, 1.1)


def palm(p, x, y, height, lean, s=1.0):
    dark = (28, 8, 52, 255)
    top = (x + lean, y - height)
    p.line([(x, y), (x + lean * .3, y - height * .5), top], dark, 3 * s)
    for a in (-2.9, -2.4, -1.75, -1.2, -.6, -.1):
        ex, ey = top[0] + math.cos(a) * 17 * s, top[1] + math.sin(a) * 10 * s + 6 * s
        mx, my = top[0] + math.cos(a) * 10 * s, top[1] + math.sin(a) * 10 * s - 2 * s
        p.poly([top, (mx, my - 2 * s), (ex, ey), (mx, my + 2 * s)], dark)


def striped_sun(p, x, y, r):
    layer = type(p)(p.w, p.h)
    for i in range(int(r * 2 * p.ss)):
        k = i / (r * 2 * p.ss)
        yy = y - r + i / p.ss
        gap = (yy - y) / r
        if gap > 0 and (yy - y) % (r / 5) < gap * r / 7:
            continue
        half = math.sqrt(max(0, r * r - (yy - y) ** 2))
        layer.line([(x - half, yy), (x + half, yy)], (255, int(214 - 150 * k), int(80 + 90 * k), 255), .5)
    p.img.alpha_composite(layer.img)


@style(rounded(2), synth_border)
def synthwave(part, art, light, rng):
    if part != 'KEYS':
        for i in range(-9, 10):
            art.line([(150 + i * 7, 34), (150 + i * 24, 56)], (255, 60, 200, 110), 1)
        for y in (34, 38, 44, 52):
            art.line([(56, y), (236, y)], (255, 60, 200, 110), 1)
        if part == 'FPS':  # cassette
            art.rect(6, 13, 50, 44, (255, 92, 190, 255), 4)
            art.rect(10, 16, 46, 34, (255, 236, 200, 255), 2)
            for i, color in enumerate(((255, 180, 60), (255, 100, 90), (150, 70, 220))):
                art.rect(10, 17 + i * 2.6, 46, 19 + i * 2.6, color + (255,))
            for x in (19, 37):
                art.dot(x, 29, 4.6, (36, 14, 66, 255))
                art.dot(x, 29, 1.9, WHITE)
            art.poly([(15, 44), (18, 37), (38, 37), (41, 44)], (120, 40, 150, 255))
        else:
            striped_sun(art, IX, 28, 20)
            palm(art, 34, 50, 26, -4, .8)
        return
    for _ in range(46):
        art.dot(rng.uniform(0, WIDTH), rng.uniform(0, 130), rng.uniform(.5, 1.2), (255, 255, 255, rng.randint(90, 220)))
    fade(art, 70, 178, (255, 40, 160), 0, 130)
    striped_sun(art, 118, 118, 54)
    for points in ([(0, 178), (0, 138), (20, 118), (40, 146), (56, 130), (84, 178)],
                   [(236, 178), (236, 128), (214, 144), (196, 120), (174, 152), (160, 178)]):
        art.poly(points, (46, 14, 86, 255))
        art.line(points[1:], (90, 220, 255, 255), 1.4)
        for px, py in points[2:-1]:
            art.line([(px, py), (px + 7, 178)], (90, 220, 255, 90), .9)
    art.rect(0, 178, WIDTH, HEIGHT, (30, 6, 62, 255))
    for i in range(-14, 15):
        art.line([(118 + i * 9, 178), (118 + i * 44, HEIGHT)], (255, 70, 210, 170), 1.2)
    y, gap = 178.0, 4.0
    while y < HEIGHT:
        art.line([(0, y), (WIDTH, y)], (255, 70, 210, 170), 1.2)
        y += gap
        gap *= 1.33
    palm(art, 8, 238, 62, 8)
    palm(art, 228, 238, 66, -10)


# ----------------------------------------------------------- forest
def forest_border(p, rng):
    def side(x0, y0, x1, y1):
        length = math.hypot(x1 - x0, y1 - y0)
        n = int(length / 2)
        nx, ny = (y1 - y0) / length, -(x1 - x0) / length
        pts = []
        for i in range(n + 1):
            k, wave = i / n, math.sin(i * .42) * 1.4
            pts.append((x0 + (x1 - x0) * k + nx * wave, y0 + (y1 - y0) * k + ny * wave))
        p.line(pts, WHITE, 1.5)
        for i in range(4, n - 2, 7):
            d = 1 if i // 7 % 2 else -1
            a = math.atan2(y1 - y0, x1 - x0) + d * .9
            p.poly(spin(pts[i][0], pts[i][1], [(0, 0), (3, -2), (7, 0), (3, 2)], a), WHITE)
    side(3, 4, p.w - 3, 4)
    side(p.w - 4, 3, p.w - 4, p.h - 3)
    side(p.w - 3, p.h - 4, 3, p.h - 4)
    side(4, p.h - 3, 4, 3)


def mushroom(p, x, y, s, cap, glow=None):
    if glow:
        halo(p, x, y - 9 * s, 17 * s, glow, 150)
    p.rect(x - 2.4 * s, y - 9 * s, x + 2.4 * s, y, (236, 226, 204, 255), 1.6 * s)
    p.poly([(x + math.cos(a) * 9 * s, y - 8 * s - math.sin(a) * 9 * s) for a in [math.pi * i / 16 for i in range(17)]], cap)
    for dx, dy, r in ((-4, -11, 1.3), (1, -14, 1.6), (5, -10.5, 1.1)):
        p.dot(x + dx * s, y + dy * s, r * s, (255, 250, 236, 255))


@style(rounded(9), forest_border)
def forest(part, art, light, rng):
    if part != 'KEYS':
        for x, r in ((150, 18), (180, 24), (214, 20)):
            art.dot(x, 64, r, (30, 74, 50, 255))
        for _ in range(5):
            x, y = rng.uniform(150, 226), rng.uniform(8, 36)
            halo(art, x, y, 7, (230, 255, 120), 220)
            art.dot(x, y, 1, (250, 255, 200, 255))
        if part == 'FPS':
            mushroom(art, 34, 47, 1.0, (232, 140, 60, 255))
            mushroom(art, 21, 48, 1.75, (208, 56, 50, 255))
        else:  # acorn
            art.poly([(IX + math.cos(a) * 13, 28 + math.sin(a) * 20) for a in [math.pi * i / 20 for i in range(21)]], (204, 140, 66, 255))
            art.oval(IX - 5, 34, 2, 7, (238, 184, 110, 255))
            art.line([(28, 14), (31, 5)], (104, 70, 40, 255), 3)
            art.oval(IX, 22, 16, 9, (124, 82, 46, 255))
            for i in range(5):
                art.arc(16 + i * 6, 22, 3.4, 4, 0, 180, (86, 54, 30, 255), 1)
        return
    fade(art, 0, 200, (110, 190, 150), 70, 0)
    halo(art, 142, 16, 24, (240, 255, 220), 150)
    art.dot(142, 16, 9, (240, 250, 220, 230))
    for x, w, color in ((44, 13, (20, 56, 44, 255)), (92, 10, (22, 62, 48, 255)), (172, 15, (20, 56, 44, 255)),
                        (208, 9, (22, 62, 48, 255))):
        art.poly([(x, 0), (x + w, 0), (x + w + 5, 240), (x - 5, 240)], color)
        for y in (30, 96, 130):
            art.line([(x + w / 2, y + 16), (x + w / 2 + (16 if y % 4 else -16), y)], color, 3)
    for x, y, r in ((0, 82, 20), (30, 76, 16), (232, 80, 22), (84, 0, 14), (200, 76, 14)):
        for _ in range(7):
            art.dot(x + rng.uniform(-r, r) * .7, y + rng.uniform(-r, r) * .5, r * .5, rng.choice(
                [(30, 92, 62, 255), (38, 108, 70, 255), (26, 78, 56, 255)]))
    art.poly([(0, 226), (60, 218), (118, 230), (180, 217), (236, 226), (236, 284), (0, 284)], (26, 66, 42, 255))
    for x, y in ((104, 236), (134, 236), (56, 236), (190, 236)):
        for a in (-.9, -.45, 0, .45, .9):
            art.poly(spin(x, y, [(-1.4, 0), (1.4, 0), (0, -15)], a), (56, 138, 78, 255))
    mushroom(art, 17, 232, 1.1, (90, 200, 220, 255), (90, 230, 255))
    mushroom(art, 222, 232, 1.2, (170, 110, 230, 255), (190, 120, 255))
    mushroom(art, 16, 280, 1.4, (208, 56, 50, 255))
    mushroom(art, 32, 281, .9, (232, 140, 60, 255))
    mushroom(art, 214, 280, 1.3, (90, 200, 220, 255), (90, 230, 255))
    for x in range(48, 196, 9):
        art.poly([(x, 284), (x + 2, 284), (x + rng.uniform(-3, 5), 272 - rng.uniform(0, 5))], (56, 138, 78, 255))
    for _ in range(17):
        x, y = rng.uniform(4, 232), rng.uniform(60, 262)
        halo(art, x, y, 7, (230, 255, 120), 230)
        art.dot(x, y, 1.1, (250, 255, 200, 255))


# ------------------------------------------------------------ dragon
def dragon_shape(p):
    pts, n = [], int(p.w / 14)
    p.rect(0, 3, p.w, p.h, WHITE, 5)
    for i in range(n):  # spikes along the top
        x = (i + .5) * p.w / n
        pts = [(x - 5, 5), (x, 0), (x + 5, 5)]
        p.poly(pts, WHITE)


def dragon_border(p, rng):
    # glowing cracks that grow from the edges
    for side in range(4):
        for _ in range(2 if side % 2 == 0 and p.w > 100 else 1):
            x, y, a = ((rng.uniform(12, p.w - 12), p.h, -1.57), (0, rng.uniform(18, p.h - 10), 0),
                       (rng.uniform(12, p.w - 12), 3, 1.57), (p.w, rng.uniform(18, p.h - 10), 3.14))[side]
            pts = [(x, y)]
            for _ in range(5):
                a2 = a + rng.uniform(-.9, .9)
                x, y = x + math.cos(a2) * 4.2, y + math.sin(a2) * 3.4
                pts.append((x, y))
            for i in range(len(pts) - 1):
                p.line(pts[i:i + 2], WHITE, 2.4 - i * .4)
    p._paint(lambda d: d.rounded_rectangle([p.ss, 4 * p.ss, (p.w - 1) * p.ss, (p.h - 1) * p.ss], 4 * p.ss, outline=WHITE, width=5))
    p.glow(4, 1.2)


def scales(p, y0, y1, rng):
    row, y = 0, y1
    while y > y0 - 12:
        for x in range(-8 + row % 2 * 8, p.w + 16, 16):
            tone = rng.randint(-10, 12)
            p.dot(x, y, 9.4, (46 + tone // 2, 8, 14, 255))
            p.dot(x, y - 1, 8.4, (104 + tone, 22 + tone // 3, 26, 255))
            p.arc(x, y - 1, 7, 7, 40, 110, (170 + tone, 56, 40, 255), 1.1)
        y -= 9
        row += 1


def coin(p, x, y, s):
    p.oval(x, y + 1, 5.4 * s, 3 * s, (160, 100, 20, 255))
    p.oval(x, y, 5.4 * s, 3 * s, (250, 196, 60, 255))
    p.oval(x, y, 3.4 * s, 1.7 * s, (255, 224, 120, 255))


@style(dragon_shape, dragon_border)
def dragon(part, art, light, rng):
    scales(art, 0, HEIGHT if part == 'KEYS' else 60, rng)
    if part != 'KEYS':
        fade(art, 0, 56, (20, 4, 8), 60, 150)
        if part == 'FPS':  # eye
            art.oval(IX, 28, 22, 15, (30, 6, 10, 255))
            halo(art, IX, 28, 26, (255, 150, 30), 200)
            art.poly([(8, 28), (18, 18), (28, 14.5), (38, 18), (48, 28), (38, 38), (28, 41), (18, 38)], (255, 186, 40, 255))
            art.dot(IX, 28, 11, (255, 110, 20, 255))
            art.oval(IX, 28, 3, 11.5, (20, 4, 8, 255))
            art.dot(IX - 5, 23, 2.2, (255, 250, 220, 255))
        else:  # flame
            halo(art, IX, 32, 28, (255, 110, 20), 190)
            for s, color in ((1, (232, 60, 24, 255)), (.68, (255, 146, 36, 255)), (.38, (255, 232, 130, 255))):
                pts = [(0, -46), (9, -32), (8, -26), (14, -31), (18, -14), (12, -2), (0, 2), (-12, -2), (-17, -14), (-12, -26), (-7, -20), (-6, -34)]
                art.poly([(IX + x * s, 48 + y * s) for x, y in pts], color)
        return
    fade(art, 0, 284, (16, 2, 8), 70, 130)
    halo(art, 118, 292, 120, (255, 120, 30), 150)
    # hoard
    for y in range(262, 290, 5):
        for x in range(-4, 242, 9):
            top = 268 - 9 * math.sin(x * .035 + .4) ** 2
            if y > top:
                coin(art, x + rng.uniform(-2, 2), y, 1)
    for x, y, color in ((24, 266, (70, 200, 255)), (208, 262, (90, 230, 130)), (170, 272, (230, 80, 220))):
        art.poly([(x - 8, y), (x - 4, y - 7), (x + 4, y - 7), (x + 8, y), (x, y + 10)], color + (255,))
        art.poly([(x - 4, y), (x - 2, y - 6), (x + 2, y - 6), (x + 4, y)], (255, 255, 255, 130))
    for _ in range(34):
        art.dot(rng.uniform(0, 236), rng.uniform(20, 240), rng.uniform(.6, 1.6), (255, rng.randint(130, 210), 60, 230))


# ----------------------------------------------------------- heaven
def heaven_border(p, rng):
    p.frame(1, WHITE, 2, 13)
    p.frame(4.5, (255, 255, 255, 130), .9, 10)
    p.glow(3, .5)


def cloud(p, x, y, s, color=(255, 255, 255, 255), shade=(206, 222, 246, 255)):
    puffs = ((-15, 0, 8), (-6, -6, 10), (6, -8, 11), (16, -1, 8), (0, 1, 10))
    for dx, dy, r in puffs:
        p.dot(x + dx * s, y + (dy + 2.4) * s, r * s, shade)
    for dx, dy, r in puffs:
        p.dot(x + dx * s, y + dy * s, r * s, color)


def wing(p, x, y, s, d, color=(255, 255, 255, 255), edge=(214, 176, 96, 255)):
    for i in range(5):
        a = -.15 - i * .27
        feather = [(0, -2.6), (13 - i * 1.4, -3), (17 - i * 1.6, 0), (13 - i * 1.4, 2.4), (0, 2.6)]
        pts = [(x + d * (px - x), py) for px, py in spin(x, y, feather, a, s)]
        p.poly(pts, color)
        p.line(pts[1:4], edge, .9)


@style(rounded(14), heaven_border)
def heaven(part, art, light, rng):
    gold, deep = (244, 196, 88, 255), (206, 150, 52, 255)
    if part != 'KEYS':
        cloud(art, 214, 58, 1.1)
        cloud(art, 170, 62, .9)
        if part == 'FPS':  # winged halo
            wing(art, 33, 36, 1.2, 1, (232, 240, 255, 255))
            wing(art, 23, 36, 1.2, -1, (232, 240, 255, 255))
            art.arc(28, 27, 12, 5.5, 0, 360, deep, 4.4)
            art.arc(28, 26, 12, 5.5, 0, 360, (255, 224, 120, 255), 3)
        else:  # harp
            art.line([(17, 45), (15, 14)], gold, 4)
            art.line([(15, 14), (22, 9), (31, 15), (40, 11)], gold, 4)
            art.line([(40, 11), (38, 27), (29, 40), (17, 46)], deep, 4)
            for i in range(5):
                art.line([(20 + i * 3.6, 14 + (i % 3)), (20 + i * 3.6, 42 - i * 4)], (255, 246, 214, 255), 1)
            art.dot(15, 13, 3, (255, 232, 150, 255))
        return
    fade(art, 0, 150, (120, 176, 250), 150, 0)
    fade(art, 120, 284, (255, 214, 150), 0, 130)
    halo(art, 118, 4, 62, (255, 244, 190), 230)
    for x0, x1 in ((112, 20), (116, 86), (121, 156), (126, 226)):
        art.poly([(x0, -4), (x0 + 5, -4), (x1 + 20, 220), (x1 - 8, 220)], (255, 248, 210, 70))
    # gate between the clouds
    for x in (92, 144):
        art.rect(x - 5, 96, x + 5, 176, (250, 246, 238, 255), 1)
        art.rect(x - 7, 92, x + 7, 98, gold, 1)
        art.dot(x, 88, 4.4, gold)
    art.arc(118, 112, 21, 21, 180, 360, gold, 2.6)
    for x in range(100, 140, 6):
        top = 112 - math.sqrt(max(0, 21 ** 2 - (x - 118) ** 2))
        art.line([(x, top), (x, 176)], (244, 196, 88, 190), 1.6)
    for x, y, s in ((24, 100, .7), (212, 96, .8), (100, 66, .55)):
        cloud(art, x, y, s, (255, 255, 255, 230))
    for x, y, s in ((16, 176, 1.2), (70, 182, 1.1), (118, 178, 1), (168, 184, 1.2), (220, 176, 1.2),
                    (0, 226, 1.4), (48, 236, 1.2), (104, 232, 1.4), (150, 238, 1.2), (204, 230, 1.5)):
        cloud(art, x, y, s)
    fade(art, 222, 240, (255, 255, 255), 0, 170)
    for x, y, s in ((20, 282, 1.1), (62, 286, 1), (172, 286, 1), (214, 282, 1.1)):
        cloud(art, x, y, s)
    for x, y in ((14, 128), (220, 136), (146, 14), (92, 30)):
        art.poly([(x, y - 5), (x + 1.2, y - 1.2), (x + 5, y), (x + 1.2, y + 1.2), (x, y + 5), (x - 1.2, y + 1.2),
                  (x - 5, y), (x - 1.2, y - 1.2)], (255, 224, 120, 255))


# ------------------------------------------------------------- hell
def hell_shape(p):
    p.poly([(0, 7), (7, 0), (p.w * .5, 2), (p.w - 7, 0), (p.w, 7), (p.w - 2, p.h * .5), (p.w, p.h - 7),
            (p.w - 7, p.h), (p.w * .5, p.h - 2), (7, p.h), (0, p.h - 7), (2, p.h * .5)], WHITE)


def hell_border(p, rng):
    w, h = p.w, p.h
    pts = [(1, 7.5), (7.5, 1), (w * .5, 3), (w - 7.5, 1), (w - 1, 7.5), (w - 3, h * .5), (w - 1, h - 7.5),
           (w - 7.5, h - 1), (w * .5, h - 3), (7.5, h - 1), (1, h - 7.5), (3, h * .5)]
    p.line(pts + pts[:2], WHITE, 2)
    for x, y, dx, dy in ((2, 2, 1, 1), (w - 2, 2, -1, 1), (2, h - 2, 1, -1), (w - 2, h - 2, -1, -1)):
        p.poly([(x, y + dy * 13), (x + dx * 5, y + dy * 5), (x + dx * 13, y)], WHITE)
    p.glow(3.5, .9)


def flames(p, x0, x1, base, height, rng):
    for scale, color in ((1, (196, 30, 24, 255)), (.68, (255, 104, 30, 255)), (.38, (255, 206, 84, 255))):
        pts, x = [(x0, base)], x0
        state = random.Random(int(x0 + base))
        while x < x1:
            step = state.uniform(8, 14)
            tip = height * state.uniform(.55, 1) * scale
            pts += [(x + step * .55, base - tip), (x + step, base - height * .18 * scale)]
            x += step
        p.poly(pts + [(x1 + 14, base)], color)


def skull(p, x, y, s, horns=False):
    bone, dark = (236, 220, 196, 255), (40, 10, 14, 255)
    if horns:
        for d in (-1, 1):
            p.poly([(x + d * 7 * s, y - 7 * s), (x + d * 17 * s, y - 9 * s), (x + d * 18 * s, y - 20 * s),
                    (x + d * 24 * s, y - 7 * s), (x + d * 17 * s, y - s), (x + d * 9 * s, y)], (150, 116, 92, 255))
    p.oval(x, y - 3 * s, 11 * s, 10 * s, bone)
    p.rect(x - 6 * s, y + 2 * s, x + 6 * s, y + 12 * s, bone, 2 * s)
    p.oval(x - 4.5 * s, y - 2 * s, 3.2 * s, 3.4 * s, dark)
    p.oval(x + 4.5 * s, y - 2 * s, 3.2 * s, 3.4 * s, dark)
    if horns:
        p.dot(x - 4.5 * s, y - 2 * s, 1.4 * s, (255, 90, 40, 255))
        p.dot(x + 4.5 * s, y - 2 * s, 1.4 * s, (255, 90, 40, 255))
    p.poly([(x, y + 2 * s), (x - 1.6 * s, y + 5 * s), (x + 1.6 * s, y + 5 * s)], dark)
    for i in (-1, 0, 1):
        p.line([(x + i * 3 * s, y + 8 * s), (x + i * 3 * s, y + 12 * s)], dark, .9 * s)


def chain(p, x, y0, y1):
    y, flat = y0, False
    while y < y1:
        if flat:
            p.line([(x, y), (x, y + 6)], (112, 96, 104, 255), 1.8)
        else:
            p.arc(x, y + 3.4, 2.6, 4.4, 0, 360, (136, 118, 126, 255), 1.5)
        y += 5.4
        flat = not flat


@style(hell_shape, hell_border)
def hell(part, art, light, rng):
    if part != 'KEYS':
        fade(art, 16, 56, (200, 20, 20), 0, 120)
        flames(art, 150, 240, 58, 22, rng)
        if part == 'FPS':
            skull(art, 28, 30, 1.05, True)
        else:  # trident
            iron, shine = (170, 60, 56, 255), (255, 140, 110, 255)
            art.line([(28, 50), (28, 10)], iron, 3.4)
            art.line([(16, 14), (16, 25), (22, 30), (34, 30), (40, 25), (40, 14)], iron, 3.2)
            for x, y in ((16, 6), (28, 3), (40, 6)):
                art.poly([(x, y), (x + 4.6, y + 9), (x, y + 7.4), (x - 4.6, y + 9)], shine)
        return
    fade(art, 0, 284, (190, 16, 24), 20, 150)
    halo(art, 118, 122, 70, (255, 50, 26), 220)
    # rock spires, far then near
    for color, low, high, seed in (((74, 12, 22, 255), 86, 150, 3), ((40, 8, 16, 255), 126, 206, 5)):
        state = random.Random(seed)
        x = -10
        while x < WIDTH + 10:
            w = state.uniform(16, 34)
            middle = abs(x + w / 2 - 118) < 34
            top = (low + 62 if middle else state.uniform(low, high))
            art.poly([(x - 5, 242), (x + w * .35, top + 16), (x + w * .5, top), (x + w * .62, top + 20), (x + w + 6, 242)], color)
            x += w * .72
    # gate with a burning passage
    art.poly([(86, 160), (90, 104), (100, 88), (118, 82), (136, 88), (146, 104), (150, 160)], (30, 6, 14, 255))
    art.poly([(97, 160), (99, 110), (108, 98), (118, 94), (128, 98), (137, 110), (139, 160)], (150, 14, 20, 255))
    halo(art, 118, 140, 30, (255, 120, 40), 230)
    for d in (-1, 1):
        art.poly([(118 + d * 20, 90), (118 + d * 34, 84), (118 + d * 32, 66), (118 + d * 42, 88), (118 + d * 30, 104)], (30, 6, 14, 255))
    for x, end in ((90, 44), (148, 58), (12, 126), (224, 118), (226, 196)):
        chain(art, x, 80 * (end > 78) + 80 * (end > 158) - 3, end)
    flames(art, -6, 242, 240, 26, rng)
    flames(art, -6, 242, 290, 24, rng)
    skull(art, 18, 266, .78)
    skull(art, 218, 266, .78)
    for _ in range(40):
        art.dot(rng.uniform(0, 236), rng.uniform(8, 240), rng.uniform(.6, 1.5), (255, rng.randint(90, 190), 50, 230))


# ------------------------------------------------------- spider-man
def spider_border(p, rng):
    p.frame(1, WHITE, 2, 6)


def big_web(p, cx, cy, radius, spokes, color, turn=0.0):
    angles = [turn + i * math.tau / spokes for i in range(spokes)]
    for a in angles:
        p.line([(cx, cy), (cx + math.cos(a) * radius, cy + math.sin(a) * radius)], color, 1.3)
    r = 11.0
    while r < radius:
        for i, a in enumerate(angles):
            b = angles[(i + 1) % spokes] + (math.tau if i == spokes - 1 else 0)
            pts = []
            for k in range(7):
                t = k / 6
                sag = 1 - .17 * math.sin(t * math.pi)
                pts.append((cx + math.cos(a + (b - a) * t) * r * sag, cy + math.sin(a + (b - a) * t) * r * sag))
            p.line(pts, color, 1.1)
        r *= 1.34


def spider(p, x, y, s, color):
    p.oval(x, y - 5 * s, 3.4 * s, 4 * s, color)
    p.oval(x, y + 5 * s, 4.6 * s, 7.6 * s, color)
    for d in (-1, 1):
        for pts in ([(2, -5), (9, -12), (8, -20)], [(3, -3), (13, -7), (17, -14)],
                    [(3, 0), (13, 4), (17, 13)], [(2, 3), (8, 11), (8, 21)]):
            p.line([(x + d * a * s, y + b * s) for a, b in pts], color, 1.9 * s)


@style(rounded(6), spider_border)
def spider_man(part, art, light, rng):
    line, blue = (52, 6, 16, 170), (28, 54, 140, 255)
    if part != 'KEYS':
        art.poly([(176, 0), (240, 0), (240, 60), (148, 60)], blue)
        art.line([(176, -2), (148, 58)], (14, 18, 50, 255), 2.4)
        for x, top in ((166, 36), (184, 22), (202, 32), (220, 16)):
            art.rect(x, top, x + 15, 60, (18, 32, 92, 255))
            for y in range(top + 4, 56, 7):
                art.rect(x + 4, y, x + 6.5, y + 3, (255, 224, 130, 150))
                art.rect(x + 9, y, x + 11.5, y + 3, (255, 224, 130, 80))
        if part == 'FPS':
            big_web(art, 28, 28, 60, 12, (52, 6, 16, 110))
            spider(art, 28, 28, 1.05, (18, 12, 26, 255))
        else:  # ball of web on a thread
            big_web(art, 28, 28, 60, 12, (52, 6, 16, 110))
            art.line([(36, 20), (52, 2)], (240, 244, 255, 255), 2)
            art.dot(27, 29, 14, (190, 200, 222, 255))
            art.dot(26, 28, 12.6, (244, 247, 255, 255))
            for i in range(4):
                art.arc(26, 28, 3 + i * 3.2, 12.4, 60 * i, 60 * i + 170, (150, 162, 192, 255), 1.1)
                art.arc(26, 28, 12.4, 3 + i * 3.2, 40 * i, 40 * i + 150, (150, 162, 192, 255), 1.1)
        return
    # blue panels on the sides like on a costume, a web over the red part
    big_web(art, 118, 118, 230, 16, line, .1)
    for d in (0, 1):
        def side(points):
            return [(236 - x if d else x, y) for x, y in points]
        art.poly(side([(-2, 98), (34, 80), (22, 122), (46, 160), (30, 206), (62, 242), (-2, 242)]), blue)
        art.line(side([(34, 80), (22, 122), (46, 160), (30, 206), (62, 242)]), (14, 18, 50, 255), 2.4)
        for x, top in ((-3, 196), (10, 180), (24, 206)):
            art.poly(side([(x, top), (x + 11, top), (x + 11, 240), (x, 240)]), (18, 32, 92, 255))
            for y in range(top + 5, 236, 8):
                art.dot(side([(x + 5.5, y)])[0][0], y, 1.3, (255, 224, 130, 190))
    spider(art, 218, 262, .82, (18, 12, 26, 255))
    art.line([(218, 240), (218, 250)], (240, 244, 255, 220), 1.2)


# ----------------------------------------------------- professional
def quiet_border(p, rng):
    p.frame(.5, (255, 255, 255, 46), 1, 7)
    if p.h > 60:  # a short accent under the letter
        p.rect(p.w / 2 - 8, p.h - 11, p.w / 2 + 8, p.h - 9, (255, 255, 255, 200), 1)


@style(rounded(7), quiet_border)
def professional(part, art, light, rng):
    if part == 'KEYS':
        return
    if part == 'FPS':  # display
        light._paint(lambda d: d.rounded_rectangle([16 * light.ss, 17 * light.ss, 40 * light.ss, 34 * light.ss], 3 * light.ss, outline=WHITE, width=2 * light.ss))
        light.rect(27, 34, 29, 39, WHITE)
        light.rect(22, 38, 34, 40, WHITE, 1)
    else:  # mouse
        light._paint(lambda d: d.rounded_rectangle([20 * light.ss, 14 * light.ss, 36 * light.ss, 42 * light.ss], 8 * light.ss, outline=WHITE, width=2 * light.ss))
        light.rect(27, 19, 29, 25, WHITE, 1)


# -------------------------------------------------------- minecraft
ORB = ['...oooo...', '.oogggdoo.', '.oglllgdo.', 'ogllkklgdo', 'oglkkkklgo', 'oglkkkklgo', 'odglkklgdo', '.odglllgo.', '.oodgggoo.', '...oooo...']
FLASK = ['...bbb...', '...bwb...', '...bwb...', '..bw.wb..', '.bw...wb.', 'bwppppppb', 'bpmppmppb', 'bppppmppb', '.bpppppb.', '..bbbbb..']
PIXELS = {'o': (16, 46, 44, 255), 'g': (52, 168, 130, 255), 'd': (26, 100, 84, 255), 'l': (150, 240, 190, 255), 'k': (18, 26, 34, 255),
          'b': (214, 222, 240, 255), 'w': (150, 166, 200, 200), 'p': (226, 60, 150, 255), 'm': (255, 170, 214, 255)}


def pixel_border(p, rng):
    for i in range(0, p.w, 4):
        for y in (0, p.h - 4):
            p.rect(i, y, i + 4, y + 4, (255, 255, 255, rng.choice((130, 180, 235))))
    for i in range(4, p.h - 4, 4):
        for x in (0, p.w - 4):
            p.rect(x, i, x + 4, i + 4, (255, 255, 255, rng.choice((130, 180, 235))))


@style(rounded(0), pixel_border)
def minecraft(part, art, light, rng):
    """Obsidian around a portal, lava underneath."""
    w, h = art.w, art.h
    cx, cy = (118, 120) if part == 'KEYS' else (150, 28)
    for y in range(0, h, 4):
        for x in range(0, w, 4):
            dx, dy = (x + 2 - cx) / (92 if part == 'KEYS' else 120), (y + 2 - cy) / (104 if part == 'KEYS' else 40)
            r = math.hypot(dx, dy)
            if r < 1 + rng.uniform(-.07, .07):
                v = .5 + .5 * math.sin(math.atan2(dy, dx) * 2 + r * 9)
                v = max(0, min(1, v * .8 + rng.uniform(0, .25)))
                art.rect(x, y, x + 4, y + 4, (int(62 + 110 * v), int(14 + 50 * v), int(130 + 110 * v), 215))
            else:
                art.rect(x, y, x + 4, y + 4, rng.choice([(20, 14, 34), (28, 20, 46), (14, 10, 24), (44, 32, 72)]) + (235,))
    if part != 'KEYS':
        art.rect(0, 0, 52, h, (20, 14, 34, 255))
        for y in range(0, h, 4):
            for x in range(0, 56, 4):
                if rng.random() < .3:
                    art.rect(x, y, x + 4, y + 4, (40, 30, 64, 255))
        rows = ORB if part == 'FPS' else FLASK
        for j, row in enumerate(rows):
            for i, char in enumerate(row):
                if char != '.':
                    art.rect(8 + i * 4, 8 + j * 4, 12 + i * 4, 12 + j * 4, PIXELS[char])
        return
    for x in range(0, w, 4):
        crust = 268 + 4 * rng.choice((0, 0, 1))
        for y in range(240, 284, 4):
            if y >= crust:
                art.rect(x, y, x + 4, y + 4, rng.choice([(255, 150, 30), (255, 190, 60), (240, 100, 20)]) + (255,))
            else:
                art.rect(x, y, x + 4, y + 4, rng.choice([(92, 30, 34), (110, 38, 40), (74, 22, 28)]) + (255,))
    # weeping blocks
    for x, y in ((8, 88), (64, 84), (224, 100), (12, 172), (100, 224), (220, 220), (88, 8), (144, 60)):
        for dy, a in ((0, 255), (4, 220), (8, 140)):
            art.rect(x, y + dy, x + 4, y + dy + 4, (190, 80, 255, a))


FRAMED = (minecraft, neon_city, ink, synthwave, forest, dragon, heaven, hell, spider_man)
