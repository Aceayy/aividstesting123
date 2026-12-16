"""Ep96: What if you stepped in a puddle with socks on?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Stepped in a Puddle with Socks On'
WET = '#8fa6c8'
WATER = '#7fc8ff'
SPLASH1 = 4.3
SPLASH2 = 12.2
DOG = 16.3

def dry(n):
    if n < SPLASH1: return int(100 - n * 3)
    if n < SPLASH2: return max(50, int(87 - (n - SPLASH1) * 20))
    return max(0, int(50 - (n - SPLASH2) * 60))

def squish(n):
    if n < 7.0: return 0
    return int((n - 7.0) * 3.5) if n < 14 else int(7 * 3.5)

def wetsocks(n):
    return 0 if n < SPLASH1 else 1 if n < SPLASH2 else 2

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    for i in range(-3, 12):
        for j in range(0, 14): rect(i * 70 + (j % 2) * 35, j * 70, i * 70 + (j % 2) * 35 + 66, j * 70 + 66, '#d8f6e2', 6, None)
    rect(-200, 760, 740, 1160, '#e0a76b', 0, None)
    rect(-200, 740, 740, 780, '#f4e3c0', 6)

def puddle(x, y, s=1.0, n=0):
    oval(x, y, 110 * s + 4 * sin(n * 3), 26 * s, WATER, None)
    oval(x - 30 * s, y - 6 * s, 30 * s, 6 * s, '#c8ecff', None)

def dog(x, y, s, n, slurp=False):
    tr(x, y, s)
    oval(0, 0, 90, 55, '#d9a066')
    line([(80, -20), (120 + 10 * sin(n * 30), -60)], '#d9a066', 18)
    for dx in (-55, -20, 30, 60): rect(dx - 10, 30, dx + 10, 90, '#d9a066', 6)
    hy = 10 * sin(n * 20) if slurp else 0
    oval(-95, -50 + 40 + hy, 52, 45, '#d9a066')
    oval(-130, -80 + 40 + hy, 18, 34, '#8a5a3a'); oval(-62, -80 + 40 + hy, 18, 34, '#8a5a3a')
    dot(-110, -56 + 40 + hy, 7, ink); dot(-80, -56 + 40 + hy, 7, ink)
    tr()

def bowl(x, y, s, n, slosh=False):
    rect(x - 60 * s, y - 30 * s, x + 60 * s, y + 20 * s, '#4f8cff', 14)
    oval(x, y - 30 * s, 56 * s, 10 * s, WATER, None)
    if slosh:
        for i in range(4):
            u = (n * 2 + i * .25) % 1
            dot(x - 50 * s + i * 30 * s, y - 40 * s - 60 * s * sin(u * 3.14), 9 * s, WATER)

def kid(x, y, s, n, m='smile', walk=True, wl=False, wr=False, hands=None, tilt=0, legs=None):
    lg = (20 * sin(n * 12) if walk else 0) if legs is None else legs
    actor(x, y, s, n, m, hands, gaze=(14, 0), legs=lg, tilt=tilt)
    for dx, wet in ((-1, wl), (1, wr)):
        if wet:
            fx = x + dx * (57 + lg) * s
            rect(fx - 42 * s, y + 323 * s, fx + 42 * s, y + 365 * s, WET, 18 * s)
            dot(fx + 30 * s, y + 380 * s + 10 * (n * 3 % 1) * s, 6 * s, WATER)

def foot(x, y, s, n, wet=0.0):
    rect(x - 40 * s, y - 260 * s, x + 40 * s, y - 60 * s, '#48446a', 20)
    c = mixc(paper, WET, wet)
    rect(x - 50 * s, y - 120 * s, x + 40 * s, y, c, 30)
    rect(x - 50 * s, y - 70 * s, x + 150 * s, y + 10 * s, c, 36)
    if wet > .5:
        for i in range(3): dot(x - 20 * s + i * 50 * s, y + 20 * s + 20 * ((n * 2 + i * .3) % 1) * s, 8 * s, WATER)

def hook(n):
    kitchen(n)
    puddle(270, 790, 2.0, n)
    u = clamp(n / 1.0)
    foot(220, 520 + 230 * u, 1.3, n, 0)
    if n > 1.0: burst(270, 760, (n - 1.0) * 2, WATER)

def walkin(n, t0=3.1):
    kitchen(n)
    puddle(400, 800, 1.0, n)
    bowl(500, 760, .8, n)
    kid(80 + 150 * clamp((n - t0) / 1.2), 465, .7, n, 'smile')
    k = pop((n - 3.4) / .25)
    if k > 0 and t0 > 2: label(270, 880, 'KITCHEN', 100 * k + 1, sea)

def dogbowl(n):
    kitchen(n)
    puddle(220, 800, 1.3, n)
    bowl(250, 720, 1.6, n, True)
    dog(450, 610, 1.5, n, True)

def splash(n):
    kitchen(n)
    puddle(270, 790, 2.0, n)
    u = clamp((n - 4.2) / .2)
    foot(220, 520 + 230 * u, 1.3, n, clamp((n - SPLASH1) * 2))
    if n > SPLASH1:
        burst(270, 760, (n - SPLASH1) * 2, WATER)
        for i in range(6):
            a = -.4 - i * .45
            r = 260 * clamp((n - SPLASH1) * 1.5)
            dot(270 + r * cos(a), 760 + r * sin(a) + 300 * (n - SPLASH1) ** 2, 14, WATER)
    k = pop((n - SPLASH1) / .25)
    if k > 0: label(270, 220, 'SPLASH!', 110 * k + 1, sea)

def soaked(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    foot(240, 620, 1.6, n, 1)
    k = pop((n - 5.9) / .25)
    if k > 0: label(270, 880, 'SOAKED', 120 * k + 1, red)

def squishwalk(n):
    kitchen(n)
    kid(120 + 110 * (n - 7.0), 465, .7, n, 'worry', True, False, True)
    for i in range(3):
        u = (n * 2 + i * .33) % 1
        dot(220 + 110 * (n - 7.0) + 30 * i, 700 - 60 * u, 6 + 8 * u, WATER)
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 880, 'SQUISH', 120 * k + 1, sea)

def gross(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    head(270, 500, 1.35, n, 'squint', gaze=(0, 16))
    for i in range(3): label(120 + 150 * i, 820 - 20 * (i % 2), 'SQUISH', 50, sea)

def hop(n):
    kitchen(n)
    puddle(390, 800, 1.0, n)
    h = 80 * abs(sin(n * 7))
    kid(170, 455 - h, .7, n, 'worry', False, False, True, [(-160, -40), (160, -40)], legs=-25)
    k = pop((n - 9.4) / .25)
    if k > 0: label(270, 880, 'HOP HOP', 100 * k + 1, gold)

def wobble(n):
    kitchen(n)
    puddle(390, 800, 1.0, n)
    tl = 40 * sin(n * 10)
    kid(220 + tl, 455, .7, n, 'shock', False, False, True, [(-190, -60 + tl), (190, -60 - tl)], tilt=tl)
    k = pop((n - 10.8) / .25)
    if k > 0: label(270, 220, 'WOBBLE', 100 * k + 1, red)

def splash2(n):
    kitchen(n)
    puddle(270, 790, 2.0, n)
    u = clamp((n - 11.8) / .4)
    foot(320, 520 + 230 * u, 1.3, n, clamp((n - SPLASH2) * 2))
    if n > SPLASH2: burst(300, 760, (n - SPLASH2) * 2, WATER)
    k = pop((n - SPLASH2) / .25)
    if k > 0: label(270, 220, 'SPLASH 2', 100 * k + 1, sea)

def both(n):
    kitchen(n)
    puddle(270, 810, 1.6, n)
    kid(270, 460, .75, n, 'shock', False, True, True)
    k = pop((n - 12.9) / .25)
    if k > 0: label(270, 220, 'BOTH FEET', 100 * k + 1, red)

def twosocks(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    foot(140, 640, 1.1, n, 1)
    foot(350, 640, 1.1, n, 1)
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 880, '2 WET SOCKS', 90 * k + 1, red)

def doglast(n):
    kitchen(n)
    puddle(220, 810, 1.8, n)
    bowl(200, 720, 1.8, n, True)
    dog(420, 600, 1.7, n, True)
    k = pop((n - DOG) / .25)
    if k > 0: label(270, 220, 'SLURP', 120 * k + 1, sea)

def deadpan(n):
    kitchen(n)
    puddle(270, 810, 1.6, n)
    kid(270, 460, .75, n, 'flat', False, True, True)
    label(270, 220, 'WHY', 130, red)

def hud(n):
    hudbadge(115, 62, 'SOCK DRY', f'{dry(n)}%', 1, red, 90)
    hudbadge(425, 62, 'SQUISHES', str(squish(n)), 1, sea, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU STEPPED IN', 'A PUDDLE IN SOCKS?'], .05, y=178, sizes=[36, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, dogbowl, (1, 270, 480)),
    (2.2, walkin, (1, 270, 480)),
    (4.2, splash, (1, 270, 480)),
    (5.4, soaked, (1, 270, 480)),
    (7.0, squishwalk, (1, 270, 480)),
    (8.2, gross, (1, 270, 480)),
    (9.2, hop, (1, 270, 480)),
    (10.4, wobble, (1, 270, 480)),
    (11.6, splash2, (1, 270, 480)),
    (12.7, both, (1, 270, 480)),
    (14.1, twosocks, (1, 270, 480)),
    (15.7, doglast, (1, 270, 480)),
    (17.4, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.8, 4.0, 5.0, 6.2, 7.2, 8.3, 9.4, 10.3, 11.0, 12.0, 12.8, 13.6, 14.3, 15.0, 15.8, 16.8, 18.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=DOG, test='test' in sys.argv, sheet_times=times, hud=hud)
