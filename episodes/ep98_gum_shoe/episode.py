"""Ep98: What if you stepped on gum with your new shoes?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Stepped on Gum with Your New Shoes'
GUM = '#ff7ac0'
TREE = 18.7

def stuck(n):
    for t, v in [(17.3, 4), (14.6, 3), (12.0, 2), (0.6, 1)]:
        if n >= t: return v
    return 0

def clean(n):
    return max(0, int(100 - n * 5.2))

def outside(n, scroll=0.0):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    for i in range(4):
        x = (i * 220 - scroll * .5) % 880 - 170
        dot(x, 520, 90, '#6cc46a')
        rect(x - 14, 520, x + 14, 620, '#8a5a3a', 6, None)
    rect(-200, 600, 740, 660, '#7bd36a', 0, None)
    rect(-200, 660, 740, 1160, '#c9c9d9', 0)
    for i in range(6):
        x = (i * 160 - scroll) % 960 - 200
        line([(x, 660), (x - 40, 1160)], '#a8a8b8', 4)

def sneaker(x, y, s, n, gum=False, stick=False, leaf=False, sparkle=False):
    tr(x, y, s)
    rect(-110, -10, 120, 30, paper, 14)
    if stick: rect(-240, 22, 20, 44, '#8a5a3a', 10)
    if leaf:
        oval(180, 42, 80, 34, '#3fae4a')
        line([(110, 42), (250, 42)], '#2a7a32', 5)
    rect(-100, -110, 60, 0, red, 40)
    rect(0, -60, 120, 0, red, 30)
    for i in range(3): line([(-40 + i * 24, -90), (-20 + i * 24, -40)], paper, 6)
    if gum: oval(10, 34, 50, 16, GUM, ink, 4)
    tr()
    if sparkle:
        for i in range(3): star(x - 120 * s + i * 120 * s, y - 160 * s + 12 * sin(n * 6 + i), 20 + 6 * sin(n * 8 + i))

def kid(x, y, s, n, m='smile', walk=True, lift=0.0, hands=None, tree=0.0, items=0, g=(14, 0)):
    lg = 20 * sin(n * 12) if walk else 0
    actor(x, y - lift * 40 * s, s, n, m, hands, gaze=g, legs=lg)
    fx = x + (57 + lg) * s
    fy = y + 365 * s - lift * 40 * s
    if items >= 1: oval(fx, fy + 4 * s, 34 * s, 10 * s, GUM, None)
    if items >= 2: rect(fx - 10 * s, fy, fx + 120 * s, fy + 12 * s, '#8a5a3a', 6)
    if items >= 3: oval(fx + 140 * s, fy + 6 * s, 40 * s, 20 * s, '#3fae4a')
    if tree > 0:
        L = 360 * s * tree
        rect(fx, fy - 14 * s, fx + L, fy + 26 * s, '#8a5a3a', 12)
        dot(fx + L + 60 * s, fy - 120 * s, 170 * s * tree, '#4fbf5a')
        dot(fx + L - 50 * s, fy - 190 * s, 110 * s * tree, '#6cd46a')
        dot(fx + L + 150 * s, fy - 200 * s, 90 * s * tree, '#6cd46a')

def hook(n):
    outside(n)
    u = clamp(n / .5)
    oval(270, 800, 50, 18, GUM, ink, 4)
    sneaker(260, 520 + 260 * u, 1.6, n, n > .5)
    if n > .5: burst(270, 800, (n - .5) * 2, GUM)

def strut(n):
    outside(n, n * 200)
    kid(250, 430, .75, n, 'grin')
    for i in range(3): star(150 + i * 120, 760 + 10 * sin(n * 6 + i), 16)

def newshoe(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    sneaker(270, 560, 1.8, n, sparkle=True)
    k = pop((n - 2.4) / .25)
    if k > 0: label(270, 880, 'BRAND NEW', 100 * k + 1, gold)

def lift(n):
    outside(n)
    u = clamp((n - 3.1) / .8)
    kid(230, 430, .75, n, 'worry', False, u)
    fx = 230 + 57 * .75
    line([(fx, 430 + 365 * .75 - u * 30), (fx + 10, 720)], GUM, 6)
    oval(fx + 10, 720, 30, 10, GUM, None)
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 880, 'LIFT', 120 * k + 1, sea)

def stretch(n):
    outside(n)
    u = clamp((n - 4.3) / 1.0)
    sy = 680 - 360 * u
    sneaker(270, sy, 1.4, n, True)
    for d in (-1, 1):
        curve((270 + d * 20, sy + 40), (270 + d * (30 + 20 * sin(n * 6)), (sy + 820) / 2), (270 + d * 30, 820), GUM, 10)
    oval(270, 822, 60, 18, GUM, ink, 4)
    k = pop((n - 4.8) / .25)
    if k > 0: label(270, 880, 'STREEETCH', 90 * k + 1, GUM)

def gross(n, t0=5.6, m='squint', word='EWW'):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    head(270, 500, 1.35, n, m, gaze=(0, 16))
    k = pop((n - t0) / .25)
    if k > 0: label(270, 860, word, 120 * k + 1, red)

def gross1(n): gross(n)
def gross2(n):
    gross(n, 9.6, 'shock', 'NOOO')
    sweat(390, 400, n)

def scrape(n):
    outside(n)
    j = 120 * sin(n * 8)
    for i in range(4): rect(120 + i * 70, 810, 160 + i * 70, 822, GUM, 6, None)
    sneaker(270 + j, 740, 1.3, n, True)
    speedlines(n, paper, 4, 680, 800)
    k = pop((n - 6.8) / .25)
    if k > 0: label(270, 220, 'SCRAPE', 110 * k + 1, sea)

def both(n):
    outside(n)
    rect(60, 800, 480, 830, GUM, 14, None)
    sneaker(270, 600, 1.5, n, True)
    line([(280, 660), (300, 800)], GUM, 6)
    k = pop((n - 8.5) / .25)
    if k > 0: label(270, 220, 'NOW IT IS BOTH', 80 * k + 1, red)

def grabstick(n):
    outside(n)
    u = clamp((n - 10.7) / .4)
    kid(230, 430, .75, n, 'angry', False, 0, [(-150, 220), (170, 120 - 60 * u)], items=1)
    line([(230 + 170 * .75, 430 + (120 - 60 * u) * .75), (230 + 170 * .75 + 40, 430 + (120 - 60 * u) * .75 + 180)], '#8a5a3a', 14)
    k = pop((n - 10.9) / .25)
    if k > 0: label(270, 880, 'STICK', 120 * k + 1, gold)

def stickstuck(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    j = 10 * sin(n * 30)
    sneaker(270 + j, 520, 1.8, n, True, n > 12.0)
    if n > 12.0: burst(200, 560, (n - 12.0) * 2, GUM)
    k = pop((n - 12.2) / .25)
    if k > 0: label(270, 880, 'STUCK', 120 * k + 1, red)

def grableaf(n):
    outside(n)
    kid(230, 430, .75, n, 'worry', False, 0, [(-150, 220), (170, 80)], items=2)
    oval(230 + 170 * .75 + 20, 430 + 50, 40, 22, '#3fae4a')
    k = pop((n - 13.5) / .25)
    if k > 0: label(270, 880, 'LEAF?', 120 * k + 1, grass)

def leafstuck(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    j = 10 * sin(n * 30)
    sneaker(190 + j, 520, 1.4, n, True, True, n > 14.6)
    if n > 14.6: burst(440, 580, (n - 14.6) * 2, grass)
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 880, '+ LEAF', 120 * k + 1, grass)

def shake(n):
    outside(n)
    kid(200, 430, .75, n, 'angry', False, .5 + .5 * sin(n * 20), [(-170, -40), (170, -40)], items=3)
    k = pop((n - 15.6) / .25)
    if k > 0: label(270, 220, 'SHAKE IT', 100 * k + 1, red)

def treeshot(n):
    outside(n)
    kid(130, 440, .6, n, 'shock', False, 0, items=3, tree=clamp((n - 16.5) / .8))

def walkhome(n):
    outside(n, (n - 17.9) * 120)
    rect(380, 380, 560, 600, '#f2c29a', 6)
    poly([(360, 380), (470, 290), (580, 380)], red)
    rect(440, 500, 490, 600, '#8a5a3a', 6)
    kid(110, 450, .55, n, 'flat', True, 0, items=3, tree=1)
    k = pop((n - TREE) / .25)
    if k > 0: label(270, 220, 'WHOLE TREE', 100 * k + 1, grass)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    label(270, 860, 'NEW SHOES', 100, red)

def hud(n):
    hudbadge(115, 62, 'SHOE CLEAN', f'{clean(n)}%', 1, red, 90)
    hudbadge(425, 62, 'STUCK ON IT', str(stuck(n)), 1, sea, 90)
    if n < 3.0:
        title(n, ['WHAT IF YOU STEPPED ON', 'GUM IN NEW SHOES?'], .05, y=178, sizes=[36, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, strut, (1, 270, 480)),
    (2.3, newshoe, (1, 270, 480)),
    (3.0, lift, (1, 270, 480)),
    (4.2, stretch, (1, 270, 480)),
    (5.5, gross1, (1, 270, 480)),
    (6.5, scrape, (1, 270, 480)),
    (8.2, both, (1, 270, 480)),
    (9.4, gross2, (1, 270, 480)),
    (10.6, grabstick, (1, 270, 480)),
    (11.7, stickstuck, (1, 270, 480)),
    (13.1, grableaf, (1, 270, 480)),
    (14.3, leafstuck, (1, 270, 480)),
    (15.4, shake, (1, 270, 480)),
    (16.4, treeshot, (1, 270, 480)),
    (17.9, walkhome, (1, 270, 480)),
    (19.6, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.1, 2.9, 3.8, 4.7, 5.7, 6.6, 7.6, 8.4, 9.2, 10.1, 10.9, 11.8, 12.6, 13.4, 14.3, 15.3, 16.3, 17.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=TREE, test='test' in sys.argv, sheet_times=times, hud=hud)
