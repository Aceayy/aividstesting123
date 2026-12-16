"""Ep82: What if you had to get the last bit of toothpaste out?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Get the Last Bit of Toothpaste Out'
SKIN = ROLES[0][0]
DROP = 11.3
FALL = 13.3

def power(n):
    pts = [(0, 10), (3.1, 30), (5.4, 45), (8.15, 70), (9.5, 85), (11.1, 100), (99, 100)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if n < b: return int(va + (vb - va) * (n - a) / (b - a))

def drops(n):
    return 0 if n < DROP + .6 else 1

def tiles(c='#bfe8f0'):
    rect(-200, -200, 740, 1160, c, 0, None)
    for i in range(-200, 760, 90): line([(i, -200), (i, 1160)], '#a5d5df', 4)
    for j in range(-200, 1160, 90): line([(-200, j), (740, j)], '#a5d5df', 4)

def tube(x, y, s, n, sq=0.0, roll=0.0, ang=0.0):
    """horizontal tube, cap on the right. sq: squeeze 0..1, roll: rolled from the left 0..1"""
    h = 70 * s * (1 - .55 * sq)
    x0 = x - 200 * s + 330 * s * roll
    x1 = x + 150 * s
    poly([(x0, y - h), (x1, y - 50 * s), (x1, y + 50 * s), (x0, y + h)], paper)
    rect(x1 - 120 * s, y - 30 * s, x1 - 60 * s, y + 30 * s, sea, 6, None)
    rect(x1, y - 30 * s, x1 + 70 * s, y + 30 * s, '#4f8cff', 8)
    if roll > 0:
        oval(x0, y, 40 * s * (1 + roll), 70 * s * (1 - .3 * roll), paper)
        curve((x0 - 20 * s, y), (x0, y - 30 * s), (x0 + 20 * s, y), ink, 4)
    return x1 + 70 * s, y

def brush(x, y, s, paste=0.0):
    rect(x - 220 * s, y - 14 * s, x + 80 * s, y + 14 * s, '#ff8fb1', 14)
    rect(x + 20 * s, y - 50 * s, x + 100 * s, y - 14 * s, paper, 8)
    for i in range(5): line([(x + 28 * s + i * 16 * s, y - 50 * s), (x + 28 * s + i * 16 * s, y - 16 * s)], '#4f8cff', 4)
    if paste > 0: oval(x + 60 * s, y - 62 * s, 14 * s * paste, 10 * s * paste, '#e8fbff')

def hands(x, y, s, n, sq):
    j = 6 * sin(n * 30)
    for d in (-1, 1):
        oval(x - 40 * s, y + d * (90 - 35 * sq) * s + j, 60 * s, 40 * s, SKIN)

def hook(n):
    tiles()
    sq = .5 + .4 * sin(n * 8)
    tube(270, 540, 1.3, n, sq)
    hands(270, 540, 1.3, n, sq)
    brush(390, 800, 1.0)

def strain(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 480, 1.35, n, 'angry', gaze=(0, 0))
    sweat(390, 360, n)

def squeeze(n):
    tiles()
    sq = .3 + .5 * abs(sin(n * 5))
    tube(250, 420, 1.1, n, sq)
    hands(250, 420, 1.1, n, sq)
    brush(400, 640, 1.1)
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 860, 'SQUEEEZE', 100 * k + 1, sea)

def nothing(n):
    tiles('#e6e2f2')
    brush(280, 540, 2.0)
    k = pop((n - 4.5) / .25)
    if k > 0: label(270, 860, 'NOTHING', 110 * k + 1, red)

def roll(n):
    tiles()
    u = ease(clamp((n - 5.5) / 1.3))
    tube(270, 480, 1.3, n, .2, roll=u * .6)
    oval(270 - 260 + 430 * u * .6, 420, 50, 40, SKIN)
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 860, 'ROLL IT UP', 96 * k + 1, sea)

def still(n):
    rect(-200, -200, 740, 1160, '#c9c9d9', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    k = pop((n - 7.1) / .25)
    if k > 0: label(270, 860, 'STILL NOTHING', 76 * k + 1, red)

def rrect(cx, cy, L, h, ang, c):
    ux, uy = cos(ang), sin(ang)
    px, py = -uy, ux
    poly([(cx + px * h, cy + py * h), (cx + ux * L + px * h, cy + uy * L + py * h),
          (cx + ux * L - px * h, cy + uy * L - py * h), (cx - px * h, cy - py * h)], c)

def fold(n):
    tiles()
    u = ease(clamp((n - 8.3) / .5))
    F = (170, 520)
    rrect(F[0], F[1], 220, 60, 0, paper)
    rect(F[0] + 220, F[1] - 34, F[0] + 290, F[1] + 34, '#4f8cff', 8)
    rect(F[0] + 120, F[1] - 30, F[0] + 180, F[1] + 30, sea, 6, None)
    a = pi - u * (pi - .35)
    rrect(F[0], F[1] - 60 * u, 220, 50, -a if u < .5 else -a, '#f4f4f4')
    oval(F[0], F[1] - 30 * u, 30, 60, SKIN)
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 860, 'FOLD IT', 110 * k + 1, sea)

def stand(n):
    tiles()
    rect(-200, 760, 740, 1160, '#e6e2f2', 0)
    b = 30 * abs(sin(n * 9))
    actor(270, 290 - b, .8, n, 'angry', [(-150, 100), (150, 100)], legs=10)
    tube(270, 615, 1.0, n, .9)
    k = pop((n - 9.6) / .25)
    if k > 0: label(270, 870, 'STAND ON IT', 84 * k + 1, red)

def stomp(n):
    tiles()
    b = 40 * abs(sin(n * 9))
    tube(270, 560, 1.4, n, .95)
    for d in (-1, 1):
        rect(270 + d * 90 - 70, 380 - b, 270 + d * 90 + 70, 470 - b, paper, 30)
    speedlines(n, ink, 6, 300, 400, 60)
    k = pop((n - 10.45) / .25)
    if k > 0: label(270, 860, 'STOMP', 110 * k + 1, red)

def drop(n):
    tiles()
    tx, ty = tube(200, 480, 1.3, n, .95)
    u = ease(clamp((n - DROP) / 1.0))
    oval(tx + 14 + 10 * u, ty, 10 + 14 * u, 8 + 12 * u, '#e8fbff')
    k = pop((n - DROP - .2) / .25)
    if k > 0: label(270, 830, 'ONE TINY DROP', 76 * k + 1, sea)

def sink(n):
    tiles()
    oval(270, 640, 240, 110, paper)
    oval(270, 640, 200, 80, '#dfe6ee')
    dot(270, 650, 18, ink)
    u = clamp((n - FALL) / .5)
    oval(270, 300 + 340 * u * u, 22, 18, '#e8fbff')
    rect(380, 380, 420, 520, '#c9c9d9', 10)
    k = pop((n - FALL - .45) / .25)
    if k > 0: label(270, 860, 'IN THE SINK', 90 * k + 1, red)

def sad(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    head(270, 480, 1.35, n, 'sad', gaze=(0, 10))
    label(270, 860, 'NOOO', 120, red)

def hud(n):
    hudbadge(115, 62, 'POWER', f'{power(n)}%', 1, red, 90)
    hudbadge(425, 62, 'PASTE OUT', f'{drops(n)}', 1, sea, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU NEEDED THE', 'LAST BIT OF TOOTHPASTE?'], .05, y=178, sizes=[36, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.15, 270, 500)),
    (2.4, strain, (1, 270, 480)),
    (3.1, squeeze, (1, 270, 480)),
    (4.45, nothing, (1, 270, 480)),
    (5.4, roll, (1, 270, 480)),
    (7.0, still, (1, 270, 480)),
    (8.15, fold, (1, 270, 480)),
    (9.45, stand, (1, 270, 480)),
    (10.4, stomp, (1, 270, 480)),
    (11.1, drop, (1, 270, 480)),
    (12.2, drop, (1.25, 330, 520)),
    (13.1, sink, (1, 270, 480)),
    (14.3, sad, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.4, 3.0, 3.6, 4.2, 4.8, 5.4, 6.0, 6.6, 7.2, 7.8, 8.4, 9.0, 9.7, 10.4, 11.0, 11.7, 12.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=FALL + .5, test='test' in sys.argv, sheet_times=times, hud=hud)
