"""Ep85: What if your hand got stuck in a chip can?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Hand Got Stuck in a Chip Can'
SKIN = ROLES[0][0]
TIP = 14.3
FALL = 15.2

def stuck(n):
    return int(n * 37)

def chips(n):
    return 1 if n < FALL + .3 else 0

def can(x, y, s, ang=0.0):
    """can centred on the hand at x,y; opening at the hand, body going away along ang (0 = up)"""
    ux, uy = sin(ang), -cos(ang)
    px, py = -uy, ux
    L, R = 230 * s, 62 * s
    b0 = (x - ux * 30 * s, y - uy * 30 * s)
    b1 = (b0[0] + ux * L, b0[1] + uy * L)
    poly([(b0[0] + px * R, b0[1] + py * R), (b1[0] + px * R, b1[1] + py * R), (b1[0] - px * R, b1[1] - py * R), (b0[0] - px * R, b0[1] - py * R)], red)
    m = (b0[0] + ux * L * .5, b0[1] + uy * L * .5)
    line([(m[0] + px * R * .9, m[1] + py * R * .9), (m[0] - px * R * .9, m[1] - py * R * .9)], gold, int(26 * s) + 1)
    line([(b1[0] + px * R, b1[1] + py * R), (b1[0] - px * R, b1[1] - py * R)], '#8a8a9a', int(16 * s) + 1)
    line([(b0[0] + px * R, b0[1] + py * R), (b0[0] - px * R, b0[1] - py * R)], '#c9c9d9', int(10 * s) + 1)

def chip(x, y, s=1, rot=0):
    oval(x, y, 34 * s, 22 * s, '#ffc94a')
    curve((x - 20 * s, y + 4 * s * cos(rot)), (x, y - 8 * s), (x + 20 * s, y + 4 * s), '#e0a030', 4)

def kitchen():
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    rect(-200, 760, 740, 1160, '#e8c39a', 0)
    for i in range(-200, 760, 80): line([(i, 760), (i - 40, 1160)], '#d3ab80', 4)

def kidcan(x, y, s, n, m, hand=(150, -40), ang=0.0, other=None, role=0):
    actor(x, y, s, n, m, [other or (-130, 250), hand], gaze=(16, -10), role=role)
    can(x + hand[0] * s, y + hand[1] * s, s * 1.0, ang)

def hook(n):
    kitchen()
    j = 30 * sin(n * 14)
    kidcan(230, 460, .8, n, 'shock', (160 + j * .3, -60 + j), .3)

def cutaway(n, depth, t0=None, lab=None, col=red):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    rect(150, 220, 390, 860, red, 20)
    rect(170, 240, 370, 840, '#5a1e22', 14, None)
    line([(150, 230), (390, 230)], '#c9c9d9', 14)
    chip(270, 800, 1.6)
    y = 120 + depth
    rect(230, -200, 310, y, SKIN, 30)
    oval(270, y, 50, 46, SKIN)
    if lab:
        k = pop((n - t0) / .25)
        if k > 0: label(270, 900, lab, 70 * k + 1, col)

def last(n): cutaway(n, 0, 2.6, '1 CHIP LEFT')
def reach(n): cutaway(n, 420 * ease(clamp((n - 3.6) / .8)))
def inside(n): cutaway(n, 420 + 200 * ease(clamp((n - 4.4) / .8)), 4.6, 'HAND GOES IN', sea)

def stuckshot(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    j = 8 * sin(n * 30)
    rect(230, -200, 310, 400 + j, SKIN, 30)
    can(270, 400 + j, 1.6, pi)
    k = pop((n - 5.85) / .25)
    if k > 0: label(270, 860, 'STUCK', 130 * k + 1, red)

def pull(n):
    kitchen()
    j = 10 * sin(n * 25)
    kidcan(200, 460, .8, n, 'angry', (230 + j, 120), pi / 2, other=(330 + j, 140))
    k = pop((n - 7.2) / .25)
    if k > 0: label(270, 870, 'PULL', 130 * k + 1, red)

def comes(n):
    kitchen()
    u = ease(clamp((n - 8.3) / .4))
    kidcan(230, 460, .8, n, 'shock', (200 - 30 * u, 220 - 280 * u), pi / 2 * (1 - u) + .3 * u)
    k = pop((n - 8.5) / .25)
    if k > 0: label(270, 870, 'IT COMES WITH YOU', 60 * k + 1, red)

def faceclose(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    head(220, 520, 1.2, n, 'worry', gaze=(16, -10))
    can(420, 400, 1.0, .25)

def shake(n):
    kitchen()
    j = 50 * sin(n * 30)
    kidcan(220, 460, .8, n, 'angry', (170 + j * .5, -60 + j), .3 + j / 200)
    for i in range(3): curve((440 + i * 20, 200), (470 + i * 20, 260), (440 + i * 20, 320), ink, 6)
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 870, 'SHAKE IT', 110 * k + 1, sea)

def walk(n):
    kitchen()
    x = 120 + (n - 11.1) * 110
    kidcan(x, 460 - 8 * abs(sin(n * 8)), .75, n, 'flat', (170, 40 + 20 * sin(n * 8)), .9)
    k = pop((n - 11.4) / .25)
    if k > 0: label(270, 840, 'CAN HAND', 90 * k + 1, red)

def mom(n):
    kitchen()
    u = ease(clamp((n - TIP) / .5))
    actor(390, 420, .8, n, 'flat', [(-150, 260), (-200, 200)], role=5, gaze=(-16, 6))
    kidcan(150, 470, .7, n, 'worry', (170, 200 + 60 * u), pi / 2 + u * pi / 2)
    k = pop((n - 13.8) / .25)
    if k > 0: label(270, 870, 'MOM TIPS IT', 90 * k + 1, sea)

def falls(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    rect(230, -200, 310, 300, SKIN, 30)
    can(270, 300, 1.4, pi)
    u = clamp((n - FALL) / .6)
    chip(270, 640 + 200 * u * u, 1.6, n * 3)
    k = pop((n - FALL - .3) / .25)
    if k > 0: label(270, 220, 'THE CHIP FALLS OUT', 58 * k + 1, red)

def deadpan(n):
    kitchen()
    actor(270, 420, .9, n, 'flat', [(-130, 260), (130, 260)])
    chip(270, 820, 1.2)
    label(270, 230, 'OH.', 120, red)

def hud(n):
    s = stuck(n)
    hudbadge(115, 62, 'TIME STUCK', f'{s // 60}:{s % 60:02d}', 1, red, 90)
    hudbadge(425, 62, 'CHIPS LEFT', f'{chips(n)}', 1, gold, 90)
    if n < 2.5:
        title(n, ['WHAT IF YOUR HAND GOT', 'STUCK IN A CHIP CAN?'], .05, y=178, sizes=[38, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.2, hook, (1.2, 300, 420)),
    (2.4, last, (1, 270, 480)),
    (3.5, reach, (1, 270, 480)),
    (4.4, inside, (1, 270, 480)),
    (5.7, stuckshot, (1, 270, 480)),
    (7.0, pull, (1, 270, 480)),
    (8.1, comes, (1, 270, 480)),
    (9.0, faceclose, (1, 270, 480)),
    (9.7, shake, (1, 270, 480)),
    (11.1, walk, (1, 270, 480)),
    (12.3, walk, (1.15, 290, 500)),
    (13.55, mom, (1, 270, 480)),
    (15.0, falls, (1, 270, 480)),
    (16.2, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.1, 2.0, 2.6, 3.3, 3.9, 4.5, 5.2, 5.9, 6.6, 7.3, 8.0, 8.7, 9.4, 10.1, 10.8, 11.6, 12.3, 13.2, 14.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=FALL, test='test' in sys.argv, sheet_times=times, hud=hud)
