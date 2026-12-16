"""Ep143: What if your little brother yelled, the floor is lava?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Little Brother Yelled the Floor Is Lava'
STEP = 12.6
BRO = 4

def lava_f(n): return int(1800 + n * 37 + 20 * sin(n * 6))
def jumps(n): return sum(n >= t for t in (3.35, 4.9, 6.45, 9.0))

def room(n):
    rect(-200, -200, 740, 1160, '#ffe0b8', 0, None)
    rect(-200, 740, 740, 1160, '#ff5a2a', 0, None)
    for i in range(9):
        u = (n * .6 + i / 9) % 1
        oval((i * 83) % 600 - 30, 800 + (i * 37) % 300, 16 + 20 * u, 10 + 12 * u, '#ffb03a', None)
    for i in range(-2, 9): curve((i * 90, 760), (i * 90 + 45, 745 + 8 * sin(n * 3 + i)), (i * 90 + 90, 760), '#ffd24a', 5)

def couch(x, y, s=1):
    rect(x - 200 * s, y - 120 * s, x + 200 * s, y + 60 * s, '#5a7ad0', 30)
    rect(x - 230 * s, y - 40 * s, x - 170 * s, y + 140 * s, '#4a62b0', 24)
    rect(x + 170 * s, y - 40 * s, x + 230 * s, y + 140 * s, '#4a62b0', 24)
    rect(x - 180 * s, y + 40 * s, x + 180 * s, y + 140 * s, '#6a8ae0', 20)

def chair(x, y, s=1):
    rect(x - 90 * s, y - 140 * s, x + 90 * s, y + 20 * s, '#c25a4a', 20)
    rect(x - 100 * s, y + 10 * s, x + 100 * s, y + 70 * s, '#d96a58', 16)
    for d in (-1, 1): line([(x + d * 80 * s, y + 70 * s), (x + d * 80 * s, y + 140 * s)], ink, 10)

def pillow(x, y, s=1):
    rect(x - 80 * s, y - 30 * s, x + 80 * s, y + 30 * s, gold, 26)

def lamp(x, y, s=1, tip=0.0):
    tr(x, y, s)
    a = tip * 1.4
    top = (110 * sin(a) * 2, -220 * cos(a))
    line([(0, 0), top], ink, 10)
    tr()
    tx, ty = x + top[0] * s, y + top[1] * s
    poly([(tx - 60 * s, ty + 30 * s), (tx + 60 * s, ty + 30 * s), (tx + 40 * s, ty - 50 * s), (tx - 40 * s, ty - 50 * s)], '#ffd36a')
    rect(x - 50 * s, y, x + 50 * s, y + 20 * s, ink, 6)

def hook(n):
    room(n)
    j = 40 * abs(sin(n * 4))
    actor(270, 420 - j, .8, n, 'shock', [(-200, -60), (200, -60)], legs=40 * sin(n * 4))
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'FLOOR IS LAVA', 82 * k + 1, red)

def yell(n):
    room(n)
    actor(270, 470, .85, n, 'shock', [(-130, 60), (130, 60)], role=BRO, talk=True)

def oncouch(n):
    room(n)
    couch(270, 640, 1.1)
    u = ease((n - 3.3) / .5)
    actor(270, lerp(700, 420, u) if u < 1 else 420, .6, n, 'grin', [(-180, -100), (180, -100)])
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 250, 'COUCH', 140 * k + 1, sea)

def onchair(n):
    room(n)
    chair(270, 620, 1.3)
    u = ease((n - 4.9) / .5)
    actor(270, lerp(700, 440, u) if u < 1 else 440, .55, n, 'grin', [(-180, -100), (180, -100)], role=BRO)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 250, 'CHAIR', 140 * k + 1, gold)

def leap(n):
    room(n)
    pillow(420, 730, 1.2)
    u = min(1, (n - 6.4) / 1.3)
    x = lerp(60, 420, u); y = 520 - 200 * sin(u * 3.14)
    actor(x, y, .55, n, 'grin', [(-200, -60), (200, -60)], legs=40)
    speedlines(n, paper, 4, 300, 600, 60)
    k = pop((n - 6.45) / .25)
    if k > 0: label(270, 250, 'LEAP', 150 * k + 1, sea)

def slides(n):
    room(n)
    u = ease((n - 7.95) / .8)
    x = lerp(220, 380, u)
    pillow(x, 730, 1.2)
    actor(x + 20 * sin(n * 20), 520, .55, n, 'shock', [(-200, -100), (200, 40)])
    speedlines(n, paper, 4, 650, 760, 60)
    k = pop((n - 8.0) / .25)
    if k > 0: label(270, 250, 'SLIDE', 150 * k + 1, red)

def grablamp(n):
    room(n)
    lamp(400, 720, 1.4)
    actor(230, 470, .6, n, 'worry', [(-200, 80), (260, -120)])
    k = pop((n - 9.0) / .25)
    if k > 0: label(270, 250, 'LAMP', 150 * k + 1, gold)

def tips(n):
    room(n)
    t = ease((n - 10.3) / .6)
    lamp(400, 720, 1.4, t)
    actor(230 + 60 * t, 470 + 60 * t, .6, n, 'shock', [(-200, -120), (260, -120 + 100 * t)])
    if t >= 1: burst(470, 720, n, gold, 50, 140)
    k = pop((n - 10.3) / .25)
    if k > 0: label(270, 250, 'CRASH', 150 * k + 1, red)

def momin(n):
    room(n)
    rect(320, 260, 500, 740, '#ae5b48', 10)
    u = ease((n - 11.55) / .6)
    actor(lerp(560, 410, u), 470, .65, n, 'flat', role=5)
    actor(130, 470, .55, n, 'shock', [(-160, -200), (160, -200)])
    k = pop((n - 11.55) / .25)
    if k > 0: label(270, 250, 'MOM', 150 * k + 1, sea)

def stepped(n):
    room(n)
    rect(-200, 200, 740, 740, '#ffe0b8', 0, None)
    u = ease((n - 12.6) / .5)
    for d in (-1, 1):
        x = 270 + d * 90
        down = u if d == 1 else 0
        line([(x, 0), (x, 560 + 160 * down)], '#27325c', 60)
        rect(x - 50, 560 + 160 * down, x + 70, 620 + 160 * down, '#e85a5a', 20)
    if u > .8:
        for i in range(5): oval(360 + 40 * sin(i * 2), 740 - 20 * i - 30 * ((n * 2) % 1), 10 + 3 * i, 8 + 2 * i, '#ffb03a', None)
    k = pop((n - STEP) / .2)
    if k > 0: label(270, 250, 'ON THE LAVA', 98 * k + 1, red)

def gone(n):
    room(n)
    actor(270, 450, .85, n, 'sad', [(-130, 60), (130, 60)], role=BRO, talk=True)
    for i in range(4):
        u = (n * 2 + i / 4) % 1
        dot(220 + 100 * (i % 2), 470 + 200 * u, 10, '#5ac8ff')
    k = pop((n - 14.4) / .25)
    if k > 0:
        tr(270, 230, k); rect(-170, -45, 170, 45, paper, 20); txt(0, 0, "SHE'S GONE!", 44, ink, 'impact'); tr()

def cleanroom(n):
    room(n)
    actor(270, 480, .9, n, 'flat', [(-130, 240), (200, -100)], role=5, talk=n < 17.4)
    k = pop((n - 15.95) / .25)
    if k > 0:
        tr(270, 230, k); rect(-230, -45, 230, 45, paper, 20); txt(0, 0, 'GO CLEAN YOUR ROOM', 36, ink, 'impact'); tr()

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe0b8', 0, None)
    rect(-200, 740, 740, 1160, '#c9a07a', 0, None)
    head(170, 500, .9, n, 'sad')
    head(390, 520, .75, n, 'sad', role=BRO)
    label(270, 880, 'GAME OVER', 108, red)

def hud(n):
    hudbadge(115, 62, 'LAVA', '%d F' % lava_f(n), 1, red, 90)
    hudbadge(425, 62, 'JUMPS', '%d' % jumps(n), 1, sea, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOUR LITTLE', 'BROTHER YELLED THE', 'FLOOR IS LAVA?'], .05, y=178, sizes=[34, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, yell, (1, 270, 480)),
    (3.2, oncouch, (1, 270, 480)),
    (4.75, onchair, (1, 270, 480)),
    (6.3, leap, (1, 270, 480)),
    (7.85, slides, (1, 270, 480)),
    (8.85, grablamp, (1, 270, 480)),
    (10.15, tips, (1, 270, 480)),
    (11.4, momin, (1, 270, 480)),
    (12.45, stepped, (1, 270, 480)),
    (13.4, stepped, (1, 270, 480)),
    (14.25, gone, (1, 270, 480)),
    (15.8, cleanroom, (1, 270, 480)),
    (17.6, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.7, 3.1, 4.4, 5.6, 6.3, 7.0, 7.6, 8.4, 9.2, 9.8, 10.4, 11.1, 11.6, 12.4, 13.0, 14.0, 14.6, 15.3, 16.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=STEP, test='test' in sys.argv, sheet_times=times, hud=hud)
