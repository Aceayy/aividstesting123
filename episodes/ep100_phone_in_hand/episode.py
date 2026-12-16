"""Ep100: What if you lost your phone while holding it?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Lost Your Phone While Holding It'
COUCH = '#4f8cff'; COUCH2 = '#3a6ad0'
HAND = 16.4
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1

def checked(n):
    for t, v in [(9.3, 5), (7.7, 4), (6.5, 3), (5.2, 2), (3.0, 1)]:
        if n >= t: return v
    return 0

def panic(n):
    return min(100, int(20 + n * 5.5)) if n < HAND else 0

def living(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#f5c993', 8)
    rect(-200, 820, 740, 1160, '#c9805a', 0)

def couch(y=600, fly=0.0, n=0):
    rect(20, y - 220, 520, y, COUCH2, 30)
    rect(-10, y - 140, 70, y + 140, COUCH, 30); rect(470, y - 140, 550, y + 140, COUCH, 30)
    rect(60, y + 40, 480, y + 150, COUCH2, 10)
    for i, x0 in enumerate((60, 270)):
        dy = fly * (300 + 100 * i) * (1 - fly * .3)
        dx = fly * (-200 if i == 0 else 200)
        rect(x0 + dx, y - 20 - dy, x0 + 210 + dx, y + 60 - dy, COUCH, 24)
    for x in (60, 470): rect(x, y + 150, x + 20, y + 200, '#8a5a3a', 4)

def kidp(x, y, s, n, m='worry', other=None, walk=False, g=(14, 0), screen=None, tilt=0):
    hx, hy = 170, 120
    actor(x, y, s, n, m, [other or (-150, 220), (hx, hy)], gaze=g, legs=20 * sin(n * 12) if walk else 0, tilt=tilt)
    phone(x + hx * s, y + (hy - 40) * s, .45 * s)
    if screen: screen(x + hx * s, y + (hy - 40) * s, .45 * s)

def hook(n):
    living(n)
    couch(620)
    kidp(270 + 30 * sin(n * 6), 400, .8, n, 'shock', (-170, -60), g=(16 * sin(n * 5), 0))
    sweat(380, 330, n)

def handclose(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(200, 420, 1.1, n, 'worry', gaze=(-16, 0))
    oval(400, 720, 90, 70, ROLES[0][0])
    phone(400, 620, .8)
    for i in range(4): oval(330 + i * 45, 690, 22, 34, ROLES[0][0], ink, 4)

def pocket(n):
    living(n)
    j = 30 * sin(n * 14)
    kidp(250, 420, .8, n, 'worry', (-60, 260 + j))
    k = pop((n - 3.2) / .25)
    if k > 0: label(270, 880, 'POCKET', 120 * k + 1, sea)

def empty(n):
    rect(-200, -200, 740, 1160, '#48446a', 0, None)
    u = clamp((n - 4.2) / .4)
    rect(150, 300 + 100 * u, 390, 560 + 100 * u, '#e8e4f8', 40)
    for i in range(3):
        a = n * 3 + i * 2
        dot(270 + 80 * cos(a), 400 + 100 * u + 30 * sin(a), 10, '#b8b4c8')
    k = pop((n - 4.5) / .25)
    if k > 0: label(270, 880, 'NOT THERE', 100 * k + 1, red)

def under(n):
    living(n)
    couch(560)
    rect(60, 760, 480, 820, '#1e1b3a', 6, None)
    head(110, 840, .7, n, 'squint', gaze=(16, 0))
    oval(260, 880, 140, 40, sea)
    oval(390, 870, 40, 30, ROLES[0][0])
    phone(390, 820, .35)
    k = pop((n - 5.6) / .25)
    if k > 0: label(270, 220, 'UNDER COUCH', 90 * k + 1, sea)

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    rect(-200, 640, 740, 1160, '#e0a76b', 0, None)
    rect(-200, 560, 740, 640, '#f4e3c0', 6)
    for i in range(3): rect(40 + i * 160, 200, 160 + i * 160, 380, '#ffffff', 10)
    kidp(250 + 40 * sin(n * 5), 400, .78, n, 'worry', (-180, 60), g=(16 * sin(n * 6), 0))
    k = pop((n - 6.8) / .25)
    if k > 0: label(270, 880, 'KITCHEN', 120 * k + 1, gold)

def cushions(n):
    living(n)
    couch(600, clamp((n - 7.8) / .6), n)
    kidp(270, 380, .7, n, 'angry', (-170, -80))
    k = pop((n - 8.1) / .25)
    if k > 0: label(270, 880, 'FLIP!', 120 * k + 1, red)

def family(n):
    living(n)
    for i, (x, r) in enumerate([(100, 5), (270, DAD), (440, 4)]):
        head(x, 560 + 6 * sin(n * 3 + i), .6, n, 'flat', role=r, gaze=(0, 0))
        rect(x - 60, 640, x + 60, 820, ROLES[r][2], 30)
    k = pop((n - 9.4) / .25)
    if k > 0: bubble(270, 320, 'SEEN MY PHONE', k, True, 36, 220)

def dad(n):
    living(n)
    actor(300, 440, .8, n, 'flat', [(-150, 220), (170, -40)], role=DAD, gaze=(-14, 0), talk=n < 12.6)
    rect(278, 440 + 26 * .8, 322, 440 + 35 * .8, '#453448', 5, None)
    k = pop((n - 11.8) / .25)
    if k > 0: bubble(250, 250, 'JUST CALL IT', k, False, 34, 190)

def calling(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(170, 420, 1.0, n, 'squint', gaze=(16, 6))
    oval(380, 700, 80, 60, ROLES[0][0])
    phone(380, 560, 1.1)
    txt(380, 470, 'CALLING', 34, ink, 'impact')
    txt(380, 530, 'MY PHONE', 40, red, 'impact')
    for i in range(3):
        r = 40 + 40 * ((n * 1.5 + i * .33) % 1)
        dot(380, 640, 0, ink)
        oval(380, 650, r, r * .4, None, sea, 4)
    k = pop((n - 13.2) / .25)
    if k > 0: label(270, 880, 'RING RING', 100 * k + 1, sea)

def zoomhand(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    u = ease(clamp((n - 14.3) / 1.0))
    s = 1 + 1.2 * u
    oval(270, 600, 90 * s, 70 * s, ROLES[0][0])
    phone(270, 520, .5 * s)
    for i in range(4): oval(270 - 70 * s + i * 45 * s, 570, 22 * s, 34 * s, ROLES[0][0], ink, 4)
    for i in range(10):
        a = i * .628 + n
        line([(270 + 240 * cos(a), 520 + 240 * sin(a)), (270 + 300 * cos(a), 520 + 300 * sin(a))], gold, 8)

def realize(n):
    rect(-200, -200, 740, 1160, '#fff9c4', 0, None)
    head(270, 440, 1.2, n, 'shock', gaze=(10, 16))
    oval(400, 760, 80, 60, ROLES[0][0])
    phone(400, 680, .7)
    if n > HAND: burst(400, 680, (n - HAND) * 2, gold)
    k = pop((n - HAND) / .25)
    if k > 0: label(270, 880, 'IN YOUR HAND', 90 * k + 1, red)

def stare(n):
    living(n)
    for i, (x, r) in enumerate([(100, 5), (270, DAD), (440, 4)]):
        head(x, 520, .6, n, 'flat', role=r, gaze=(0, 0))
        rect(x - 60, 600, x + 60, 820, ROLES[r][2], 30)
    label(270, 220, 'REALLY', 120, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 460, 1.2, n, 'flat', gaze=(0, 0))
    oval(420, 760, 80, 60, ROLES[0][0])
    phone(420, 680, .7)
    label(270, 880, 'OOPS', 120, gold)

def hud(n):
    hudbadge(115, 62, 'PLACES CHECKED', str(checked(n)), 1, sea, 90)
    hudbadge(425, 62, 'PANIC', f'{panic(n)}%', 1, red, 90)
    if n < 2.8:
        title(n, ['WHAT IF YOU LOST YOUR', 'PHONE WHILE HOLDING IT?'], .05, y=178, sizes=[36, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, handclose, (1, 270, 480)),
    (2.8, pocket, (1, 270, 480)),
    (4.1, empty, (1, 270, 480)),
    (5.1, under, (1, 270, 480)),
    (6.4, kitchen, (1, 270, 480)),
    (7.6, cushions, (1, 270, 480)),
    (9.2, family, (1, 270, 480)),
    (10.9, dad, (1, 270, 480)),
    (12.6, calling, (1, 270, 480)),
    (14.3, zoomhand, (1, 270, 480)),
    (15.6, realize, (1, 270, 480)),
    (17.0, stare, (1, 270, 480)),
    (18.0, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.2, 3.0, 3.9, 4.7, 5.6, 6.5, 7.4, 8.3, 9.2, 10.0, 10.9, 11.7, 12.6, 13.4, 14.2, 14.9, 15.6, 16.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=HAND, test='test' in sys.argv, sheet_times=times, hud=hud)
