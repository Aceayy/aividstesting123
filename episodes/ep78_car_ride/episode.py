"""Ep78: What if you had to stay awake on a long car ride?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *
import kit as KM

TITLE = 'What If You Had to Stay Awake on a Long Car Ride'
DROP1 = 7.8
SNAP1 = 8.95
FAST = 10.15
HOME = 12.0

def miles(n):
    return int(n * 11) if n < HOME else int(HOME * 11)

def drops(n):
    if n < DROP1: return 0
    if n < FAST: return 1
    return min(40, 1 + int((n - FAST) * 22))

def kid(x, y, s, n, m, drop=0, lean=0, hands=None):
    orig = KM.head
    def hd(hx, hy, hs, *a, **k):
        tr()
        line([(x + 85 * s, y + 110 * s), (x - 70 * s, y + 275 * s)], '#3a3a4a', max(2, int(26 * s)))
        orig(hx + lean, hy + drop, hs, *a, **k)
    KM.head = hd
    actor(x, y, s, n, m, hands or [(-110, 250), (110, 250)])
    KM.head = orig

def window(n, night=False):
    rect(-200, -200, 740, 1160, '#3d3a52' if not night else '#141228', 0, None)
    rect(-40, 120, 580, 520, '#1d1b2e' if night else sky, 40)
    if not night:
        for i in range(6):
            x = (i * 170 - n * 260) % 1020 - 140
            rect(x - 8, 380, x + 8, 470, '#8a5a3a', 0, None)
            oval(x, 360, 50, 55, grass)
        rect(-40, 460, 580, 520, '#9a9a9a', 0, None)
    else:
        dot(440, 210, 40, paper)
        for i in range(8): dot(40 + i * 66, 170 + (i * 37) % 90, 4, gold)
    rect(-40, 120, 580, 520, None, 40)

def seat(n):
    rect(60, 380, 480, 980, '#5a5a78', 60)
    rect(-200, 790, 740, 1160, '#2a2840', 0)

def car(n, m='flat', drop=0, lean=0, night=False):
    window(n, night)
    seat(n)
    kid(270, 470, .95, n, m, drop, lean)

def hook(n):
    d = 55 * max(0, sin(n * 3.2))
    car(n, 'squint' if d > 25 else 'worry', drop=d, lean=d * .5)

def promise(n):
    car(n, 'grin')
    k = pop((n - 3.2) / .25)
    if k > 0: bubble(270, 240, "I'LL STAY UP!", k, True, 40, 300)

def promise2(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.4, n, 'shock', gaze=(0, 0))
    k = pop((n - 4.3) / .25)
    if k > 0: label(270, 860, 'WIDE AWAKE', 84 * k + 1, red)

def tenmin(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    clockface(270, 470, 3.2, 0, int((n - 4.95) * 9) % 60, n)
    k = pop((n - 5.05) / .25)
    if k > 0: label(270, 860, '10 MINUTES IN', 76 * k + 1, red)

def heavy(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    s = 1.35
    head(270, 480, s, n, 'worry', gaze=(0, 4))
    u = clamp((n - 6.1) / 1.3)
    lid = (-34 + 60 * u * (0.85 + .15 * sin(n * 9))) * s
    for d in (-1, 1):
        a = 270 + d * 45 * s
        rect(a - 36 * s, 480 - 40 * s, a + 36 * s, 480 + lid, ROLES[0][0], 8, None)
        line([(a - 34 * s, 480 + lid), (a + 34 * s, 480 + lid)], ink, 7)
    k = pop((n - 6.3) / .25)
    if k > 0: label(270, 860, 'SO HEAVY', 90 * k + 1, paper)

def drop(n):
    u = ease(clamp((n - DROP1) / .5))
    car(n, 'sleep', drop=70 * u, lean=30 * u)
    k = pop((n - 8.0) / .25)
    if k > 0: label(270, 840, 'HEAD DROP', 84 * k + 1, gold)

def snap(n):
    u = clamp((n - SNAP1) / .2)
    car(n, 'shock', drop=70 * (1 - u) - 18 * pop((n - SNAP1) / .3), lean=30 * (1 - u))
    if n > SNAP1: burst(270, 470, (n - SNAP1) * 2, gold)
    k = pop((n - SNAP1 - .1) / .25)
    if k > 0: label(270, 830, 'SNAP!', 110 * k + 1, red)

def fast(n):
    d = 70 * max(0, sin((n - FAST) * 16))
    car(n, 'sleep' if d > 35 else 'shock', drop=d, lean=d * .4)
    k = pop((n - FAST) / .25)
    if k > 0: label(270, 830, f'x{drops(n)}', 120 * k + 1, gold)

def home(n):
    window(n, True)
    rect(200, 300, 470, 470, '#c46a4a', 0)
    poly([(180, 305), (335, 210), (490, 305)], '#7a3a3a')
    rect(250, 370, 330, 470, gold, 6)
    rect(380, 340, 440, 400, gold, 6)
    rect(-40, 120, 580, 520, None, 40)
    seat(n)
    kid(270, 470, .95, n, 'sleep', drop=60, lean=30)
    for i in range(3):
        z = (n * 1.2 + i * .33) % 1
        label(390 + 40 * z + i * 10, 400 - 120 * z, 'Z', int(40 + 30 * z), paper)
    k = pop((n - 12.2) / .25)
    if k > 0: label(270, 830, 'DRIVEWAY', 96 * k + 1, gold)

def later(n):
    rect(-200, -200, 740, 1160, '#141228', 0, None)
    head(270, 480, 1.3, n, 'sleep', gaze=(0, 0))
    oval(330, 590 + 10 * sin(n * 3), 10, 22, '#70e7ff')
    for i in range(3):
        z = (n * 1.2 + i * .33) % 1
        label(400 + 40 * z, 330 - 120 * z, 'Z', int(40 + 30 * z), paper)
    k = pop((n - 13.85) / .25)
    if k > 0: label(270, 860, '3 HOURS LATER', 78 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'MILES', f'{miles(n)}', 1, sea, 90)
    hudbadge(425, 62, 'HEAD DROPS', f'{drops(n)}', 1, red, 90)
    if n < 3.0:
        title(n, ['WHAT IF YOU HAD TO STAY', 'AWAKE ON A CAR RIDE?'], .05, y=178, sizes=[34, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 470)),
    (1.3, hook, (1.15, 270, 440)),
    (2.4, hook, (1.3, 270, 430)),
    (3.0, promise, (1.0, 270, 480)),
    (4.2, promise2, (1, 270, 480)),
    (4.95, tenmin, (1, 270, 480)),
    (6.1, heavy, (1, 270, 480)),
    (7.0, heavy, (1.1, 270, 500)),
    (7.75, drop, (1.0, 270, 480)),
    (8.9, snap, (1.1, 270, 470)),
    (10.1, fast, (1.0, 270, 480)),
    (11.0, fast, (1.15, 270, 520)),
    (11.95, home, (1.0, 270, 480)),
    (12.9, home, (1.12, 290, 500)),
    (13.75, later, (1, 270, 480)),
    (14.8, later, (1.12, 270, 500)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.0, 3.6, 4.3, 5.0, 5.6, 6.2, 6.9, 7.5, 8.2, 8.9, 9.6, 10.3, 11.0, 11.8, 12.6, 13.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=8.95, test='test' in sys.argv, sheet_times=times, hud=hud)
