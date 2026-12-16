"""Ep151: What if you were the last one left in dodgeball?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Were the Last One Left in Dodgeball'
BONK = 13.4
ROLESEQ = [1, 2, 4, 1, 2, 4]

def dodged(n):
    if n < 8.2: return int(n * .8)
    return min(20, 6 + int((n - 8.2) * 5))
def team(n):
    if n < 11.5: return 1
    if n < BONK: return 6
    return 5

def gym(n):
    rect(-200, -200, 740, 1160, '#dfe8f0', 0, None)
    rect(-200, 640, 740, 1160, '#e0a76b', 0, None)
    for i in range(-3, 12): line([(i * 70, 640), (i * 70 - 60, 1160)], '#cf9358', 4)
    line([(-200, 760), (740, 760)], red, 6)

def ball(x, y, s=1):
    oval(x, y, 34 * s, 34 * s, red)
    curve((x - 30 * s, y - 8 * s), (x, y + 10 * s), (x + 30 * s, y - 8 * s), '#b83a3a', max(2, int(4 * s)))

def hook(n):
    gym(n)
    actor(270 + 40 * sin(n * 6), 470, .8, n, 'shock', [(-200, 0), (200, 0)], legs=30 * sin(n * 6))
    for i in range(4):
        u = (n * 1.5 + i / 4) % 1
        ball(-50 + 650 * u, 300 + 120 * i, 1)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'LAST ONE', 140 * k + 1, red)

def alone(n):
    gym(n)
    actor(270, 520, .65, n, 'worry')

def bench(n):
    gym(n)
    rect(-200, 640, 740, 680, '#8a5a3a', 6)
    for i in range(5): actor(60 + 105 * i, 470, .45, n, 'sad', role=[1, 2, 4, 3 if False else 1, 2][i])
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 250, 'ALL OUT', 140 * k + 1, red)

def six(n):
    gym(n)
    for i in range(6):
        x = 60 + 84 * i
        actor(x, 470 + 20 * (i % 2), .4, n, 'grin', [(-130, 240), (150, -60)], role=ROLESEQ[i])
        ball(x + .4 * 150, 470 + 20 * (i % 2) - .4 * 60 - 20, .7)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 250, 'SIX', 160 * k + 1, gold)

def incoming(n):
    gym(n)
    u = (n - 6.6) / 1.4
    for i in range(6):
        ball(270 + 200 * cos(i) * (1 - u), 470 + 200 * sin(i) * (1 - u), .8 + 1.4 * u)
    k = pop((n - 6.7) / .25)
    if k > 0: label(270, 880, 'INCOMING', 125 * k + 1, red)

def move(n, start, word, kind):
    gym(n)
    u = ease((n - start) / .3)
    if kind == 'duck':
        actor(270, 470 + 120 * u, .8, n, 'squint', [(-200, 60), (200, 60)])
        ball(-50 + 700 * ((n - start) / .7), 420, 1)
    elif kind == 'jump':
        actor(270, 470 - 140 * sin(min(1, (n - start) / .7) * 3.14), .8, n, 'grin', [(-200, -100), (200, -100)], legs=40)
        ball(600 - 700 * ((n - start) / .7), 760, 1)
    else:
        f = int((n - start) * 10) % 2
        actor(270, 470, .8, n, 'grin', [(-200, -40), (200, 40)] if f else [(-200, 40), (200, -40)])
        for i in range(3): curve((100, 350 + 120 * i), (270, 300 + 120 * i), (440, 350 + 120 * i), paper, 6)
        ball(-50 + 700 * ((n - start) / .7), 600, 1)
    k = pop((n - start) / .2)
    if k > 0: label(270, 250, word, 150 * k + 1, sea)

def duck(n): move(n, 8.25, 'DUCK', 'duck')
def jump(n): move(n, 9.0, 'JUMP', 'jump')
def spin(n): move(n, 9.72, 'SPIN', 'spin')

def catch(n):
    gym(n)
    actor(270, 470, .8, n, 'grin', [(-60, 150), (60, 150)])
    ball(270, 470 + .8 * 130, 1.3)
    for i in range(5): star(80 + 95 * i, 270 + 20 * sin(n * 5 + i), 18, gold)
    k = pop((n - 10.5) / .25)
    if k > 0: label(270, 880, 'CAUGHT IT', 120 * k + 1, gold)

def backin(n):
    gym(n)
    u = ease((n - 11.5) / 1.0)
    actor(270, 470, .6, n, 'grin', [(-180, -120), (180, -120)])
    for i in range(5):
        x = lerp(-80 - 60 * i, 40 + 110 * i if i < 2 else 330 + 70 * (i - 2), u)
        actor(x, 500, .45, n, 'grin', [(-160, -100), (160, -100)], role=[1, 2, 4, 1, 2][i], legs=20 * sin(n * 8 + i))
    k = pop((n - 11.55) / .25)
    if k > 0: label(270, 250, 'BACK IN', 140 * k + 1, sea)

def bonk(n):
    gym(n)
    u = min(1, (n - BONK) / .3)
    actor(270, 470, .8, n, 'shock' if u >= 1 else 'grin', [(-180, -120), (180, -120)])
    ball(lerp(600, 290, u), lerp(150, 330, u), 1.2)
    if u >= 1: burst(270, 340, n, gold, 40, 120)
    k = pop((n - BONK) / .2)
    if k > 0: label(270, 880, 'BONK', 150 * k + 1, red)

def dizzy(n):
    gym(n)
    head(270, 500, 1.3, n, 'squint')
    for i in range(5):
        a = n * 4 + i * 1.26
        star(270 + 150 * cos(a), 330 + 40 * sin(a), 20, gold)
    oval(330, 340, 40, 26, '#ff9aa0', None)

def endshot(n):
    gym(n)
    head(270, 500, 1.3, n, 'flat')
    label(270, 880, "YOU'RE OUT", 110, red)

def hud(n):
    hudbadge(115, 62, 'DODGED', '%d' % dodged(n), 1, sea, 90)
    hudbadge(425, 62, 'TEAM IN', '%d' % team(n), 1, red, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU WERE THE', 'LAST ONE LEFT', 'IN DODGEBALL?'], .05, y=178, sizes=[32, 38, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, alone, (1, 270, 480)),
    (3.2, bench, (1, 270, 480)),
    (4.75, six, (1, 270, 480)),
    (6.55, incoming, (1, 270, 480)),
    (8.1, duck, (1, 270, 480)),
    (8.85, jump, (1, 270, 480)),
    (9.6, spin, (1, 270, 480)),
    (10.35, catch, (1, 270, 480)),
    (11.35, backin, (1, 270, 480)),
    (12.4, backin, (1, 270, 480)),
    (13.15, bonk, (1, 270, 480)),
    (14.5, dizzy, (1, 270, 480)),
    (15.55, endshot, (1, 270, 480)),
    (16.5, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.5, 3.0, 4.5, 5.8, 6.5, 7.3, 7.8, 8.6, 9.3, 9.9, 10.6, 11.3, 11.7, 12.0, 12.6, 13.1, 13.6, 14.2, 14.7]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=BONK, test='test' in sys.argv, sheet_times=times, hud=hud)
