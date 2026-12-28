"""Tiny pixel companions, drawn by hand as text and looking to the right.

A sheet has 8 frames of 16 px: 0 idle, 1 idle blinking, 2 breathing out, 3 the same
blinking, 4-7 walking. The outline is added automatically from the neighbouring colours.
"""
from PIL import Image

CELL = 16
INK = '#1c1420'

PETS = {
    'anime': dict(  # bunny
        colors=dict(w='#fffafc', s='#e6cfe0', p='#ff9ec4', e='#7a2850'), blink='s',
        body=['......w..w..',
              '......wp.wp.',
              '......wp.wp.',
              '......wwwww.',
              '.....wwwwwww',
              '.....wwwewwp',
              '.ss..wwwpww.',
              'swwwwwwwww..',
              'wwwwwwwwws..',
              'swwwwwwwss..'],
        legs=[['.sww...ww...'], ['sww.....ww..'], ['..sww.ww....']]),
    'halloween': dict(  # black cat in a witch hat
        colors=dict(b='#40345a', l='#5e4e80', h='#7d3cb4', o='#ff9628', y='#ffd23c', p='#ff8ca0'), blink='l',
        body=['.....h......',
              '......hh....',
              '......hhh...',
              '.....ooooo..',
              '....hhhhhhh.',
              'l....bbbbb..',
              'b....bybyb..',
              'b....bbpbb..',
              'bbbbbbbbb...',
              '.blbbbbbb...',
              '.bbbbbbbb...'],
        legs=[['.b.b..b.b...', '.b.b..b.b...'], ['.b.b..b.b...', 'b..b..b..b..'], ['.b.b..b.b...', '..bb..bb....']]),
    'new_year': dict(  # penguin
        colors=dict(n='#34466e', d='#24304e', w='#fafaff', r='#de3440', k='#b42434', o='#ffa032', e='#1c1420'), blink='d',
        body=['....rrr...',
              'w..rrrrr..',
              '.rrrrrrr..',
              '..wwwwwww.',
              '..nnnnnnn.',
              '..nnwweww.',
              '..nnwwwwoo',
              '..rrrrrrr.',
              '.dnkwwwww.',
              '.dnkwwwww.',
              '.dnnwwwww.',
              '..nnnwww..'],
        legs=[['...oo.oo..'], ['..oo...oo.'], ['....oooo..']]),
    'minecraft': dict(  # portal slime
        colors=dict(g='#8a3cc8', G='#c88cff', s='#5e2494', e='#ffc850', m='#ff9640'), blink='s',
        body=['..gggggggg..',
              '.gGGgggggggg',
              '.gGggggggggg',
              '.ggggegggegg',
              '.ggggegggegg',
              '.ggggggggggg',
              '.gggggmmmggs',
              '.ggggggggggs',
              '..ssssssssss'],
        legs=[[], [], []], hop=True),
    'star_wars': dict(  # box droid on tracks
        colors=dict(a='#ff5046', w='#eef2f6', s='#9aa2b4', o='#f08232', k='#2a3040', c='#5adcff', t='#4a5064', T='#8088a0'), blink='k',
        eye='c',
        body=['..a.......',
              '..s.......',
              '.wwwwwwww.',
              '.wwwwwkck.',
              '.wwwwwkkk.',
              '..ooooooo.',
              '...sssss..',
              '.wwwwwwww.',
              '.wkkwwwaw.',
              '.oooooooo.',
              '.wwwwwwss.'],
        legs=[['tTtTtTtTtt', '.tttttttt.'], ['ttTtTtTtTt', '.tttttttt.'], ['TtTtTtTttt', '.tttttttt.']]),
    'neon_city': dict(  # robot dog
        colors=dict(d='#4a3c8c', l='#7a68c8', m='#ff46aa', c='#5af0ff', k='#221a48'), blink='k', eye='c',
        body=['........m...',
              '.......dd.d.',
              '.......dd.d.',
              'c.....dllldd',
              '.m....dkcckd',
              '.d....dddddd',
              '.dllllldddd.',
              '.dmmmmmmd...',
              '.dddddddd...'],
        legs=[['.dd...dd....', '.k.k..k.k...', '.c.c..c.c...'], ['.dd...dd....', 'k..k..k..k..', 'c..c..c..c..'],
              ['.dd...dd....', '..kk..kk....', '..cc..cc....']]),
    'ink': dict(  # fox
        colors=dict(f='#e8702c', F='#b84e1c', w='#fff4e4', k='#342428', e='#1c1420'), blink='F',
        body=['.......k...k.',
              '.......ff.ff.',
              '.ww....fffff.',
              'wwf....ffeffk',
              'fff....fwwww.',
              'ffff..fffww..',
              '.fffffffff...',
              '..fffffwww...',
              '..FFffffw....'],
        legs=[['..k.k..k.k...', '..k.k..k.k...'], ['..k.k..k.k...', '.k..k..k..k..'], ['..k.k..k.k...', '...kk..kk....']]),
    'synthwave': dict(  # flamingo
        colors=dict(p='#ff78be', P='#d83c96', l='#ffb4dc', k='#2a1838', o='#ff9650', e='#2a1838'), blink='P',
        body=['.......ppp..',
              '......ppepl.',
              '......pp.kk.',
              '......pp....',
              '......ppp...',
              '.......pp...',
              '.Pppppppp...',
              'PPpPPPpppp..',
              '.PPPPPppp...',
              '...pppp.....'],
        legs=[['....o.o.....', '....o.o.....', '....oooo....'], ['....o.o.....', '...o...o....', '...oo..oo...'],
              ['.....oo.....', '.....oo.....', '.....ooo....']]),
    'forest': dict(  # hedgehog with an apple
        colors=dict(b='#6e4c38', B='#a07850', d='#4e3428', t='#f0c8a0', e='#1c1420', k='#1c1420', r='#dc3c34', g='#6cb848', p='#ff9c90'),
        blink='B',
        body=['....g........',
              '...rr........',
              '..brrb.b.....',
              '.bBbBbBbb....',
              'bBbBbBbBbbt..',
              'dbBbBbBbbttt.',
              'bBbBbBbbttett',
              'dbBbBbbbttttk',
              '.dbdbdbttptk.'],
        legs=[['..t.t..t.t...'], ['.t..t..t..t..'], ['...tt..tt....']]),
    'dragon': dict(  # baby dragon
        colors=dict(g='#4cba7c', G='#2e8c5a', y='#ffe08c', o='#ff8440', O='#d85a28', e='#1c1420'), blink='G',
        body=['.......y..y..',
              '.......yg.yg.',
              '......oggggg.',
              '.o....gggeggg',
              '.oo...ggggggg',
              '.ooo.ogggGGG.',
              '..oOoogyy....',
              'g..Ooggyyy...',
              'gg..gggyyy...',
              '.gggggggyy...'],
        legs=[['...GG..GG....'], ['..GG....GG...'], ['....GGGG.....']]),
    'heaven': dict(  # lamb with a halo and a wing
        colors=dict(h='#ffdc5a', w='#ffffff', s='#d8e2f4', f='#f4d0b4', e='#3c2c40', g='#ffeeb4', G='#f0c878'), blink='G',
        body=['......hhhhh..',
              '.............',
              '......wwwww..',
              '.....wwwwfff.',
              '..ww.wwwfefff',
              '.wwwwwwwffff.',
              'swgggGwwwff..',
              'wwwggGGwww...',
              'swwwgGwwws...',
              '.sswwwsss....'],
        legs=[['..f.f..f.f...', '..G.G..G.G...'], ['..f.f..f.f...', '.G..G..G..G..'], ['..f.f..f.f...', '...GG..GG....']]),
    'hell': dict(  # imp
        colors=dict(r='#e23c34', R='#a01e28', h='#ffe0b0', y='#ffdc3c', w='#ffffff', o='#ff8250'), blink='R', eye='y',
        body=['.....h....h.',
              '.....hr..rh.',
              '.....rrrrrr.',
              'R....rryrry.',
              'RR...rrrrrr.',
              'RRR..rrwRwr.',
              '.RRRrrrrr...',
              '..RRrroor...',
              'o...rroorr..',
              '.R.rrrrr....',
              '..RRrrrr....'],
        legs=[['....rr.rr...', '....RR.RR...'], ['....rr.rr...', '...RR...RR..'], ['....rrrr....', '.....RRR....']]),
    'spider_man': dict(  # jumping spider
        colors=dict(k='#3a4680', K='#28305c', r='#e0303c', R='#a81e30', w='#ffffff', e='#10142c'), blink='K', eye='w',
        body=['..rrrr.......',
              '.rrkrrr......',
              'rrkkkrrkkkk..',
              'rrrkrrkkwkkw.',
              'RrkrkrkkekKe.',
              '.RrrrRkkkkkk.',
              '..RRR.KkkkK..'],
        legs=[['.k.kk.kk.kk..', 'k.k..k..k..k.', 'k.k..k..k..k.'], ['.k.kk.kk.kk..', 'k..k.k...k..k', 'k..k.k...k..k'],
              ['.k.kk.kk.kk..', '.kk...k.k..k.', '.kk...k.k..k.']]),
}


