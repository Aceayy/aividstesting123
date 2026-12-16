"""Ep67: What if your pen ran out of ink during a test?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Pen Ran Out of Ink During a Test'
SKIN = ROLES[0][0]
DEAD = 7.13

def pen(x, y, s, n, ang=0):
    # simple diagonal pen, tip at (x, y)
    dx, dy = 140 * s, -200 * s
    line([(x, y), (x + dx, y + dy)], ink, int(34 * s) + 1)
    line([(x + 12 * s, y - 18 * s), (x + dx, y + dy)], '#4f8cff', int(24 * s) + 1)
    dot(x, y, 6 * s, ink)

def paper_(x0, y0, x1, y1):
    rect(x0, y0, x1, y1, paper, 10)
    for i in range(int((y1 - y0) / 50)):
        line([(x0 + 30, y0 + 50 + i * 50), (x1 - 30, y0 + 50 + i * 50)], '#cfd8ef', 3)

def hook(n):
    classroom(n)
    desk(640)
    actor(270, 420, .75, n, 'squint', [(-110, 250), (90 + 30 * sin(n * 18), 250)], gaze=(0, 18))
    paper_(130, 700, 410, 900)
    pen(340 + 30 * sin(n * 18), 760, .5, n)

def scribbling(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper_(40, 250, 500, 900)
    for i in range(6):
        w = 300 if i < 5 else 300 * clamp((n - 2.4) / 1)
        line([(80, 330 + i * 70), (80 + w, 330 + i * 70)], '#4f8cff', 8)
    x = 80 + 300 * clamp((n - 2.4) / 1)
    pen(x, 680, 1.0, n)

def lastq(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper_(40, 250, 500, 900)
    label(270, 340, 'QUESTION 20', 64, red)
    label(270, 450, 'OF 20', 50, ink if False else '#4f8cff')
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 640, 'LAST ONE', 90 * k + 1, gold)

def know(n):
    classroom(n)
    actor(270, 470, .85, n, 'grin', [(-120, 240), (140, -60)], gaze=(0, -10))
    oval(270, 230, 50, 60, gold)
    rect(250, 280, 290, 310, '#8d8aa8', 6)
    for i in range(6):
        a = i * pi / 3 + n
        line([(270 + 70 * cos(a), 230 + 70 * sin(a)), (270 + 95 * cos(a), 230 + 95 * sin(a))], gold, 6)
    k = pop((n - 5.6) / .25)
    if k > 0: label(270, 880, 'YOU KNOW IT', 84 * k + 1, paper)

def stops(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper_(40, 250, 500, 900)
    u = clamp((n - DEAD + .4) / .4)
    line([(80, 400), (80 + 220 * u, 400)], '#4f8cff', 8)
    for i in range(6):
        dot(310 + i * 22, 400, 4, '#9fb7ff')
    pen(440, 400, 1.0, n)
    k = pop((n - DEAD) / .25)
    if k > 0: label(270, 220 + 20, 'NO INK', 90 * k + 1, red)

def circles(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper_(40, 250, 500, 900)
    for i in range(5):
        curve((120 + i * 70, 560), (150 + i * 70, 480), (180 + i * 70, 560), '#dfe6f7', 6)
    a = n * 20
    pen(270 + 80 * cos(a), 560 + 50 * sin(a), 1.0, n)
    k = pop((n - 8.9) / .25)
    if k > 0: label(270, 240, 'SCRIBBLE', 84 * k + 1, red)

def lick(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(220, 470, 1.15, n, 'shock', gaze=(16, 6))
    oval(300, 560, 30, 26, red)
    pen(330 + 6 * sin(n * 20), 560, .9, n)
    k = pop((n - 9.4) / .25)
    if k > 0: label(270, 880, 'LICK THE TIP', 76 * k + 1, red)

def teacher(n):
    classroom(n)
    actor(270, 470, .85, n, 'flat', [(-140, 100), (140, -40)], role=3, talk=True)
    k = pop((n - 11.0) / .25)
    if k > 0: bubble(270, 230, 'ONE MINUTE LEFT', k, False, 42, 230)

def panic(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 470, 1.3, n, 'shock', gaze=(0, 0))
    sweat(400, 330, n, 1.4); sweat(140, 330, n, 1.2)
    label(270, 880, '1 MINUTE', 96, paper)

def crayon(x, y, s):
    line([(x, y), (x + 120 * s, y - 220 * s)], ink, int(56 * s) + 1)
    line([(x + 8 * s, y - 14 * s), (x + 120 * s, y - 220 * s)], '#ff7aa8', int(44 * s) + 1)
    poly([(x - 20 * s, y + 10 * s), (x + 22 * s, y + 4 * s), (x - 6 * s, y + 48 * s)], '#ff7aa8')

def crayonw(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    paper_(40, 250, 500, 900)
    u = clamp((n - 14.0) / 1.2)
    w = 340 * u
    line([(80, 560), (80 + w, 560)], '#ff7aa8', 30)
    crayon(80 + w, 520, 1.2)
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 240, 'WITH A CRAYON', 70 * k + 1, '#ff4f8a')

def done(n):
    classroom(n)
    desk(640)
    actor(270, 420, .75, n, 'grin', [(-110, 250), (110, 250)], gaze=(0, 18))
    paper_(130, 700, 410, 900)
    line([(170, 780), (370, 780)], '#ff7aa8', 22)

def hud(n):
    t = max(0, int(300 - n * 20.5))
    hudbadge(115, 62, 'TIME LEFT', f'{t // 60}:{t % 60:02d}', 1, red, 90)
    hudbadge(425, 62, 'INK', f'{max(0, 100 - int(n * 14))}%' if n < DEAD else '0%', 1, '#4f8cff', 90)
    if n < 2.4:
        title(n, ['WHAT IF YOUR PEN', 'RAN OUT OF INK?'], .05, y=178, sizes=[44, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.3, hook, (1.1, 270, 470)),
    (2.4, scribbling, (1, 270, 480)),
    (3.5, lastq, (1, 270, 480)),
    (4.7, know, (1, 270, 480)),
    (5.9, know, (1.12, 270, 520)),
    (6.7, stops, (1, 270, 480)),
    (8.0, circles, (1, 270, 480)),
    (9.2, lick, (1, 270, 480)),
    (10.4, teacher, (1, 270, 480)),
    (11.7, panic, (1, 270, 480)),
    (12.9, panic, (1.1, 270, 500)),
    (13.9, crayonw, (1, 270, 480)),
    (15.4, done, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.1, 3.8, 4.5, 5.2, 5.9, 6.6, 7.3, 8.0, 8.7, 9.4, 10.1, 10.8, 11.5, 12.2, 12.9, 14.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=7.2, test='test' in sys.argv, sheet_times=times, hud=hud)
