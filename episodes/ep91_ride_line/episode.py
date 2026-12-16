"""Ep91: What if you waited in line for the best ride at the park?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Waited in Line for the Best Ride'
SKIN = ROLES[0][0]
CLOSE = 14.1
REOPEN = 16.9
RIDE = 18.0

def waited(n):
    if n < RIDE: return int(n * 5.5)
    return int(RIDE * 5.5)

def ahead(n):
    if n < 6.4: return 240
    if n < 12.6: return max(1, 240 - int((n - 6.4) * 39))
    return 0

def park(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    curve((-200, 420), (60, 120), (300, 420), '#d4537e', 10)
    curve((300, 420), (480, 160), (740, 420), '#d4537e', 10)
    for x in (-100, 60, 220, 380, 540): line([(x, 420), (x, 760)], '#a04a6a', 6)
    rect(-200, 760, 740, 1160, '#c9b79a', 0)

def car(x, y, s, n, kid=False):
    rect(x - 80 * s, y - 30 * s, x + 80 * s, y + 30 * s, red, 14)
    if kid: head(x, y - 70 * s, .6 * s, n, 'shock', gaze=(0, 0))
    for d in (-1, 1): dot(x + d * 50 * s, y + 34 * s, 14 * s, ink)

def queue(n, kidx=270, kidm='flat', step=0.0):
    park(n)
    cx = (n * 400) % 1200 - 300
    car(cx, 140 + 60 * sin(cx / 120), .7, n)
    for i, (x, r) in enumerate([(60, 2), (480, 1)]):
        actor(x, 500, .6, n + i, 'flat', [(-110, 240), (110, 240)], role=r)
    line([(-200, 700), (740, 700)], '#e04444', 8)
    actor(kidx + step, 490, .65, n, kidm, [(-120, 240), (120, 240)], gaze=(16, 0))

def hook(n): queue(n, 270, 'worry')

def kidface(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 540, 1.35, n, 'grin', gaze=(16, -10))

def loop(n):
    park(n)
    a = n * 4
    car(270 + 150 * cos(a), 500 + 150 * sin(a), 1.2, n)
    for i in range(3): line([(80, 300 + i * 40), (40, 300 + i * 40)], paper, 6)

def sign(n):
    park(n)
    rect(260, 480, 280, 760, '#8a5a3a', 0)
    rect(110, 260, 430, 500, paper, 20)
    txt(270, 310, 'WAIT TIME', 40, ink, 'impact')
    k = pop((n - 3.9) / .25)
    if k > 0: label(270, 410, '90 MIN', 90 * k + 1, red)

def wait1(n):
    queue(n, 270, 'flat')
    k = pop((n - 5.1) / .25)
    if k > 0: label(270, 880, 'WAIT', 120 * k + 1, red)

def step(n):
    u = ease(clamp((n - 6.4) / .4))
    queue(n, 270, 'smile', 40 * u)
    k = pop((n - 6.5) / .25)
    if k > 0: label(270, 880, 'ONE STEP', 110 * k + 1, sea)

def feetstep(n):
    rect(-200, -200, 740, 1160, '#c9b79a', 0, None)
    for d in (-1, 1):
        x = 270 + d * 90 + 30 * ease(clamp((n - 6.4) / .4))
        rect(x - 70, 560, x + 70, 640, paper, 30)
    label(270, 300, '1 INCH', 110, red)

def bored(n):
    rect(-200, -200, 740, 1160, '#c9c9d9', 0, None)
    head(270, 480, 1.35, n, 'squint', gaze=(0, 0))
    k = pop((n - 7.85) / .25)
    if k > 0: label(270, 860, 'WAIT MORE', 100 * k + 1, ink if False else '#4f8cff')

def rain(n):
    queue(n, 310, 'sad')
    rect(-200, -200, 740, 1160, None, 0, None)
    for i in range(30):
        x = (i * 73) % 760 - 100
        y = (i * 131 + n * 900) % 1100 - 100
        line([(x, y), (x - 10, y + 40)], '#4f8cff', 5)
    k = pop((n - 9.1) / .25)
    if k > 0: label(270, 880, 'RAIN', 130 * k + 1, '#4f8cff')

def feet(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    for d in (-1, 1):
        x = 270 + d * 100
        rect(x - 80, 520, x + 80, 620, paper, 30)
        r = 40 + 20 * abs(sin(n * 8))
        for i in range(3): curve((x - r, 470 - i * 30), (x, 450 - r * .3 - i * 30), (x + r, 470 - i * 30), red, 5)
    k = pop((n - 10.4) / .25)
    if k > 0: label(270, 860, 'FEET HURT', 100 * k + 1, red)

def gate(n, m='grin', closed=0.0, openlab=False):
    park(n)
    rect(380, 300, 400, 760, ink, 0)
    rect(500, 300, 520, 760, ink, 0)
    actor(200, 480, .7, n, m, [(-120, 240), (120, 240)], gaze=(16, 0))
    if closed > 0:
        sw = 10 * sin(n * 6)
        rect(300, 380 + sw, 530, 540 + sw, red, 14)
        txt(415, 430 + sw, 'CLOSED', 46, paper, 'impact')
        txt(415, 490 + sw, 'FOR BREAK', 30, paper, 'impact')

def next_(n):
    gate(n)
    k = pop((n - 11.7) / .25)
    if k > 0: label(270, 850, "YOU'RE NEXT", 84 * k + 1, sea)

def closed(n):
    gate(n, 'shock', 1)
    k = pop((n - CLOSE) / .25)
    if k > 0: label(270, 880, 'NOOO', 130 * k + 1, red)

def facec(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    head(270, 480, 1.35, n, 'sad', gaze=(0, 10))
    label(270, 860, 'A BREAK?!', 100, red)

def later(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    clockface(270, 470, 3.0, 0, int((n - 15.8) * 30) % 60, n)
    k = pop((n - 15.9) / .25)
    if k > 0: label(270, 860, '10 MIN LATER', 86 * k + 1, gold)

def reopen(n):
    gate(n, 'grin')
    k = pop((n - REOPEN) / .25)
    if k > 0:
        burst(460, 460, (n - REOPEN) * 2, gold)
        label(270, 880, 'OPEN!', 120 * k + 1, sea)

def ride(n):
    park(n)
    a = (n - RIDE) * 3
    car(270 + 180 * cos(a), 430 + 180 * sin(a), 1.6, n, True)
    t = max(0, 30 - int((n - RIDE) * 20))
    label(270, 880, f'0:{t:02d}', 120, red)

def thatsit(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    for i in range(5): line([(180 + i * 40, 330), (170 + i * 45, 260)], ROLES[0][1], 14)
    label(270, 860, "THAT'S IT?", 100, red)

def hud(n):
    w = waited(n)
    hudbadge(115, 62, 'WAITED', f'{w} MIN', 1, red, 90)
    hudbadge(425, 62, 'AHEAD', f'{ahead(n)}', 1, gold, 90)
    if n < 3.3:
        title(n, ['WHAT IF YOU WAITED IN LINE', 'FOR THE BEST RIDE?'], .05, y=178, sizes=[32, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, kidface, (1, 270, 480)),
    (2.4, loop, (1, 270, 480)),
    (3.3, sign, (1, 270, 480)),
    (5.0, wait1, (1.1, 270, 520)),
    (5.9, step, (1, 270, 480)),
    (6.8, feetstep, (1, 270, 480)),
    (7.7, bored, (1, 270, 480)),
    (8.9, rain, (1, 270, 480)),
    (10.25, feet, (1, 270, 480)),
    (11.5, next_, (1, 270, 480)),
    (12.6, next_, (1.15, 260, 520)),
    (13.6, closed, (1, 270, 480)),
    (15.0, facec, (1, 270, 480)),
    (15.8, later, (1, 270, 480)),
    (16.8, reopen, (1, 270, 480)),
    (17.95, ride, (1, 270, 480)),
    (19.4, thatsit, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.3, 3.2, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.6, 17.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=CLOSE, test='test' in sys.argv, sheet_times=times, hud=hud)
