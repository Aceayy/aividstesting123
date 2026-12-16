"""Ep109: What if you tried to stop the microwave before it beeps?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Stop the Microwave Before It Beeps'
BEEP = 12.16
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1
SK = ROLES[0][0]
KEYS = [(0, 15), (5.04, 10), (6.4, 5), (8.16, 3), (9.2, 2), (10.76, 1), (BEEP, 0)]

def secs(n):
    for (a, va), (b, vb) in zip(KEYS, KEYS[1:]):
        if n < b: return max(vb, int(ceil(lerp(va, vb, (n - a) / (b - a)))))
    return 0

def awake(n):
    if n < 13.0: return 0
    return min(4, 1 + int((n - 13.0) / .4))

def kitchen(n, light=0.0):
    rect(-200, -200, 740, 1160, mixc('#223050', '#ffe3a8', light), 0, None)
    rect(-200, 640, 740, 1160, mixc('#2a2a40', '#c98a5a', light), 0, None)
    rect(-200, 600, 740, 660, mixc('#3b4566', '#f4e3c0', light), 6)

def microwave(x, y, s, n, beep=0.0):
    tr(x, y, s)
    rect(-200, -130, 200, 130, '#d8dde8', 18)
    on = n < BEEP
    rect(-175, -105, 70, 105, '#ffd36a' if on else '#3a3f55', 12)
    if on:
        a = n * 3
        oval(-52, 60, 90, 18, '#fff3c4', ink, 3)
        oval(-52 + 30 * cos(a), 40, 50 * abs(cos(a)) + 12, 26, '#ff8a5c')
    rect(90, -105, 180, -40, ink, 8)
    v = secs(n)
    txt(135, -72, '0:%02d' % v, 30, red if v <= 3 else grass, 'impact')
    for r in range(3):
        for c in range(2): rect(98 + c * 44, -25 + r * 30, 130 + c * 44, -3 + r * 30, paper, 4, ink, 3)
    rect(98, 70, 174, 104, red, 8, ink, 3); txt(136, 88, 'STOP', 18, paper, 'impact')
    tr()
    if beep > 0:
        for i in range(3):
            curve((x + 210 * s + i * 30, y - 60 - i * 20), (x + 240 * s + i * 40, y), (x + 210 * s + i * 30, y + 60 + i * 20), red, 8)

def digits(n, v, c):
    rect(-200, -200, 740, 1160, '#1b1f33', 0, None)
    rect(30, 300, 510, 660, ink, 30, '#55607f', 10)
    s = 1 + .08 * sin(n * 20)
    txt(270, 480, '0:%02d' % v, int(190 * s), c, 'impact')

def finger(x, y, s, shake=0.0, n=0):
    """horizontal finger from the right, tip at (x, y)."""
    j = shake * 8 * sin(n * 60)
    tr(x, y + j, s)
    rect(0, -28, 240, 28, SK, 28)
    oval(300, 20, 90, 80, SK)
    oval(24, -6, 14, 18, '#ffd9c7', ink, 3)
    tr()

def hook(n):
    kitchen(n)
    microwave(200, 470, 1.0, n)
    finger(390 + 15 * sin(n * 5), 557, .9, 1, n)
    k = pop((n - .2) / .25)
    if k > 0: label(270, 870, 'STOP IT AT 0:01', 80 * k + 1, red)

def tiptoe(n):
    kitchen(n)
    microwave(420, 520, .55, n)
    x = 60 + 120 * clamp((n - 1.4) / 1.4)
    actor(x, 450, .8, n, 'squint', [(-120, 60), (130, 30 + 20 * sin(n * 6))], gaze=(16, 0), pj=True, legs=10 * sin(n * 8))
    k = pop((n - 1.8) / .25)
    if k > 0: label(270, 880, 'SHHH', 120 * k + 1, sky)

def watch(n):
    kitchen(n)
    microwave(330, 560, .7, n)
    actor(150, 420, 1.0, n, 'squint', [(140, 180), (-130, 240)], gaze=(16, 6), pj=True)
    k = pop((n - 3.8) / .25)
    if k > 0: label(270, 880, 'EYES ON IT', 90 * k + 1, gold)

def ten(n):
    digits(n, secs(n), grass)
    k = pop((n - 5.1) / .25)
    if k > 0: label(270, 220, 'TEN', 120 * k + 1, grass)

def five(n):
    digits(n, secs(n), gold)
    k = pop((n - 6.4) / .25)
    if k > 0: label(270, 220, 'FIVE', 120 * k + 1, gold)

def ready(n):
    kitchen(n)
    microwave(200, 470, 1.0, n)
    finger(440 - 60 * clamp((n - 7.1) / .8), 557, .9, .4, n)
    k = pop((n - 7.3) / .25)
    if k > 0: label(270, 870, 'GET READY', 100 * k + 1, sea)

def three(n):
    digits(n, secs(n), red)
    sweat(470, 250, n)
    k = pop((n - 8.2) / .25)
    if k > 0: label(270, 220, 'THREE', 120 * k + 1, red)

def two(n):
    kitchen(n)
    microwave(200, 470, 1.0, n)
    finger(380, 557, .9, 1.5, n)
    k = pop((n - 9.2) / .25)
    if k > 0: label(270, 870, 'TWO', 140 * k + 1, red)

def slip(n):
    kitchen(n)
    microwave(200, 470, 1.0, n)
    u = ease((n - 9.9) / .4)
    finger(380 + 40 * u, 557 + 160 * u, .9, 0, n)
    if u > .5: speedlines(n, paper, 3, 380, 640)
    k = pop((n - 10.0) / .25)
    if k > 0: label(270, 220, 'SLIP', 140 * k + 1, sky)

def one(n):
    kitchen(n)
    microwave(340, 560, .7, n)
    actor(130, 430, .95, n, 'shock', [(170 + 40 * sin(n * 9), 140), (160, 200)], gaze=(16, 6), pj=True)
    sweat(200, 330, n)
    k = pop((n - 10.8) / .25)
    if k > 0: label(270, 880, 'ONE SECOND', 90 * k + 1, red)

def beep(n):
    rect(-200, -200, 740, 1160, '#ff5a5f' if int(n * 8) % 2 else '#ffd36a', 0, None)
    microwave(250, 520, 1.0, n, 1)
    burst(270, 520, (n - BEEP) * 3, paper, 120, 320)
    k = pop((n - BEEP) / .2)
    if k > 0: label(270, 230, 'BEEEEP', 140 * k + 1, paper)

def house(n):
    rect(-200, -200, 740, 1160, '#151c44', 0, None)
    for i in range(14): star((i * 97) % 540, 60 + (i * 53) % 160, 5, paper)
    poly([(20, 330), (270, 140), (520, 330)], '#a34a3a')
    rect(40, 320, 500, 860, '#e8c28a', 6)
    for i, (wx, wy) in enumerate([(150, 450), (390, 450), (150, 680), (390, 680)]):
        lit = n > 13.0 + i * .4
        rect(wx - 80, wy - 80, wx + 80, wy + 80, '#ffe46b' if lit else '#28305a', 8)
        if lit:
            head(wx, wy - 10, .4, n, 'angry' if i != 3 else 'shock', role=[5, 4, DAD, 0][i])
    k = pop((n - 13.2) / .25)
    if k > 0: label(270, 240, 'EVERYONE UP', 90 * k + 1, gold)

def dadface(x, y, s):
    rect(x - 34 * s, y + 34 * s, x + 34 * s, y + 48 * s, '#453448', 6, None)

def dadin(n):
    kitchen(n, .6)
    microwave(410, 540, .55, n)
    x = 620 - 260 * clamp((n - 14.7) / 1.0)
    actor(130, 450, .8, n, 'worry', [(-120, 200), (140, 160)], gaze=(16, 0), pj=True)
    oval(130 + 112 + 40, 410 + 120, 70, 16, paper)
    oval(130 + 112 + 40, 410 + 104, 46, 22, '#ff8a5c')
    actor(x, 410, .9, n, 'sleep', [(-150, 200), (150, 200)], role=DAD)
    dadface(x, 410, .9)
    k = pop((n - 15.3) / .25)
    if k > 0: label(270, 880, 'DAD', 130 * k + 1, sky)

def takes(n):
    kitchen(n, .6)
    u = ease((n - 16.4) / .5)
    actor(130, 450, .8, n, 'shock', [(140, 160 - 30 * u), (-120, 220)], gaze=(16, 0), pj=True)
    px = lerp(130 + 140 * .8 + 40, 330, u)
    actor(400, 410, .9, n, 'sleep', [(-150 + 0 * u, 200 - 60 * u), (150, 200)], role=DAD)
    dadface(400, 410, .9)
    oval(px, 410 + 120, 70, 16, paper)
    oval(px, 410 + 104, 46, 22, '#ff8a5c')
    k = pop((n - 16.5) / .25)
    if k > 0: label(270, 220, 'YOINK', 120 * k + 1, red)

def tobed(n):
    rect(-200, -200, 740, 1160, '#2b3360', 0, None)
    rect(-200, 760, 740, 1160, '#3a3f66', 0, None)
    x = 270 + 220 * clamp((n - 17.3) / 1.2)
    actor(x, 420, .9, n, 'sleep', [(-140, 120), (150, 200)], role=DAD, legs=10 * sin(n * 6))
    dadface(x, 420, .9)
    oval(x - 140 * .9, 420 + 120 * .9 - 10, 70, 16, paper)
    oval(x - 140 * .9, 420 + 120 * .9 - 26, 46, 22, '#ff8a5c')
    for i in range(2): txt(x + 60 + 30 * i, 260 - 20 * i - 10 * sin(n * 3), 'Z', 40 + 10 * i, '#c0b8ff', 'impact')
    k = pop((n - 17.5) / .25)
    if k > 0: label(270, 880, 'GOODNIGHT', 100 * k + 1, lilac)

def empty(n):
    kitchen(n, .3)
    actor(270, 440, 1.0, n, 'flat', [(-130, 200), (130, 200)], gaze=(0, 0), pj=True)
    label(270, 880, 'NO SNACK', 110, red)

def hud(n):
    hudbadge(115, 62, 'TIMER', '0:%02d' % secs(n), 1, red, 90)
    hudbadge(425, 62, 'HOUSE AWAKE', '%d/4' % awake(n), 1, sea, 90)
    if n < 3.65:
        title(n, ['WHAT IF YOU TRIED TO', 'STOP THE MICROWAVE', 'BEFORE IT BEEPS?'], .05, y=178, sizes=[34, 36, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, tiptoe, (1, 270, 480)),
    (2.8, watch, (1, 270, 480)),
    (4.9, ten, (1, 270, 480)),
    (6.3, five, (1, 270, 480)),
    (7.0, ready, (1, 270, 480)),
    (8.1, three, (1, 270, 480)),
    (9.1, two, (1, 270, 480)),
    (9.8, slip, (1, 270, 480)),
    (10.7, one, (1, 270, 480)),
    (12.1, beep, (1, 270, 480)),
    (12.9, house, (1, 270, 480)),
    (14.7, dadin, (1, 270, 480)),
    (16.3, takes, (1, 270, 480)),
    (17.2, tobed, (1, 270, 480)),
    (18.5, empty, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.0, 3.0, 3.8, 4.6, 5.3, 6.4, 7.3, 8.0, 8.7, 9.3, 10.2, 10.8, 11.6, 12.5, 13.3, 14.2, 15.3, 16.3]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=BEEP, test='test' in sys.argv, sheet_times=times, hud=hud)
