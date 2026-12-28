"""Pixel frames in the manner of cosy farming games: thick borders with a lit upper edge,
a few scratches and small decorations on the corners."""
import random
from PIL import Image, ImageDraw

MARGIN = 4  # pixels around the key, decorations stick out there

# style: outline, dark, middle and light tone of the frame, decoration for the corners
FRAMES = {
    'anime': ('5A2146', 'B8487E', 'F08AB4', 'FFC8DC', 'flower'),
    'halloween': ('2C1426', '7A3A18', 'C8691E', 'F29A34', 'pump'),
    'new_year': ('1E2C50', '5A86B4', 'A8D0EC', 'F4FCFF', 'snow'),
    'minecraft': ('1A1028', '4E2C78', '8848BC', 'C08CF0', 'gem'),
    'star_wars': ('10121E', '4A5268', '8C96AC', 'D4DCE8', 'star'),
    'neon_city': ('160C30', '3E2C80', 'D83C98', '5CE8F0', 'lamp'),
    'ink': ('2E1C18', '6E2A20', 'A83A2A', 'D86848', 'leaf'),
    'synthwave': ('200A3C', '7A2478', 'E84C9C', 'FFA85C', 'sun'),
    'forest': ('2A1C14', '5C3C22', '8E6234', 'C09450', 'mush'),
    'dragon': ('2A0C10', '7E3018', 'C8782C', 'FFCC54', 'gem2'),
    'heaven': ('7A5020', 'C89038', 'F4CC60', 'FFF2B8', 'cloud'),
    'hell': ('1C060A', '5A1418', 'A02A20', 'F0602C', 'flame'),
    'spider_man': ('14122C', '22307A', '3C58C0', '88A4F0', 'web'),
}
DECOR = {
    'flower': (['.pp.pp.', 'ppppppp', '.ppypp.', '..yyy..', '.ppypp.', 'ppppppp', '.pp.pp.'],
        {'p': 'FFB4D2', 'y': 'FFE070'}),
    'pump': (['...g...', '..gg...', '.ooooo.', 'oyooyoo', 'ooooooo', 'oyyyyyo', '.ooooo.'],
        {'g': '6CA040', 'o': 'F08424', 'y': 'FFE468'}),
    'snow': (['...w...', '.w.w.w.', '..www..', 'wwwwwww', '..www..', '.w.w.w.', '...w...'],
        {'w': 'FFFFFF'}),
    'gem': (['..ppp..', '.pwppp.', 'pwppppd', 'ppppppd', '.ppppd.', '..ppd..', '...d...'],
        {'p': 'C060F0', 'w': 'F8E0FF', 'd': '7028A8'}),
    'star': (['...y...', '...y...', '.yywyy.', 'yywwwyy', '.yywyy.', '...y...', '...y...'],
        {'y': 'FFD83C', 'w': 'FFFFFF'}),
    'lamp': (['.kkkkk.', 'kcccccc', 'kcwcwck', 'kcccccc', 'kkkkkkk', '..k.k..', '..k.k..'],
        {'k': 'E048A0', 'c': '50E8F0', 'w': 'FFFFFF'}),
    'leaf': (['r..r..r', 'rr.r.rr', '.rrorr.', 'rrooorr', '.rrorr.', '...b...', '...b...'],
        {'r': 'D8402C', 'o': 'F08848', 'b': '6A3820'}),
    'sun': (['..yyy..', '.yyyyy.', 'ooooooo', '.......', 'ppppppp', '.......', '.ppppp.'],
        {'y': 'FFE060', 'o': 'FFA050', 'p': 'FF60A8'}),
    'mush': (['..rrr..', '.rwrrr.', 'rrrrwrr', 'rwrrrrr', '..www..', '..www..', '..wwd..'],
        {'r': 'E04438', 'w': 'FFF0D0', 'd': 'C8A880'}),
    'gem2': (['..rrr..', '.rwrrr.', 'rwrrrrd', 'rrrrrrd', '.rrrrd.', '..rrd..', '...d...'],
        {'r': 'F04438', 'w': 'FFD0B0', 'd': '981C20'}),
    'cloud': (['.......', '..www..', '.wwwww.', 'wwwwwww', 'wwwwwww', 'sssssss', '.......'],
        {'w': 'FFFFFF', 's': 'C4DCF4'}),
    'flame': (['...r...', '..rr...', '..rrr.r', '.rrorrr', '.roooor', '.royyor', '..oyyo.'],
        {'r': 'E03420', 'o': 'FF8830', 'y': 'FFE468'}),
    'web': (['w..w..w', '.w.w.w.', '..www..', 'wwwwwww', '..www..', '.w.w.w.', 'w..w..w'],
        {'w': 'F0F4FF'}),
}
# where the decoration sits: horizontal side, vertical side
CORNERS = {'W': 'rt', 'A': 'lt', 'D': 'rb', 'LMB': 'lb', 'RMB': 'rt', 'SPACE': 'lb'}

