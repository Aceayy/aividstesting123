"""Ep106: What if you tried to make toast by yourself?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Make Toast by Yourself'
DOWN = 5.0
ALARM = 9.5
POP = 16.3
DOGC = '#d9a066'

def done(n):
    if n < DOWN: return int(n * 2)
    return min(999, int((n - DOWN) * 60))

def smoke_pct(n):
    return 0 if n < 8.0 else min(100, int((n - 8.0) * 25))

def bread_c(n):
    return mixc('#f4d29a', '#1e1b1b', clamp((n - DOWN) / 10))

def kitchen(n, red_=0.0):
    c = mixc('#c9f0d6', '#ff9a9a', red_)
    rect(-200, -200, 740, 1160, c, 0, None)
    rect(-200, 640, 740, 1160, '#e0a76b', 0, None)
    rect(-200, 600, 740, 660, '#f4e3c0', 6)

def toaster(x, y, s, n, down=0.0, bread=True, shake=0.0, popped=0.0):
    j = shake * 6 * sin(n * 50)
    x += j
    if bread:
        by = y - 110 * s + 70 * s * down - 260 * s * popped
        for d in (-1, 1):
            rect(x + d * 55 * s - 40 * s, by - 50 * s, x + d * 55 * s + 40 * s, by + 40 * s, bread_c(n), 16)
    rect(x - 150 * s, y - 110 * s, x + 150 * s, y + 90 * s, '#c8d0e0', 40)
    for d in (-1, 1): rect(x + d * 55 * s - 44 * s, y - 118 * s, x + d * 55 * s + 44 * s, y - 100 * s, ink, 6)
    ly = y - 60 * s + 70 * s * down
    rect(x + 150 * s, ly - 14 * s, x + 200 * s, ly + 14 * s, ink, 6)
    dot(x - 100 * s, y + 40 * s, 12 * s, red if down > .5 else '#55506e')

def smoke(x, y, n, amt=1.0):
    for i in range(int(6 * amt)):
        u = (n * .8 + i * .17) % 1
        oval(x - 40 + 50 * sin(i * 2 + n), y - 300 * u, 30 + 40 * u, 24 + 30 * u, mixc('#8a8a9a', '#d8d8e0', u), None)

def alarm(x, y, s, n, on=False):
    rect(x - 80 * s, y - 20 * s, x + 80 * s, y + 30 * s, paper, 20)
    dot(x, y + 5 * s, 14 * s, red if on and int(n * 6) % 2 else '#aa4444')
    if on:
        for d in (-1, 1):
            for i in range(3): curve((x + d * (100 + 30 * i) * s, y - 40 * s), (x + d * (120 + 30 * i) * s, y), (x + d * (100 + 30 * i) * s, y + 40 * s), red, 5)

def hook(n):
    kitchen(n)
    toaster(270, 560, 1.3, n, 0, True, .5)
    for i in range(3): star(150 + 120 * i, 300 + 15 * sin(n * 6 + i), 18)

def excited(n):
    kitchen(n)
    actor(200, 420, .78, n, 'grin', [(-150, 220), (170, 80)], gaze=(16, 0))
    rect(200 + 170 * .78 - 40, 420 + 30, 200 + 170 * .78 + 40, 420 + 120, '#f4d29a', 16)
    toaster(450, 600, .5, n)

def breadin(n):
    kitchen(n)
    u = clamp((n - 3.0) / 1.0)
    toaster(270, 600, 1.3, n, 0, True)
    if u < 1:
        for d in (-1, 1):
            rect(270 + d * 72 - 52, 200 + 200 * u, 270 + d * 72 + 52, 320 + 200 * u, '#f4d29a', 18)
    k = pop((n - 3.5) / .25)
    if k > 0: label(270, 880, 'BREAD IN', 110 * k + 1, gold)

def lever(n):
    kitchen(n)
    u = clamp((n - 4.6) / .4)
    toaster(240, 600, 1.25, n, u)
    oval(240 + 175 * 1.25, 600 - 60 * 1.25 + 70 * 1.25 * u - 40, 40, 34, ROLES[0][0])
    k = pop((n - DOWN) / .25)
    if k > 0: label(270, 220, 'CLICK', 120 * k + 1, sea)

def waiting(n):
    kitchen(n)
    toaster(420, 600, .6, n, 1)
    actor(170, 420, .78, n, 'flat', [(-150, 220), (150, 220)], gaze=(16, 6), legs=10 * max(0, sin(n * 12)))
    clockface(420, 260, .9, 3, int(n * 30) % 60, n)
    k = pop((n - 6.0) / .25)
    if k > 0: label(270, 880, 'WAIT', 120 * k + 1, sea)

def nothing(n):
    kitchen(n)
    toaster(270, 600, 1.3, n, 1)
    smoke(270, 450, n, .3)
    k = pop((n - 7.2) / .25)
    if k > 0: label(270, 880, 'NOTHING', 120 * k + 1, red)

def sniff(n):
    kitchen(n)
    head(270, 540, 1.3, n, 'squint', gaze=(0, -10))
    smoke(380, 420, n, .8)
    k = pop((n - 8.6) / .25)
    if k > 0: label(270, 880, 'SMOKE', 120 * k + 1, ink)

def beep(n):
    kitchen(n, .4 + .4 * sin(n * 12))
    alarm(270, 400, 1.6, n, True)
    smoke(270, 760, n, 1)
    k = pop((n - ALARM) / .25)
    if k > 0: label(270, 880, 'BEEP BEEP', 100 * k + 1, red)

def towel(n):
    kitchen(n, .3 + .3 * sin(n * 12))
    alarm(270, 160, 1.0, n, True)
    a = 60 * sin(n * 14)
    actor(270, 470, .75, n, 'shock', [(-150 + a, -200), (150 + a, -200)], gaze=(0, -16))
    rect(270 + a * .75 - 90, 230, 270 + a * .75 + 90, 290, sea, 12)
    smoke(270, 760, n, .6)

def howl(n):
    kitchen(n, .3)
    tr(330, 640, 1.6)
    oval(0, 0, 100, 60, DOGC)
    line([(90, -20), (130 + 10 * sin(n * 30), -60)], DOGC, 18)
    for dx in (-60, -25, 30, 65): rect(dx - 10, 30, dx + 10, 95, DOGC, 6)
    line([(-60, -20), (-90, -70)], DOGC, 50)
    oval(-100, -80, 50, 50, DOGC)
    oval(-78, -118, 18, 36, '#8a5a3a')
    dot(-92, -90, 7, ink)
    oval(-130, -118, 28, 24, DOGC)
    oval(-142, -134, 12, 14 + 4 * sin(n * 20), ink)
    tr()
    for i in range(3):
        u = (n * 1.2 + i * .33) % 1
        txt(200 - 60 * u, 360 - 120 * u, 'O', 30 + 10 * i, ink, 'impact')
    k = pop((n - 12.4) / .25)
    if k > 0: label(270, 220, 'AWOOOO', 120 * k + 1, sea)

def momin(n):
    kitchen(n, .3)
    u = clamp((n - 13.4) / .5)
    actor(-60 + 300 * u, 450, .8, n, 'shock', [(-170, -60), (170, -60)], role=5, gaze=(16, 0), legs=25 * sin(n * 14) if u < 1 else 0)
    smoke(420, 700, n, .7)

def shaking(n):
    kitchen(n, .2)
    toaster(270, 600, 1.4, n, 1, True, 1)
    smoke(270, 420, n, 1)

def popup(n):
    kitchen(n, .2)
    u = clamp((n - POP) / .4)
    toaster(270, 640, 1.2, n, 1 - u, True, 0, u)
    if n > POP: burst(270, 400, (n - POP) * 2, gold)
    smoke(270, 400, n, 1)
    k = pop((n - POP) / .25)
    if k > 0: label(270, 220, 'POP!', 130 * k + 1, red)

def charcoal(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    for d in (-1, 1):
        rect(270 + d * 110 - 90, 380, 270 + d * 110 + 90, 600, '#1e1b1b', 30)
        for i in range(3): dot(270 + d * 110 - 40 + 40 * i, 450 + 40 * (i % 2), 10, '#3a3434')
    smoke(270, 360, n, .8)
    k = pop((n - 18.4) / .25)
    if k > 0: label(270, 860, 'CHARCOAL', 110 * k + 1, ink)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    for i in range(5): dot(200 + 35 * i, 600 + 15 * (i % 2), 12, '#55505a')
    label(270, 860, 'CRUNCHY', 120, gold)

def hud(n):
    hudbadge(115, 62, 'TOASTED', f'{done(n)}%', 1, red, 90)
    hudbadge(425, 62, 'SMOKE', f'{smoke_pct(n)}%', 1, sea, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU TRIED TO', 'MAKE TOAST YOURSELF?'], .05, y=178, sizes=[38, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, excited, (1, 270, 480)),
    (2.5, breadin, (1, 270, 480)),
    (4.2, lever, (1, 270, 480)),
    (5.7, waiting, (1, 270, 480)),
    (6.9, nothing, (1, 270, 480)),
    (8.0, sniff, (1, 270, 480)),
    (9.2, beep, (1, 270, 480)),
    (10.7, towel, (1, 270, 480)),
    (12.0, howl, (1, 270, 480)),
    (13.3, momin, (1, 270, 480)),
    (14.3, shaking, (1, 270, 480)),
    (15.6, popup, (1, 270, 480)),
    (16.8, charcoal, (1, 270, 480)),
    (18.6, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.2, 3.2, 4.1, 5.0, 5.8, 6.6, 7.4, 8.3, 9.2, 10.0, 10.8, 11.6, 12.5, 13.4, 14.2, 15.0, 16.0, 16.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=POP, test='test' in sys.argv, sheet_times=times, hud=hud)
