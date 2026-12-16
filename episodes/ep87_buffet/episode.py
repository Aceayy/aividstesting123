"""Ep87: What if you went to an all you can eat buffet?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Went to an All You Can Eat Buffet'
SKIN = ROLES[0][0]
ADDS = [4.15, 4.7, 5.4, 6.1, 6.45, 6.8, 7.6, 7.9, 8.2, 8.5, 8.8]
BITES = [12.6, 12.95, 13.3, 13.65]

def items(n):
    return sum(n > t for t in ADDS)

def bites(n):
    return sum(n > t for t in BITES)

def stomach(n):
    return min(100, int(n * 2) + 18 * bites(n) + (10 if n > 14.7 else 0))

def food(kind, x, y, s=1):
    if kind == 0:
        poly([(x - 50 * s, y - 20 * s), (x + 50 * s, y - 20 * s), (x, y + 30 * s)], gold)
        for d in (-1, 0, 1): dot(x + d * 20 * s, y - 8 * s, 6 * s, red)
    elif kind == 1:
        for i in range(5): rect(x - 30 * s + i * 14 * s, y - 50 * s, x - 22 * s + i * 14 * s, y, '#ffd75a', 2, ink, 2)
        rect(x - 36 * s, y - 20 * s, x + 36 * s, y + 24 * s, red, 6)
    elif kind == 2:
        oval(x, y, 50 * s, 22 * s, '#f2dca0')
        for i in range(3): curve((x - 40 * s, y - 6 * s + i * 6 * s), (x, y - 16 * s + i * 6 * s), (x + 40 * s, y - 6 * s + i * 6 * s), '#c9a860', 3)
    elif kind == 3:
        oval(x, y, 40 * s, 22 * s, '#a85a2e')
        rect(x + 30 * s, y - 6 * s, x + 56 * s, y + 6 * s, paper, 4, ink, 2)
    else:
        oval(x, y, 44 * s, 20 * s, [grass, pink, lilac, sea, gold][kind % 5])

KINDS = [0, 1, 2, 3, 3, 3, 4, 5, 6, 7, 8]

def plate(x, y, s, n, k=None, wob=0.0):
    oval(x, y, 140 * s, 34 * s, paper)
    oval(x, y, 100 * s, 22 * s, '#ecebf4', None)
    k = items(n) if k is None else k
    for i in range(k):
        off = wob * sin(n * 6 + i * .3) * i * 2 * s
        drop = 0
        if i < len(ADDS): drop = 300 * s * (1 - ease(clamp((n - ADDS[i]) / .3)))
        food(KINDS[i], x + off + ((i * 37) % 30 - 15) * s, y - 26 * s - i * 40 * s - drop, s)

def buffet(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    rect(-200, 560, 740, 1160, '#c98a5a', 0)
    rect(-200, 520, 740, 600, '#d9d9e8', 10)
    for i in range(4):
        x = 50 + i * 150
        rect(x - 60, 470, x + 60, 530, '#c9c9d9', 10)
        food(i, x, 470 - 6 * sin(n * 5 + i), 1.1)

def hook(n):
    buffet(n)
    actor(270, 650, .75, n, 'grin', [(-150, 200), (150, 200)], gaze=(0, -14))
    plate(270 + 120, 650 + 150, .7, n, 3 + int(n * 2) % 4, wob=1)

def drool(n):
    rect(-200, -200, 740, 1160, '#ffb6c6', 0, None)
    head(270, 520, 1.35, n, 'grin', gaze=(0, -10))
    oval(330, 650 + 20 * sin(n * 3), 12, 26, '#70e7ff')

def grab(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    u = ease(clamp((n - 2.8) / .5))
    plate(270, 560 + 300 * (1 - u), 1.6, n, 0)
    k = pop((n - 3.0) / .25)
    if k > 0: label(270, 860, 'GRAB A PLATE', 80 * k + 1, sea)

def pile(n, labs, fy=None):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    plate(270, 720, 1.4, n)
    cur = [(t, w) for t, w in labs if n > t]
    if cur:
        t, w = cur[-1]
        k = pop((n - t) / .25)
        label(270, 860, w, 96 * k + 1, red)

def pile1(n): pile(n, [(4.15, 'PIZZA'), (4.7, 'FRIES')])
def pile2(n): pile(n, [(5.4, 'NOODLES')])
def pile3(n): pile(n, [(6.1, '3 WINGS')])

def tower(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    plate(270, 820, 1.0, n, wob=.5)
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 230, 'A TOWER', 100 * k + 1, red)

def hold(n):
    buffet(n)
    actor(200, 600, .7, n, 'shock', [(150, 150), (210, 150)], gaze=(16, -14))
    plate(350, 720, .6, n, wob=1.2)

def walk(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    rect(-200, 760, 740, 1160, '#e8c39a', 0)
    x = 120 + (n - 9.2) * 50
    actor(x, 450, .7, n, 'worry', [(150, 150), (210, 150)], gaze=(16, -14), legs=6 * sin(n * 3))
    plate(x + 125, 560, .55, n, wob=2)
    k = pop((n - 9.6) / .25)
    if k > 0: label(270, 840, 'VERY SLOWLY', 72 * k + 1, red)

def sit(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    actor(170, 470, .75, n, 'grin', [(-120, 260), (160, 250)], gaze=(16, 0))
    rect(-200, 700, 740, 1160, '#c98a5a', 0)
    plate(380, 720, .6, n)
    k = pop((n - 11.5) / .25)
    if k > 0: label(270, 870, 'SIT DOWN', 100 * k + 1, sea)

def chew(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    head(270, 480, 1.35, n, 'squint', gaze=(0, 0), talk=True)
    b = bites(n)
    if b: label(270, 860, f'BITE {b}', 110, red)

def sighs(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    actor(170, 500, .75, n, 'sleep', [(-140, 250), (140, 250)], tilt=-10)
    rect(-200, 700, 740, 1160, '#c98a5a', 0)
    plate(380, 720, .6, n, max(0, items(n) - 2))

def full(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    rect(170, 220, 370, 760, paper, 30)
    u = stomach(n) / 100
    rect(190, 740 - 500 * u, 350, 740, red, 20, None)
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 870, 'FULL', 130 * k + 1, red)

def cake(x, y, s, n):
    rect(x - 130 * s, y - 120 * s, x + 130 * s, y + 60 * s, '#ffb6c6', 20)
    rect(x - 130 * s, y - 130 * s, x + 130 * s, y - 80 * s, paper, 20)
    dot(x, y - 160 * s, 26 * s, red)
    for i in range(3): rect(x - 70 * s + i * 60 * s, y - 220 * s, x - 60 * s + i * 60 * s, y - 135 * s, '#4f8cff', 4)

def dessert(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    cake(370, 640, .9, n)
    actor(140, 450, .65, n, 'worry', [(-130, 250), (130, 250)], gaze=(16, 6))
    k = pop((n - 16.0) / .25)
    if k > 0: label(270, 230, 'STILL DESSERT', 78 * k + 1, gold)

def hud(n):
    hudbadge(115, 62, 'STOMACH', f'{stomach(n)}%', 1, red, 90)
    hudbadge(425, 62, 'ON PLATE', f'{items(n)}', 1, gold, 90)
    if n < 2.7:
        title(n, ['WHAT IF YOU WENT TO AN', 'ALL YOU CAN EAT BUFFET?'], .05, y=178, sizes=[36, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 560)),
    (1.3, drool, (1, 270, 480)),
    (2.7, grab, (1, 270, 480)),
    (4.0, pile1, (1, 270, 480)),
    (5.3, pile2, (1.1, 270, 500)),
    (6.0, pile3, (1, 270, 480)),
    (7.3, tower, (1, 270, 480)),
    (8.4, hold, (1, 270, 500)),
    (9.2, walk, (1, 270, 480)),
    (10.4, walk, (1.15, 330, 480)),
    (11.35, sit, (1, 270, 480)),
    (12.4, chew, (1, 270, 480)),
    (13.95, sighs, (1, 270, 480)),
    (14.7, full, (1, 270, 480)),
    (15.8, dessert, (1, 270, 480)),
    (17.0, dessert, (1.15, 320, 500)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.3, 3.0, 3.6, 4.2, 4.8, 5.4, 6.1, 6.8, 7.4, 8.1, 8.8, 9.5, 10.2, 11.0, 11.7, 12.5, 13.5, 14.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=14.7, test='test' in sys.argv, sheet_times=times, hud=hud)
