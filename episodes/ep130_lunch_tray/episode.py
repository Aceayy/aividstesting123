"""Ep130: What if you had to carry a full lunch tray across the cafeteria?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Carry a Full Lunch Tray Across the Cafeteria'
SPILL = 15.9

def steps(n): return int(n * 2.2) + 1 if n < 14.6 else 33
def dist(n): return max(0, int(30 - n * 2.05))

def caf(n, scroll=0):
    rect(-200, -200, 740, 1160, '#bfe6d8', 0, None)
    for i in range(-2, 10):
        x = i * 120 - (scroll * 60) % 120
        rect(x, 140, x + 100, 300, '#9fd0c0', 6, None)
    rect(-200, 720, 740, 1160, '#e9d8b8', 0, None)
    for i in range(-2, 12):
        x = i * 80 - (scroll * 60) % 80
        line([(x, 720), (x - 60, 1160)], '#d6c29c', 4)

def table(x, y, w=260):
    rect(x - w / 2, y, x + w / 2, y + 30, '#e8894a', 8)
    line([(x - w / 2 + 30, y + 30), (x - w / 2 + 30, y + 140)], ink, 12)
    line([(x + w / 2 - 30, y + 30), (x + w / 2 - 30, y + 140)], ink, 12)

def soup(x, y, s=1):
    tr(x, y, s); oval(0, 0, 46, 20, '#f2a23a'); rect(-46, 0, 46, 30, paper, 14); oval(0, -2, 38, 12, '#f7c46a', None); tr()

def milk(x, y, s=1, fall=0):
    tr(x, y, s)
    rect(-22, -60, 22, 20, paper, 4); poly([(-22, -60), (0, -85), (22, -60)], '#5aa0ff')
    rect(-22, -40, 22, -10, '#5aa0ff', 0, None); txt(0, -25, 'MILK', 14, paper, 'impact')
    tr()

def pudding(x, y, s=1):
    tr(x, y, s); poly([(-30, -40), (30, -40), (22, 20), (-22, 20)], paper); oval(0, -40, 30, 10, '#8a5534'); tr()

def tray(x, y, s, wob=0, items=True):
    tr(x, y, s)
    rect(-150, -10, 150, 20, '#8fb3c9', 10)
    tr()
    if items:
        soup(x - 85 * s + wob * 6, y - 18 * s - abs(wob) * 3, s)
        milk(x + wob * 10, y - 8 * s, s)
        pudding(x + 90 * s + wob * 8, y - 12 * s, s)

def walker(n, x, y, s, wob, m='worry', scroll=None):
    actor(x, y, s, n, m, [(-150, 200), (150, 200)], legs=14 * sin(n * 8))
    tray(x, y + 200 * s, s, wob)

def hook(n):
    caf(n, n)
    walker(n, 270, 440, .85, 2 * sin(n * 9), 'worry')
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, "DON'T SPILL", 100 * k + 1, red)

def side(n):
    caf(n, n)
    walker(n, 270, 440, .85, 1.5 * sin(n * 7), 'squint')

def side2(n):
    caf(n, n)
    walker(n, 270, 500, 1.0, 1.5 * sin(n * 7), 'squint')

def item(n, start, fn, word, c):
    caf(n)
    rect(70, 640, 470, 690, '#8fb3c9', 18)
    w = 10 * sin(n * 12)
    fn(270 + w, 600, 2.6)
    k = pop((n - start) / .2)
    if k > 0: label(270, 250, word, 130 * k + 1, c)

def soupi(n): item(n, 4.12, soup, 'SOUP', gold)
def milki(n): item(n, 4.6, milk, 'MILK', sea)
def puddi(n): item(n, 5.06, pudding, 'PUDDING', red)

def wobble(n):
    caf(n, n)
    walker(n, 270, 330, 1.0, 5 * sin(n * 14), 'shock')
    k = pop((n - 5.55) / .25)
    if k > 0: label(270, 880, 'WOBBLE', 130 * k + 1, red)

def chair(n):
    caf(n)
    u = ease((n - 7.4) / .6)
    table(160, 640, 300)
    cx = 260 + 140 * u
    actor(cx, 450, .7, n, 'flat', role=2, gaze=(-10, 0))
    rect(cx - 80, 640, cx + 80, 670, '#5a6aa8', 8); line([(cx - 60, 670), (cx - 60, 760)], ink, 10); line([(cx + 60, 670), (cx + 60, 760)], ink, 10)
    if u > 0: speedlines(n, paper, 5, 600, 800, 60)
    k = pop((n - 7.1) / .25)
    if k > 0: label(270, 880, 'CHAIR!', 130 * k + 1, red)

def spin(n):
    caf(n, n * 2)
    u = (n - 8.9) * 2.5
    x = 270 + 70 * sin(u * 3.14)
    m = 'grin' if int(u * 2) % 2 == 0 else 'shock'
    walker(n, x, 360, .85, 3 * sin(n * 12), m)
    for i in range(3): curve((x - 200, 300 + 120 * i), (x, 240 + 120 * i), (x + 200, 300 + 120 * i), paper, 5)
    k = pop((n - 9.0) / .25)
    if k > 0: label(270, 880, 'SPIN', 140 * k + 1, sea)

def fork(n):
    caf(n)
    u = min(1, max(0, (n - 10.3) / .6))
    fy = lerp(200, 800, u * u)
    tr(270, fy, 1.6)
    line([(0, -60), (0, 40)], '#9aa4b4', 10)
    for d in (-12, 0, 12): line([(d, -60), (d, -95)], '#9aa4b4', 6)
    tr()
    if u >= 1: burst(270, 800, n, gold, 30, 90)
    k = pop((n - 10.2) / .25)
    if k > 0: label(270, 250, 'FORK', 140 * k + 1, red)

def hop(n):
    caf(n, n)
    j = max(0, sin((n - 11.5) * 3.5)) * 160
    tr(270, 830, 1.0); line([(-50, 0), (40, 0)], '#9aa4b4', 8); tr()
    walker(n, 270, 330 - j, .85, 2 * sin(n * 10), 'grin')
    k = pop((n - 11.5) / .25)
    if k > 0: label(270, 880, 'HOP', 140 * k + 1, sea)

def almost(n):
    caf(n)
    table(270, 640, 380)
    actor(150, 460, .65, n, 'grin', [(-130, 100), (200, -150)], role=1)
    actor(390, 460, .65, n, 'smile', role=2)
    k = pop((n - 13.05) / .25)
    if k > 0: label(270, 880, 'ALMOST', 130 * k + 1, gold)

def madeit(n):
    caf(n)
    table(270, 680, 440)
    tray(270, 660, 1.0, 0)
    actor(270, 380, .7, n, 'grin', [(-160, -60), (160, -60)])
    for i in range(10):
        a = i * .63 + n
        dot(270 + 200 * cos(a) * (n - 14.5) * 1.5, 360 + 200 * sin(a) * (n - 14.5) * 1.5, 9, [gold, red, sea, pink][i % 4])
    k = pop((n - 14.6) / .25)
    if k > 0: label(270, 250, 'MADE IT', 130 * k + 1, gold)

def knock(n):
    caf(n)
    table(270, 680, 440)
    rect(-200, 660, 740, 685, '#8fb3c9', 0, None) if False else None
    tray(270, 660, 1.0, 0, False)
    soup(270 - 85, 642); pudding(270 + 90, 648)
    actor(270, 380, .7, n, 'shock' if n > SPILL else 'smile', [(-140, 200), (90 + 60 * min(1, max(0, (n - 15.7) * 3)), 230)])
    u = min(1, max(0, (n - SPILL) / .4))
    if u < 1:
        milk(270 + 40 * u, 652, 1)
    else:
        tr(330, 650, 1); rect(-60, -22, 20, 22, paper, 4); poly([(20, -22), (45, 0), (20, 22)], '#5aa0ff'); tr()
        oval(400 + 30 * (n - SPILL), 690, 80 + 120 * min(1, n - SPILL), 18, paper, None)
    k = pop((n - SPILL) / .2)
    if k > 0: label(270, 880, 'NOOO', 150 * k + 1, red)

def endshot(n):
    caf(n)
    rect(-200, 640, 740, 1160, '#e8894a', 0, None)
    oval(270, 800, 240, 90, paper, None)
    for i in range(5): oval(270 + 60 * sin(n * 2 + i), 780 + 15 * i, 40, 12, '#f3efe0', None)
    head(270, 440, 1.3, n, 'flat')
    label(270, 215, 'SPILLED', 130, sea)

def hud(n):
    hudbadge(115, 62, 'STEPS', '%d' % steps(n), 1, sea, 90)
    hudbadge(425, 62, 'SPILLS', '1' if n >= SPILL else '0', 1, red, 90)
    if n < 3.6:
        title(n, ['WHAT IF YOU HAD TO', 'CARRY A FULL LUNCH', 'TRAY ACROSS THE', 'CAFETERIA?'], .05, y=170, sizes=[32, 34, 34, 38], cols=[paper, paper, paper, gold], gap=50)

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, side2, (1, 270, 480)),
    (3.0, side, (1.0, 270, 480)),
    (4.08, soupi, (1, 270, 480)),
    (4.56, milki, (1, 270, 480)),
    (5.03, puddi, (1, 270, 480)),
    (5.5, wobble, (1, 270, 480)),
    (7.0, chair, (1, 270, 480)),
    (8.85, spin, (1, 270, 480)),
    (10.1, fork, (1, 270, 480)),
    (11.4, hop, (1, 270, 480)),
    (12.95, almost, (1, 270, 480)),
    (14.5, madeit, (1, 270, 480)),
    (15.5, knock, (1, 270, 480)),
    (17.3, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.8, 3.3, 4.3, 4.8, 5.2, 6.2, 7.8, 9.4, 10.8, 11.8, 13.5, 14.9, 15.7, 16.2, 16.8, 17.5, 18.2, 18.7, 19.1]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=SPILL, test='test' in sys.argv, sheet_times=times, hud=hud)
