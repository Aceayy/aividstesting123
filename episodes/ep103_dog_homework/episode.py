"""Ep103: What if your dog actually ate your homework?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Dog Actually Ate Your Homework'
GRADE = 16.4
DOGC = '#d9a066'

def due(n):
    return f'{max(0, int(60 - n * 3.3))} MIN'

def left(n):
    if n < 4.6: return 100
    return max(48, int(100 - (n - 4.6) * 30))

def home(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#f5c993', 8)
    rect(-200, 820, 740, 1160, '#c9805a', 0)

def table(y=640):
    rect(40, y, 500, y + 30, '#af633c', 8)
    for x in (70, 450): rect(x, y + 30, x + 20, 820, '#8a5a3a', 4)

def paper(x, y, s, n, half=0.0, wet=False, grade=0.0):
    tr(x, y, s)
    c = '#e8eef8' if wet else paper_c
    if half > 0:
        cut = 100 - 200 * half * .5
        pts = [(-80, -110), (80, -110), (80, cut)]
        for i in range(6): pts.append((80 - i * 32, cut + (14 if i % 2 else -14)))
        pts.append((-80, cut))
        poly(pts, c)
    else:
        rect(-80, -110, 80, 110, c, 6)
    for i in range(5):
        yy = -80 + i * 34
        if half == 0 or yy < 100 - 100 * half:
            line([(-60, yy), (60, yy)], '#9fb7ff', 3)
    txt(0, -90, 'HOMEWORK', 22, red, 'impact')
    if wet:
        for i in range(3): dot(-40 + i * 40, -20 + 30 * ((n * 2 + i * .3) % 1), 8, '#7fc8ff')
    tr()
    if grade > 0:
        k = pop(grade)
        dot(x + 40 * s, y - 20 * s, 60 * s * max(k, .01), paper_c)
        txt(x + 40 * s, y - 20 * s, 'A', int(110 * s * max(k, .01)) + 1, red, 'impact')

paper_c = '#ffffff'

def dog(x, y, s, n, chew=False, run=0.0, flip=False):
    d = -1 if flip else 1
    tr(x, y, s)
    oval(0, 0, 90, 55, DOGC)
    line([(80 * d, -20), ((120 + 10 * sin(n * 30)) * d, -60)], DOGC, 18)
    for i, dx in enumerate((-55, -20, 30, 60)):
        sw = 25 * sin(n * 18 + i * 1.6) * run
        rect(dx * d - 10 + sw, 30, dx * d + 10 + sw, 90, DOGC, 6)
    hy = 6 * sin(n * 20) if chew else 0
    oval(-95 * d, -50 + hy, 52, 45, DOGC)
    oval(-130 * d, -80 + hy, 18, 34, '#8a5a3a'); oval(-62 * d, -80 + hy, 18, 34, '#8a5a3a')
    dot(-110 * d, -56 + hy, 7, ink); dot(-80 * d, -56 + hy, 7, ink)
    oval(-120 * d, -30 + hy, 16, 10, ink)
    tr()

def hook(n):
    home(n)
    dog(360, 600, 1.8, n, True)
    paper(110, 620, .7, n, .3 + n * .2)
    for i in range(6):
        u = (n * 1.5 + i * .17) % 1
        rect(60 - 120 * u * (i % 3), 700 + 150 * u, 80 - 120 * u * (i % 3), 716 + 150 * u, paper_c, 3)

def proud(n):
    home(n)
    table()
    paper(300, 590, .5, n)
    actor(150, 430, .72, n, 'grin', [(-150, 220), (170, 160)], gaze=(16, 6))
    star(300, 470, 20 + 5 * sin(n * 8))

def closeup(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper(270, 520, 2.4, n)
    for i in range(3): star(110 + i * 160, 220 + 10 * sin(n * 5 + i), 18)

def leave(n):
    home(n)
    table()
    paper(300, 590, .5, n)
    u = clamp((n - 3.9) / .5)
    actor(170 - 260 * u, 430, .72, n, 'smile', [(-150, 220), (150, 220)], gaze=(-16, 0), legs=20 * sin(n * 12) if u > 0 else 0)
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 220, 'ONE SECOND', 100 * k + 1, sea)

def peek(n):
    home(n)
    table(700)
    paper(300, 650, .5, n)
    u = clamp((n - 4.5) / .5)
    tr(400, 760 - 90 * u, 1.4)
    oval(0, 0, 60, 52, DOGC)
    oval(-40, -30, 20, 38, '#8a5a3a'); oval(40, -30, 20, 38, '#8a5a3a')
    dot(-20, -6, 8, ink); dot(20, -6, 8, ink)
    oval(0, 20, 16, 10, ink)
    tr()
    table(700)

def back(n):
    home(n)
    table()
    paper(300, 590, .5, n, .5)
    u = clamp((n - 5.4) / .5)
    actor(-120 + 260 * u, 430, .72, n, 'shock' if u >= 1 else 'smile', [(-150, 220), (150, 220)], gaze=(16, 6), legs=20 * sin(n * 12) if u < 1 else 0)

def halfgone(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper(270, 500, 2.4, n, clamp((n - 6.2) / .3))
    k = pop((n - 6.9) / .25)
    if k > 0: label(270, 880, 'HALF GONE', 110 * k + 1, red)

def chewing(n):
    home(n)
    dog(340, 620, 2.0, n, True)
    paper(110, 680, .45, n, .6)
    for i in range(4):
        u = (n * 1.2 + i * .25) % 1
        rect(40 + 50 * i, 760 + 60 * u, 60 + 50 * i, 776 + 60 * u, paper_c, 3)
    k = pop((n - 7.9) / .25)
    if k > 0: label(270, 220, 'CHEW CHEW', 100 * k + 1, gold)

def chase(n):
    home(n)
    speedlines(n, paper_c, 6, 300, 800)
    x = (n - 9.0) * 200
    dog(160 + 40 * sin(n * 5), 720, .9, n, False, 1)
    paper(60 + 40 * sin(n * 5), 680, .3, n, .5)
    actor(420, 460, .65, n, 'angry', [(-180, 40), (150, 220)], gaze=(-16, 0), legs=25 * sin(n * 14))
    k = pop((n - 9.4) / .25)
    if k > 0: label(270, 220, 'CHASE', 120 * k + 1, red)

def tug(n):
    home(n)
    j = 30 * sin(n * 10)
    dog(400 + j, 680, 1.1, n, False, 0, True)
    actor(110 + j, 450, .7, n, 'angry', [(-150, 220), (170, 160)], gaze=(16, 0))
    paper(250 + j, 600, .5, n, .5)
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 220, 'GOT IT', 120 * k + 1, sea)

def wet(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper(270, 500, 2.4, n, .5, True)
    for i in range(4):
        u = (n * 1.4 + i * .25) % 1
        dot(160 + 70 * i, 660 + 200 * u, 12, '#7fc8ff')
    k = pop((n - 12.3) / .25)
    if k > 0: label(270, 880, 'WET + TORN', 100 * k + 1, sea)

def handin(n):
    classroom(n)
    actor(130, 440, .7, n, 'worry', [(-150, 220), (170, 100)], gaze=(16, 0))
    paper(270, 520, .45, n, .5, True)
    actor(420, 420, .75, n, 'flat', [(-170, 100), (150, 220)], role=3, gaze=(-16, 0))
    k = pop((n - 13.6) / .25)
    if k > 0: label(270, 880, 'HAND IT IN', 100 * k + 1, sea)

def looks(n):
    classroom(n)
    head(200, 480, 1.0, n, 'squint', gaze=(16, 10), role=3)
    paper(410, 560, .9, n, .5, True)

def grade(n):
    classroom(n)
    paper(270, 520, 2.0, n, .5, True, clamp((n - GRADE) / .3) if n > GRADE else 0)
    if n > GRADE: burst(350, 480, (n - GRADE) * 2, gold)
    k = pop((n - GRADE - .2) / .25)
    if k > 0: label(270, 880, 'A FOR HALF', 100 * k + 1, red)

def ending(n):
    home(n)
    actor(170, 440, .75, n, 'grin', [(-150, 220), (170, 60)], gaze=(16, 0))
    paper(170 + 170 * .75, 440 + 20, .5, n, .5, True, 1)
    dog(420, 720, .9, n, True, 0, True)
    label(270, 220, 'GOOD BOY', 110, gold)

def hud(n):
    hudbadge(115, 62, 'DUE IN', due(n), 1, red, 90)
    hudbadge(425, 62, 'HOMEWORK', f'{left(n)}%', 1, sea, 90)
    if n < 3.2:
        title(n, ['WHAT IF YOUR DOG ACTUALLY', 'ATE YOUR HOMEWORK?'], .05, y=178, sizes=[32, 42], cols=[paper_c, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, proud, (1, 270, 480)),
    (2.3, closeup, (1, 270, 480)),
    (3.2, leave, (1, 270, 480)),
    (4.4, peek, (1, 270, 480)),
    (5.3, back, (1, 270, 480)),
    (6.2, halfgone, (1, 270, 480)),
    (7.6, chewing, (1, 270, 480)),
    (9.0, chase, (1, 270, 480)),
    (10.7, tug, (1, 270, 480)),
    (11.8, wet, (1, 270, 480)),
    (13.2, handin, (1, 270, 480)),
    (14.6, looks, (1, 270, 480)),
    (15.8, grade, (1, 270, 480)),
    (17.4, ending, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.1, 2.9, 3.8, 4.7, 5.5, 6.3, 7.1, 7.9, 8.7, 9.5, 10.3, 11.2, 12.0, 12.8, 13.6, 14.4, 15.2, 16.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=GRADE, test='test' in sys.argv, sheet_times=times, hud=hud)
