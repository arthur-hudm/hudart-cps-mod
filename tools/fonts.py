"""Letters and numbers for the HD look. All of them share one set of skeletons,
every style walks along them with its own pen."""
import math
import os
import random
import sys
from dataclasses import dataclass
from PIL import Image, ImageChops, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets',
                   'hudartcps', 'textures', 'font')
CHARS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'
COLUMNS = 9
SIZES = (64, 32, 16)  # height of a capital letter, small copies keep small text clean
DRAW = 256  # letters are drawn at this height and scaled down

# x and y go from 0 to 1, a third value marks a corner that the style may round or cut
S = 1
GLYPHS = {
    'A': [[(0, 1), (.5, 0), (1, 1)], [(.17, .66), (.83, .66)]],
    'B': [[(0, .48), (.9, .48, S), (.9, 0, S), (0, 0), (0, 1), (1, 1, S), (1, .48, S), (.3, .48)]],
    'C': [[(1, .24), (1, 0, S), (0, 0, S), (0, 1, S), (1, 1, S), (1, .76)]],
    'D': [[(0, 0), (1, 0, S), (1, 1, S), (0, 1), (0, 0)]],
    'E': [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, .49), (.8, .49)]],
    'F': [[(1, 0), (0, 0), (0, 1)], [(0, .5), (.8, .5)]],
    'G': [[(1, .22), (1, 0, S), (0, 0, S), (0, 1, S), (1, 1, S), (1, .55), (.58, .55)]],
    'H': [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .49), (1, .49)]],
    'I': [[(.5, 0), (.5, 1)]],
    'J': [[(1, 0), (1, 1, S), (0, 1, S), (0, .72)]],
    'K': [[(0, 0), (0, 1)], [(1, 0), (.06, .56)], [(.36, .4), (1, 1)]],
    'L': [[(0, 0), (0, 1), (1, 1)]],
    'M': [[(0, 1), (0, 0), (.5, .62), (1, 0), (1, 1)]],
    'N': [[(0, 1), (0, 0), (1, 1), (1, 0)]],
    'O': [[(.5, 0), (1, 0, S), (1, 1, S), (0, 1, S), (0, 0, S), (.5, 0)]],
    'P': [[(0, 1), (0, 0), (1, 0, S), (1, .56, S), (0, .56)]],
    'Q': [[(.5, 0), (1, 0, S), (1, 1, S), (0, 1, S), (0, 0, S), (.5, 0)], [(.6, .7), (1.02, 1.04)]],
    'R': [[(0, 1), (0, 0), (1, 0, S), (1, .54, S), (0, .54)], [(.48, .54), (1, 1)]],
    'S': [[(1, .22), (1, 0, S), (0, 0, S), (0, .49, S), (1, .49, S), (1, 1, S), (0, 1, S), (0, .78)]],
    'T': [[(0, 0), (1, 0)], [(.5, 0), (.5, 1)]],
    'U': [[(0, 0), (0, 1, S), (1, 1, S), (1, 0)]],
    'V': [[(0, 0), (.5, 1), (1, 0)]],
    'W': [[(0, 0), (.24, 1), (.5, .25), (.76, 1), (1, 0)]],
    'X': [[(0, 0), (1, 1)], [(1, 0), (0, 1)]],
    'Y': [[(0, 0), (.5, .52), (1, 0)], [(.5, .52), (.5, 1)]],
    'Z': [[(0, 0), (1, 0), (0, 1), (1, 1)]],
    '0': [[(.5, 0), (1, 0, S), (1, 1, S), (0, 1, S), (0, 0, S), (.5, 0)]],
    '1': [[(.12, .22), (.58, 0), (.58, 1)]],
    '2': [[(0, .24), (0, 0, S), (1, 0, S), (1, .5, S), (0, 1), (1, 1)]],
    '3': [[(0, .18), (0, 0, S), (.95, 0, S), (.95, .48, S), (.36, .48)],
          [(.36, .48), (1, .48, S), (1, 1, S), (0, 1, S), (0, .82)]],
    '4': [[(.72, 1), (.72, 0), (0, .7), (1, .7)]],
    '5': [[(.94, 0), (.08, 0), (.05, .42), (1, .42, S), (1, 1, S), (0, 1, S), (0, .82)]],
    '6': [[(.95, .18), (.95, 0, S), (0, 0, S), (0, 1, S), (1, 1, S), (1, .45, S), (.05, .45)]],
    '7': [[(0, 0), (1, 0), (.36, 1)]],
    '8': [[(.5, 0), (.94, 0, S), (.94, .47, S), (.06, .47, S), (.06, 0, S), (.5, 0)],
          [(.5, .47), (1, .47, S), (1, 1, S), (0, 1, S), (0, .47, S), (.5, .47)]],
    '9': [[(.05, .82), (.05, 1, S), (1, 1, S), (1, 0, S), (0, 0, S), (0, .55, S), (.95, .55)]],
    '_': [[(0, .5), (1, .5)]],
}
# A with a flat top for the technical styles
FLAT_A = [[(0, 1), (0, 0, S), (1, 0, S), (1, 1)], [(0, .6), (1, .6)]]
WIDTHS = {'I': .3, 'M': 1.3, 'W': 1.42, 'L': .84, 'E': .86, 'F': .84, 'J': .84, 'T': .98, 'O': 1.08, 'Q': 1.08}


