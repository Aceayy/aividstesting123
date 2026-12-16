"""Ep79: What if your straw kept floating up?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Straw Kept Floating Up'
SKIN = ROLES[0][0]
SPIN = 10.4
NORMAL = 12.75

def hgt(n):
    if n < 2.4: return 40 + 80 * ((n * .7) % 1)
    if n < 3.95: return -140 * (1 - ease(clamp((n - 2.6) / 1.0))) * 0 + 0
    if n < 4.9: return 100 * ease(clamp((n - 3.95) / .9))
    if n < 6.1: return 100 * (1 - ease(clamp((n - 5.0) / .5)))
    if n < 7.55: return 120 * ease(clamp((n - 6.15) / 1.2))
    if n < 10.3: return 120 * (1 - ease(clamp((n - 7.65) / .5)))
    return 0

def tries(n):
    return sum(n > t for t in (5.0, 7.65, 9.3, 12.8))

def straw(bx, by, ang, L=300, s=1):
    tx, ty = bx + L * s * sin(ang), by - L * s * cos(ang)
    line([(bx, by), (tx, ty)], ink, int(30 * s) + 1)
    line([(bx, by), (tx, ty)], paper, int(20 * s) + 1)
    for i in range(1, 8, 2):
        a, b = i / 8, (i + .5) / 8
        line([(bx + (tx - bx) * a, by + (ty - by) * a), (bx + (tx - bx) * b, by + (ty - by) * b)], red, int(20 * s) + 1)
    return tx, ty

def cup(x, y, s, n, h=0.0, ang=.18, with_straw=True, tilt_full=1.0):
    top = y - 260 * s
    poly([(x - 110 * s, top), (x + 110 * s, top), (x + 85 * s, y), (x - 85 * s, y)], '#e8f6ff')
    lv = top + 70 * s
    poly([(x - 100 * s, lv), (x + 100 * s, lv), (x + 82 * s, y - 8 * s), (x - 82 * s, y - 8 * s)], '#7a3b1e', None)
    for i in range(6):
        u = (n * .9 + i * .17) % 1
        dot(x - 60 * s + i * 24 * s, y - 20 * s - u * 160 * s, 5 * s, '#c58a5e')
    tip = None
    if with_straw:
        tip = straw(x - 10 * s, y - 40 * s - h * s, ang, 330, s)
        poly([(x - 110 * s, top), (x + 110 * s, top), (x + 85 * s, y), (x - 85 * s, y)], None)
        poly([(x - 100 * s, lv), (x + 100 * s, lv), (x + 82 * s, y - 8 * s), (x - 82 * s, y - 8 * s)], None, None)
        rect(x - 100 * s, lv - 4 * s, x + 100 * s, lv + 4 * s, '#a85a2e', 0, None)
    line([(x - 75 * s, top + 30 * s), (x - 60 * s, y - 40 * s)], paper, int(8 * s) + 1)
    return tip

def table():
    rect(-200, 700, 740, 1160, '#c98a5a', 0)
    line([(-200, 740), (740, 740)], '#a86a3a', 6)

def room():
    rect(-200, -200, 740, 1160, '#ffe3b5', 0, None)
    table()

def finger(x, y, s=1):
    rect(x - 22 * s, y - 10 * s, x + 22 * s, y + 160 * s, SKIN, 20)
    oval(x, y + 10 * s, 14 * s, 10 * s, '#ffd9c9', ink, 3)

def hook(n):
    room()
    actor(140, 420, .7, n, 'shock', [(-150, 220), (150, 300)], gaze=(16, -6))
    cup(380, 700, 1.0, n, hgt(n))

def putin(n):
    room()
    d = 260 * (1 - ease(clamp((n - 2.5) / 1.0)))
    tip = cup(300, 800, 1.1, n, d)
    oval(tip[0] + 10, tip[1] + 20, 46, 40, SKIN)
    k = pop((n - 2.9) / .25)
    if k > 0: label(270, 875, 'SODA TIME', 74 * k + 1, red)

def rises(n):
    room()
    tip = cup(300, 800, 1.1, n, hgt(n))
    for i in range(3):
        line([(470 + i * 20, 360 - 30 * ((n * 2 + i * .3) % 1)), (470 + i * 20, 320 - 30 * ((n * 2 + i * .3) % 1))], ink, 6)
    k = pop((n - 4.05) / .25)
    if k > 0: label(270, 875, 'IT RISES', 86 * k + 1, red)

def push(n):
    room()
    tip = cup(300, 800, 1.1, n, hgt(n))
    finger(tip[0], tip[1] - 160 + 10, 1.0)
    k = pop((n - 5.05) / .25)
    if k > 0: label(270, 875, 'PUSH IT DOWN', 74 * k + 1, sea)

def again(n):
    room()
    actor(140, 420, .7, n, 'worry', [(-150, 220), (150, 300)], gaze=(16, 6))
    cup(380, 700, 1.0, n, hgt(n))
    k = pop((n - 6.25) / .25)
    if k > 0: label(270, 870, 'AGAIN?!', 100 * k + 1, red)

def hold(n):
    room()
    tip = cup(300, 800, 1.1, n, hgt(n))
    finger(tip[0], tip[1] - 160 + 10, 1.0)
    k = pop((n - 7.75) / .25)
    if k > 0: label(270, 860, 'ONE FINGER', 80 * k + 1, sea)

def drink(n):
    room()
    actor(210, 430, .8, n, 'squint', [(-160, 250), (150, 300)], gaze=(16, 0))
    cup(390, 780, 1.0, n, 0, ang=-.52)
    k = pop((n - 9.35) / .25)
    if k > 0: label(270, 875, 'SIP...', 80 * k + 1, sea)

def spin(n):
    room()
    u = ease(clamp((n - SPIN) / .9))
    hit = n > SPIN + .9
    actor(210, 430, .8, n, 'squint' if hit else 'shock', [(-160, 250), (150, 300)], gaze=(16, 0))
    cup(390, 780, 1.0, n, 0, ang=-.52 - u * 6.1)
    if hit:
        burst(175, 430, (n - SPIN - .9) * 2.5, red)
        k = pop((n - SPIN - .95) / .25)
        if k > 0: label(270, 875, 'OW!', 130 * k + 1, red)

def ow(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 480, 1.3, n, 'angry', gaze=(0, 0))
    oval(270 - 45 * 1.3, 480 + 6 * 1.3, 40, 40, '#ff6a6a')
    line([(270 - 45 * 1.3 - 24, 488), (270 - 45 * 1.3 + 24, 488)], ink, 8)
    straw(420, 820, -.9 + .1 * sin(n * 8), 300, 1)
    k = pop((n - 11.5) / .25)
    if k > 0: label(270, 210, 'RIGHT IN THE EYE', 66 * k + 1, red)

def normal(n):
    room()
    u = ease(clamp((n - NORMAL) / .6))
    actor(200, 430, .8, n, 'flat', [(-160, 250), (210 - 30 * u, 300 - 60 * u)], gaze=(16, 0))
    tr()
    straw(60, 790, 1.55, 300, .9)
    cup(390 - 30 * u, 760 - 140 * u, .6, n, 0, with_straw=False)
    k = pop((n - 13.0) / .25)
    if k > 0: label(270, 860, 'NORMAL PERSON', 72 * k + 1, red)
    k = pop((n - 13.5) / .25)
    if k > 0: label(270, 210, 'NO STRAW', 74 * k + 1, ink if False else '#4f8cff')

def hud(n):
    hudbadge(115, 62, 'STRAW UP', f'{int(hgt(n) / 10)} CM', 1, red, 90)
    hudbadge(425, 62, 'TRIES', f'{tries(n)}', 1, gold, 90)
    if n < 2.5:
        title(n, ['WHAT IF YOUR STRAW', 'KEPT FLOATING UP?'], .05, y=178, sizes=[40, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.25, hook, (1.15, 320, 470)),
    (2.45, putin, (1, 270, 480)),
    (3.95, rises, (1, 270, 480)),
    (4.9, push, (1, 270, 480)),
    (6.1, again, (1.0, 270, 480)),
    (7.55, hold, (1, 270, 480)),
    (8.4, hold, (1.15, 300, 500)),
    (9.2, drink, (1.0, 270, 480)),
    (10.3, spin, (1.0, 270, 480)),
    (11.4, ow, (1, 270, 480)),
    (12.65, normal, (1, 270, 480)),
    (13.9, normal, (1.12, 270, 500)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.0, 3.6, 4.3, 5.0, 5.6, 6.2, 6.9, 7.5, 8.2, 8.9, 9.6, 10.3, 11.0, 11.8, 12.4, 13.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=11.3, test='test' in sys.argv, sheet_times=times, hud=hud)
