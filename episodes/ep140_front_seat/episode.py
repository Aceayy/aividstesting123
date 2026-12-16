"""Ep140: What if you raced your little brother to the front seat?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Raced Your Little Brother to the Front Seat'
LOCK = 13.1
BRO = 4

def tocar(n): return max(0, int(30 - max(0, n - 5.9) * 7)) if n < 11 else 0
def lead(n):
    if n < 5.9: return 0
    if n < 8.4: return -int((n - 5.9) * 2)
    if n < 14.85: return min(6, int((n - 8.4) * 3) - 5)
    return -9

def house(n):
    rect(-200, -200, 740, 1160, '#ffe9c8', 0, None)
    rect(-200, 760, 740, 1160, '#c98f6a', 0, None)

def drive(n):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    rect(-200, 700, 740, 1160, '#8a8a96', 0, None)
    rect(-200, 640, 740, 700, grass, 0, None)

def car(x, y, s, n, bro=False, open_=False):
    tr(x, y, s)
    rect(-260, -60, 260, 80, red, 40)
    poly([(-160, -60), (-110, -170), (140, -170), (190, -60)], red)
    rect(-110, -150, 10, -70, '#cfe9f7', 10)
    rect(30, -150, 140, -70, '#cfe9f7', 10)
    line([(20, -60), (20, 70)], ink, 4)
    rect(60, -20, 110, -5, ink, 6)
    for d in (-1, 1): oval(d * 160, 80, 55, 55, ink); oval(d * 160, 80, 25, 25, '#c0c4d0')
    tr()
    if bro:
        head(x + 85 * s, y - 100 * s, .32 * s, n, 'grin', role=BRO)

def hook(n):
    house(n)
    for i, (r, x) in enumerate(((0, 170), (BRO, 380))):
        actor(x + 10 * sin(n * 8 + i), 450 + 15 * abs(sin(n * 8 + i)), .8 if r == 0 else .65, n, 'grin', [(-160, 160 + 60 * sin(n * 8)), (160, 160 - 60 * sin(n * 8))], role=r, legs=30 * sin(n * 8 + i))
    speedlines(n, paper, 6)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'FRONT SEAT', 100 * k + 1, red)

def eye(n):
    house(n)
    actor(150, 500, .75, n, 'squint', gaze=(14, 0))
    actor(400, 530, .62, n, 'squint', gaze=(-14, 0), role=BRO)

def letsgo(n):
    house(n)
    actor(270, 470, .9, n, 'grin', [(-130, 240), (160, -40)], role=5, talk=n < 4.6)
    k = pop((n - 3.6) / .25)
    if k > 0:
        tr(270, 240, k); rect(-150, -45, 150, 45, paper, 20); txt(0, 0, "LET'S GO", 44, ink, 'impact'); tr()

def freeze(n):
    house(n)
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    actor(150, 500, .75, n, 'shock', gaze=(14, 0))
    actor(400, 530, .62, n, 'shock', gaze=(-14, 0), role=BRO)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 880, 'FREEZE', 140 * k + 1, sea)

def run(n):
    house(n)
    for i, (r, x, sz) in enumerate(((0, 150, .75), (BRO, 400, .62))):
        actor(x + 15 * sin(n * 9 + i), 500 + 15 * abs(sin(n * 9 + i)), sz, n, 'grin', [(-160, 160 + 60 * sin(n * 9)), (160, 160 - 60 * sin(n * 9))], role=r, legs=30 * sin(n * 9 + i))
    speedlines(n, paper, 6)
    k = pop((n - 5.9) / .25)
    if k > 0: label(270, 250, 'RUN', 160 * k + 1, red)

def stairs(n, who, start, word):
    house(n)
    for i in range(7):
        rect(-200 + i * 0, 300 + i * 80, 140 + i * 70, 380 + i * 80, '#b07050', 4)
    u = ((n - start) * .8) % 1
    if who == BRO:
        x, y = lerp(60, 460, u), lerp(280, 700, u) - 20 * abs(sin(n * 12))
        actor(x, y, .5, n, 'grin', role=BRO, legs=30 * sin(n * 12))
    else:
        line([(-200, 370), (600, 780)], '#8a5a3a', 18)
        u = min(1, (n - start) / 1.3)
        x = lerp(70, 480, u); y = 370 + .5125 * (x + 200) - 175
        actor(x, y, .5, n, 'grin', [(-200, -100), (200, -100)])
        speedlines(n, paper, 5)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 130 * k + 1, sea if who == BRO else gold)

def st1(n): stairs(n, BRO, 7.15, 'STAIRS')
def rail(n): stairs(n, 0, 8.45, 'RAIL SLIDE')

def first(n):
    drive(n)
    car(330, 600, 1.0, n)
    u = ease((n - 9.9) / .8)
    actor(lerp(40, 110, u), 440, .6, n, 'grin', [(-160, 100), (160, 100)], legs=20 * sin(n * 9))
    k = pop((n - 10.0) / .25)
    if k > 0: label(270, 250, 'FIRST', 150 * k + 1, gold)

def first2(n):
    drive(n)
    car(330, 600, 1.0, n)
    actor(110, 440, .6, n, 'grin', [(-160, -160), (160, -160)])
    for i in range(5): star(60 + 100 * i, 250 + 20 * sin(n * 5 + i), 18, gold)

def grab(n):
    drive(n)
    car(240, 560, 1.6, n)
    j = 10 * sin(n * 30)
    tr(240 + 1.6 * 85 + j, 560 - 1.6 * 12, 1.4); oval(0, 0, 40, 34, '#ffb67d'); tr()
    k = pop((n - 11.85) / .25)
    if k > 0: label(270, 880, 'PULL', 150 * k + 1, sea)

def locked(n):
    drive(n)
    car(240, 560, 1.6, n)
    tr(240 + 1.6 * 85, 560 - 1.6 * 12, 1.4); oval(0, 0, 40, 34, '#ffb67d'); tr()
    rect(380, 300, 460, 380, gold, 10); curve((395, 300), (420, 240), (445, 300), ink, 10)
    k = pop((n - LOCK) / .2)
    if k > 0: label(270, 880, 'LOCKED', 140 * k + 1, red)

def unlock(n):
    house(n)
    actor(270, 470, .9, n, 'smile', [(-130, 240), (180, 60)], role=5)
    rect(270 + .9 * 180 - 20, 470 + .9 * 60 - 60, 270 + .9 * 180 + 20, 470 + .9 * 60 - 10, ink, 10)
    if n > 13.9:
        for i in range(3): curve((440 + 25 * i, 380), (470 + 25 * i, 410), (440 + 25 * i, 440), sea, 5)
    k = pop((n - 13.9) / .25)
    if k > 0: label(270, 880, 'BEEP BEEP', 120 * k + 1, sea)

def otherside(n):
    drive(n)
    u = ease((n - 14.9) / .6)
    car(270, 600, 1.3, n, bro=u > .9)
    if u < .9: actor(lerp(560, 420, u), 430, .45, n, 'grin', role=BRO, legs=30 * sin(n * 12))
    k = pop((n - 15.0) / .25)
    if k > 0: label(270, 250, 'OTHER SIDE', 115 * k + 1, red)

def endshot(n):
    drive(n)
    head(270, 480, 1.4, n, 'flat')
    label(270, 880, 'BACK SEAT', 125, red)

def hud(n):
    hudbadge(115, 62, 'TO CAR', '%d M' % tocar(n), 1, sea, 90)
    l = lead(n) if n > 0 else 0
    hudbadge(425, 62, 'YOUR LEAD', ('%+d M' % l) if l else '0 M', 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU RACED', 'YOUR LITTLE BROTHER', 'TO THE FRONT SEAT?'], .05, y=178, sizes=[34, 34, 34], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, eye, (1, 270, 480)),
    (3.0, letsgo, (1, 270, 480)),
    (4.75, freeze, (1, 270, 480)),
    (5.8, run, (1, 270, 480)),
    (7.0, st1, (1, 270, 480)),
    (8.3, rail, (1, 270, 480)),
    (9.85, first, (1, 270, 480)),
    (11.0, first2, (1, 270, 480)),
    (11.7, grab, (1, 270, 480)),
    (12.95, locked, (1, 270, 480)),
    (13.7, unlock, (1, 270, 480)),
    (14.75, otherside, (1, 270, 480)),
    (16.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.8, 3.6, 4.4, 5.2, 6.3, 7.5, 8.2, 8.9, 9.6, 10.2, 10.9, 11.4, 12.0, 12.6, 13.0, 13.6, 14.4, 15.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=LOCK, test='test' in sys.argv, sheet_times=times, hud=hud)
