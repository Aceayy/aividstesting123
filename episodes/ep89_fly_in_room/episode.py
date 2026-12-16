"""Ep89: What if a fly got into your room?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If a Fly Got Into Your Room'
SKIN = ROLES[0][0]
SWING1 = 6.6
SWING2 = 9.7
CRASH = 10.5

def swings(n):
    return sum(n > t for t in (SWING1, SWING2))

def buzz(n):
    return 60 + int(25 * abs(sin(n * 3.3)))

def fly(x, y, s, n):
    for d in (-1, 1):
        a = .5 + .4 * sin(n * 80)
        oval(x + d * 16 * s, y - 14 * s - 6 * s * a, 16 * s, 10 * s, '#e8fbff')
    oval(x, y, 18 * s, 14 * s, ink)
    dot(x + 14 * s, y - 2 * s, 6 * s, red)

def buzzlines(x, y, n, s=1):
    for i in range(3):
        a = n * 9 + i * 2.1
        line([(x + 40 * s * cos(a), y + 40 * s * sin(a)), (x + 60 * s * cos(a), y + 60 * s * sin(a))], ink, 4)

def shoe(x, y, s, ang=0.0):
    tr(x, y, s)
    poly([(-70, -20), (40, -30), (80, 10), (80, 30), (-70, 30)], '#4f8cff')
    rect(-75, 22, 85, 40, paper, 8)
    tr()

def lamp(x, y, s, tip=0.0):
    a = tip * pi / 2
    def rot(px, py): return (x + px * cos(a) - py * sin(a), y + px * sin(a) + py * cos(a))
    rect(x - 60 * s, y - 10 * s, x + 60 * s, y + 10 * s, ink, 6) if tip == 0 else None
    line([rot(0, 0), rot(0, -200 * s)], ink, int(12 * s) + 1)
    poly([rot(-90 * s, -180 * s), rot(90 * s, -180 * s), rot(50 * s, -300 * s), rot(-50 * s, -300 * s)], gold)
    return rot(0, -260 * s)

def hook(n):
    bedroom(n)
    fx, fy = 270 + 210 * cos(n * 4), 500 + 220 * sin(n * 4) * .9
    head(270, 520, 1.2, n, 'angry', gaze=(int(14 * cos(n * 4)), int(10 * sin(n * 6))))
    fly(fx, fy, 1.4, n)
    buzzlines(fx, fy, n, 1.2)

def ear(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(200, 500, 1.4, n, 'shock', gaze=(16, 0))
    fx = max(390, 560 - (n - 2.3) * 300) + 20 * sin(n * 9)
    fly(fx, 520 + 30 * sin(n * 20), 2, n)
    buzzlines(fx, 520, n, 1.6)
    k = pop((n - 2.6) / .25)
    if k > 0: label(270, 860, 'BZZZZZ', 110 * k + 1, ink if False else '#4f8cff')

def grabshoe(n):
    bedroom(n)
    u = ease(clamp((n - 4.1) / .4))
    actor(230, 460, .8, n, 'angry', [(-130, 250), (150, 250 - 300 * u)], gaze=(16, -10))
    shoe(230 + 150 * .8, 460 + (250 - 300 * u) * .8 - 30, .9)
    k = pop((n - 4.4) / .25)
    if k > 0: label(270, 870, 'GRAB A SHOE', 84 * k + 1, sea)

def wall(n, swing_t=None):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#ffc173', 10)
    gone = swing_t is not None and n > swing_t - .1
    if not gone: fly(300, 460, 2.4, n)
    else:
        u = (n - swing_t) * 3
        fly(300 + 300 * u, 460 - 200 * u, 2.4, n)
    if swing_t is not None:
        u = ease(clamp((n - swing_t + .3) / .3))
        shoe(560 - 260 * u, 470, 2.0)
        if n > swing_t: burst(300, 470, (n - swing_t) * 2.5, red)
    k = pop((n - 5.3) / .25)
    if k > 0 and swing_t is None: label(270, 860, 'ON THE WALL', 84 * k + 1, red)

def wall1(n): wall(n)
def swing1(n): wall(n, SWING1)

def miss(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 480, 1.35, n, 'angry', gaze=(0, -10))
    k = pop((n - 7.55) / .25)
    if k > 0: label(270, 860, 'MISS', 130 * k + 1, red)

def lampshot(n):
    bedroom(n)
    tip = lamp(380, 760, 1.2)
    fly(tip[0], tip[1] - 20, 1.6, n)
    actor(130, 470, .6, n, 'angry', [(-130, 250), (150, -60)], gaze=(16, -6))
    shoe(130 + 90, 470 - 60 - 20, .7)
    k = pop((n - 8.3) / .25)
    if k > 0: label(270, 220, 'ON THE LAMP', 80 * k + 1, red)

def swing2(n):
    bedroom(n)
    u = ease(clamp((n - SWING2 + .3) / .3))
    tip = lamp(380, 760, 1.2, .25 * clamp((n - SWING2) / .4))
    actor(150, 470, .6, n, 'angry', [(-130, 250), (150 + 120 * u, -60 + 120 * u)], gaze=(16, -6))
    shoe(150 + (150 + 120 * u) * .6, 470 + (-60 + 120 * u) * .6 - 20, .7)
    if n > SWING2: burst(tip[0], tip[1], (n - SWING2) * 2.5, gold)
    k = pop((n - SWING2) / .25)
    if k > 0: label(270, 220, 'SWING', 110 * k + 1, red)

def crash(n):
    bedroom(n)
    u = ease(clamp((n - 10.4) / .4))
    lamp(320, 800, 1.3, u)
    if n > CRASH + .3:
        burst(520, 780, (n - CRASH) * 2, red)
    k = pop((n - CRASH) / .25)
    if k > 0: label(270, 220, 'CRASH', 120 * k + 1, red)

def nose(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    head(270, 460, 1.5, n, 'shock', gaze=(0, 14))
    fly(270, 460 + 50, 1.3, n)
    k = pop((n - 12.3) / .25)
    if k > 0: label(270, 830, 'ON YOUR NOSE', 80 * k + 1, gold)

def window(n, fly_out=False):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    rect(70, 140, 470, 660, '#af633c', 14)
    rect(90, 160, 450, 640, sky, 6)
    u = ease(clamp((n - 13.8) / .5))
    rect(90, 160, 270 - 180 * u, 640, '#c9ecff', 4)
    rect(270 + 180 * u, 160, 450, 640, '#c9ecff', 4)
    if fly_out:
        v = clamp((n - 14.8) / 1.0)
        fly(270 + 40 * sin(n * 10), 760 - 500 * v, 1.6 - .8 * v, n)
        k = pop((n - 15.2) / .25)
        if k > 0: label(270, 860, 'BYE', 130 * k + 1, sea)
    else:
        fly(380, 760, 1.6, n)
        k = pop((n - 13.8) / .25)
        if k > 0: label(270, 860, 'OPEN WINDOW', 84 * k + 1, sea)

def win1(n): window(n)
def win2(n): window(n, True)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(16, -10))
    label(270, 860, 'REALLY?', 110, red)

def hud(n):
    hudbadge(115, 62, 'BUZZ', f'{buzz(n)} DB', 1, '#4f8cff', 90)
    hudbadge(425, 62, 'SWINGS', f'{swings(n)}', 1, red, 90)
    if n < 2.3:
        title(n, ['WHAT IF A FLY GOT', 'INTO YOUR ROOM?'], .05, y=178, sizes=[44, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.2, hook, (1.15, 270, 500)),
    (2.3, ear, (1, 270, 480)),
    (3.95, grabshoe, (1, 270, 480)),
    (5.05, wall1, (1, 270, 480)),
    (6.3, swing1, (1, 270, 480)),
    (7.45, miss, (1, 270, 480)),
    (8.0, lampshot, (1, 270, 480)),
    (9.35, swing2, (1, 270, 480)),
    (10.4, crash, (1, 270, 480)),
    (11.6, nose, (1, 270, 480)),
    (12.9, nose, (1.15, 270, 470)),
    (13.6, win1, (1, 270, 480)),
    (14.7, win2, (1, 270, 480)),
    (15.9, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.1, 2.1, 2.8, 3.6, 4.4, 5.2, 5.9, 6.5, 7.2, 7.9, 8.5, 9.2, 9.8, 10.5, 11.2, 11.9, 12.6, 13.4, 14.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=CRASH, test='test' in sys.argv, sheet_times=times, hud=hud)
