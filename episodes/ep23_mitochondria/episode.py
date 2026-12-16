"""Ep23: What if the teacher called on you and you weren't listening?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If the Teacher Called on You and You Werent Listening'

def emb(n): return min(100, int(n * 2) if n < 3.85 else int(8 + (n - 3.85) * 9))

def door(x, open_=1):
    rect(x - 80, 150, x + 80, 640, '#7a3f2a', 6)
    rect(x - 70, 160, x + 70, 640, '#3a3050', 0, None)
    rect(x - 70, 160, lerp(x + 70, x - 50, open_), 640, '#b0673f', 6)
    if open_ < .5: dot(x + 45, 420, 10, gold)

def room(n, open_=1):
    classroom(n)
    door(470, open_)

def cloud(x, y, k, n):
    if k <= 0: return
    tr(x, y, k)
    for a, b, r in [(-80, 0, 60), (0, -30, 80), (80, 0, 60), (0, 30, 70)]: dot(a, b, r + 6, ink)
    for a, b, r in [(-80, 0, 60), (0, -30, 80), (80, 0, 60), (0, 30, 70)]: dot(a, b, r, paper)
    tr()
    tr(x, y, k * .9)
    oval(0, 0, 50, 50, '#ff9a5a', ink, 4)
    for i in range(6): dot(30 * cos(i + n), 30 * sin(i + n), 8, red)
    tr()

def hook(n):
    room(n)
    desk(700)
    actor(200, 560, .85, n, 'smile', [(-60, 140), (60, 140)], gaze=(10, -14), tilt=6 * sin(n * 2))
    cloud(380, 380, 1, n)
    for i in range(3): dot(290 + i * 25, 470 - i * 25, 8 + i * 3, paper)
    bubble(120, 360, 'Max?', pop((n - 1.56) / .25), False, 40, 80) if n > 1.5 else None

def dream(n):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    for i in range(6): star(60 + i * 90, 250 + 40 * sin(n * 3 + i), 18)
    cloud(270, 520, 2.4, n)
    k = pop((n - 3.2) / .2)
    if k > 0: label(270, 820, 'MAX!!', 100 * k + 1, red)

def turn(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    u = ease((n - 3.9) / .6)
    for r in range(3):
        for c in range(4):
            x, y = 90 + c * 120 + (r % 2) * 30, 330 + r * 190
            head(x, y, .42, n, 'flat' if u > .5 else 'smile', gaze=(0, 0), role=[1, 2, 4, 3][(r + c) % 4])
        rect(-200, 410 + r * 190, 740, 450 + r * 190, '#c48a5a', 6)
    label(270, 180, 'EVERYONE TURNS', 64, gold)

def panic(n):
    room(n)
    head(270, 480, 1.4, n, 'shock', gaze=(14 * sin(n * 9), 0))
    for d in (-1, 1):
        tr(270 + d * 170, 270, 1); a = n * 6 * d
        for i in range(8): line([(0, 0), (40 * cos(a + i * pi / 4), 40 * sin(a + i * pi / 4))], '#a0a0b0', 14)
        dot(0, 0, 26, '#a0a0b0'); dot(0, 0, 10, ink); tr()
    label(270, 820, 'SAY SOMETHING', 64, red)

def uh(n):
    room(n)
    desk(700)
    actor(270, 520, 1.0, n, 'worry', [(-130, 40), (130, 180)], talk=7.3 < n < 8.2, gaze=(-10, -10))
    sweat(390, 470, n, .8); sweat(140, 480, n + .3, .7)
    bubble(270, 300, 'Uh...', pop((n - 7.3) / .25), True, 40, 90)

def mito(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    tr(270, 470, 1.6)
    oval(0, 0, 150, 80, '#ff9a5a', ink, 6)
    for i in range(5): curve((-110 + i * 50, -40), (-90 + i * 50, 40), (-70 + i * 50, -40), ink, 5)
    tr()
    head(270, 790, .6, n, 'grin', gaze=(0, -14), talk=True)
    k = pop((n - 8.48) / .3)
    if k > 0: label(270, 210, 'THE MITOCHONDRIA?', 54 * k + 1, gold)

def teacher_stare(n):
    room(n)
    actor(270, 480, 1.05, n, 'flat', [(-50, 170), (50, 150)], role=3, gaze=(0, 0))
    label(270, 200, '...', 100, paper)

def question(n):
    room(n)
    actor(220, 480, .9, n, 'flat', [(-130, 230), (170, 20)], role=3, talk=10.8 < n < 12.4, gaze=(14, 0))
    k = pop((n - 10.85) / .3)
    if k > 0: box(230, 250, ['Can you close', 'the door?'], k, paper, 34)
    line([(380, 470), (440, 420)], red, 10)

def walk(n):
    room(n)
    u = clamp((n - 12.45) / 1.7)
    s = sin(n * 6)
    actor(lerp(120, 330, u), 520, .9, n, 'squint', [(-110, 230 - 30 * s), (110, 230 + 30 * s)], gaze=(12, 0), legs=20 * s)
    for i in range(4): head(60 + i * 60, 860, .3, n, 'flat', gaze=(14, -10), role=[1, 2, 4, 1][i])
    label(270, 200, 'THE LONGEST WALK', 56, gold)

def close(n):
    u = ease((n - 14.25) / 1.6)
    room(n, 1 - u)
    s = sin(n * 3)
    actor(330, 520, .9, n, 'squint', [(140, 0), (-110, 230)], gaze=(12, 0), legs=8 * s)
    label(270, 200, 'VERY QUIETLY', 64, paper)
    if u > .95: txt(470, 700, 'click', 34, ink, 'comicbd')

def hud(n):
    e = emb(n)
    hudbadge(105, 62, 'EMBARRASSED', f'{e}%', 1, red if e > 40 else '#e08a2e', 92)
    if n < 2.1:
        title(n, ['WHAT IF YOU WEREN\'T', 'LISTENING?'], .05, y=178, sizes=[44, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 500)),
    (2.1, dream, (1, 270, 480)),
    (3.85, turn, (1, 270, 480)),
    (5.0, panic, (1, 270, 480)),
    (7.2, uh, (1, 270, 480)),
    (8.4, mito, (1, 270, 480)),
    (9.75, teacher_stare, (1, 270, 480)),
    (10.8, question, (1, 270, 480)),
    (12.45, walk, (1, 270, 480)),
    (14.2, close, (1.05, 330, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.6, 2.3, 3.0, 3.6, 4.3, 5.0, 5.7, 6.4, 7.1, 7.8, 8.5, 9.2, 9.9, 10.6, 11.3, 12.4, 13.2, 13.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=11.76, test='test' in sys.argv, sheet_times=times, hud=hud)
