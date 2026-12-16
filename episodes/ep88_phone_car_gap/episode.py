"""Ep88: What if you dropped your phone between the car seat and the console?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Dropped Your Phone in the Car Seat Gap'
SKIN = ROLES[0][0]
GRAB = 15.0

def depth(n):
    pts = [(0, 0), (2.6, 12), (4.0, 14), (5.5, 30), (8.9, 30), (9.6, 50), (GRAB, 50), (GRAB + .6, 0), (99, 0)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if n < b: return va + (vb - va) * (n - a) / (b - a)

def found(n):
    return sum(n > t for t in (10.6, 12.5, 13.5, GRAB + .3))

def gap(n, fingers=0.0, item=None):
    rect(-200, -200, 740, 1160, '#2a2840', 0, None)
    rect(-200, 300, 215, 1160, '#4a4a60', 30)
    rect(325, 300, 740, 1160, '#6a6a80', 20)
    rect(215, 300, 325, 1160, '#141220', 0, None)
    for i in range(4): line([(-200, 420 + i * 120), (215, 420 + i * 120)], '#3a3a50', 6)
    rect(-200, 260, 215, 320, '#5a5a74', 30)
    rect(325, 260, 740, 320, '#7a7a90', 20)
    py = 320 + depth(n) * 9
    if (depth(n) > 0.5 or n < 1) and n < GRAB:
        rect(228, py, 312, py + 170, ink, 12)
        rect(236, py + 12, 304, py + 158, '#4f8cff', 6, None)
    if fingers > 0:
        fy = 100 + fingers
        for dx in (-17, 17):
            rect(270 + dx - 14, -200, 270 + dx + 14, fy, SKIN, 14)
        oval(270, 150, 70, 55, SKIN)
        if item: item(270, fy + 10)

def hook(n):
    gap(n)
    k = pop((n - .2) / .25)
    for i in range(3):
        line([(230 - i * 18, 240 - i * 16), (210 - i * 18, 220 - i * 16)], paper, 5)

def carface(n):
    rect(-200, -200, 740, 1160, '#3d3a52', 0, None)
    rect(-40, 120, 580, 420, sky, 40)
    head(270, 560, 1.3, n, 'shock', gaze=(0, 14))

def slides(n):
    gap(n)
    k = pop((n - 4.2) / .25)
    if k > 0: label(270, 180, 'INTO THE GAP', 80 * k + 1, red)

def reach(n):
    rect(-200, -200, 740, 1160, '#3d3a52', 0, None)
    rect(-200, 500, 300, 1160, '#4a4a60', 30)
    rect(330, 560, 740, 1160, '#6a6a80', 20)
    actor(170, 330, .7, n, 'angry', [(-130, 250), (170 + 10 * sin(n * 10), 340)], gaze=(16, 14))
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 880, 'REACH IN', 100 * k + 1, sea)

def fingers(n): 
    gap(n, 200 + 30 * sin(n * 6))
    k = pop((n - 6.7) / .25)
    if k > 0: label(270, 880, 'TWO FINGERS FIT', 70 * k + 1, sea)

def touch(n):
    gap(n, 200 + depth(n) * 9)
    k = pop((n - 8.0) / .25)
    if k > 0: label(270, 880, 'TOUCH IT', 100 * k + 1, sea)

def further(n):
    gap(n, 330)
    k = pop((n - 9.2) / .25)
    if k > 0: label(270, 880, 'DEEPER', 120 * k + 1, red)

def fry(x, y):
    rect(x - 16, y, x + 16, y + 150, '#d9b44a', 6)
    for i in range(5): dot(x - 14 + (i % 2) * 28, y + 20 + i * 26, 7, '#8a8a6a')

def coin(x, y):
    oval(x, y + 50, 50, 50, gold); oval(x, y + 50, 36, 36, '#ffdf8a', ink, 4)

def pen(x, y):
    rect(x - 18, y, x + 18, y + 230, '#4f8cff', 8)
    poly([(x - 18, y + 230), (x + 18, y + 230), (x, y + 270)], paper)

def pull(n, item, t0, lab):
    u = ease(clamp((n - t0) / .4))
    gap(n, 420 - 220 * u, item)
    k = pop((n - t0 - .2) / .25)
    if k > 0: label(270, 880, lab, (56 if len(lab) > 12 else 90) * k + 1, gold)

def fryshot(n): pull(n, fry, 10.5, 'FRY FROM LAST YEAR')

def gross(n):
    rect(-200, -200, 740, 1160, '#c9e6a0', 0, None)
    head(220, 520, 1.2, n, 'worry', gaze=(16, -6))
    fry(430, 300)
    label(270, 880, 'EW', 130, '#5a8a2a')

def coinshot(n): pull(n, coin, 12.4, 'A COIN')
def penshot(n): pull(n, pen, 13.4, 'A LOST PEN')

def grab(n):
    def ph(x, y):
        rect(x - 42, y, x + 42, y + 170, ink, 12); rect(x - 34, y + 12, x + 34, y + 158, '#4f8cff', 6, None)
    gap(n, 420 - 260 * ease(clamp((n - GRAB) / .5)), ph if n > GRAB else None)
    if n > GRAB + .5: burst(270, 330, (n - GRAB) * 2, gold)
    k = pop((n - GRAB - .3) / .25)
    if k > 0: label(270, 800, 'GOT IT!', 110 * k + 1, sea)

def vphone(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    j = 6 * sin(n * 50)
    phone(270 + j, 470, 1.4)
    txt(270 + j, 420, 'VIBRATE', 40, ink)
    txt(270 + j, 480, 'ON', 56, red)
    for d in (-1, 1):
        for i in range(2): curve((270 + d * (150 + i * 30), 380), (270 + d * (170 + i * 30), 470), (270 + d * (150 + i * 30), 560), ink, 6)
    k = pop((n - 16.6) / .25)
    if k > 0: label(270, 870, 'THE WHOLE TIME', 78 * k + 1, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#3d3a52', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    label(270, 870, 'BZZZ', 120, gold)

def hud(n):
    hudbadge(115, 62, 'DEPTH', f'{int(depth(n))} CM', 1, red, 90)
    hudbadge(425, 62, 'FOUND', f'{found(n)}', 1, gold, 90)
    if n < 4.0:
        title(n, ['WHAT IF YOUR PHONE FELL', 'IN THE CAR SEAT GAP?'], .05, y=178, sizes=[36, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.3, 270, 500)),
    (2.6, carface, (1, 270, 480)),
    (4.0, slides, (1, 270, 480)),
    (5.5, reach, (1, 270, 480)),
    (6.55, fingers, (1, 270, 480)),
    (7.85, touch, (1.1, 270, 500)),
    (8.85, further, (1, 270, 480)),
    (10.4, fryshot, (1, 270, 480)),
    (11.5, gross, (1, 270, 480)),
    (12.3, coinshot, (1, 270, 480)),
    (13.25, penshot, (1, 270, 480)),
    (14.6, grab, (1, 270, 480)),
    (15.8, grab, (1.15, 270, 480)),
    (16.45, vphone, (1, 270, 480)),
    (17.8, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.3, 3.4, 4.0, 4.7, 5.4, 6.1, 6.8, 7.5, 8.2, 9.0, 9.7, 10.4, 11.1, 11.8, 12.6, 13.4, 14.3, 15.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=GRAB, test='test' in sys.argv, sheet_times=times, hud=hud)
