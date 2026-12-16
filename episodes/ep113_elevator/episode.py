"""Ep113: What if a little kid pressed every button in the elevator?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If a Little Kid Pressed Every Button in the Elevator'
DING = 16.4
KID = 4
STEEL = '#b9c2d6'

def floor(n):
    if n < 8.96: return 1
    if n < 9.7: return 2
    if n < 10.44: return 3
    if n < 12.7: return 4
    return min(10, 4 + int((n - 12.7) / .25))

def late(n): return 1 + int(n * .5)

def panel(x, y, s, n, pressed):
    tr(x, y, s)
    rect(-110, -230, 110, 230, '#8d97ad', 14)
    for i in range(10):
        r, c = divmod(i, 2)
        bx, by = -45 + 90 * c, -180 + 80 * r
        on = i < pressed
        oval(bx, by, 30, 30, gold if on else paper, ink, 4)
        txt(bx, by + 2, str(i + 1), 26, ink, 'impact')
    tr()

def lift(n, open_=0.0, inside=True):
    rect(-200, -200, 740, 1160, STEEL, 0, None)
    for i in range(-2, 10): line([(i * 80, -200), (i * 80, 1160)], '#a9b2c6', 4)
    rect(-200, 760, 740, 1160, '#6b6f80', 0, None)

def doors(x, y, s, o):
    tr(x, y, s)
    rect(-170, -300, 170, 300, '#3b3f55', 6)
    rect(-160, -290, -160 + 160 * (1 - o), 290, '#d0d6e4', 4)
    rect(160 - 160 * (1 - o), -290, 160, 290, '#d0d6e4', 4)
    rect(-60, -360, 60, -310, ink, 8)
    tr()

def hand(x, y, s, n):
    oval(x, y, 50 * s, 40 * s, ROLES[KID][0])
    rect(x - 12 * s, y - 80 * s, x + 12 * s, y, ROLES[KID][0], 12)

def hook(n):
    lift(n)
    p = min(10, int(n * 8))
    panel(270, 540, 1.4, n, p)
    r, c = divmod(min(9, p), 2)
    hand(270 + (-45 + 90 * c) * 1.4 + 20, 540 + (-180 + 80 * r) * 1.4 + 100, 1.1, n)
    k = pop((n - .2) / .25)
    if k > 0: label(270, 880, 'EVERY BUTTON', 90 * k + 1, gold)

def lobby(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    rect(-200, 760, 740, 1160, '#c98a5a', 0, None)
    doors(420, 450, .75, 1)
    x = 120 + 120 * clamp((n - 1.4) / 2.6)
    actor(x, 440, .8, n, 'worry', [(-140, 100), (150, 100)], gaze=(16, 0), legs=20 * sin(n * 12))
    speedlines(n, paper, 3, 300, 700)
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 880, "YOU'RE LATE", 90 * k + 1, red)

def jumpin(n):
    lift(n)
    u = ease((n - 4.3) / .6)
    doors(270, 470, 1.0, 1 - .3 * u)
    actor(270, 440 - 60 * sin(u * 3.14), .75, n, 'grin', [(-160, -40), (160, -40)], legs=20)
    k = pop((n - 4.5) / .25)
    if k > 0: label(270, 880, 'MADE IT', 110 * k + 1, grass)

def kidin(n):
    lift(n)
    actor(150, 430, .8, n, 'smile', gaze=(16, 6))
    x = 560 - 160 * clamp((n - 5.4) / 1.2)
    actor(x, 560, .55, n, 'grin', role=KID, gaze=(-16, 0), legs=10 * sin(n * 10))
    k = pop((n - 5.8) / .25)
    if k > 0: label(270, 220, 'LITTLE KID', 100 * k + 1, sea)

def pressall(n):
    lift(n)
    p = min(10, int((n - 7.4) * 7))
    panel(270, 470, 1.4, n, p)
    r, c = divmod(min(9, max(0, p)), 2)
    hand(270 + (-45 + 90 * c) * 1.4 + 20, 470 + (-180 + 80 * r) * 1.4 + 100, 1.1, n)
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 880, 'ALL OF THEM', 100 * k + 1, red)

def ding(n, num, start, m):
    lift(n)
    u = ease((n - start) / .3)
    doors(270, 470, 1.0, u)
    actor(270, 440, .75, n, m)
    actor(420, 580, .5, n, 'grin', role=KID, gaze=(-16, 0))
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, 'FLOOR ' + num, 110 * k + 1, gold)

def f2(n): ding(n, 'TWO', 8.96, 'flat')
def f3(n): ding(n, 'THREE', 9.7, 'squint')
def f4(n): ding(n, 'FOUR', 10.44, 'angry')

def stairs(n, sweat_=0.0):
    rect(-200, -200, 740, 1160, '#e9d3b0', 0, None)
    for i in range(10):
        y = 960 - i * 110 + (n * 300 % 110)
        rect(-200 + i * 0, y, 740, y + 20, '#b98a5a', 0, None)
    line([(-200, 900), (740, 100)], '#8a5a3a', 12)

def exitst(n):
    lift(n)
    doors(150, 470, .8, 1)
    x = 230 + 200 * clamp((n - 11.3) / 1.0)
    actor(x, 440, .8, n, 'angry', [(-150, 100), (150, 100)], gaze=(16, 0), legs=20 * sin(n * 12))
    rect(420, 150, 540, 220, grass, 8)
    txt(480, 185, 'STAIRS', 24, paper, 'impact')
    k = pop((n - 11.4) / .25)
    if k > 0: label(270, 880, 'STAIRS', 120 * k + 1, grass)

def runup(n):
    stairs(n)
    actor(270, 440 + 20 * sin(n * 14), .85, n, 'angry', [(-150, 100 + 60 * sin(n * 14)), (150, 100 - 60 * sin(n * 14))], legs=30 * sin(n * 14))
    speedlines(n, paper, 4, 200, 800)
    k = pop((n - 12.8) / .25)
    if k > 0: label(270, 880, 'TEN FLOORS', 100 * k + 1, red)

def sweaty(n):
    rect(-200, -200, 740, 1160, '#e9d3b0', 0, None)
    rect(-200, 760, 740, 1160, '#b98a5a', 0, None)
    actor(270, 470 + 10 * sin(n * 8), .9, n, 'sleep', [(-120, 290), (120, 290)], talk=True)
    for i in range(4): sweat(150 + 80 * i, 330 + 20 * (i % 2), n + i)
    oval(270, 800, 160, 22, '#9fd8ff', None)
    k = pop((n - 14.5) / .25)
    if k > 0: label(270, 220, 'SO SWEATY', 100 * k + 1, sea)

def opens(n):
    rect(-200, -200, 740, 1160, '#e9d3b0', 0, None)
    rect(-200, 760, 740, 1160, '#b98a5a', 0, None)
    u = ease((n - DING) / .4)
    doors(330, 470, 1.0, u)
    if u > .3: actor(330, 560, .55, n, 'grin', role=KID)
    actor(90, 470, .7, n, 'shock', gaze=(16, 0))
    k = pop((n - DING) / .2)
    if k > 0: label(270, 220, 'DING', 140 * k + 1, gold)

def waves(n):
    rect(-200, -200, 740, 1160, STEEL, 0, None)
    a = 50 * sin(n * 10)
    actor(270, 430, .85, n, 'grin', [(-160, 220), (170 + a * .3, -120 + a)], role=KID)
    k = pop((n - 17.5) / .25)
    if k > 0: label(270, 880, 'HI', 160 * k + 1, sea)

def endshot(n):
    rect(-200, -200, 740, 1160, '#e9d3b0', 0, None)
    head(270, 480, 1.5, n, 'flat')
    for i in range(3): sweat(150 + 110 * i, 300, n + i)
    label(270, 870, 'TAKE THE STAIRS', 80, red)

def hud(n):
    hudbadge(115, 62, 'FLOOR', str(floor(n)), 1, sea, 90)
    hudbadge(425, 62, 'LATE BY', '%d MIN' % late(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF A LITTLE KID', 'PRESSED EVERY BUTTON', 'IN THE ELEVATOR?'], .05, y=178, sizes=[34, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, lobby, (1, 270, 480)),
    (3.0, lobby, (1.15, 270, 520)),
    (4.3, jumpin, (1, 270, 480)),
    (5.3, kidin, (1, 270, 480)),
    (7.3, pressall, (1, 270, 480)),
    (8.9, f2, (1, 270, 480)),
    (9.7, f3, (1, 270, 480)),
    (10.4, f4, (1, 270, 480)),
    (11.1, exitst, (1, 270, 480)),
    (12.6, runup, (1, 270, 480)),
    (14.2, sweaty, (1, 270, 480)),
    (16.3, opens, (1, 270, 480)),
    (17.3, waves, (1, 270, 480)),
    (18.9, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.4, 3.3, 4.2, 5.2, 6.4, 7.4, 8.2, 8.8, 9.6, 10.4, 11.3, 12.0, 13.0, 14.2, 14.8, 15.4, 16.2, 16.9]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=DING, test='test' in sys.argv, sheet_times=times, hud=hud)