@dataclass
class Style:
    width: float = .62      # width of a normal letter without its stroke
    weight: float = .16     # stroke thickness
    corner: float = .5      # size of soft corners
    cut: bool = False       # cut the corners instead of rounding them
    pen: str = 'round'      # round, flat (straight ends, sharp corners) or broad
    angle: float = 0        # broad pen: its direction
    thin: float = .4        # broad pen: thickness across its direction
    slant: float = 0
    taper: float = 0        # how much the ends get thinner
    wobble: float = 0
    serif: float = 0
    flat_a: bool = False
    spacing: float = .1
    face: object = None     # brightness by position, 0 to 1
    glow: bool = False
    edge: float = .07       # width of the outline behind the letter


def fade(top, bottom):
    return lambda x, y: top + (bottom - top) * y


def metal(x, y):
    """Bright sky over a dark horizon, like on polished gold."""
    return .92 + .08 * (y / .5) if y < .5 else .78 + .2 * ((y - .5) / .5)


def snow(x, y):
    return 1 if y < .3 + .055 * math.sin(x * 15) + .03 * math.sin(x * 34) else .86


def slices(x, y):
    return 0 if y > .5 and (y - .5) % .145 < .042 else 1 - .22 * y


def bevel(x, y):
    return 1 if y < .5 else .8


STYLES = {
    'anime': Style(width=.6, weight=.2, corner=.5, face=fade(1, .88), spacing=.09),
    'halloween': Style(width=.56, weight=.215, corner=.42, pen='broad', angle=65, thin=.62, taper=.7, wobble=.035,
                       spacing=.1, face=fade(1, .84)),
    'new_year': Style(width=.6, weight=.19, corner=.5, face=snow),
    'minecraft': Style(width=.6, weight=.2, corner=.14, cut=True, pen='flat', flat_a=True, face=bevel, spacing=.1),
    'star_wars': Style(width=.72, weight=.17, corner=.3, pen='flat', flat_a=True, spacing=.08),
    'neon_city': Style(width=.6, weight=.115, corner=.24, cut=True, pen='flat', flat_a=True, glow=True, spacing=.13),
    'ink': Style(width=.62, weight=.23, corner=.5, pen='broad', angle=-48, thin=.38, taper=.45, wobble=.022),
    'synthwave': Style(width=.64, weight=.17, corner=.16, cut=True, pen='flat', slant=.2, face=slices),
    'forest': Style(width=.58, weight=.17, corner=.5, taper=.3, wobble=.04, spacing=.1, face=fade(1, .82)),
    'dragon': Style(width=.6, weight=.215, corner=.3, cut=True, pen='broad', angle=20, thin=.62, serif=.13, face=metal,
                    spacing=.13),
    'heaven': Style(width=.64, weight=.17, corner=.5, pen='broad', angle=0, thin=.42, serif=.11, spacing=.14),
    'hell': Style(width=.58, weight=.23, corner=.26, cut=True, pen='broad', angle=35, thin=.62, taper=.85, wobble=.012,
                  face=fade(1, .86), spacing=.1),
    'spider_man': Style(width=.52, weight=.2, corner=.2, pen='flat', slant=.16, spacing=.08),
    'professional': Style(width=.6, weight=.125, corner=.5, pen='flat', spacing=.13),
}


