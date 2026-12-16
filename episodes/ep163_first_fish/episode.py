"""Ep163: What if you caught your very first fish?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Caught Your Very First Fish'
BEND = 5.05
UP = 9.97
TINY = 11.25
WATER = '#3a9ad8'
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1

def minutes(n):
    if n < 2.76: return int(n * 2)
    if n < BEND: return int(lerp(5, 60, (n - 2.76) / 2.3))
    return 60
def size(n): return '??' if n < TINY else '1 IN'

def lake(n, dock=True):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    poly([(-200, 380), (60, 300), (250, 360), (480, 290), (740, 380)], '#6aa86a', None)
    rect(-200, 380, 740, 1160, WATER, 0, None)
    for i in range(8):
        x = (i * 120 + n * 30) % 900 - 150
        curve((x, 450 + i * 70), (x + 30, 440 + i * 70), (x + 60, 450 + i * 70), '#6ab8ee', 4)
    if dock:
        rect(-200, 640, 260, 690, '#a0703a', 0, ink, 4)
        for x in (-60, 60, 200): line([(x, 690), (x, 900)], '#7a5020', 14)

def rod(hx, hy, tx, ty, bend=0.0):
    mx = (hx + tx) / 2 + bend * 60; my = (hy + ty) / 2 + bend * 80
    curve((hx, hy), (mx, my - 40), (tx, ty), '#5a3a2a', 7)
    return (tx, ty)

def bobber(x, y):
    oval(x, y, 14, 14, red); rect(x - 14, y, x + 14, y + 10, paper, 0, None); oval(x, y, 14, 14, None, ink, 3)

def hook(n):
    lake(n)
    j = 6 * sin(n * 30)
    actor(150 + j, 470, .75, n, 'shock', [(120, 60), (160, 20)], tilt=-10)
    tip = rod(150 + 160 * .75, 470 + 40 * .75, 430, 400, 1)
    line([tip, (440, 560)], ink, 3)
    for i in range(6):
        a = i * 1.05 + n * 3
        dot(440 + cos(a) * 50, 560 + sin(a) * 15, 8, paper)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'FISH ON', 150 * k + 1, sea)

def bob(n):
    lake(n, False)
    bobber(270, 560 + 8 * sin(n * 4))
    line([(270, 546 + 8 * sin(n * 4)), (300, 200)], ink, 3)
    for r in (40, 70): oval(270, 572, r + 10 * sin(n * 3), r * .25, None, '#9ad0f8', 3)
    k = pop((n - 1.5) / .25)
    if k > 0: label(270, 880, 'FIRST FISH', 120 * k + 1, gold)

def wait(n):
    lake(n)
    sx = lerp(80, 460, clamp((n - 2.7) / 2.3))
    dot(sx, 180 - 60 * sin(clamp((n - 2.7) / 2.3) * 3.14), 40, '#ffd36a')
    actor(120, 480, .6, n, 'flat', [(130, 60), (150, 40)])
    rod(120 + 140 * .6, 480 + 50 * .6, 400, 430)
    line([(400, 430), (420, 560)], ink, 3); bobber(420, 568)
    k = pop((n - 2.8) / .25)
    if k > 0: label(270, 880, 'WAITING', 140 * k + 1, sea)

def nothing(n):
    lake(n)
    actor(270, 450, .9, n, 'sleep' if int(n * 3) % 2 else 'flat', [(-130, 240), (130, 240)])
    k = pop((n - 4.6) / .2)
    if k > 0: label(270, 880, 'NOTHING', 140 * k + 1, lilac)

def bends(n):
    lake(n, False)
    u = clamp((n - BEND) / .4)
    rod(-40, 900, 380, 300 + 160 * u, u)
    line([(380, 300 + 160 * u), (400, 600)], ink, 4)
    if u < 1: bobber(400, 600 + 60 * u)
    for r in (40, 70, 100): oval(400, 610, r * u, r * .25 * u, None, paper, 4)
    k = pop((n - BEND) / .2)
    if k > 0: label(270, 880, 'BEND', 150 * k + 1, red)

def pull(n):
    lake(n)
    j = 6 * sin(n * 30)
    actor(170 + j, 450, .85, n, 'squint', [(120, 60), (160, 20)], tilt=-14)
    for i in range(3): sweat(90 + 80 * i, 330, n + i)
    tip = rod(170 + 160 * .85, 450 + 40 * .85, 470, 400, 1)
    line([tip, (480, 600)], ink, 3)
    k = pop((n - 6.35) / .25)
    if k > 0: label(270, 880, 'PULL', 150 * k + 1, red)

def dad(n):
    lake(n)
    j = 5 * sin(n * 30)
    actor(110 + j, 430, .8, n, 'shock', [(140, 100), (170, 70)], role=DAD, tilt=-10)
    oval(110 + j, 430 + 28 * .8, 34 * .8, 10 * .8, '#453448', None)
    actor(300 + j, 500, .6, n, 'squint', [(120, 60), (160, 20)], tilt=-10)
    tip = rod(300 + 140 * .6, 500 + 30 * .6, 480, 400, 1)
    line([tip, (490, 600)], ink, 3)
    k = pop((n - 8.2) / .25)
    if k > 0: label(270, 880, 'DAD', 150 * k + 1, sea)

def up(n):
    lake(n, False)
    u = clamp((n - UP) / .5)
    for i in range(10):
        a = -3.14 * i / 9
        dot(270 + cos(a) * 200 * u, 620 + sin(a) * 260 * u + 200 * u * u * (1 if u > .7 else 0), 18, paper)
    line([(270, -200), (270, 620 - 200 * u)], ink, 4)
    for i in range(4): star(80 + 130 * i, 260 + 20 * sin(n * 5 + i), 18, gold)
    k = pop((n - UP) / .2)
    if k > 0: label(270, 880, 'UP!', 150 * k + 1, gold)

def fish(x, y, s):
    tr(x, y, s)
    oval(0, 0, 30, 16, '#9ac0d8'); poly([(26, 0), (46, -14), (46, 14)], '#7aa0c0'); dot(-16, -4, 4, ink)
    tr()

def tiny(n):
    rect(-200, -200, 740, 1160, '#ffe36a', 0, None)
    line([(270, -200), (270, 420)], ink, 4)
    fish(270, 450 + 6 * sin(n * 8), 1.4 + .05 * sin(n * 9))
    rect(330, 500, 490, 660, '#ffb67d', 34, ink, 5)
    for y in (540, 580, 620): line([(430, y), (490, y)], ink, 4)
    rect(340, 390, 395, 530, '#ffb67d', 26, ink, 5)
    rect(348, 398, 387, 440, '#ffd8c0', 16, ink, 3)
    k = pop((n - TINY) / .2)
    if k > 0: label(270, 880, 'TINY', 150 * k + 1, red)

def endshot(n):
    lake(n)
    actor(130, 450, .8, n, 'flat', [(-130, 240), (130, 240)], role=DAD)
    oval(130, 450 + 28 * .8, 34 * .8, 10 * .8, '#453448', None)
    actor(350, 480, .7, n, 'flat', [(-130, 240), (150, -60)])
    line([(350 + 150 * .7, 480 - 60 * .7), (350 + 150 * .7, 440)], ink, 3)
    fish(350 + 150 * .7, 450 + 5 * sin(n * 8), .5)
    label(270, 880, '1 INCH', 150, red)

def hud(n):
    hudbadge(115, 62, 'MINUTES', str(minutes(n)), 1, sea, 90)
    hudbadge(425, 62, 'FISH SIZE', size(n), 1, red, 90)
    if n < 2.3:
        title(n, ['WHAT IF YOU CAUGHT', 'YOUR VERY', 'FIRST FISH?'], .05, y=178, sizes=[34, 38, 42], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.4, bob, (1, 270, 480)),
    (2.65, wait, (1, 270, 480)),
    (4.45, nothing, (1, 270, 480)),
    (4.95, bends, (1, 270, 480)),
    (6.2, pull, (1, 270, 480)),
    (8.05, dad, (1, 270, 480)),
    (9.85, up, (1, 270, 480)),
    (11.15, tiny, (1, 270, 480)),
    (12.45, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.6, 3.3, 4.1, 4.5, 4.9, 5.6, 6.2, 6.8, 7.4, 8.0, 8.6, 9.2, 9.8, 10.3, 10.8, 11.3, 11.9]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=UP, test='test' in sys.argv, sheet_times=times, hud=hud)
