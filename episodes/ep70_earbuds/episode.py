"""Ep70: What if your earbuds got tangled?  python episode.py [test]"""
import sys, random; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Earbuds Got Tangled'
SKIN = ROLES[0][0]
TWO = 11.75

def knot(x, y, r, n, seed=3, wob=1.0):
    rnd = random.Random(seed)
    pts = [(x + rnd.uniform(-r, r), y + rnd.uniform(-r, r)) for _ in range(9)]
    for i in range(len(pts) - 2):
        a, b, c = pts[i], pts[i + 1], pts[i + 2]
        b = (b[0] + 6 * wob * sin(n * 5 + i), b[1] + 6 * wob * cos(n * 4 + i))
        curve(a, b, c, ink, 22)
        curve(a, b, c, paper, 12)

def bud(x, y, s=1.0):
    oval(x, y, 26 * s, 30 * s, paper)
    dot(x, y - 6 * s, 10 * s, '#c9c9d9')

def notes(n, y=230):
    for i in range(3):
        label(110 + i * 160, y + 20 * sin(n * 4 + i), '♪', 50, gold)

def hook(n):
    rect(-200, -200, 740, 1160, '#c7f0e0', 0, None)
    actor(270, 470, .8, n, 'worry', [(-60, 160), (60, 160)], gaze=(0, 16))
    knot(270, 640, 70, n)

def pocket(n):
    rect(-200, -200, 740, 1160, '#48446a', 0, None)
    rect(60, 380, 480, 700, '#3a3550', 40)
    u = ease(clamp((n - 2.6) / 1.2))
    y = lerp(650, 380, u)
    oval(270, y - 40, 60, 50, SKIN)
    knot(270, y + 60, 60 * u + 5, n)
    k = pop((n - 2.8) / .25)
    if k > 0: label(270, 880, 'OUT OF YOUR POCKET', 56 * k + 1, paper)

def giant(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    knot(270, 480, 200, n, 5)
    bud(120, 700, 2); bud(430, 300, 2)
    k = pop((n - 4.4) / .25)
    if k > 0: label(270, 880, 'ONE GIANT KNOT', 70 * k + 1, red)

def shock(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 480, 1.3, n, 'shock', gaze=(0, 16))

def pull(n):
    rect(-200, -200, 740, 1160, '#c7f0e0', 0, None)
    u = clamp((n - 6.7) / 1.0)
    r = lerp(150, 90, u)
    knot(270, 480, r, n, 5, .3)
    ex = lerp(330, 470, u)
    line([(270 + r * .5, 480), (ex, 300)], ink, 14); line([(270 + r * .5, 480), (ex, 300)], paper, 8)
    bud(ex, 290, 1.6)
    oval(ex + 30, 330, 50, 44, SKIN)
    k = pop((n - 6.8) / .25)
    if k > 0: label(270, 880, 'PULL ONE END', 78 * k + 1, red)

def tighter(n):
    rect(-200, -200, 740, 1160, '#ffb6c6', 0, None)
    u = clamp((n - 8.0) / 1.0)
    r = lerp(110, 50, u)
    knot(270, 480, r, n, 5, .1)
    for i in range(8):
        a = i * pi / 4
        line([(270 + (r + 60) * cos(a), 480 + (r + 60) * sin(a)), (270 + (r + 100) * cos(a), 480 + (r + 100) * sin(a))], ink, 6)
    k = pop((n - 8.2) / .25)
    if k > 0: label(270, 880, 'TIGHTER', 104 * k + 1, red)

def fivemin(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    clockface(270, 430, 2.2, int(n * 3) % 12, int(n * 200) % 60, n)
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 860, '5 MINUTES', 92 * k + 1, red)

def working(n):
    rect(-200, -200, 740, 1160, '#c7f0e0', 0, None)
    actor(270, 470, .8, n, 'angry', [(-80 + 40 * sin(n * 14), 170), (80 - 40 * sin(n * 14), 170)], gaze=(0, 16))
    knot(270, 660, 60, n, 7)
    sweat(380, 330, n, 1)

def two(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    knot(160, 480, 110, n, 5)
    knot(390, 480, 110, n, 9)
    line([(220, 480), (330, 480)], ink, 14); line([(220, 480), (330, 480)], paper, 8)
    k = pop((n - TWO) / .25)
    if k > 0: label(270, 880, 'TWO KNOTS', 96 * k + 1, red)

def songover(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    phone(270, 480, 1.7)
    label(270, 440, 'SONG', 54, '#4f8cff')
    label(270, 520, 'ENDED', 64, red)
    k = pop((n - 13.0) / .25)
    if k > 0: label(270, 880, 'ALREADY OVER', 76 * k + 1, paper)

def ending(n):
    rect(-200, -200, 740, 1160, '#c7f0e0', 0, None)
    actor(270, 470, .8, n, 'sad', [(-60, 160), (60, 160)], gaze=(0, 16))
    knot(200, 640, 55, n, 5); knot(340, 640, 55, n, 9)

def hud(n):
    hudbadge(115, 62, 'KNOTS', '1' if n < TWO else '2', 1, red, 90)
    t = int(n * 11)
    hudbadge(425, 62, 'SONG', f'{t // 60}:{t % 60:02d}' if t < 180 else 'OVER', 1, gold, 90)
    if n < 2.5:
        title(n, ['WHAT IF YOUR EARBUDS', 'GOT TANGLED?'], .05, y=178, sizes=[40, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.1, 270, 450)),
    (2.5, pocket, (1, 270, 480)),
    (4.3, giant, (1, 270, 480)),
    (5.5, shock, (1, 270, 480)),
    (6.6, pull, (1, 270, 480)),
    (7.9, tighter, (1, 270, 480)),
    (9.2, fivemin, (1, 270, 480)),
    (10.5, working, (1, 270, 480)),
    (11.6, two, (1, 270, 480)),
    (12.9, songover, (1, 270, 480)),
    (14.2, ending, (1, 270, 480)),
    (15.6, ending, (1.12, 270, 560)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.1, 3.8, 4.5, 5.2, 5.9, 6.6, 7.3, 8.0, 8.7, 9.4, 10.1, 10.8, 11.5, 12.2, 13.0, 14.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=11.8, test='test' in sys.argv, sheet_times=times, hud=hud)
