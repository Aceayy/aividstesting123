"""Ep45: What if you had to blow up all the balloons?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Blow Up All the Balloons'
BCOL = [red, gold, sea, lilac, pink, '#4f8cff', grass]
BASE = ROLES[0]

def flush(u):
    ROLES[0] = (mixc(BASE[0], '#ff4a4a', u),) + BASE[1:]

def count(n):
    pts = [(0, 0), (3.8, 1), (5.5, 5), (8.1, 10), (13.4, 20)]
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if n < b: return int(lerp(x, y, clamp((n - a) / (b - a))))
    return 20

def balloon(x, y, s, c, string=True):
    if s <= .02: return
    if string: curve((x, y + 80 * s), (x + 20 * s * sin(x), y + 140 * s), (x, y + 200 * s), ink, 3)
    oval(x, y, 60 * s, 75 * s, c)
    poly([(x - 10 * s, y + 85 * s), (x + 10 * s, y + 85 * s), (x, y + 72 * s)], c)
    oval(x - 22 * s, y - 30 * s, 12 * s, 20 * s, '#ffffff', None)

def party(n, many=0):
    rect(-200, -200, 740, 1160, '#d9ecff', 0, None)
    for i in range(9): poly([(i * 70 - 40, 0), (i * 70 + 30, 0), (i * 70 - 5, 60)], BCOL[i % 7])
    line([(-40, 0), (600, 0)], ink, 4)
    rect(-200, 820, 740, 1160, '#e9b98a', 0)
    for i in range(int(many)):
        bx = 40 + (i * 97) % 470; by = 780 - (i * 53) % 140
        balloon(bx, by + 6 * sin(n * 3 + i), .7, BCOL[i % 7], False)

def blower(x, y, s, n, face, size, col, red_u=0, jitter=0):
    flush(red_u)
    actor(x + jitter * sin(n * 40), y, s, n, face, [(-60, 120), (60, 120)])
    flush(0)
    balloon(x, y + s * 60 - size * 75 * s * 1.0 - 10, size * s * 1.1, col, False) if False else None
    tr()
    bx, by = x, y + s * 70
    cy = by + 75 * s * size
    if size > .05:
        oval(bx, cy, 60 * s * size, 75 * s * size, col)
        oval(bx - 22 * s * size, cy - 30 * s * size, 12 * s * size, 20 * s * size, '#ffffff', None)
    for d in (-1, 1): oval(bx + d * 50 * s * max(size, .6), cy, 24 * s, 24 * s, BASE[0])

def hook(n):
    party(n, 4)
    sz = .6 + .9 * clamp(n / 3.6)
    blower(270, 470, .9, n, 'squint', sz + .05 * sin(n * 8), red)

def first(n):
    party(n, 1)
    if n < 4.8:
        balloon(270, 360, 1.6 * pop((n - 3.8) / .3) + .02, red)
        label(270, 860, 'BALLOON #1', 64, paper)
    else:
        actor(270, 470, .9, n, 'grin', [(-130, 230), (140, -110)])
        balloon(420, 220, .9, red)
        k = pop((n - 4.85) / .25)
        if k > 0: label(270, 860, 'EASY', 90 * k + 1, grass)

def fifth(n):
    party(n, 5)
    u = clamp((n - 5.5) / 1.1)
    blower(270, 470, .9, n, 'worry', .5 + 1.0 * u, gold, red_u=.5 * u)
    sweat(430, 330, n)
    label(270, 880, 'BALLOON #5', 64, gold)

def redface(n):
    rect(-200, -200, 740, 1160, '#ffb0b0', 0, None)
    flush(clamp((n - 6.7) / .8) * .85)
    head(270, 500, 1.35, n, 'squint')
    flush(0)
    for i in range(3):
        a = n * 3 + i * 2.1
        txt(270 + 230 * cos(a), 500 + 230 * sin(a), '!', 60, red, 'impact', ink)
    k = pop((n - 7.0) / .25)
    if k > 0: label(270, 850, 'FACE: RED', 80 * k + 1, red)

def tenth(n):
    party(n, 10)
    blower(270, 470, .9, n, 'sad', 1.2 + .3 * sin(n * 5), lilac, red_u=.85, jitter=6)
    label(270, 880, 'BALLOON #10', 64, lilac)

def stars(n):
    rect(-200, -200, 740, 1160, '#2a2450', 0, None)
    flush(.7)
    head(270, 520, 1.2, n, 'sleep', gaze=(0, 0))
    flush(0)
    for i in range(6):
        a = n * 3 + i * pi / 3
        star(270 + 220 * cos(a), 270 + 60 * sin(a), 30, gold)
    label(270, 860, 'SEEING STARS', 74, gold)

def tie(n):
    party(n, 14)
    j = 8 * sin(n * 45)
    balloon(270, 330, 2.0, sea, False)
    for d in (-1, 1):
        line([(270 + d * 200, 900), (270 + d * 40 + j, 520 + j)], ink, 61)
        line([(270 + d * 200, 900), (270 + d * 40 + j, 520 + j)], sea, 49)
        oval(270 + d * 30 + j * d, 520 - j, 34, 32, BASE[0])
    curve((270, 520), (290 + j, 560), (270, 600), ink, 6)
    label(270, 140 + 60, 'SHAKING FINGERS', 60, paper)

def roomful(n):
    party(n, 19)
    blower(270, 470, .8, n, 'worry', 1.1, '#4f8cff', red_u=.6, jitter=5)
    label(270, 200, 'THE LAST ONE', 66, gold)

def done(n):
    party(n, 20)
    u = clamp((n - 13.45) / .4)
    flush(.4 * (1 - u))
    actor(270, lerp(470, 620, u), .85, n, 'sleep' if u > .5 else 'grin', [(-160, 120), (160, 120)], legs=40 * u)
    flush(0)
    k = pop((n - 13.55) / .25)
    if k > 0: label(270, 220, 'DONE', 110 * k + 1, grass)

def finally_(n):
    party(n, 20)
    head(270, 560, 1.1, n, 'grin')
    for i in range(3): balloon(100 + i * 170, 230 + 15 * sin(n * 3 + i), .8, BCOL[i + 2])
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 870, 'FINALLY', 90 * k + 1, gold)

def pump(x, y, s, n, push):
    rect(x - 30 * s, y, x + 30 * s, y + 220 * s, '#4f8cff', 10)
    rect(x - 80 * s, y + 220 * s, x + 80 * s, y + 245 * s, ink, 8)
    line([(x, y - 70 * s + push), (x, y)], ink, 14)
    rect(x - 70 * s, y - 90 * s + push, x + 70 * s, y - 60 * s + push, red, 10)

def dad_in(n):
    party(n, 20)
    u = clamp((n - 15.2) / 1.0)
    dx = lerp(640, 360, u)
    actor(dx, 470, .85, n, 'grin', [(-140, 160), (140, 230)], role=2, hat=True, legs=25 * sin(n * 8) * (1 - u))
    for d in (-1, 1): oval(dx + d * 20, 470 + 39, 22, 9, '#4a2a1a', None)
    pump(dx - 150, 560, .9, n, 0)
    actor(110, 520, .65, n, 'shock', [(-110, 230), (110, 230)], gaze=(14, 0))
    if n > 15.8: label(330, 200, 'BALLOON PUMP', 66, red)

def pumping(n):
    party(n, 20)
    push = 50 * abs(sin(n * 9))
    actor(370, 470, .85, n, 'grin', [(-150, 50 + push), (-100, 50 + push)], role=2, hat=True)
    for d in (-1, 1): oval(370 + d * 20, 470 + 39, 22, 9, '#4a2a1a', None)
    pump(220, 560, .9, n, push)
    for i in range(5):
        u = clamp((n - 16.5 - i * .25) / .3)
        balloon(60 + i * 100, 300 - 80 * (i % 2), .7 * pop(u) + .01, BCOL[i])
    actor(110, 620, .55, n, 'flat', [(-110, 230), (110, 230)], gaze=(14, -6))
    k = pop((n - 16.7) / .25)
    if k > 0: label(270, 880, '3 SECONDS EACH', 60 * k + 1, gold)

def hud(n):
    hudbadge(115, 62, 'BALLOONS', f'{count(n)}/20', 1, red, 100)
    lungs = max(3, int(100 - n * 7.5))
    hudbadge(425, 62, 'LUNGS', f'{lungs}%', 1, grass if lungs > 50 else red, 100)
    if n < 3.7:
        title(n, ['WHAT IF YOU BLEW UP', 'EVERY BALLOON?'], .05, y=178, sizes=[38, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.9, hook, (1.25, 270, 500)),
    (3.75, first, (1, 270, 480)),
    (5.5, fifth, (1, 270, 480)),
    (6.7, redface, (1, 270, 480)),
    (8.1, tenth, (1, 270, 480)),
    (9.25, stars, (1, 270, 480)),
    (10.85, tie, (1, 270, 480)),
    (12.25, roomful, (1, 270, 480)),
    (13.45, done, (1, 270, 480)),
    (14.3, finally_, (1, 270, 480)),
    (15.15, dad_in, (1, 270, 480)),
    (16.4, pumping, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.0, 4.6, 5.4, 6.2, 7.0, 7.8, 8.6, 9.4, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=16.4, test='test' in sys.argv, sheet_times=times, hud=hud)
