"""Ep132: What if you tried to sneak a cookie before dinner?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Sneak a Cookie Before Dinner'
CLINK = 11.0

def stealth(n):
    if n < CLINK: return max(70, 100 - int(n * 2.5))
    return 0

def tojar(n): return max(0, int(200 - n * 19))

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    rect(-200, 700, 740, 1160, '#e0a76b', 0, None)
    for i in range(-3, 12): rect(i * 90, 700, i * 90 + 88, 1160, '#d69a5e', 0, None) if i % 2 else None

def shelf(x, y, s=1, lid=0.0, jar=True):
    rect(x - 150 * s, y, x + 150 * s, y + 20 * s, '#ae5b48', 6)
    if jar:
        tr(x, y, s)
        rect(-60, -130, 60, 0, '#cfe9f7', 20)
        for i in range(4): oval(-30 + 20 * i, -50 - 25 * (i % 2), 24, 22, '#c98a4a', ink, 3)
        rect(-70, -150 - 60 * lid, 70, -125 - 60 * lid, '#e85a5a', 12)
        dot(0, -160 - 60 * lid, 14, '#e85a5a')
        txt(0, -95, 'COOKIES', 20, ink, 'impact')
        tr()

def stove(x, y, s, n, stir=True):
    rect(x - 180 * s, y, x + 180 * s, y + 600 * s, '#c8d0e0', 10)
    rect(x - 120 * s, y - 120 * s, x + 120 * s, y, '#55506e', 20)
    rect(x - 140 * s, y - 130 * s, x + 140 * s, y - 105 * s, '#3a3550', 10)
    if stir:
        for i in range(3):
            u = (n * .7 + i / 3) % 1
            oval(x + 110 * s + 20 * s * i, y - 150 * s - 120 * s * u, 14 + 18 * u, 12 + 14 * u, '#eef2f8', None)

def mom(n, x, y, s, m='squint', stir=True, talk=False):
    a = sin(n * 6) * 40 if stir else 0
    actor(x, y, s, n, m, [(-130, 230), (40 + a, 230)], role=5, talk=talk)
    line([(x + (40 + a) * s, y + 230 * s), (x + (20 + a) * s, y + 100 * s)], '#8a5a3a', 10)

def chair(x, y, s=1):
    rect(x - 90 * s, y, x + 90 * s, y + 25 * s, '#5a6aa8', 8)
    rect(x - 90 * s, y - 160 * s, x - 65 * s, y, '#5a6aa8', 6)
    for d in (-1, 1): line([(x + d * 70 * s, y + 25 * s), (x + d * 70 * s, y + 150 * s)], ink, 10)

def scene(n, kidx=380, kidy=400, onchair=True, m='grin', lid=0.0, mm='squint', stir=True, talk=False, reach=True):
    kitchen(n)
    shelf(400, 290, .8, lid)
    if onchair: chair(kidx, kidy + 160 * .55 + 140)
    hands = [(-130, 240), (60, -220)] if reach else None
    actor(kidx, kidy, .55, n, m, hands)
    mom(n, 170, 470, .75, mm, stir, talk)
    stove(170, 700, .9, n, stir)

def hook(n):
    scene(n, m='grin')
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'SHHH', 150 * k + 1, sea)

def peek(n):
    kitchen(n)
    shelf(270, 480, 1.0)
    head(270 + 15 * sin(n * 3), 720, 1.1, n, 'grin', gaze=(0, -14))

def cooking(n):
    kitchen(n)
    mom(n, 270, 440, .9, 'smile')
    stove(270, 720, 1.1, n)
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 880, 'COOKING', 120 * k + 1, gold)

def topshelf(n, z):
    kitchen(n)
    shelf(270, 560, 1.6)
    k = pop((n - 4.4) / .25)
    if k > 0: label(270, 880, 'TOP SHELF', 120 * k + 1, red)

def ts1(n): topshelf(n, 1)

def push(n):
    kitchen(n)
    u = ease((n - 6.7) / 1.3)
    cx = lerp(150, 300, u)
    chair(cx + 130, 650, 1.0)
    actor(cx - 20, 470, .7, n, 'squint', [(-130, 240), (200, 200)], legs=10 * sin(n * 6))
    k = pop((n - 6.7) / .25)
    if k > 0: label(270, 250, 'PUSH', 140 * k + 1, sea)

def slowly(n):
    kitchen(n)
    for d in (-1, 1):
        fx = 270 + d * 90 + 10 * sin(n * 2 + d)
        rect(fx - 60, 620 - 20 * max(0, sin(n * 2 + d)), fx + 60, 680 - 20 * max(0, sin(n * 2 + d)), paper, 22)
        line([(fx, 300), (fx, 640)], '#48446a', 60)
    k = pop((n - 8.25) / .2)
    if k > 0: label(270, 250, 'SLOWLY', 130 * k + 1, sea)

def climb(n):
    u = ease((n - 8.7) / .7)
    scene(n, kidy=lerp(540, 400, u), onchair=True, m='squint', reach=u > .8)
    k = pop((n - 8.75) / .25)
    if k > 0: label(270, 880, 'CLIMB', 130 * k + 1, gold)

def lift(n):
    kitchen(n)
    u = ease((n - 9.8) / .8)
    shelf(270, 640, 1.8, u * .8)
    k = pop((n - 9.75) / .25)
    if k > 0: label(270, 880, 'LIFT', 140 * k + 1, sea)

def clink(n):
    kitchen(n)
    j = 8 * sin(n * 60)
    shelf(270 + j, 640, 1.8, .8)
    burst(270, 280, n, red, 60, 170)
    k = pop((n - CLINK) / .2)
    if k > 0: label(270, 880, 'CLINK', 150 * k + 1, red)

def stops(n):
    kitchen(n)
    mom(n, 270, 440, .9, 'flat', False)
    stove(270, 720, 1.1, n, False)
    k = pop((n - 11.75) / .25)
    if k > 0: label(270, 880, 'STOPPED', 120 * k + 1, red)

def freeze(n):
    kitchen(n)
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    actor(270, 450, .9, n, 'shock', [(-130, 240), (150, -240)])
    for i in range(6): star(80 + 80 * i, 300 + 40 * sin(i), 14, paper)
    k = pop((n - 12.75) / .25)
    if k > 0: label(270, 880, 'FREEZE', 140 * k + 1, sea)

def putback(n):
    scene(n, m='shock', mm='squint', stir=True, talk=n < 14.8)
    k = pop((n - 13.5) / .25)
    if k > 0:
        tr(170, 300, k); rect(-160, -40, 160, 40, paper, 20); txt(0, 0, 'PUT IT BACK', 34, ink, 'impact'); tr()

def nolook(n):
    kitchen(n)
    mom(n, 270, 440, .9, 'squint')
    stove(270, 720, 1.1, n)
    k = pop((n - 15.05) / .25)
    if k > 0: label(270, 880, "DIDN'T LOOK", 100 * k + 1, gold)

def endshot(n):
    kitchen(n)
    head(270, 480, 1.4, n, 'sad')
    label(270, 880, 'BUSTED', 150, red)

def hud(n):
    hudbadge(115, 62, 'STEALTH', '%d%%' % stealth(n), 1, sea, 90)
    hudbadge(425, 62, 'TO COOKIES', '%d CM' % tojar(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU TRIED', 'TO SNEAK A COOKIE', 'BEFORE DINNER?'], .05, y=178, sizes=[34, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, peek, (1, 270, 480)),
    (3.0, cooking, (1, 270, 480)),
    (4.3, ts1, (1, 270, 480)),
    (5.5, ts1, (1.25, 270, 560)),
    (6.6, push, (1, 270, 480)),
    (8.2, slowly, (1, 270, 480)),
    (8.65, climb, (1, 270, 480)),
    (9.65, lift, (1, 270, 480)),
    (10.95, clink, (1, 270, 480)),
    (11.7, stops, (1, 270, 480)),
    (12.7, freeze, (1, 270, 480)),
    (13.45, putback, (1, 270, 480)),
    (15.0, nolook, (1, 270, 480)),
    (16.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.8, 2.6, 3.6, 4.8, 5.9, 7.3, 8.4, 9.2, 10.3, 11.2, 12.1, 13.0, 13.8, 14.5, 15.3, 16.0, 16.7, 17.2, 17.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=CLINK, test='test' in sys.argv, sheet_times=times, hud=hud)
