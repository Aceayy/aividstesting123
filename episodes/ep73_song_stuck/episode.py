"""Ep73: What if a song got stuck in your head?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If a Song Got Stuck in Your Head'
LOUD = 11.8

def note(x, y, s, c=gold):
    oval(x, y, 22 * s, 17 * s, c)
    line([(x + 18 * s, y - 4 * s), (x + 18 * s, y - 80 * s)], ink, int(8 * s) + 1)
    poly([(x + 18 * s, y - 80 * s), (x + 50 * s, y - 60 * s), (x + 18 * s, y - 55 * s)], c)

def swirl(x, y, r, n, s=1.0, c=gold, count=5):
    for i in range(count):
        a = n * 2.4 + i * 2 * pi / count
        note(x + r * cos(a), y + r * sin(a), s, c)

def hook(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    head(270, 520, 1.15, n, 'squint', gaze=(0, 0))
    swirl(270, 520, 215, n, 1.0)

def car(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(-200, 700, 740, 1160, '#8d8aa8', 0)
    rect(40, 480, 500, 680, '#4f8cff', 40)
    rect(130, 360, 420, 500, '#4f8cff', 40)
    rect(160, 385, 390, 490, '#d9f0ff', 20)
    head(275, 470, .45, n, 'smile')
    for d in (140, 400): dot(d, 690, 55, ink)
    for i in range(3):
        r = 40 + ((n * 2 + i * .33) % 1) * 120
        curve((470 + r * .3, 420 - r * .6), (470 + r * .7, 420), (470 + r * .3, 420 + r * .6), paper, 6)
    k = pop((n - 3.0) / .25)
    if k > 0: label(270, 880, 'HEAR IT ONCE', 80 * k + 1, paper)

def repeat(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    head(270, 480, 1.1, n, 'flat', gaze=(0, 0))
    a = n * 4
    for i in range(10):
        b = a + i * .5
        dot(270 + 230 * cos(b), 480 + 230 * sin(b), 14 - i, '#d4537e')
    k = pop((n - 4.8) / .25)
    if k > 0: label(270, 880, 'ON REPEAT', 96 * k + 1, '#d4537e')

def inclass(n):
    classroom(n)
    actor(270, 470, .8, n, 'flat', [(-130, 230), (130, 230)], gaze=(0, 0))
    swirl(270, 470, 150, n, .6)
    k = pop((n - 6.5) / .25)
    if k > 0: label(270, 880, 'IN CLASS', 96 * k + 1, paper)

def dinner(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    actor(270, 440, .8, n, 'flat', [(-130, 260), (130, 260)])
    rect(-200, 660, 740, 1160, '#c98a5a', 0)
    oval(270, 700, 140, 36, paper)
    oval(270, 694, 80, 20, '#ffd45a', None)
    swirl(270, 440, 150, n, .6)
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 880, 'AT DINNER', 96 * k + 1, red)

def shower(n):
    rect(-200, -200, 740, 1160, '#9fe0e8', 0, None)
    for i in range(-2, 9):
        for j in range(-2, 14): rect(i * 80, j * 80, i * 80 + 76, j * 80 + 76, '#bdeef2', 4, None)
    head(270, 520, 1.1, n, 'sleep', gaze=(0, 0))
    for i in range(12):
        x = 80 + (i * 37) % 380
        y = 180 + ((n * 400 + i * 90) % 260)
        line([(x, y), (x, y + 24)], '#4f8cff', 5)
    swirl(270, 500, 220, n, .8)
    k = pop((n - 8.6) / .25)
    if k > 0: label(270, 880, 'IN THE SHOWER', 76 * k + 1, '#126679')

def phones(x, y, s, n):
    curve((x - 130 * s, y), (x, y - 190 * s), (x + 130 * s, y), ink, int(20 * s) + 1)
    for d in (-1, 1): rect(x + d * 130 * s - 30 * s, y - 40 * s, x + d * 130 * s + 30 * s, y + 50 * s, red, 14 * s)

def other(n):
    rect(-200, -200, 740, 1160, '#c7f0e0', 0, None)
    head(270, 500, 1.15, n, 'grin', gaze=(0, 0))
    phones(270, 470, 1.15, n)
    swirl(270, 480, 240, n, .8, '#2bb673', 4)
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 880, 'A DIFFERENT SONG', 64 * k + 1, '#126679')

def louder(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 520, 1.15, n, 'shock', gaze=(0, 0))
    phones(270, 490, 1.15, n)
    k = clamp((n - LOUD) / .4)
    swirl(270, 520, 220 + 40 * k, n * (1 + k), .8 + .5 * k, red, 6)
    q = pop((n - LOUD) / .25)
    if q > 0: label(270, 880, 'LOUDER', 110 * q + 1, red)

def night(n):
    rect(-200, -200, 740, 1160, '#1e1b3a', 0, None)
    rect(330, 110, 510, 260, '#2e2a4a', 12)
    label(420, 185, '3:00', 60, red)
    rect(-200, 620, 740, 1160, '#3a3550', 0)
    rect(-40, 560, 580, 700, '#6c82d6', 30)
    head(200, 520, .9, n, 'flat', gaze=(0, -10))
    swirl(200, 520, 160, n, .8, '#ffe9a0', 4)
    k = pop((n - 13.8) / .25)
    if k > 0: label(270, 860, 'STILL HUMMING', 62 * k + 1, paper)

def hud(n):
    hudbadge(115, 62, 'PLAYS', f'{int(n * 3) + 1}', 1, '#d4537e', 90)
    vol = min(100, 20 + int(n * 3)) if n < LOUD else 999
    hudbadge(425, 62, 'VOLUME', f'{vol}%', 1, red if n >= LOUD else gold, 90)
    if n < 2.9:
        title(n, ['WHAT IF A SONG GOT', 'STUCK IN YOUR HEAD?'], .05, y=178, sizes=[42, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.1, 270, 470)),
    (2.6, car, (1, 270, 480)),
    (3.9, car, (1.15, 290, 470)),
    (4.6, repeat, (1, 270, 480)),
    (6.2, inclass, (1, 270, 480)),
    (7.4, dinner, (1, 270, 480)),
    (8.4, shower, (1, 270, 480)),
    (9.8, other, (1, 270, 480)),
    (11.6, louder, (1, 270, 480)),
    (12.8, louder, (1.12, 270, 520)),
    (13.6, night, (1, 270, 480)),
    (15.1, night, (1.1, 250, 560)),
    (16.4, hook, (1.0, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=11.85, test='test' in sys.argv, sheet_times=times, hud=hud)
