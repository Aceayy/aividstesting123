"""Ep90: What if you had to open a toy in plastic packaging?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Open a Toy in Plastic Packaging'
SKIN = ROLES[0][0]
OPEN = 12.1
BEND = 9.1

def pct(n):
    if n >= OPEN: return 100
    return min(9, int(n * .8))

def tools(n):
    return sum(n > t for t in (3.6, 5.8, 7.9, 10.4))

def robot(x, y, s, n):
    rect(x - 50 * s, y - 40 * s, x + 50 * s, y + 80 * s, '#b9bfd0', 12)
    rect(x - 40 * s, y - 120 * s, x + 40 * s, y - 50 * s, '#c9cfe0', 12)
    dot(x - 18 * s, y - 88 * s, 9 * s, sea); dot(x + 18 * s, y - 88 * s, 9 * s, sea)
    line([(x, y - 120 * s), (x, y - 150 * s)], ink, 5); dot(x, y - 154 * s, 8 * s, red)
    for d in (-1, 1): rect(x + d * 50 * s - 14 * s, y - 30 * s, x + d * 50 * s + 14 * s, y + 50 * s, '#9aa0b4', 8)

def package(x, y, s, n, shake=0.0, open_=0.0, ties=0):
    j = shake * sin(n * 40)
    x += j
    rect(x - 150 * s, y - 220 * s, x + 150 * s, y + 220 * s, red, 20)
    txt(x, y - 180 * s, 'ROBOT', int(40 * s), paper, 'impact')
    robot(x, y + 20 * s, s, n)
    for i in range(ties):
        yy = y - 100 * s + (i % 8) * 26 * s
        line([(x - 60 * s, yy), (x + 60 * s, yy + 6 * s)], '#d9d9d9', int(6 * s) + 1)
    lid = open_ * 120 * s
    rect(x - 110 * s, y - 140 * s - lid, x + 110 * s, y + 180 * s - lid, None, 30, '#8fd3ff', int(8 * s) + 2)
    line([(x - 80 * s, y - 110 * s - lid), (x - 50 * s, y + 100 * s - lid)], paper, int(6 * s) + 1)

def table():
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    rect(-200, 760, 740, 1160, '#c98a5a', 0)

def hook(n):
    table()
    package(330, 520, .9, n, 10)
    actor(120, 480, .65, n, 'angry', [(-120, 240), (230, 40)], gaze=(16, 0))

def angry(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 540, 1.35, n, 'angry', gaze=(0, 0))
    sweat(390, 420, n)

def pulledge(n):
    table()
    package(270, 520, 1.2, n, 4)
    for d in (-1, 1): oval(270 + d * 150 + 10 * sin(n * 20), 300, 46, 40, SKIN)
    k = pop((n - 3.7) / .25)
    if k > 0: label(270, 880, 'PULL THE EDGE', 76 * k + 1, sea)

def nothing(n, t0):
    rect(-200, -200, 740, 1160, '#c9c9d9', 0, None)
    package(270, 480, 1.3, n)
    k = pop((n - t0) / .25)
    if k > 0: label(270, 880, 'NOTHING', 110 * k + 1, red)

def nothing1(n): nothing(n, 4.85)

def teeth(n):
    table()
    package(340, 520, 1.0, n, 6)
    head(215 + 8 * sin(n * 20), 380, 1.0, n, 'grin', gaze=(16, 0))
    k = pop((n - 5.8) / .25)
    if k > 0: label(270, 880, 'USE YOUR TEETH', 74 * k + 1, sea)

def flat(n):
    rect(-200, -200, 740, 1160, '#c9c9d9', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    k = pop((n - 7.15) / .25)
    if k > 0: label(270, 870, 'NOTHING', 110 * k + 1, red)

def scissors(x, y, s, n, bent=0.0, open_=0.0):
    a = .25 + .2 * open_
    for d in (-1, 1):
        ex, ey = x + 220 * s * cos(d * a), y + 220 * s * sin(d * a)
        if bent > 0 and d == 1:
            mx, my = x + 110 * s * cos(a), y + 110 * s * sin(a)
            line([(x, y), (mx, my), (mx + 60 * s, my + 100 * s * bent)], '#c9c9d9', int(16 * s) + 1)
        else:
            line([(x, y), (ex, ey)], '#c9c9d9', int(16 * s) + 1)
        line([(x, y), (x - 70 * s, y + d * 40 * s)], '#c9c9d9', int(12 * s) + 1)
        oval(x - 100 * s, y + d * 50 * s, 34 * s, 26 * s, None, red, int(12 * s) + 1)
    dot(x, y, 8 * s, ink)

def cut(n):
    table()
    package(330, 520, 1.0, n, 3)
    scissors(150, 380, .9, n, 0, abs(sin(n * 8)))
    k = pop((n - 8.0) / .25)
    if k > 0: label(270, 880, 'SCISSORS', 100 * k + 1, sea)

def bend(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    scissors(200, 480, 1.3, n, clamp((n - BEND) / .4))
    k = pop((n - BEND - .2) / .25)
    if k > 0: label(270, 870, 'THEY BEND', 100 * k + 1, red)

def bigger(n):
    table()
    package(380, 540, .8, n, 3)
    scissors(110, 430, 1.8, n, 0, abs(sin(n * 6)))
    k = pop((n - 10.5) / .25)
    if k > 0: label(270, 880, 'BIGGER SCISSORS', 70 * k + 1, sea)

def opens(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    u = ease(clamp((n - OPEN) / .4))
    package(270, 500, 1.2, n, 0, u)
    if n > OPEN: burst(270, 400, (n - OPEN) * 2, gold)
    k = pop((n - OPEN - .1) / .25)
    if k > 0: label(270, 880, 'FINALLY!', 110 * k + 1, sea)

def ties(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    c = min(40, int((n - 13.7) * 16)) if n > 13.7 else 0
    package(270, 500, 1.3, n, 0, 1, min(24, c))
    if c > 0: label(270, 840, f'{c} TWIST TIES', 76, red)

def nooo(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    head(270, 480, 1.35, n, 'sad', gaze=(0, 10))
    label(270, 870, 'NOOO', 130, red)

def hud(n):
    hudbadge(115, 62, 'OPENED', f'{pct(n)}%', 1, sea, 90)
    hudbadge(425, 62, 'TOOLS', f'{tools(n)}', 1, red, 90)
    if n < 3.3:
        title(n, ['WHAT IF YOU HAD TO OPEN', 'A NEW TOY?'], .05, y=178, sizes=[36, 56], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.3, hook, (1.2, 320, 520)),
    (2.4, angry, (1, 270, 480)),
    (3.4, pulledge, (1, 270, 480)),
    (4.75, nothing1, (1, 270, 480)),
    (5.6, teeth, (1, 270, 480)),
    (7.05, flat, (1, 270, 480)),
    (7.8, cut, (1, 270, 480)),
    (8.9, bend, (1, 270, 480)),
    (10.25, bigger, (1, 270, 480)),
    (11.8, opens, (1, 270, 480)),
    (13.1, ties, (1, 270, 480)),
    (14.5, ties, (1.12, 270, 470)),
    (15.6, nooo, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.2, 3.0, 3.6, 4.3, 5.0, 5.6, 6.3, 7.0, 7.6, 8.3, 9.0, 9.6, 10.3, 11.0, 11.7, 12.5, 13.3, 14.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=OPEN, test='test' in sys.argv, sheet_times=times, hud=hud)
