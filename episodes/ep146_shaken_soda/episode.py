"""Ep146: What if your little brother shook your soda?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1
BRO = 4

TITLE = 'What If Your Little Brother Shook Your Soda'
SPRAY = 12.7

def fizz(n):
    if n < 6.9: return min(100, int(60 + n * 6))
    return max(0, int(100 - (n - 6.9) * 30))
def waited(n):
    if n < 7.95: return 0
    if n < 8.7: return 1
    if n < 9.45: return 5
    return 10

def room(n):
    rect(-200, -200, 740, 1160, '#e0f0ff', 0, None)
    rect(-200, 760, 740, 1160, '#c9a07a', 0, None)

def can(x, y, s, n, shake=0.0, open_=False):
    j = shake * 14 * sin(n * 50)
    tr(x + j, y, s)
    rect(-50, -90, 50, 90, red, 16)
    rect(-50, -90, 50, -70, '#c0c4d0', 8)
    rect(-50, 70, 50, 90, '#c0c4d0', 8)
    txt(0, 0, 'FIZZ', 30, paper, 'impact')
    if open_: oval(10, -90, 14, 6, ink, None)
    tr()
    if shake > 0:
        for i in range(5):
            u = (n * 2 + i / 5) % 1
            dot(x + j + 60 * s * sin(i * 3), y - 100 * s - 40 * u, 8 * s, paper)

def hook(n):
    room(n)
    actor(270, 470, .9, n, 'grin', [(-130, 240), (190, 170 + 40 * sin(n * 30))], role=BRO)
    can(270 + .9 * 190 + 10, 470 + .9 * (170 + 40 * sin(n * 30)) - 40, .8, n, 1)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'SHAKE IT', 130 * k + 1, red)

def canclose(n):
    room(n)
    can(270, 640, 2.4, n, 1)

def saw(n):
    room(n)
    rect(-200, -200, 100, 1160, '#ae5b48', 0, None)
    head(170, 480, .9, n, 'squint', (16, 0))
    actor(400, 500, .6, n, 'grin', [(-130, 240), (140, 40 + 40 * sin(n * 30))], role=BRO)
    can(400 + .6 * 140, 500 + .6 * (40 + 40 * sin(n * 30)) - 30, .5, n, 1)
    k = pop((n - 2.8) / .25)
    if k > 0: label(270, 880, 'YOU SAW', 140 * k + 1, sea)

def hands(n):
    room(n)
    actor(270, 470, .9, n, 'grin', [(-130, 240), (200, 120)], role=BRO)
    can(270 + .9 * 200 + 10, 470 + .9 * 120 - 30, .8, n)
    k = pop((n - 4.4) / .25)
    if k > 0: label(270, 880, 'BIG SMILE', 125 * k + 1, gold)

def sus(n):
    room(n)
    actor(270, 470, .9, n, 'squint', [(-130, 240), (180, 120)])
    can(270 + .9 * 180 + 10, 470 + .9 * 120 - 30, .8, n)
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 880, 'NOPE', 150 * k + 1, red)

def wait(n):
    room(n)
    actor(270, 470, .9, n, 'flat', [(-130, 240), (130, 240)])
    can(430, 720, .7, n)
    k = pop((n - 6.95) / .25)
    if k > 0: label(270, 250, 'WAIT', 150 * k + 1, sea)

def clk(n, m, start, word):
    room(n)
    clockface(270, 470, 2.2, 3, m + int((n - start) * 4), n)
    k = pop((n - start) / .2)
    if k > 0: label(270, 880, word, 140 * k + 1, gold)

def c1(n): clk(n, 1, 7.95, '1 MIN')
def c5(n): clk(n, 5, 8.7, '5 MIN')
def c10(n): clk(n, 10, 9.45, '10 MIN')

def safe(n):
    room(n)
    actor(270, 470, .9, n, 'grin', [(-130, 240), (180, 120)])
    can(270 + .9 * 180 + 10, 470 + .9 * 120 - 30, .8, n)
    k = pop((n - 10.2) / .25)
    if k > 0: label(270, 880, 'SAFE', 150 * k + 1, sea)

def opencan(n):
    room(n)
    can(270, 560, 2.2, n, 0, n > 11.4)
    for d in (-1, 1): oval(270 + d * 140, 600, 50, 46, '#ffb67d')
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 880, 'CLICK', 150 * k + 1, gold)

def nothing(n):
    room(n)
    head(270, 480, 1.4, n, 'flat')
    k = pop((n - 12.2) / .2)
    if k > 0: label(270, 880, 'NOTHING', 140 * k + 1, sea)

def spraysound(n):
    room(n)
    rect(300, 260, 500, 760, '#ae5b48', 10)
    rect(320, 280, 480, 740, '#ffe9c8', 0, None)
    for i in range(10):
        u = (n * 2 + i / 10) % 1
        dot(400 + 120 * u * sin(i * 2), 520 - 200 * u * cos(i * 1.3), 10 + 6 * u, '#c98a4a')
    head(150, 500, .9, n, 'shock', (16, 0))
    k = pop((n - SPRAY) / .2)
    if k > 0: label(270, 880, 'SPRAY', 150 * k + 1, red)

def kitchen_dad(n, start, word):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    actor(270, 470, .9, n, 'shock', [(-130, 240), (200, 160)], role=DAD)
    for d in (-1, 1): oval(270 + d * 18 * .9, 470 + 28 * .9, 18 * .9, 7 * .9, '#453448', None)
    can(270 + .9 * 200 + 10, 470 + .9 * 160 - 30, .8, n, 0, True)
    for i in range(14):
        u = (n * 1.5 + i / 14) % 1
        side = 1 if i % 2 else -1
        dot(270 + side * (130 + 90 * u), 260 + 380 * u, 10, '#c98a4a')
    for i in range(6): dot(190 + 32 * i, 610 + 20 * sin(i), 9, '#c98a4a')
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 140 * k + 1, red)

def dad1(n): kitchen_dad(n, 14.15, 'SOAKED')
def dad2(n): kitchen_dad(n, 15.05, "DAD TOO")

def endshot(n):
    room(n)
    actor(270, 470, .9, n, 'grin', [(-160, -160), (160, -160)], role=BRO)
    label(270, 880, 'GOT HIM', 140, gold)

def hud(n):
    hudbadge(115, 62, 'FIZZ', '%d%%' % fizz(n), 1, red, 90)
    hudbadge(425, 62, 'WAITED', '%d MIN' % waited(n), 1, sea, 90)
    if n < 2.4:
        title(n, ['WHAT IF YOUR LITTLE', 'BROTHER SHOOK', 'YOUR SODA?'], .05, y=178, sizes=[34, 38, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, canclose, (1, 270, 480)),
    (2.7, saw, (1, 270, 480)),
    (4.2, hands, (1, 270, 480)),
    (5.6, sus, (1, 270, 480)),
    (6.85, wait, (1, 270, 480)),
    (7.9, c1, (1, 270, 480)),
    (8.6, c5, (1, 270, 480)),
    (9.35, c10, (1, 270, 480)),
    (10.1, safe, (1, 270, 480)),
    (11.1, opencan, (1, 270, 480)),
    (12.15, nothing, (1, 270, 480)),
    (12.6, spraysound, (1, 270, 480)),
    (14.05, dad1, (1, 270, 480)),
    (15.0, dad2, (1, 270, 480)),
    (16.2, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 4.0, 5.2, 6.3, 7.1, 7.7, 8.3, 9.1, 9.9, 10.5, 10.8, 11.4, 12.0, 12.4, 13.2, 13.6, 14.3, 14.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=SPRAY, test='test' in sys.argv, sheet_times=times, hud=hud)