def trace(points, style, w, h):
    """Turns a skeleton into evenly spaced points, soft corners become curves or cuts."""
    spots = [(p[0] * w, p[1] * h) for p in points]
    path = [spots[0]]
    for i in range(1, len(points)):
        x, y = spots[i]
        if len(points[i]) < 3 or i == len(points) - 1:
            path.append((x, y))
            continue
        ends = []
        for other in (spots[i - 1], spots[i + 1]):
            dx, dy = other[0] - x, other[1] - y
            length = math.hypot(dx, dy)
            edge = i - 1 if other is spots[i - 1] else i + 1
            free = length / 2 if len(points[edge]) == 3 else length * .92
            reach = min(style.corner * h * 1.05, free)
            ends.append((x + dx / length * reach, y + dy / length * reach))
        (ax, ay), (bx, by) = ends
        if style.cut:
            path += ends
            continue
        k = .5523
        c, d = (ax + (x - ax) * k, ay + (y - ay) * k), (bx + (x - bx) * k, by + (y - by) * k)
        for step in range(25):
            t = step / 24
            u = 1 - t
            path.append(tuple(u ** 3 * a + 3 * u * u * t * m + 3 * u * t * t * n + t ** 3 * b
                              for a, m, n, b in ((ax, c[0], d[0], bx), (ay, c[1], d[1], by))))
    even = []
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        length = math.hypot(bx - ax, by - ay)
        if length < .01:
            continue
        count = max(1, int(length / 2))
        even += [(ax + (bx - ax) * s / count, ay + (by - ay) * s / count) for s in range(count)]
    even.append(path[-1])
    return even


