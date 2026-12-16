"""Ep127: What if your eraser ripped a hole in your homework?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Eraser Ripped a Hole in Your Homework'
TEAR = 10.8
DESKC = '#ae5b48'
ERASER = '#ff8fb1'

def rubspeed(n):
    if n < 1.3: return int(200 + 60 * sin(n * 12))
    if n < 6.1: return 0
    if n < 8.9: return int(60 + 10 * sin(n * 12))
    if n < 12.2: return int(120 + (n - 8.9) * 60 + 20 * sin(n * 12))
    return 0

def paperleft(n):
    if n < 1.3: return max(88, int(100 - n * 9))
    if n < TEAR: return 100
    return max(80, int(100 - (n - TEAR) * 15))

def paper_(x, y, s, n, mark=1.0, hole=0.0, note=False):
    tr(x, y, s)
    rect(-200, -260, 200, 260, paper, 8, '#c9c2b0', 4)
    for i in range(9): line([(-170, -200 + i * 50), (170, -200 + i * 50)], '#a8c8ff', 3)
    line([(-140, -260), (-140, 260)], '#ff9aa0', 3)
    for i in range(6):
        if i != 3: rect(-120, -215 + i * 50, 120 - 60 * (i % 2), -200 + i * 50, '#6a6f80', 4, None)
    if mark > 0:
        for j in range(3): line([(-40 + 10 * j, -60 + 4 * j), (40 + 10 * j, -40 - 6 * j)], mixc(paper, ink, mark), 8)
    if hole > 0:
        pts = [((60 + 14 * ((i * 7) % 3)) * hole * cos(i * .52), (50 + 14 * ((i * 5) % 3)) * hole * sin(i * .52) - 50) for i in range(12)]
        poly(pts, DESKC, '#8a8070', 3)
    if note:
        txt(10, 170, 'NICE WINDOW', 38, red, 'comicbd')
    tr()

def eraser(x, y, s, a=0.0):
    tr(x + 20 * sin(a), y, s)
    rect(-60, -40, 60, 40, ERASER, 12)
    rect(-60, -40, -20, 40, '#4f8cff', 8)
    tr()

def deskbg(n):
    rect(-200, -200, 740, 1160, DESKC, 0, None)
    for i in range(-2, 10): line([(i * 90, -200), (i * 90 + 60, 1160)], '#9a4f3e', 4)

def hook(n):
    deskbg(n)
    paper_(270, 480, 1.2, n, .6, .3 + .2 * n / 1.3)
    eraser(270, 420, 1.1, n * 25)
    speedlines(n, paper, 4, 300, 600)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'TOO HARD', 120 * k + 1, red)

def strain(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.5, n, 'angry', gaze=(0, 16))
    for i in range(3): sweat(160 + 110 * i, 320, n + i)

def writing(n):
    classroom(n)
    desk(640)
    actor(270, 430, .8, n, 'smile', [(-130, 240), (120, 240)], gaze=(0, 16))
    paper_(270, 760, .45, n, 1 if n > 3.5 else 0)
    k = pop((n - 3.5) / .25)
    if k > 0: label(270, 220, 'OOPS', 140 * k + 1, red)

def graberaser(n):
    deskbg(n)
    paper_(270, 520, 1.0, n)
    u = ease((n - 4.9) / .6)
    eraser(lerp(480, 330, u), lerp(800, 600, u), 1.0)
    oval(lerp(480, 330, u) + 30, lerp(800, 600, u) + 40, 60, 46, ROLES[0][0])
    k = pop((n - 5.0) / .25)
    if k > 0: label(270, 220, 'ERASER', 130 * k + 1, ERASER)

def rub(n):
    deskbg(n)
    paper_(270, 480, 1.2, n, .9)
    eraser(270, 420, 1.1, n * 12)
    k = pop((n - 6.2) / .25)
    if k > 0: label(270, 900, 'RUB RUB', 130 * k + 1, ERASER)

def stillthere(n):
    deskbg(n)
    paper_(270, 520, 1.8, n, .85)
    k = pop((n - 7.5) / .25)
    if k > 0: label(270, 220, 'STILL THERE', 110 * k + 1, red)

def harder(n, start, word):
    deskbg(n)
    paper_(270, 480, 1.2, n, .7)
    eraser(270, 420, 1.1, n * 30)
    speedlines(n, paper, 6, 250, 700)
    k = pop((n - start) / .2)
    if k > 0: label(270, 900, word, 130 * k + 1, red)

def harder1(n): harder(n, 9.0, 'HARDER')
def harder2(n):
    rect(-200, -200, 740, 1160, '#ff9b9b', 0, None)
    head(270, 480, 1.5, n, 'angry', gaze=(0, 16))
    k = pop((n - 10.0) / .2)
    if k > 0: label(270, 880, 'HARDER', 150 * k + 1, red)

def tear(n):
    deskbg(n)
    u = clamp((n - TEAR) / 1.2)
    paper_(270, 480, 1.2, n, .5, .2 + .5 * u)
    eraser(270, 340, 1.0, n * 30)
    k = pop((n - TEAR) / .2)
    if k > 0: label(270, 900, 'RIIIIP', 140 * k + 1, red)

def holeshot(n):
    deskbg(n)
    paper_(270, 480, 1.4, n, 0, .8)
    k = pop((n - 12.3) / .25)
    if k > 0: label(270, 900, 'A HOLE', 140 * k + 1, gold)

def peek(n):
    rect(-200, -200, 740, 1160, paper, 0, None)
    for i in range(14): line([(-200, 40 + i * 70), (740, 40 + i * 70)], '#a8c8ff', 4)
    pts = [((220 + 30 * ((i * 7) % 3)) * cos(i * .52) + 270, (200 + 30 * ((i * 5) % 3)) * sin(i * .52) + 480) for i in range(12)]
    poly(pts, '#ffe9b5', '#8a8070', 5)
    head(270, 500, 1.2, n, 'squint', gaze=(0, 0))
    k = pop((n - 13.6) / .25)
    if k > 0: label(270, 900, 'I CAN SEE YOU', 90 * k + 1, sea)

def turnin(n):
    classroom(n)
    rect(250, 560, 560, 640, '#ae5b48', 8)
    actor(430, 400, .75, n, 'smile', [(-140, 200), (140, 220)], role=3, gaze=(-16, 0))
    u = ease((n - 15.7) / .8)
    actor(120, 450, .75, n, 'worry', [(-130, 220), (lerp(140, 200, u), 80)], gaze=(16, 0))
    paper_(120 + lerp(140, 200, u) * .75 + 40, 450 + 60, .25, n, 0, .8)
    k = pop((n - 15.8) / .25)
    if k > 0: label(270, 220, 'TURN IT IN', 110 * k + 1, sea)

def note(n):
    deskbg(n)
    paper_(270, 480, 1.2, n, 0, .8, n > 17.3)
    k = pop((n - 17.3) / .25)
    if k > 0: label(270, 900, 'TEACHER NOTE', 82 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.5, n, 'flat')
    label(270, 870, 'AIR CONDITIONED', 66, sky)

def hud(n):
    hudbadge(115, 62, 'RUB SPEED', str(rubspeed(n)), 1, ERASER, 90)
    hudbadge(425, 62, 'PAPER LEFT', '%d%%' % paperleft(n), 1, sea, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOUR ERASER', 'RIPPED YOUR HOMEWORK?'], .05, y=178, sizes=[36, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, strain, (1, 270, 480)),
    (2.8, writing, (1, 270, 480)),
    (4.8, graberaser, (1, 270, 480)),
    (6.1, rub, (1, 270, 480)),
    (7.4, stillthere, (1, 270, 480)),
    (8.9, harder1, (1, 270, 480)),
    (9.9, harder2, (1, 270, 480)),
    (10.7, tear, (1, 270, 480)),
    (12.2, holeshot, (1, 270, 480)),
    (13.5, peek, (1, 270, 480)),
    (15.5, turnin, (1, 270, 480)),
    (17.1, note, (1, 270, 480)),
    (18.7, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.6, 3.4, 4.4, 5.4, 6.4, 7.4, 8.1, 8.9, 9.6, 10.4, 11.2, 12.0, 12.8, 13.8, 14.6, 15.4, 16.2, 16.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=TEAR, test='test' in sys.argv, sheet_times=times, hud=hud)