GIRL = (['.....hhhhhhh.....', '...hhHHHhhhhhh...', '..hhHHhhhhhhhhp..', '.hhHhhhhhhhhpppp.', '.hhhhhhhhhhhhpyp.',
         'hhhhhhhhhhhhpppph', 'hhhhhshhhshhhhphh', 'hhhhsshhssshhhhhh', 'hhhssssssssssshhh', 'hhskkksssskkkshhh',
         'hhskwksssskwkshhh', 'hhskmksssskmkshhh', 'hhssmssssssmsshhh', 'hhrssssssssssrhhh',
         'hhhsssrrrsssshhhh', '.hhhssssssssshhh.', '.hhh.sssssss.hhh.', '..hh..ccccc..hh..'],
        dict(h='9068E8', H='C0A4FF', s='FFE2D0', k='30183C', w='FFFFFF', m='F05CA0', r='FF9CA8', p='FFB4D2', y='FFE070', c='F06CA8'))
SPIDER = (['...k.........k...', '..k...........k..', '..k..k.....k..k..', '.k..k.......k..k.', '.k..k..kkk..k..k.',
           '..k..kkkkkkk..k..', '...kkkkwkwkkkk...', '.....kkkkkkk.....', '..kkkkkkkkkkkkk..', '.k...kkkkkkk...k.',
           'k...kkkrrrkkk...k', 'k..k.kkkrkkk.k..k', '..k..kkrrrkk..k..', '..k..kkkkkkk..k..', '..k...kkkkk...k..',
           '...k...kkk...k...'],
          dict(k='181020', w='FFFFFF', r='F04040'))
ICONS = {('anime', 'FPS'): GIRL, ('spider_man', 'FPS'): SPIDER}


def rgb(code):
    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def sprite(image, rows, colors, x, y, outline=None):
    dots = {(x + i, y + j): rgb(colors[c]) for j, row in enumerate(rows) for i, c in enumerate(row) if c != '.'}
    if outline:
        for px, py in list(dots):
            for spot in ((px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)):
                dots.setdefault(spot, outline)
    for (px, py), color in dots.items():
        if 0 <= px < image.width and 0 <= py < image.height:
            image.putpixel((px, py), color)


def border(w, h, tones, rng):
    outline, dark, middle, light = tones
    image = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    r, b = w - 1, h - 1
    for inset, color in ((0, outline), (1, middle), (2, middle), (3, dark)):
        draw.rectangle([inset, inset, r - inset, b - inset], outline=color)
    draw.line([1, 1, r - 1, 1], fill=light)
    draw.line([1, 1, 1, b - 1], fill=light)
    draw.line([2, b - 1, r - 1, b - 1], fill=dark)
    draw.line([r - 1, 2, r - 1, b - 1], fill=dark)
    for _ in range((w + h) // 5):  # scratches
        x, y = rng.randrange(6, w - 8), rng.choice((2, b - 2))
        draw.line([x, y, x + rng.randrange(1, 4), y], fill=dark if rng.random() < .6 else light)
    for x, y in ((4, 4), (r - 4, 4), (4, b - 4), (r - 4, b - 4)):
        draw.point((x, y), fill=dark)
    for x, y in ((2, 2), (r - 2, 2), (2, b - 2), (r - 2, b - 2)):
        draw.point((x, y), fill=light)
    for x, y in ((0, 0), (r, 0), (0, b), (r, b)):
        image.putpixel((x, y), (0, 0, 0, 0))
    return image


def flatten(image, colors):
    """Few flat colours and hard edges."""
    alpha = image.getchannel('A').point(lambda a: 255 if a > 90 else 0)
    image = image.convert('RGB').quantize(colors, dither=0).convert('RGBA')
    image.putalpha(alpha)
    return image


def layers(name, key, art):
    """Fill, art and light pictures with the margin. Light is a grey frame that takes any colour."""
    *tones, decor = FRAMES[name]
    tones = [rgb(tone) for tone in tones]
    w, h = art.size
    size = (w + 2 * MARGIN, h + 2 * MARGIN)
    fill, picture, light = (Image.new('RGBA', size, (0, 0, 0, 0)) for _ in range(3))
    fill.paste((255, 255, 255, 255), (MARGIN + 2, MARGIN + 2, MARGIN + w - 2, MARGIN + h - 2))
    art = flatten(art, 14)
    if (name, key) in ICONS:
        rows, colors = ICONS[name, key]
        sprite(art, rows, colors, 5, (h - len(rows)) // 2)
    picture.alpha_composite(art.crop((2, 2, w - 2, h - 2)), (MARGIN + 2, MARGIN + 2))
    picture.alpha_composite(border(w, h, tones, random.Random(name + key)), (MARGIN, MARGIN))
    grey = [(v, v, v, 255) for v in (40, 130, 210, 255)]
    light.alpha_composite(border(w, h, grey, random.Random(name + key)), (MARGIN, MARGIN))
    if key in CORNERS:
        rows, colors = DECOR[decor]
        side, level = CORNERS[key]
        x = MARGIN - 1 if side == 'l' else MARGIN + w - 6
        y = MARGIN - 1 if level == 't' else MARGIN + h - 7
        for image in (picture, light):
            sprite(image, rows, colors, x, y, tones[0])
    return fill, picture, light
