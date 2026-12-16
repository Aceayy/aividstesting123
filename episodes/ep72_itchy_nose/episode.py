"""Ep72: What if your nose itched while your hands were full?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Nose Itched While Your Hands Were Full'
SKIN = ROLES[0][0]
NB = 12.4

def itch(n):
    return min(100, 10 + int(n * 6))

def street(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(-200, 640, 740, 1160, '#c9c9d9', 0)

def bricks(n, x0=-200, x1=740):
    rect(x0, -200, x1, 1160, '#c65a3a', 0, None)
    for r in range(30):
        y = -200 + r * 50
        line([(x0, y), (x1, y)], '#9a4028', 4)
        off = 60 if r % 2 else 0
        for c in range(-2, 12):
            x = c * 120 + off
            line([(x, y), (x, y + 50)], '#9a4028', 4)

def bag(x, y, s, n, i=0):
    rect(x - 60 * s, y - 70 * s, x + 60 * s, y + 70 * s, '#d9b07a', 8 * s)
    cols = ['#2bb673', gold, red]
    for j in range(3):
        oval(x - 30 * s + j * 30 * s, y - 80 * s - 10 * s * ((j + i) % 2), 20 * s, 26 * s, cols[(j + i) % 3])

def itchy(x, y, s, n, k=1.0):
    # y = eye line; marks ring the nose just below
    cy = y + 40 * s
    for i in range(8):
        a = i * pi / 4 + n * 3
        r0, r1 = 26 * s * k, (44 + 6 * sin(n * 20 + i)) * s * k
        line([(x + r0 * cos(a), cy + r0 * sin(a) * .8), (x + r1 * cos(a), cy + r1 * sin(a) * .8)], red, 5)

def loaded(x, y, s, n, m='worry', tilt=0, legs=0):
    actor(x, y, s, n, m, [(-150, 230), (150, 230)], tilt=tilt, legs=legs)
    bag(x - 150 * s, y + 320 * s, s, n, 0)
    bag(x + 150 * s, y + 320 * s, s, n, 1)
    bag(x + 175 * s, y + 210 * s, .8 * s, n, 2)

def hook(n):
    street(n)
    loaded(270, 380, .8, n, 'squint', legs=20 * sin(n * 7))
    itchy(270, 380, .8, n)

def bags(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    for i, x in enumerate((120, 270, 420)):
        bag(x, 520 + 20 * sin(n * 5 + i), 1.1, n, i)
    k = pop((n - 3.3) / .25)
    if k > 0: label(270, 860, '3 BAGS', 104 * k + 1, red)

def walk(n):
    street(n)
    loaded(270, 380, .8, n, 'smile', legs=25 * sin(n * 8))

def nose(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 460, 1.35, n, 'squint', gaze=(0, 10))
    itchy(270, 460, 1.35, n)
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 880, 'ITCH', 120 * k + 1, red)

def wiggle(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    head(270 + 14 * sin(n * 24), 460, 1.35, n, 'squint', gaze=(0, 10))
    k = pop((n - 7.5) / .25)
    if k > 0: label(270, 880, 'WIGGLE IT', 90 * k + 1, '#d4537e')

def worse(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 460, 1.35, n, 'shock', gaze=(0, 10))
    itchy(270, 460, 1.35, n, 1.4)
    k = pop((n - 9.0) / .25)
    if k > 0: label(270, 880, 'WORSE', 120 * k + 1, red)

def shoulder(n):
    street(n)
    loaded(270, 400, .8, n, 'squint', tilt=-40 - 10 * sin(n * 9))
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 220 + 20, 'TRY YOUR SHOULDER', 54 * k + 1, red)

def reach(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    head(270, 460, 1.3, n, 'worry', gaze=(-16, 10))
    sweat(400, 330, n, 1.2)
    k = pop((n - 11.4) / .25)
    if k > 0: label(270, 880, "CAN'T REACH", 90 * k + 1, red)

def wall(n):
    bricks(n, 330, 740)
    rect(-200, -200, 330, 1160, '#bfe8ff', 0, None)
    rect(-200, 640, 330, 1160, '#c9c9d9', 0)
    loaded(250, 400 + 10 * sin(n * 12), .8, n, 'squint', tilt=55)
    k = pop((n - 12.7) / .25)
    if k > 0: label(170, 220 + 20, 'THE WALL', 70 * k + 1, red)

def windows(n):
    bricks(n)
    for x, r in ((140, 1), (400, 5)):
        rect(x - 110, 280, x + 110, 560, '#bfe8ff', 10)
        head(x, 430, .6, n, 'shock', gaze=(0, 0), role=r)
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 860, 'THE NEIGHBORS', 76 * k + 1, paper)

def rub(n):
    bricks(n)
    head(330 + 30 * sin(n * 10), 470, 1.25, n, 'sleep', gaze=(14, 0))
    for i in range(4): line([(470, 360 + i * 60), (520, 360 + i * 60)], paper, 8)
    label(270, 860, 'RUB RUB RUB', 80, paper)

def ending(n):
    bricks(n, 330, 740)
    rect(-200, -200, 330, 1160, '#bfe8ff', 0, None)
    rect(-200, 640, 330, 1160, '#c9c9d9', 0)
    loaded(250, 400 + 10 * sin(n * 12), .7, n, 'grin', tilt=50)
    rect(-40, 120, 150, 300, '#bfe8ff', 10)
    head(55, 230, .45, n, 'shock', role=5)

def hud(n):
    hudbadge(115, 62, 'ITCH', f'{itch(n)}%', 1, red, 90)
    nb = 0 if n < NB + 1.6 else 2
    hudbadge(425, 62, 'WATCHING', f'{nb}', 1, gold, 90)
    if n < 3.2:
        title(n, ['WHAT IF YOUR NOSE ITCHED', 'WITH FULL HANDS?'], .05, y=178, sizes=[36, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.1, 270, 440)),
    (2.6, hook, (1.0, 270, 480)),
    (3.2, bags, (1, 270, 480)),
    (4.4, walk, (1, 270, 480)),
    (5.4, nose, (1, 270, 480)),
    (6.9, wiggle, (1, 270, 480)),
    (8.3, worse, (1, 270, 480)),
    (9.4, shoulder, (1, 270, 480)),
    (10.9, reach, (1, 270, 480)),
    (12.2, wall, (1, 270, 480)),
    (13.7, windows, (1, 270, 480)),
    (15.0, rub, (1, 270, 480)),
    (16.3, ending, (1, 270, 480)),
    (17.4, ending, (1.1, 230, 500)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=9.0, test='test' in sys.argv, sheet_times=times, hud=hud)
