"""Ep149: What if you built a sandcastle right by the water?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Built a Sandcastle Right by the Water'
FALLS = 14.8
SAND = '#e8c47a'; DSAND = '#c9a25a'; CS = '#f6dc9a'

def towers(n):
    if n < 4.8: return min(3, int(n * .7))
    return 4
def wave_m(n):
    if n < 10.4: return max(0, int(20 - n * 1.9))
    return 0

def beach(n, water=0.0):
    rect(-200, -200, 740, 1160, '#9fdcff', 0, None)
    rect(-200, 300, 740, 420, '#2a8ad0', 0, None)
    rect(-200, 420, 740, 1160, SAND, 0, None)
    if water > 0:
        y = 420 + 200 * water
        rect(-200, 420, 740, y, '#4aa8e8', 0, None)
        for i in range(-2, 9): curve((i * 90, y), (i * 90 + 45, y + 15 + 6 * sin(n * 5 + i)), (i * 90 + 90, y), paper, 6)

def castle(x, y, s, n, nt=4, moat=True, fall=0.0, gull=False):
    if moat: oval(x, y + 40 * s, 230 * s, 60 * s, '#4aa8e8', DSAND, 5)
    if fall >= 1:
        oval(x, y + 10 * s, 160 * s, 45 * s, CS, ink, 4)
        for i in range(5): oval(x - 100 * s + 50 * i * s, y - 5 * s, 30 * s, 20 * s, CS, ink, 3)
        return
    d = fall * 40 * s
    rect(x - 130 * s, y - 80 * s + d, x + 130 * s, y + 30 * s, CS, 8, ink, 4)
    for i in range(nt):
        tx = x - 105 * s + 70 * s * i
        rect(tx - 28 * s, y - 180 * s + d * (1 + i % 2), tx + 28 * s, y - 70 * s + d, CS, 6, ink, 4)
        for k in range(3): rect(tx - 28 * s + 20 * k * s, y - 200 * s + d * (1 + i % 2), tx - 16 * s + 20 * k * s, y - 178 * s + d * (1 + i % 2), CS, 2, ink, 3)
    rect(x - 25 * s, y - 30 * s + d, x + 25 * s, y + 30 * s, DSAND, 20, None)

def gull(x, y, s, n, flap=True):
    tr(x, y, s)
    a = 30 * sin(n * 18) if flap else 0
    poly([(-10, 0), (-90, -40 - a), (-40, 0)], paper); poly([(10, 0), (90, -40 - a), (40, 0)], paper)
    oval(0, 0, 45, 28, paper)
    oval(35, -18, 20, 18, paper); dot(40, -22, 4, ink)
    poly([(52, -18), (78, -12), (52, -8)], gold)
    tr()

def hook(n):
    beach(n, .3 + .1 * sin(n * 2))
    castle(330, 760, 1.0, n)
    actor(120, 560, .55, n, 'shock', [(-160, -100), (160, -100)])
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'SAVE IT', 140 * k + 1, red)

def cclose(n):
    beach(n)
    castle(270, 820, 1.6, n)

def build(n, start, word, nt, moat):
    beach(n)
    castle(270, 760, 1.4, n, nt, moat)
    oval(150 + 30 * sin(n * 12), 870, 40, 36, '#ffb67d')
    k = pop((n - start) / .2)
    if k > 0: label(270, 250, word, 140 * k + 1, sea)

def dig(n):
    beach(n)
    oval(270, 760, 180, 60, DSAND, None)
    for i in range(4):
        u = (n * 3 + i / 4) % 1
        dot(270 + 140 * u, 720 - 160 * sin(u * 3), 12, SAND)
    oval(250 + 30 * sin(n * 14), 750, 50, 44, '#ffb67d')
    k = pop((n - 3.32) / .2)
    if k > 0: label(270, 250, 'DIG', 150 * k + 1, sea)

def stack(n): build(n, 4.06, 'STACK', 1, False)
def four(n): build(n, 4.8, 'FOUR TOWERS', 4, False)
def moat(n): build(n, 5.55, 'MOAT', 4, True)

def perfect(n):
    beach(n)
    castle(270, 760, 1.4, n)
    for i in range(5): star(80 + 95 * i, 270 + 20 * sin(n * 5 + i), 18, gold)
    k = pop((n - 6.28) / .2)
    if k > 0: label(270, 250, 'PERFECT', 140 * k + 1, gold)

def picture(n):
    beach(n)
    castle(160, 800, .9, n)
    actor(400, 470, .6, n, 'grin', [(-110, 170), (-40, 170)])
    rect(325, 535, 395, 600, ink, 10)
    if int(n * 3) % 3 == 0: rect(-200, -200, 740, 1160, '#ffffff', 0, None) if False else None
    k = pop((n - 7.05) / .25)
    if k > 0: label(270, 250, 'SMILE', 140 * k + 1, sea)

def wave(n):
    beach(n, min(.6, (n - 8.8) * .4))
    castle(270, 820, 1.2, n)
    h = min(1, (n - 8.8) / 1.2)
    poly([(-200, 420), (740, 420), (740, 420 - 300 * h), (300, 420 - 360 * h), (-200, 420 - 260 * h)], '#2a8ad0', None)
    for i in range(-2, 9): curve((i * 90, 420 - 290 * h), (i * 90 + 45, 400 - 330 * h), (i * 90 + 90, 420 - 290 * h), paper, 8)
    k = pop((n - 8.9) / .25)
    if k > 0: label(270, 880, 'BIG WAVE', 125 * k + 1, red)

def around(n):
    rect(-200, -200, 740, 1160, '#4aa8e8', 0, None)
    for i in range(6):
        u = (n * .8 + i / 6) % 1
        curve((-100 + 150 * i - 60 * u, 300 + 500 * u), (-60 + 150 * i - 60 * u, 290 + 500 * u), (-20 + 150 * i - 60 * u, 300 + 500 * u), paper, 5)
    oval(270, 700, 220, 90, SAND, DSAND, 5)
    castle(270, 690, 1.1, n, moat=False)
    k = pop((n - 10.45) / .25)
    if k > 0: label(270, 880, 'AROUND IT', 108 * k + 1, sea)

def survives(n):
    beach(n, .15)
    castle(270, 780, 1.4, n)
    for i in range(5): star(80 + 95 * i, 270 + 20 * sin(n * 5 + i), 18, gold)
    k = pop((n - 11.95) / .25)
    if k > 0: label(270, 880, 'SURVIVED', 125 * k + 1, gold)

def seagull(n):
    beach(n)
    u = ease((n - 13.0) / 1.0)
    castle(270, 820, 1.4, n)
    gull(lerp(560, 200, u), lerp(250, 820 - 1.4 * 215, u), 1.0, n, u < 1)
    k = pop((n - 13.0) / .25)
    if k > 0: label(270, 250, 'SEAGULL', 135 * k + 1, red)

def collapse(n):
    beach(n)
    f = min(1.0, (n - FALLS) / .4)
    castle(270, 820, 1.4, n, fall=f)
    gull(200, 520 - 200 * f, 1.0, n, True)
    if f >= 1: burst(270, 800, n, SAND, 60, 170)
    k = pop((n - FALLS) / .2)
    if k > 0: label(270, 250, 'GONE', 150 * k + 1, red)

def endshot(n):
    beach(n)
    head(270, 520, 1.4, n, 'flat')
    gull(430, 280, .7, n)
    label(270, 880, 'SEAGULL WINS', 84, red)

def hud(n):
    hudbadge(115, 62, 'TOWERS', '%d' % (towers(n) if n < FALLS else 0), 1, gold, 90)
    hudbadge(425, 62, 'WAVE IN', '%d M' % wave_m(n), 1, sea, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU BUILT', 'A SANDCASTLE RIGHT', 'BY THE WATER?'], .05, y=178, sizes=[34, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, cclose, (1, 270, 480)),
    (3.2, dig, (1, 270, 480)),
    (3.95, stack, (1, 270, 480)),
    (4.7, four, (1, 270, 480)),
    (5.45, moat, (1, 270, 480)),
    (6.2, perfect, (1, 270, 480)),
    (6.95, picture, (1, 270, 480)),
    (8.75, wave, (1, 270, 480)),
    (10.3, around, (1, 270, 480)),
    (11.85, survives, (1, 270, 480)),
    (12.85, seagull, (1, 270, 480)),
    (14.65, collapse, (1, 270, 480)),
    (15.85, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.5, 2.9, 3.6, 4.3, 4.9, 5.6, 6.5, 7.6, 8.4, 9.0, 9.6, 10.4, 11.0, 11.7, 12.4, 13.0, 13.4, 13.9, 14.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=FALLS, test='test' in sys.argv, sheet_times=times, hud=hud)
