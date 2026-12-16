"""Ep118: What if every step you took made the floor creak?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Every Step You Took Made the Floor Creak'
MOM = 14.6
CREAKS = [.3, .9, 6.5, 8.7, 11.5, 13.3, 13.6, 13.9, 14.2]
WOOD = '#a8683f'

def creaks(n): return sum(1 for c in CREAKS if n >= c)

def noise(n):
    v = 12
    for c in CREAKS:
        if n >= c: v = max(v, int(70 - (n - c) * 30))
    return v

def hall(n, light=0.0):
    rect(-200, -200, 740, 1160, mixc('#3b3466', '#8a6fbf', light), 0, None)
    rect(-200, 700, 740, 1160, mixc('#5a3a2a', WOOD, .5 + light * .5), 0, None)
    for i in range(-3, 12): line([(i * 90, 700), (i * 90 - 40, 1160)], '#4a2e20', 4)
    for x in (60, 480):
        rect(x - 70, 300, x + 70, 700, '#6a4a8a', 6)
        dot(x + 45, 500, 8, gold)

def creakwave(x, y, n, c=gold):
    for i in range(3):
        r = 30 + i * 30 + (n * 90) % 30
        curve((x - r, y - r * .6), (x, y - r), (x + r, y - r * .6), c, 5)

def foot(x, y, s, lift=0.0):
    oval(x, y - lift, 80 * s, 40 * s, '#9fb7ff')
    rect(x - 30 * s, y - 220 * s - lift, x + 30 * s, y - 20 * s - lift, '#6c82d6', 20)

def hook(n):
    hall(n)
    rect(-200, 400, 740, 1160, WOOD, 0, None)
    for i in range(-2, 8): line([(i * 120, 400), (i * 120 - 60, 1160)], '#7a4a2a', 6)
    p = (n * 1.6) % 1
    foot(200, 700, 1.4, 60 * (1 - abs(sin(n * 4.5))))
    foot(360, 640, 1.2, 0)
    creakwave(200, 640, n)
    k = pop((n - .3) / .2)
    if k > 0: label(270, 900, 'CREEEAK', 110 * k + 1, gold)

def wince(n):
    rect(-200, -200, 740, 1160, '#3b3466', 0, None)
    head(270, 480, 1.6, n, 'worry')
    for i in range(3): sweat(130 + 130 * i, 300, n + i)

def clock_(n):
    hall(n)
    clockface(270, 470, 2.0, 1, int(n * 6) % 60, n)
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 880, 'WAY PAST BEDTIME', 70 * k + 1, lilac)

def sneakout(n):
    hall(n)
    u = ease((n - 4.6) / .8)
    x = 60 + 160 * clamp((n - 5.0) / 1.2)
    actor(x, 440, .8, n, 'squint', [(-120, 0), (130, 60)], gaze=(16, 0), pj=True, legs=10 * sin(n * 5))
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 220, 'SNEAK MODE', 100 * k + 1, sea)

def firststep(n):
    hall(n)
    rect(-200, 400, 740, 1160, WOOD, 0, None)
    for i in range(-2, 8): line([(i * 120, 400), (i * 120 - 60, 1160)], '#7a4a2a', 6)
    u = ease((n - 6.3) / .25)
    foot(270, 700, 1.5, 80 * (1 - u))
    if u >= 1: creakwave(270, 620, n)
    k = pop((n - 6.5) / .2)
    if k > 0: label(270, 900, 'CREAK', 120 * k + 1, gold)

def slower(n):
    hall(n)
    a = sin((n - 7.6) * 2)
    actor(270, 440, .9, n, 'squint', [(-160, -20), (160, -20)], pj=True, legs=40 * a)
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 880, 'SLOWER', 120 * k + 1, sea)

def louder(n):
    hall(n)
    actor(270, 440, .9, n, 'shock', [(-160, -60), (160, -60)], pj=True)
    creakwave(270, 780, n, red)
    k = pop((n - 8.7) / .2)
    if k > 0: label(270, 220, 'CREEEEAK', 110 * k + 1, red)

def tiptoe(n):
    hall(n)
    x = 140 + 200 * clamp((n - 9.7) / 1.6)
    actor(x, 400 + 8 * sin(n * 10), .85, n, 'squint', [(-160, 20), (160, 20)], gaze=(16, 0), pj=True, legs=8 * sin(n * 10))
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 220, 'TIPTOES', 120 * k + 1, sky)

def creak2(n):
    hall(n)
    rect(-200, 400, 740, 1160, WOOD, 0, None)
    foot(270, 700, 1.5, 0)
    creakwave(270, 620, n, red)
    label(270, 900, 'CREAK', 130, red)

def stairs_(n, s=1.0):
    rect(-200, -200, 740, 1160, '#3b3466', 0, None)
    for i in range(8):
        y = 300 + i * 95
        rect(-200 + i * 70, y, 740, y + 95, WOOD, 4, '#4a2e20', 5)

def stairtop(n):
    stairs_(n)
    actor(120, 210, .6, n, 'worry', gaze=(16, 16), pj=True)
    k = pop((n - 12.1) / .25)
    if k > 0: label(270, 880, 'THE STAIRS', 110 * k + 1, lilac)

def allcreak(n):
    stairs_(n)
    i = min(7, int((n - 13.2) / .17))
    x = -200 + i * 70 + 120
    y = 300 + i * 95
    actor(x, y - 230 * .6 + 20, .6, n, 'shock', pj=True)
    for j in range(i + 1):
        txt(-200 + j * 70 + 330, 300 + j * 95 + 48, 'CREAK', 26, gold, 'impact')

def dooropen(n):
    hall(n)
    u = ease((n - MOM) / .5)
    poly([(410, 300), (550, 300), (740, 900), (300, 900)], mixc('#3b3466', '#fff3a0', u * .8), None)
    rect(410, 300, 410 + 140 * (1 - u) + 10, 700, '#6a4a8a', 6)
    actor(130, 440, .8, n, 'shock', gaze=(16, 0), pj=True)
    k = pop((n - MOM) / .25)
    if k > 0: label(270, 220, 'DOOR', 130 * k + 1, gold)

def mom(n):
    hall(n, .5)
    actor(270, 440, .95, n, 'shock', [(-150, 220), (150, 220)], role=5, pj=True)
    k = pop((n - 15.7) / .25)
    if k > 0: label(270, 880, 'MOM', 150 * k + 1, pink)

def cookies(x, y, s):
    for i in range(3): oval(x + (i - 1) * 30 * s, y - i * 6 * s, 30 * s, 26 * s, '#d9a066', ink, 4); dot(x + (i - 1) * 30 * s, y - i * 6 * s, 5 * s, '#5a3a2a')

def snack(n):
    hall(n, .5)
    actor(160, 440, .8, n, 'grin', [(-130, 220), (140, 120)], pj=True)
    actor(390, 430, .85, n, 'grin', [(-140, 120), (150, 220)], role=5, pj=True)
    cookies(390 - 140 * .85, 430 + 120 * .85, 1.0)
    k = pop((n - 16.7) / .25)
    if k > 0: label(270, 220, 'SNACK BUDDY', 90 * k + 1, gold)

def endshot(n):
    rect(-200, -200, 740, 1160, '#3b3466', 0, None)
    head(170, 470, .95, n, 'grin')
    oval(380 - 40 * .95, 470 - 144 * .95, 56 * .95, 52 * .95, ROLES[5][1])
    head(380, 470, .95, n, 'grin', role=5)
    cookies(270, 650, 1.6)
    label(270, 870, 'SHHH', 150, lilac)

def hud(n):
    hudbadge(115, 62, 'CREAKS', str(creaks(n)), 1, red, 90)
    hudbadge(425, 62, 'NOISE', '%d DB' % noise(n), 1, gold, 90)
    if n < 2.85:
        title(n, ['WHAT IF EVERY STEP', 'MADE THE FLOOR CREAK?'], .05, y=178, sizes=[38, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, wince, (1, 270, 480)),
    (2.8, clock_, (1, 270, 480)),
    (4.5, sneakout, (1, 270, 480)),
    (6.3, firststep, (1, 270, 480)),
    (7.6, slower, (1, 270, 480)),
    (8.6, louder, (1, 270, 480)),
    (9.6, tiptoe, (1, 270, 480)),
    (11.4, creak2, (1, 270, 480)),
    (11.9, stairtop, (1, 270, 480)),
    (13.2, allcreak, (1, 270, 480)),
    (14.5, dooropen, (1, 270, 480)),
    (15.5, mom, (1, 270, 480)),
    (16.5, snack, (1, 270, 480)),
    (18.0, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.6, 3.6, 4.7, 5.6, 6.4, 7.2, 7.9, 8.8, 9.8, 10.2, 10.6, 11.6, 12.3, 13.1, 13.9, 14.6, 15.3, 16.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=MOM, test='test' in sys.argv, sheet_times=times, hud=hud)
