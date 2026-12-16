"""Ep62: What if your foot fell asleep?  python episode.py [test]"""
import sys, random; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Foot Fell Asleep'
GREYS = ['#ffffff', '#cfcfe0', '#8d8aa8', '#4a4566', '#e6e6f2']

def snow(x0, y0, x1, y1, n, cell=14):
    rnd = random.Random(int(n * 24))
    y = y0
    while y < y1:
        x = x0
        while x < x1:
            rect(x, y, x + cell, y + cell, rnd.choice(GREYS), 0, None)
            x += cell
        y += cell

def staticleg(x, y, s, n, w=1.0):
    # right leg of an actor at (x, y, s)
    snow(x + s * 15, y + s * 240, x + s * (110 * w), y + s * 370, n, max(6, int(12 * s)))

def zz(x, y, n):
    for i in range(3):
        ph = (n * 1.2 + i * .33) % 1
        label(x + 30 * i + 20 * ph, y - 70 * ph - 30 * i, 'Z', 30 + 10 * i, paper)

def hook(n):
    classroom(n)
    desk(700)
    actor(270, 430, .8, n, 'worry', [(-120, 220), (120, 220)], gaze=(0, 16))
    staticleg(270, 430, .8, n)
    zz(360, 700, n)

def stand(n):
    classroom(n)
    u = ease(clamp((n - 2.3) / 1.0))
    y = lerp(520, 420, u)
    actor(270, y, .85, n, 'squint', [(-150, 100), (150, 100)], gaze=(0, 0), tilt=-20 * u)
    staticleg(270, y, .85, n)
    k = pop((n - 2.5) / .25)
    if k > 0: label(270, 880, 'STAND UP', 80 * k + 1, paper)

def gone(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    # big close-up of a leg outline with nothing inside
    rect(200, 150, 340, 760, '#e7dbff', 40, ink, 6)
    for i in range(10): dot(270 + 50 * sin(n * 3 + i), 200 + i * 55, 4, ink)
    rect(170, 740, 380, 820, paper, 30)
    k = pop((n - 4.0) / .25)
    if k > 0: label(270, 880, 'YOUR LEG IS GONE', 60 * k + 1, red)
    label(270, 230, '?', 120, gold)

def static1(n):
    rect(-200, -200, 740, 1160, '#3a3550', 0, None)
    rect(80, 240, 460, 700, '#55506e', 30)
    snow(110, 270, 430, 640, n, 16)
    rect(240, 700, 300, 760, '#55506e', 0)
    k = pop((n - 5.5) / .25)
    if k > 0: label(270, 860, 'TV STATIC', 90 * k + 1, paper)

def static2(n):
    snow(-20, -20, 560, 980, n, 20)
    head(270, 480, 1.3, n, 'shock', gaze=(0, 18))
    label(270, 860, 'BZZZZZT', 90, gold)

def step(n):
    classroom(n)
    u = clamp((n - 7.6) / 1.2)
    x = lerp(200, 320, u)
    actor(x, 430, .85, n, 'worry', [(-150, 120), (150, 60)], legs=20 * sin(n * 6))
    staticleg(x, 430, .85, n)
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 880, 'ONE STEP', 84 * k + 1, paper)

def noodle_leg(x, y, n, s=1.0):
    w = 40 * sin(n * 12)
    curve((x, y), (x + 120 * s + w, y + 150 * s), (x - 20 * s, y + 300 * s), ink, int(70 * s))
    curve((x, y), (x + 120 * s + w, y + 150 * s), (x - 20 * s, y + 300 * s), '#ffd45a', int(56 * s))
    rect(x - 100 * s, y + 280 * s, x + 40 * s, y + 340 * s, paper, 20)

def noodle(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    noodle_leg(250, 200, n, 1.4)
    k = pop((n - 9.2) / .25)
    if k > 0: label(270, 880, 'ANKLE = NOODLE', 62 * k + 1, red)

def flop(n):
    classroom(n)
    t = clamp((n - 10.3) / .6)
    actor(270, lerp(430, 520, t), .85, n, 'shock', [(-170, -60), (170, -80)], tilt=40 * sin(n * 10))
    noodle_leg(300, lerp(430, 520, t) + 200, n, .6)
    for i in range(3): star(120 + i * 150, 230 + 20 * sin(n * 8 + i), 20)

def watching(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    roles = [1, 2, 4, 3]
    pos = [(140, 330), (400, 330), (140, 640), (400, 640)]
    for (x, y), r in zip(pos, roles):
        head(x, y, .75, n + r, 'flat', gaze=(0, 0), role=r)
    k = pop((n - 11.6) / .25)
    if k > 0: label(270, 880, 'EVERYONE IS WATCHING', 50 * k + 1, red)

def stare(n):
    rect(-200, -200, 740, 1160, '#ffb6c6', 0, None)
    head(270, 480, 1.3, n, 'worry', gaze=(18, 0))
    sweat(400, 360, n, 1.2)
    for i in range(6):
        dot(60 + i * 84, 230, 22, paper); dot(60 + i * 84 + 6 * sin(n), 232, 9, ink)

def walk(n):
    classroom(n)
    u = clamp((n - 13.3) / 3.0)
    x = lerp(120, 300, u)
    actor(x, 450, .8, n, 'sad', [(-160, 80), (170, -40)], legs=30 * sin(n * 9), tilt=30 * sin(n * 9))
    staticleg(x, 450, .8, n)
    k = pop((n - 13.6) / .25)
    if k > 0: label(270, 880, 'FRONT OF THE CLASS', 54 * k + 1, paper)

def hud(n):
    hudbadge(115, 62, 'LEG FEEL', f'{min(99, int(n * 3))}%', 1, red, 90)
    hudbadge(425, 62, 'PINS', f'{int(n * 40) + 100}', 1, gold, 90)
    if n < 2.2:
        title(n, ['WHAT IF YOUR FOOT', 'FELL ASLEEP?'], .05, y=178, sizes=[42, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.2, hook, (1.12, 270, 560)),
    (2.2, stand, (1, 270, 480)),
    (3.8, gone, (1, 270, 480)),
    (5.3, static1, (1, 270, 480)),
    (6.4, static2, (1, 270, 480)),
    (7.5, step, (1, 270, 480)),
    (9.1, noodle, (1, 270, 480)),
    (10.3, flop, (1, 270, 480)),
    (11.5, watching, (1, 270, 480)),
    (12.4, stare, (1, 270, 480)),
    (13.3, walk, (1, 270, 480)),
    (15.1, walk, (1.15, 270, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, .9, 1.6, 2.4, 3.2, 3.9, 4.6, 5.3, 6.0, 6.7, 7.4, 8.1, 8.8, 9.5, 10.2, 10.9, 11.6, 12.3, 13.0, 13.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=9.3, test='test' in sys.argv, sheet_times=times, hud=hud)
