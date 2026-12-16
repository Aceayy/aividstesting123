"""Ep159: What if you built the biggest pillow fort ever?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Built the Biggest Pillow Fort Ever'
FALL = 12.9
PC = ['#ffd0a0', '#bfe3ff', '#ffb0c8', '#d0f0b0', '#e8d0ff', '#fff0a0']

def pillows(n):
    if n < 3.03: return int(2 + n)
    if n < 7.41: return int(lerp(5, 40, (n - 3.03) / 4.4))
    if n < FALL: return 40
    return 0
def fortft(n):
    if n < 7.41: return int(min(4, n * .5))
    if n < 9.84: return int(lerp(4, 9, (n - 7.41) / 2.4))
    if n < FALL: return 9
    return 0

def room(n):
    rect(-200, -200, 740, 1160, '#ffe7c4', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#ffdcae', 10)
    rect(-200, 800, 740, 1160, '#b98a6a', 0, None)
    rect(-200, -200, 740, 90, '#f6f0e6', 0, None)

def pil(x, y, w, h, c, rot=0):
    rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, c, min(w, h) / 2.2, ink, 4)

def fort(h, n, u=0.0, inside=False):
    """h: 0-1 fraction of build to ceiling. u: collapse amount"""
    rows = int(1 + h * 6)
    for r in range(rows):
        for i in range(5):
            if r > 0 and i in (2,) and r < 3: continue
            x = 70 + i * 100 + 6 * sin(r * 3 + i)
            y = 760 - r * 100
            if u > 0:
                x += (i - 2) * 140 * u + 30 * sin(r * 5 + i) * u
                y += (760 - y) * u * u - 200 * u * (1 - u) * (r % 2)
            pil(x, y, 100, 90, PC[(i + r) % 6])
    if rows > 1 and u < .3:
        top = 760 - (rows - 1) * 100 - 60
        poly([(10, top + 30), (530, top + 30), (560, top + 120), (-20, top + 120)], '#6a8cff')
        for i in range(6): line([(30 + i * 90, top + 40), (20 + i * 95, top + 115)], '#5a7aee', 5)

def hook(n):
    room(n)
    j = 10 * sin(n * 8)
    actor(170, 560, .7, n, 'grin', [(140, 60), (150, 180)], legs=20 * sin(n * 10))
    for i in range(5):
        pil(400 + j * (i / 4) + 5 * sin(n * 6 + i), 720 - i * 70, 200, 70, PC[i])
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'PILLOW FORT', 96 * k + 1, gold)

def grab(n, start, word, c, col, w_, h_):
    room(n)
    actor(140, 480, .7, n, 'grin', [(120, 120), (150, 40)], legs=10 * sin(n * 8))
    for i in range(6):
        u = ((n - start) * 1.2 + i / 6) % 1
        pil(lerp(560, 330, u), 400 + 120 * sin(u * 3.1) - 100 + i * 10, w_, h_, col[i % len(col)])
    fort(.0, n)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 140 * k + 1, c)

def gpil(n): grab(n, 3.05, 'PILLOWS', pink, PC, 120, 80)
def gblank(n): grab(n, 5.15, 'BLANKETS', sea, ['#6a8cff', '#ff8a6a', '#8adf6a'], 170, 60)

def cushions(n):
    room(n)
    rect(40, 480, 500, 720, '#b84068', 30)
    rect(40, 650, 500, 760, '#d4537e', 20)
    u = ease((n - 6.2) / .9)
    pil(lerp(270, 390, u), lerp(620, 520, u), 200, 70, '#e86a90')
    actor(lerp(330, 440, u), 440, .75, n, 'grin', [(-120, 230), (-20, 240)], legs=14 * sin(n * 8))
    k = pop((n - 6.15) / .25)
    if k > 0: label(270, 880, 'CUSHIONS', 140 * k + 1, red)

def build(n):
    room(n)
    h = clamp((n - 7.4) / 2.4)
    fort(h, n)
    actor(480, 720 - 345 * .45, .45, n, 'grin', [(-150, -100), (150, -100)], legs=14 * sin(n * 9))
    if n > 9.2:
        k = pop((n - 9.2) / .25)
        label(270, 200, 'CEILING', 140 * k + 1, red)
    else:
        k = pop((n - 7.45) / .25)
        if k > 0: label(270, 880, 'HIGHER', 140 * k + 1, gold)

def crawl(n):
    room(n)
    fort(1, n)
    rect(195, 640, 345, 800, '#3a2a4a', 40, ink, 4)
    u = ease((n - 10.05) / .7)
    head(270, lerp(790, 690, u) if u < .7 else lerp(690, 760, (u - .7) / .3), .5, n, 'grin')
    k = pop((n - 10.1) / .25)
    if k > 0: label(270, 200, 'INSIDE', 150 * k + 1, sea)

def perfect(n):
    rect(-200, -200, 740, 1160, '#3a3a6a', 0, None)
    for i in range(8): pil(-40 + i * 90, 820, 110, 100, PC[i % 6])
    poly([(-200, -200), (740, -200), (740, 260), (270, 340), (-200, 260)], '#6a8cff')
    poly([(200, 260), (340, 260), (440, 820), (100, 820)], '#fff4b0', None)
    actor(270, 470, .9, n, 'grin', [(-120, 230), (40, 120)])
    rect(270 + 40 * .9 - 14, 470 + 120 * .9 - 50, 270 + 40 * .9 + 14, 470 + 120 * .9 + 10, '#5a5a6a', 4)
    for i in range(4): star(90 + 120 * i, 360 + 20 * sin(n * 5 + i), 14, gold)
    k = pop((n - 11.05) / .25)
    if k > 0: label(270, 880, 'PERFECT', 150 * k + 1, gold)

def mom(n):
    room(n)
    fort(1, n)
    u = ease((n - 11.8) / .8)
    hx = 400 + 30 * u - 150 * .7
    poly([(hx - 20, 430), (hx + 20, 430), (300, 150), (220, 150)], '#6a8cff')
    actor(400 + 30 * u, 520, .7, n, 'smile', [(-170, -150), (-130, -110)], role=5, legs=8 * sin(n * 8))
    k = pop((n - 11.85) / .25)
    if k > 0: label(270, 200, 'MOM', 150 * k + 1, pink)

def collapse(n):
    room(n)
    u = ease((n - FALL) / .7)
    fort(1, n, u)
    if n > FALL: burst(270, 480, (n - FALL) * 2, gold, 80, 260)
    k = pop((n - FALL) / .2)
    if k > 0: label(270, 200, 'COLLAPSE', 130 * k + 1, red)

def endshot(n):
    room(n)
    for i in range(9): pil(30 + i * 60 + 10 * sin(i * 3), 740 - (i % 3) * 40, 120, 90, PC[i % 6])
    head(150, 650, .55, n, 'flat')
    for i in range(3): pil(80 + i * 70, 760, 120, 90, PC[(i + 3) % 6])
    actor(420, 480, .7, n, 'smile', [(-130, 240), (130, 240)], role=5)
    poly([(330, 590), (510, 590), (520, 760), (320, 760)], '#6a8cff')
    label(270, 200, 'BURIED', 150, red)

def hud(n):
    hudbadge(115, 62, 'PILLOWS', str(pillows(n)), 1, pink, 90)
    hudbadge(425, 62, 'FORT', '%d FT' % fortft(n), 1, sea, 90)
    if n < 2.55:
        title(n, ['WHAT IF YOU BUILT', 'THE BIGGEST', 'PILLOW FORT EVER?'], .05, y=178, sizes=[36, 40, 36], cols=[paper, gold, paper])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.5, hook, (1, 270, 480)),
    (2.95, gpil, (1, 270, 480)),
    (5.0, gblank, (1, 270, 480)),
    (6.05, cushions, (1, 270, 480)),
    (7.3, build, (1, 270, 480)),
    (8.6, build, (1, 270, 480)),
    (9.95, crawl, (1, 270, 480)),
    (10.95, perfect, (1, 270, 480)),
    (11.7, mom, (1, 270, 480)),
    (12.8, collapse, (1, 270, 480)),
    (13.75, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.8, 3.6, 4.4, 4.9, 5.6, 6.6, 7.2, 7.8, 8.4, 9.0, 9.6, 10.2, 10.6, 11.0, 11.6, 12.2, 12.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=FALL, test='test' in sys.argv, sheet_times=times, hud=hud)