def ribbon(draw, points, style, w, x0, y0, thick):
    """A stroke of constant thickness with straight ends and mitred corners."""
    path = []
    for spot in trace(points, style, w, DRAW - thick):
        spot = (spot[0] + x0, spot[1] + y0)
        if not path or math.dist(path[-1], spot) > .01:
            path.append(spot)
    r = thick / 2
    ways = [((bx - ax) / math.dist((ax, ay), (bx, by)), (by - ay) / math.dist((ax, ay), (bx, by)))
            for (ax, ay), (bx, by) in zip(path, path[1:])]
    closed = points[0] == points[-1]
    if not closed:  # the letter is cut off at its top and bottom later
        path[0] = (path[0][0] - ways[0][0] * r, path[0][1] - ways[0][1] * r)
        path[-1] = (path[-1][0] + ways[-1][0] * r, path[-1][1] + ways[-1][1] * r)
    for (ax, ay), (bx, by), (dx, dy) in zip(path, path[1:], ways):
        nx, ny = -dy * r, dx * r
        draw.polygon([(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], fill=255)
    joints = list(zip(path[1:], ways, ways[1:]))
    if closed:
        joints.append((path[0], ways[-1], ways[0]))
    for (x, y), (ax, ay), (bx, by) in joints:
        turn = ax * by - ay * bx
        if abs(turn) < 1e-6:
            continue
        side = -1 if turn > 0 else 1
        first, second = (-ay * side * r, ax * side * r), (-by * side * r, bx * side * r)
        mx, my = first[0] + second[0], first[1] + second[1]
        stretch = min(2 * r * r / max(1e-6, mx * mx + my * my), 4)
        draw.polygon([(x, y), (x + first[0], y + first[1]), (x + mx * stretch, y + my * stretch),
                      (x + second[0], y + second[1])], fill=255)


def stroke(draw, points, style, w, x0, y0, thick, rng):
    if style.pen == 'flat':
        ribbon(draw, points, style, w, x0, y0, thick)
        return
    path = trace(points, style, w, DRAW - thick)
    closed = points[0] == points[-1]
    phase = rng.uniform(0, 6)
    total = len(path)
    for i, (x, y) in enumerate(path):
        size = thick
        if style.wobble:
            size *= 1 + 3 * style.wobble * math.sin(i / 23 + phase)
            x += style.wobble * DRAW * .35 * math.sin(i / 41 + phase)
        if style.taper and not closed:
            near = min(i, total - 1 - i) / (thick * .5)
            if near < 1:
                size *= 1 - style.taper * (1 - near) ** 1.4
        x, y, r = x + x0, y + y0, size / 2
        if style.pen == 'round':
            draw.ellipse([x - r, y - r, x + r, y + r], fill=255)
        else:
            a = math.radians(style.angle)
            cx, sy = math.cos(a) * r, math.sin(a) * r
            nib = [(x + cx * math.cos(t) - sy * math.sin(t) * style.thin,
                    y + sy * math.cos(t) + cx * math.sin(t) * style.thin)
                   for t in (math.pi / 8 * n for n in range(16))]
            draw.polygon(nib, fill=255)
    if style.serif and not closed:
        for x, y in (path[0][:2], path[-1][:2]):
            low = y > DRAW * .7
            if 2 < y < DRAW - thick - 2:
                continue
            x, y = x + x0, y + y0
            out, tall = style.serif * DRAW, thick * .3
            foot = y + tall * .9 if low else y - tall * .9
            tip = y - thick * .5 if low else y + thick * .5
            draw.polygon([(x - out, foot), (x + out, foot), (x + thick * .25, tip), (x - thick * .25, tip)], fill=255)


def letter(char, style, name):
    """Shape of the letter with free space around it and the width of its body."""
    pad = DRAW // 4
    thick = style.weight * DRAW
    ratio = 1.12 if char == '_' else style.width * WIDTHS.get(char, .94 if char.isdigit() else 1)
    w = ratio * DRAW
    image = Image.new('L', (int(DRAW * 1.75), int(DRAW * 1.5)), 0)
    draw = ImageDraw.Draw(image)
    left = (image.width - w) / 2
    skeleton = FLAT_A if char == 'A' and style.flat_a else GLYPHS[char]
    rng = random.Random(name + char)
    for points in skeleton:
        stroke(draw, points, style, w, left, pad + thick / 2, thick, rng)
    if style.pen == 'flat':
        draw.rectangle([0, 0, image.width, pad - 1], fill=0)
        draw.rectangle([0, pad + DRAW, image.width, image.height], fill=0)
    if style.slant:
        image = image.transform(image.size, Image.AFFINE,
                                (1, style.slant, -style.slant * image.height / 2, 0, 1, 0), Image.BICUBIC)
    if char == 'I':
        w = thick * .2
    return image, (w + thick) / DRAW


def layers(shape, style):
    """The bright face of the letter and the outline or glow behind it."""
    pad = DRAW // 4
    alpha, tone = shape, Image.new('L', shape.size, 255)
    if style.face:
        dots = tone.load()
        for y in range(shape.height):
            for x in range(shape.width):
                dots[x, y] = int(255 * style.face(x / DRAW, min(1, max(0, (y - pad) / DRAW))))
        if style.face is slices:
            alpha = ImageChops.multiply(shape, tone.point(lambda v: 255 if v else 0))
    face = Image.merge('RGBA', (tone, tone, tone, alpha))
    grown = shape.filter(ImageFilter.GaussianBlur(style.edge * DRAW * .6)).point(lambda v: min(255, int(v * 5)))
    if style.glow:
        soft = shape.filter(ImageFilter.GaussianBlur(DRAW * .07))
        back = soft.point(lambda v: int(v * .75))
    else:
        back = grown.filter(ImageFilter.GaussianBlur(DRAW * .012))
    white = Image.new('L', shape.size, 255)
    return face, Image.merge('RGBA', (white, white, white, back))


def build(name):
    style = STYLES[name]
    sheet = Image.new('RGBA', (2048, 1024), (255, 255, 255, 0))
    widths = []
    for index, char in enumerate(CHARS):
        shape, width = letter(char, style, name)
        widths.append(width + style.spacing)
        for side, layer in enumerate(layers(shape, style)):
            top = 0
            for size in SIZES:
                w, h = size * 7 // 4, size * 3 // 2
                small = layer.resize((w, h), Image.LANCZOS)
                small.putalpha(small.getchannel('A').point(lambda v: min(255, (v + 4) // 8 * 8)))  # smaller files
                sheet.paste(small, (side * 1024 + index % COLUMNS * w, top + index // COLUMNS * h))
                top += 5 * h
    digits = max(widths[CHARS.index(d)] for d in '0123456789')  # numbers must not jump
    widths = [digits if c.isdigit() else v for c, v in zip(CHARS, widths)]
    os.makedirs(OUT, exist_ok=True)
    sheet.save(os.path.join(OUT, name + '.png'), optimize=True)
    with open(os.path.join(OUT, name + '.png.mcmeta'), 'w', newline='\n') as file:
        file.write('{"texture": {"blur": true, "clamp": true}}\n')
    with open(os.path.join(OUT, name + '.txt'), 'w', newline='\n') as file:
        file.write(' '.join('%.3f' % v for v in widths) + '\n')


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(build, sys.argv[1:] or STYLES))
