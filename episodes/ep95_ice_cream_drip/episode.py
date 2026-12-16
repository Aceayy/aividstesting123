"""Ep95: What if your ice cream started melting down the cone?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Ice Cream Started Melting Down the Cone'
SKIN = ROLES[0][0]
PINK = '#ff9ad0'
BITE = 13.6
FALL = 15.3

def scoop_left(n):
    if n >= BITE + .3: return 0
    return max(0, int(100 - n * 4.5))

def drips(n):
    return int(1 + n * 2.2) if n < FALL else int(1 + FALL * 2.2)

def cone(x, y, s, n, melt=0.0, scoop=True, spin=0.0):
    tr(x, y, s)
    poly([(-60, 0), (60, 0), (0, 200)], '#e0a050', ink, 6)
    for i in range(4): line([(-50 + i * 30, 10), (-10 + i * 30, 120)], '#b07a30', 4)
    if scoop:
        oval(0, -40, 78 + 6 * melt, 60, PINK, ink, 6)
        for j in range(5):
            jx = (-40 + j * 20 + spin * 60) % 100 - 50
            rect(jx, -70 + (j % 2) * 18, jx + 8, -58 + (j % 2) * 18, [red, gold, '#3f7fff', grass][j % 4], 3, None)
        for i, dx in enumerate([-50, -10, 35, 60]):
            ln = 30 + 140 * clamp(melt - i * .2) + 8 * sin(n * 4 + i)
            if melt > i * .2:
                rect(dx - 9, 0, dx + 9, ln, PINK, 9, None)
                dot(dx, ln, 12, PINK)
    tr()

def bg(n, c='#ffe3b0'):
    rect(-200, -200, 740, 1160, c, 0, None)
    for i in range(8): dot((i * 83) % 540, (i * 137) % 900 + 50, 18, '#fff2d8')

def sun(x, y, n, r=70):
    for i in range(10):
        a = i * 6.283 / 10 + n
        line([(x + (r + 15) * cos(a), y + (r + 15) * sin(a)), (x + (r + 50) * cos(a), y + (r + 50) * sin(a))], gold, 8)
    dot(x, y, r, gold)

def kid(x, y, s, n, m='smile', melt=0.0, scoop=True, spin=0.0, bob=0.0):
    actor(x, y, s, n, m, [(-150, 220), (150, 80 + bob)], gaze=(12, -6))
    cone(x + 150 * s, y + (20 + bob) * s, .7 * s, n, melt, scoop, spin)

def hand(x, y, s=1.0, sticky=0.0, n=0):
    oval(x, y, 120 * s, 70 * s, SKIN, ink, 6)
    for i in range(4): oval(x - 90 * s + i * 50 * s, y - 70 * s, 26 * s, 40 * s, SKIN, ink, 5)
    for i in range(int(sticky * 6)):
        dot(x - 80 * s + i * 32 * s, y - 20 * s + 20 * sin(i * 2) * s, 16 * s, PINK)

def hook(n):
    bg(n)
    sun(450, 300, n)
    cone(270, 560, 1.6, n, .3 + n * .3)
    hand(270, 900, 1.2)

def holding(n):
    bg(n, '#bfeaff')
    sun(450, 260, n)
    kid(240, 470, .75, n, 'smile', .5)

def dripclose(n):
    bg(n)
    cone(270, 360, 1.3, n, .8)
    hand(270, 760, 1.2, clamp((n - 3.5) / .6), n)
    u = clamp((n - 3.1) / .4)
    if u < 1: dot(230, 560 + 160 * u, 20, PINK)
    else: burst(240, 720, (n - 3.5) * 2, PINK)
    k = pop((n - 3.5) / .25)
    if k > 0: label(270, 880, 'DRIP!', 120 * k + 1, red)

def lick(n, m='squint', fast=False, t0=4.8, word='LICK'):
    bg(n, '#bfeaff')
    sp = 18 if fast else 6
    bob = 30 * sin(n * sp)
    head(200, 520, 1.0, n, m, gaze=(16, 0), talk=True)
    cone(390, 480 + bob, .9, n, .6 + (n - 4.6) * .08)
    if fast: speedlines(n, paper, 6, 300, 700)
    k = pop((n - t0) / .25)
    if k > 0: label(270, 880, word, 120 * k + 1, sea)

def lick1(n): lick(n)
def lick2(n): lick(n, 'angry', True, 8.2, 'FASTER!')

def drip2(n):
    bg(n)
    cone(270, 420, 1.4, n, 1.0)
    u = clamp((n - 6.0) / .4)
    dot(330, 560 + 260 * u, 22, PINK)
    k = pop((n - 6.1) / .25)
    if k > 0: label(270, 880, 'ANOTHER ONE', 80 * k + 1, red)

def spin(n):
    bg(n, '#bfeaff')
    kid(220, 470, .8, n, 'worry', .9, spin=(n - 6.8) * 4)
    for i in range(3):
        a = n * 8 + i * 2.1
        dot(340 + 90 * cos(a), 520 + 30 * sin(a), 10, paper)
    k = pop((n - 7.1) / .25)
    if k > 0: label(270, 880, 'SPIN', 120 * k + 1, gold)

def everywhere(n):
    bg(n)
    kid(220, 450, .75, n, 'shock', 1.0)
    for i in range(7):
        u = (n * 1.4 + i * .15) % 1
        dot(290 + (i % 3) * 30, 520 + 300 * u, 12, PINK)
    for i in range(4):
        oval(120 + i * 110, 830, 40 + 10 * clamp(n - 9.1), 14, PINK, None)
    k = pop((n - 9.6) / .25)
    if k > 0: label(270, 220, 'EVERYWHERE', 90 * k + 1, red)

def sticky(n):
    bg(n, '#ffe9b5')
    s = clamp((n - 10.8) / .8)
    hand(150, 520, .9, 1, n)
    hand(400, 520 - 40 * s, .9, 1, n)
    for i in range(3):
        line([(220 + i * 30, 500), (330 + i * 20, 500 - 40 * s + 10 * sin(n * 4 + i))], PINK, 8)
    k = pop((n - 11.8) / .25)
    if k > 0: label(270, 880, 'STICKY', 120 * k + 1, PINK)

def windup(n):
    bg(n, '#bfeaff')
    u = ease(clamp((n - 12.3) / 1.2))
    head(190, 500, 1.1, n, 'shock', gaze=(16, 0), talk=True)
    cone(430 - 90 * u, 470, 1.0, n, 1.0)
    k = pop((n - 12.8) / .25)
    if k > 0: label(270, 880, 'BIG BITE', 100 * k + 1, gold)

def chomp(n):
    bg(n, '#bfeaff')
    head(190, 500, 1.1, n, 'grin' if n < BITE else 'shock', gaze=(16, 0))
    if n < BITE:
        cone(340, 470, 1.0, n, 1.0)
    else:
        u = n - BITE
        cone(340, 470, 1.0, n, 0, scoop=False)
        tr(380 + 200 * u, 380 - 300 * u + 500 * u * u, 1)
        oval(0, 0, 78, 60, PINK, ink, 6)
        tr()
        burst(340, 430, u * 2, red)
    k = pop((n - BITE) / .25)
    if k > 0: label(270, 880, 'BONK', 120 * k + 1, red)

def falls(n):
    bg(n, '#c9c9d9')
    rect(-200, 760, 740, 1160, '#a0a0b0', 0)
    u = clamp((n - 14.7) / (FALL - 14.7))
    if u < 1:
        tr(270, 200 + 520 * u * u, 1.2)
        oval(0, 0, 78, 60, PINK, ink, 6)
        tr()
    else:
        oval(270, 770, 160, 40, PINK, ink, 6)
        burst(270, 740, (n - FALL) * 2, PINK)
    k = pop((n - FALL - .4) / .25)
    if k > 0: label(270, 880, 'SPLAT', 120 * k + 1, red)

def deadpan(n):
    bg(n)
    kid(230, 440, .9, n, 'flat', 0, scoop=False)

def hud(n):
    hudbadge(115, 62, 'SCOOP LEFT', f'{scoop_left(n)}%', 1, red, 90)
    hudbadge(425, 62, 'DRIPS', str(drips(n)), 1, sea, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOUR ICE CREAM', 'STARTED MELTING?'], .05, y=178, sizes=[36, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, holding, (1, 270, 480)),
    (2.3, hook, (1.1, 270, 470)),
    (3.1, dripclose, (1, 270, 480)),
    (4.6, lick1, (1, 270, 480)),
    (5.9, drip2, (1, 270, 480)),
    (6.8, spin, (1, 270, 480)),
    (8.0, lick2, (1, 270, 480)),
    (9.1, everywhere, (1, 270, 480)),
    (10.8, sticky, (1, 270, 480)),
    (12.2, windup, (1, 270, 480)),
    (13.3, chomp, (1, 270, 480)),
    (14.7, falls, (1, 270, 480)),
    (16.3, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, .9, 1.6, 2.6, 3.6, 4.4, 5.4, 6.4, 7.2, 8.0, 8.9, 9.9, 10.8, 11.8, 12.6, 13.6, 14.5, 15.2, 16.2, 17.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=FALL, test='test' in sys.argv, sheet_times=times, hud=hud)
