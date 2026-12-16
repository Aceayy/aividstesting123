"""Ep139: What if there was a spider on your ceiling at bedtime?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If There Was a Spider on Your Ceiling at Bedtime'
MISS = 7.45

def thrown(n): return 1 if n >= 6.45 else 0
def safety(n):
    if n < MISS: return max(40, int(100 - n * 7))
    return max(0, int(48 - (n - MISS) * 60))

def ceiling(n):
    rect(-200, -200, 740, 1160, '#8a82c8', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#7d75bb', 10)

def spider(x, y, s, n, wave=False):
    tr(x, y, s)
    for d in (-1, 1):
        for k in range(4):
            a = -.9 + k * .6 + .15 * sin(n * 10 + k)
            kx, ky = d * 60 * cos(a), 50 * sin(a) - 10
            line([(0, 0), (kx, ky), (kx + d * 25, ky + 30)], ink, 7)
    oval(0, 0, 40, 34, '#2a2530')
    oval(0, -36, 24, 20, '#2a2530')
    dot(-9, -40, 6, paper); dot(9, -40, 6, paper); dot(-9, -40, 3, ink); dot(9, -40, 3, ink)
    if wave: line([(30, -10), (80, -70 + 15 * sin(n * 10)), (95, -90 + 15 * sin(n * 10))], ink, 7)
    tr()

def bed(x, y, s=1):
    rect(x - 230 * s, y, x + 230 * s, y + 130 * s, '#ae5b48', 12)
    rect(x - 250 * s, y - 120 * s, x - 210 * s, y + 160 * s, '#8a4a3a', 10)
    rect(x - 210 * s, y - 40 * s, x + 230 * s, y + 40 * s, '#5a7ad0', 20)

def kidbed(n, m='shock', gaze=(0, -16), y=520):
    bedroom(n, night=True)
    bed(270, 720, 1)
    head(150, y, .8, n, m, gaze)
    rect(40, 600, 500, 700, '#5a7ad0', 30)
    rect(80, 610, 230, 650, paper, 20) if False else None

def hook(n):
    bedroom(n, night=True)
    line([(380, 0), (380, 330 + 20 * sin(n * 3))], paper, 2)
    spider(380, 350 + 20 * sin(n * 3), 1.0, n)
    bed(270, 760, 1)
    head(170, 600, .75, n, 'shock', (12, -16))
    rect(30, 680, 520, 770, '#5a7ad0', 30)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'SPIDER', 140 * k + 1, red)

def spclose(n):
    ceiling(n)
    spider(270, 640, 2.2, n)

def above(n):
    bedroom(n, night=True)
    spider(300, 200, .6, n)
    bed(270, 760, 1)
    head(170, 600, .75, n, 'shock', (10, -16))
    rect(30, 680, 520, 770, '#5a7ad0', 30)
    line([(300, 260), (300, 560)], gold, 5); poly([(285, 550), (315, 550), (300, 580)], gold, None)
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 900, 'RIGHT ABOVE', 105 * k + 1, gold)

def above2(n):
    bedroom(n, night=True)
    d = 200 + 60 * (n - 4.0)
    line([(300, 0), (300, d)], paper, 2)
    spider(300, d + 20, .9, n)
    head(270, 640, 1.2, n, 'shock', (6, -16))
    rect(-200, 760, 740, 1160, '#5a7ad0', 30)
    label(270, 900, 'RIGHT ABOVE', 105, gold)

def grab(n):
    bedroom(n, night=True)
    actor(270, 450, .9, n, 'squint', [(-130, 240), (160, -120)])
    tr(270 + .9 * 160 + 20, 450 - .9 * 120 - 30, 1.0)
    poly([(-50, -20), (-20, -40), (40, -20), (60, 10), (60, 30), (-50, 30)], paper); rect(-55, 25, 65, 40, red, 8)
    tr()
    k = pop((n - 5.15) / .25)
    if k > 0: label(270, 880, 'SHOE', 150 * k + 1, sea)

def shoe(x, y, s, a=0):
    tr(x, y, s)
    poly([(-50, -20), (-20, -40), (40, -20), (60, 10), (60, 30), (-50, 30)], paper); rect(-55, 25, 65, 40, red, 8)
    tr()

def throw(n):
    ceiling(n)
    u = ease((n - 6.4) / .8)
    spider(300, 300, 1.2, n)
    shoe(lerp(150, 380, u), lerp(1000, 360, u), 1.4)
    speedlines(n, paper, 5, 500, 900, 100)
    k = pop((n - 6.45) / .25)
    if k > 0: label(270, 880, 'THROW', 140 * k + 1, red)

def miss(n):
    ceiling(n)
    shoe(400, 360, 1.4)
    burst(400, 340, n, gold, 50, 130)
    u = ease((n - 7.45) / .5)
    spider(lerp(260, -100, u), 300, 1.2, n)
    k = pop((n - MISS) / .2)
    if k > 0: label(270, 880, 'MISS', 150 * k + 1, red)

def gone(n):
    ceiling(n)
    oval(270, 450, 140, 80, None, '#6a64a0', 6)
    k = pop((n - 8.2) / .25)
    if k > 0: label(270, 880, 'GONE', 150 * k + 1, red)

def where(n):
    bedroom(n, night=True)
    actor(270 + 30 * sin(n * 4), 470, .9, n, 'worry', gaze=(int(16 * sin(n * 4)), 0))
    for i in range(3): txt(120 + 150 * i, 300 + 20 * sin(n * 5 + i), '?', 70, gold, 'impact')
    k = pop((n - 9.75) / .25)
    if k > 0: label(270, 880, 'WHERE?', 140 * k + 1, gold)

def check(n, start, word, kind):
    rect(-200, -200, 740, 1160, '#1a1830', 0, None)
    bx = 270 + 120 * sin(n * 2.5)
    if kind == 'wall':
        oval(bx, 450, 170, 170, '#5a5490', None)
        for i in range(-1, 2): line([(bx + 60 * i, 300), (bx + 60 * i, 600)], '#4a4380', 10)
    elif kind == 'floor':
        oval(bx, 620, 220, 120, '#8a6050', None)
        for i in range(-2, 3): line([(bx + 60 * i, 520), (bx + 60 * i - 30, 720)], '#7a5040', 4)
    else:
        oval(270, 520, 220, 150, '#5a7ad0', None)
        u = ease((n - 13.6) / .5)
        rect(130, 420 - 120 * u, 410, 540 - 120 * u, paper, 40)
        if u > .8:
            for i in range(3): line([(240 + 30 * i, 600), (230 + 30 * i, 570)], ink, 5)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 140 * k + 1, sea)

def wall(n): check(n, 11.05, 'WALL', 'wall')
def floor(n): check(n, 12.3, 'FLOOR', 'floor')
def pillow(n): check(n, 13.6, 'PILLOW', 'pillow')

def couch(x, y, s=1):
    rect(x - 260 * s, y - 120 * s, x + 260 * s, y + 60 * s, '#c25a4a', 30)
    rect(x - 300 * s, y - 40 * s, x - 220 * s, y + 140 * s, '#a84a3c', 24)
    rect(x + 220 * s, y - 40 * s, x + 300 * s, y + 140 * s, '#a84a3c', 24)
    rect(x - 230 * s, y + 40 * s, x + 230 * s, y + 140 * s, '#d96a58', 20)

def oncouch(n, spid=False, word='COUCH', start=14.85):
    rect(-200, -200, 740, 1160, '#3a3560', 0, None)
    couch(270, 700, 1.0)
    head(170, 545, .75, n, 'worry' if not spid else 'shock', (12, 0) if spid else (0, 0))
    rect(70, 640, 470, 760, '#5a7ad0', 30)
    if spid: spider(420, 560, 1.0, n, wave=True)
    k = pop((n - start) / .25)
    if k > 0: label(270, 250, word, 140 * k + 1, gold if not spid else red)

def couch1(n): oncouch(n)
def couch2(n): oncouch(n, True, 'HI', 16.45)

def hud(n):
    hudbadge(115, 62, 'SHOES', '%d' % thrown(n), 1, sea, 90)
    hudbadge(425, 62, 'SAFETY', '%d%%' % safety(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF THERE WAS', 'A SPIDER ON YOUR', 'CEILING AT BEDTIME?'], .05, y=178, sizes=[34, 34, 34], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, spclose, (1, 270, 480)),
    (3.0, above, (1, 270, 480)),
    (4.0, above2, (1, 270, 480)),
    (5.0, grab, (1, 270, 480)),
    (6.3, throw, (1, 270, 480)),
    (7.35, miss, (1, 270, 480)),
    (8.1, gone, (1, 270, 480)),
    (9.6, where, (1, 270, 480)),
    (10.9, wall, (1, 270, 480)),
    (12.15, floor, (1, 270, 480)),
    (13.45, pillow, (1, 270, 480)),
    (14.75, couch1, (1, 270, 480)),
    (16.35, couch2, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.8, 3.8, 4.6, 5.7, 6.5, 7.3, 8.7, 9.8, 10.8, 11.9, 12.4, 13.0, 13.8, 14.3, 14.6, 14.9, 15.1, 15.25]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=MISS, test='test' in sys.argv, sheet_times=times, hud=hud)