def rgb(code):
    return tuple(int(code[i:i + 2], 16) for i in (1, 3, 5))


def frame(pet, index):
    walking, step = index >= 4, index - 4
    legs = pet['legs'][(0, 1, 0, 2)[step] if walking else 0]
    body = list(pet['body'])
    lift = 0
    if pet.get('hop'):
        lift = (0, 1, 3, 1)[step] if walking else 0
        if index in (2, 3) or index == 4:
            del body[5]
    elif walking:
        lift = 0
        if step % 2 == 0:  # the body rises a pixel between the steps
            body = body + [body[-1]] if len(body) + len(legs) < 14 else body
    elif index in (2, 3) and len(body) > 8:
        del body[-2]  # breathing out
    rows = body + legs
    eye = pet.get('eye', 'e')
    if index in (1, 3):
        rows = [row.replace(eye, pet['blink']) for row in rows]
    image = Image.new('RGBA', (CELL, CELL), (0, 0, 0, 0))
    width = max(map(len, rows))
    left, top = (CELL - width) // 2, CELL - 1 - len(rows) - lift
    for y, row in enumerate(rows):
        for x, char in enumerate(row):
            if char != '.':
                image.putpixel((left + x, top + y), rgb(pet['colors'][char]) + (255,))
    outlined = image.copy()
    for y in range(CELL):
        for x in range(CELL):
            if image.getpixel((x, y))[3]:
                continue
            near = [image.getpixel((x + dx, y + dy)) for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))
                    if 0 <= x + dx < CELL and 0 <= y + dy < CELL]
            near = [c for c in near if c[3]]
            if near:
                ink = rgb(INK)
                outlined.putpixel((x, y), tuple(int(near[0][i] * .22 + ink[i] * .78) for i in range(3)) + (255,))
    return outlined


def sheet(name):
    image = Image.new('RGBA', (CELL * 8, CELL), (0, 0, 0, 0))
    for index in range(8):
        image.paste(frame(PETS[name], index), (index * CELL, 0))
    return image
