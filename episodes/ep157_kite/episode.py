"""Ep157: What if you flew a kite on the windiest day of the year?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Flew a Kite on the Windiest Day of the Year'
LIFT = 9.7
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1

def wind(n):
    if n < 8.42: return int(30 + n * 3)
    return int(min(99, lerp(55, 99, (n - 8.42) / 1.3)))
def kiteft(n):
    if n < 6.2: return int(10 + n * 2)
    if n < LIFT: return int(lerp(22, 300, (n - 6.2) / 3.5))
    return int(300 + (n - LIFT) * 40)

def field(n, scroll=0, ground=700):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(3):
        x = (120 + i * 200 - n * 140) % 760 - 110
        oval(x, 150 + i * 70, 60, 20, 'white', None)
    rect(-200, ground, 740, 1160, grass, 0, None)
    for i in range(-2, 12):
        x = i * 70 - (scroll * 300) % 70
        line([(x, ground + 20), (x + 10, ground + 6)], '#5aa83a', 5)

def windlines(n, k=1.0):
    for i in range(int(6 * k)):
        y = 120 + i * 120 + 30 * sin(i * 7)
        x = (i * 173 - n * 900) % 900 - 200
        line([(x, y), (x + 120, y)], paper, 5)

def kite(x, y, s=1, n=0):
    tr(x, y, s)
    w = 6 * sin(n * 12)
    poly([(0, -80), (55 + w, 0), (0, 90), (-55 + w, 0)], red)
    poly([(0, -80), (55 + w, 0), (0, 0)], gold, None)
    poly([(0, 90), (-55 + w, 0), (0, 0)], gold, None)
    line([(0, -80), (0, 90)], ink, 4); line([(-55 + w, 0), (55 + w, 0)], ink, 4)
    for i in range(4):
        line([(0, 90 + i * 30), (12 * sin(n * 10 + i), 120 + i * 30)], ink, 3)
        oval(12 * sin(n * 10 + i), 118 + i * 30, 8, 6, (sea, pink)[i % 2], ink, 2)
    tr()

def string(a, b):
    line([a, (lerp(a[0], b[0], .5) + 20, lerp(a[1], b[1], .5) + 30), b], ink, 3)

def hook(n):
    field(n, n)
    windlines(n)
    lean = 8 * sin(n * 6)
    actor(200 + lean, 500, .8, n, 'shock', [(120, -60), (100, -40)], legs=10 * sin(n * 9), tilt=8)
    kite(460, 400 + 20 * sin(n * 3), .7, n)
    string((200 + lean + 115 * .8, 500 - 50 * .8), (460, 400 + 20 * sin(n * 3) + 60))
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'WINDY', 150 * k + 1, sea)

def kclose(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    windlines(n)
    kite(270, 540 + 20 * sin(n * 4), 2.0, n)
    k = pop((n - 1.9) / .25)
    if k > 0: label(270, 880, 'KITE', 150 * k + 1, red)

def run(n):
    field(n, n * 2)
    windlines(n, .6)
    actor(270, 440, .9, n, 'grin', [(120, -60), (-150, 200)], legs=30 * sin(n * 18))
    kite(480, 220, .5, n)
    string((270 + 120 * .9, 440 - 60 * .9), (480, 255))
    k = pop((n - 4.15) / .25)
    if k > 0: label(270, 880, 'RUN', 150 * k + 1, gold)

def up(n, start, word, c, s0):
    u = ease((n - start) / .6)
    rect(-200, -200, 740, 1160, sky, 0, None)
    windlines(n)
    s = s0 * (1 - .3 * u)
    kite(270, 420 - 60 * u, s, n)
    line([(270, 420 - 60 * u + 90 * s), (220, 1200)], ink, 3)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 150 * k + 1, c)

def kup(n): up(n, 6.2, 'UP', sea, 1.8)
def high1(n): up(n, 7.48, 'HIGHER', gold, 1.2)
def high2(n): up(n, 7.95, 'HIGHER!', red, .8)

def stronger(n):
    field(n, n)
    windlines(n, 1.6)
    for x in (80, 470):
        rect(x - 10, 500, x + 10, 700, '#8a5a3a', 0, ink, 3)
        oval(x + 30 + 10 * sin(n * 9), 470, 70, 60, '#4aa83a')
    actor(270, 440, .9, n, 'shock', [(120, -80), (100, -60)], tilt=12 + 4 * sin(n * 10))
    k = pop((n - 8.45) / .25)
    if k > 0: label(270, 880, 'STRONGER', 130 * k + 1, red)

def lift(n):
    u = ease((n - LIFT) / 1.2)
    field(n, 0, 700 + 300 * u)
    windlines(n)
    actor(270, 420 - 40 * u, .9, n, 'shock', [(40, -230), (-20, -230)], legs=12 * sin(n * 8))
    line([(270 + 10 * .9, 420 - 40 * u - 230 * .9), (330, -200)], ink, 3)
    k = pop((n - LIFT) / .25)
    if k > 0: label(270, 880, 'LIFTOFF', 150 * k + 1, gold)

def grab(n):
    u = ease((n - 11.25) / .8)
    field(n, 0, 760)
    actor(300, 300, .7, n, 'shock', [(40, -230), (-20, -230)], legs=12 * sin(n * 8))
    fy = 300 + 345 * .7
    dy = lerp(fy + 360 * .75, fy + 230 * .75, u)
    actor(lerp(500, 300, u), dy, .75, n, 'shock', [(-30, -230), (30, -230)], role=DAD, legs=20 * sin(n * 10) * (1 - u))
    oval(lerp(500, 300, u), dy + 28 * .75, 34 * .75, 10 * .75, '#453448', None)
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 880, 'GRAB', 150 * k + 1, red)

def both(n, end=False):
    u = clamp((n - 12.8) / 2)
    rect(-200, -200, 740, 1160, sky, 0, None)
    gy = lerp(820, 1100, u)
    rect(-200, gy, 740, 1300, grass, 0, None)
    for i in range(5): rect(i * 120 + 10, gy - 40, i * 120 + 70, gy, paper, 3, ink, 3)
    windlines(n)
    s = .55
    x = 270 + 20 * sin(n * 3)
    ky = 150
    actor(x, ky + 230 * s, s, n, 'grin', [(40, -230), (-20, -230)], legs=12 * sin(n * 8))
    fy = ky + 230 * s + 345 * s
    actor(x + 10 * sin(n * 4), fy + 230 * s, s, n, 'shock', [(-30, -230), (30, -230)], role=DAD, legs=25 * sin(n * 10))
    oval(x + 10 * sin(n * 4), fy + 230 * s + 28 * s, 34 * s, 10 * s, '#453448', None)
    if end: label(270, 880, 'BYE', 150, sea)
    else:
        k = pop((n - 12.85) / .25)
        if k > 0: label(270, 880, 'BOTH', 150 * k + 1, gold)

def both1(n): both(n)
def both2(n): both(n, True)

def hud(n):
    hudbadge(115, 62, 'WIND', '%d MPH' % wind(n), 1, sea, 90)
    hudbadge(425, 62, 'KITE', '%d FT' % kiteft(n), 1, red, 90)
    if n < 3.65:
        title(n, ['WHAT IF YOU FLEW', 'A KITE ON THE', 'WINDIEST DAY?'], .05, y=178, sizes=[36, 36, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.8, kclose, (1, 270, 480)),
    (3.9, run, (1, 270, 480)),
    (6.1, kup, (1, 270, 480)),
    (7.4, high1, (1, 270, 480)),
    (7.9, high2, (1, 270, 480)),
    (8.35, stronger, (1, 270, 480)),
    (9.6, lift, (1, 270, 480)),
    (11.15, grab, (1, 270, 480)),
    (12.7, both1, (1, 270, 480)),
    (14.0, both2, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.8, 3.6, 4.4, 5.2, 5.6, 6.6, 7.1, 7.6, 8.1, 8.6, 9.2, 9.8, 10.4, 11.0, 11.6, 12.2, 12.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=LIFT, test='test' in sys.argv, sheet_times=times, hud=hud)
