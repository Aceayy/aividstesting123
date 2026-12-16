"""Ep152: What if your loose tooth finally came out at lunch?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Loose Tooth Finally Came Out at Lunch'
CRUNCH = 6.67
TOSS = 14.6
ROLES.append(('#f0b58f', '#9a9aa8', paper, '#5a6a8a'))  # 6 lunch lady
LADY = len(ROLES) - 1

def wiggles(n): return int(n * 9) + 3 if n < CRUNCH else int(CRUNCH * 9) + 3
def money(n):
    if n < 8.2: return 0
    if n < TOSS + .3: return 5
    return 0

def caf(n):
    rect(-200, -200, 740, 1160, '#bfe6d8', 0, None)
    for i in range(-1, 6): rect(i * 120, 150, i * 120 + 100, 300, '#9fd0c0', 6, None)
    rect(-200, 720, 740, 1160, '#e9d8b8', 0, None)

def table(y=640):
    rect(-40, y, 580, y + 36, '#e8894a', 8)
    line([(40, y + 36), (40, y + 200)], ink, 12); line([(500, y + 36), (500, y + 200)], ink, 12)

def apple(x, y, s=1, bitten=0.0, tooth=False):
    tr(x, y, s)
    oval(0, 0, 60, 56, red)
    line([(0, -54), (6, -80)], '#6b4a2a', 8)
    poly([(8, -70), (40, -86), (30, -60)], grass)
    if bitten > 0:
        r = 30 * bitten
        oval(52, -6, r, r * 1.1, '#fff4d6', None)
        if tooth:
            poly([(30, -22), (58, -22), (60, 0), (52, 16), (46, 2), (42, 2), (36, 16), (28, 0)], paper, ink, 4)
    tr()

def gap(x, y, s):
    rect(x + 6 * s, y + 61 * s, x + 20 * s, y + 76 * s, ink, 0, None)

def kid(n, x, y, s, m, hands=None, wig=False, nogap=True):
    actor(x, y, s, n, m, hands)
    if wig:
        j = 6 * sin(n * 40)
        rect(x + (4 + j) * s, y + 60 * s, x + (18 + j) * s, y + 74 * s, paper, 3, ink, 3)
    if not nogap and m == 'grin': gap(x, y, s)

def hook(n):
    caf(n)
    j = 6 * sin(n * 40)
    actor(270, 420, .95, n, 'grin', [(30 + j, 60), (150, 200)])
    rect(270 + (4 + j) * .95, 420 + 60 * .95, 270 + (18 + j) * .95, 420 + 74 * .95, paper, 3, ink, 3)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'WIGGLE', 150 * k + 1, red)

def mirror(n):
    rect(-200, -200, 740, 1160, '#d7ecff', 0, None)
    rect(80, 180, 460, 760, '#eaf6ff', 20)
    j = 8 * sin(n * 45)
    actor(270, 420, .85, n, 'grin', [(20 + j, 50), (-150, 220)])
    rect(270 + (4 + j) * .85, 420 + 60 * .85, 270 + (18 + j) * .85, 420 + 74 * .85, paper, 3, ink, 3)
    calendar(440, 160, .55, 7, 'DAYS')
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 880, 'ONE WEEK', 130 * k + 1, gold)

def bite(n):
    caf(n); table()
    u = ease((n - 5.2) / .9)
    actor(250, 400, .9, n, 'grin', [(lerp(150, 90, u), lerp(200, 60, u)), (-130, 240)])
    apple(250 + lerp(135, 80, u) * .9, 400 + lerp(200, 70, u) * .9, .8)
    k = pop((n - 5.2) / .25)
    if k > 0: label(270, 880, 'APPLE', 150 * k + 1, red)

def crunch(n):
    rect(-200, -200, 740, 1160, '#ffd36a', 0, None)
    j = 10 * sin(n * 50) * max(0, 1 - (n - CRUNCH) * 2)
    apple(270 + j, 480, 2.4, 1)
    if n > CRUNCH: burst(270, 480, (n - CRUNCH) * 2, paper, 160, 300)
    k = pop((n - CRUNCH) / .2)
    if k > 0: label(270, 880, 'CRUNCH', 150 * k + 1, red)

def wrong(n):
    caf(n); table()
    actor(270, 410, .95, n, 'shock', [(-150, 220), (60, 90)])
    for i in range(3): sweat(160 + 110 * i, 240, n + i)
    k = pop((n - 7.15) / .25)
    if k > 0: label(270, 880, 'WAIT...', 150 * k + 1, red)

def intapple(n):
    rect(-200, -200, 740, 1160, '#ffd36a', 0, None)
    apple(200, 470, 3, 1, True)
    for i in range(4): star(90 + 120 * i, 200 + 20 * sin(n * 5 + i), 16, gold)
    k = pop((n - 8.2) / .25)
    if k > 0: label(270, 880, 'TOOTH', 150 * k + 1, red)

def gapgrin(n):
    caf(n); table()
    actor(270, 420, .95, n, 'grin', [(-150, -60), (150, -60)])
    gap(270, 420, .95)
    for i in range(3): star(120 + 150 * i, 210, 18, gold)
    k = pop((n - 9.0) / .25)
    if k > 0: label(270, 880, 'GAP', 150 * k + 1, sea)

def cheer(n):
    caf(n)
    for x, r in ((90, 1), (450, 2)):
        actor(x, 430 + 20 * abs(sin(n * 8 + x)), .6, n, 'grin', [(-150, -100), (150, -100)], role=r)
    actor(270, 400, .75, n, 'grin', [(-150, -60), (150, -60)])
    gap(270, 400, .75)
    table(660)
    k = pop((n - 10.25) / .25)
    if k > 0: label(270, 880, 'YAAAY', 150 * k + 1, gold)

def napkin(n, x, y, s, u=1.0):
    tr(x, y, s)
    poly([(-60 * u - 10, 0), (0, -50 * u - 10), (60 * u + 10, 0), (0, 40)], paper)
    tr()

def wrap(n):
    caf(n); table()
    u = ease((n - 11.8) / 1.0)
    actor(270, 400, .9, n, 'grin', [(-60, 260), (60, 260)])
    gap(270, 400, .9)
    rect(255, 627, 285, 647, paper, 4, ink, 3) if u < .5 else None
    napkin(n, 270, 640, 1.3, 1 - u * .6)
    k = pop((n - 11.85) / .25)
    if k > 0: label(270, 880, 'SAFE', 150 * k + 1, sea)

def lady(n):
    caf(n)
    u = ease((n - 13.55) / .55)
    actor(130, 420, .8, n, 'grin', [(-130, 240), (130, 240)])
    gap(130, 420, .8)
    lx = lerp(620, 400, u)
    actor(lx, 400, .85, n, 'smile', [(-150, lerp(240, 120, u)), (130, 240)], role=LADY, legs=14 * sin(n * 8) * (1 - u))
    oval(lx, 400 - 120 * .85, 110 * .85, 50 * .85, '#eef2ff', ink, 3)
    table(660)
    napkin(n, lerp(240, lx - 130, u), lerp(670, 520, u), .8)
    k = pop((n - 13.65) / .25)
    if k > 0: label(270, 880, 'LUNCH LADY', 92 * k + 1, red)

def trash(n):
    rect(-200, -200, 740, 1160, '#bfe6d8', 0, None)
    rect(-200, 720, 740, 1160, '#e9d8b8', 0, None)
    rect(170, 480, 370, 760, '#7a8a9a', 16)
    rect(150, 450, 390, 500, '#5f6e7e', 12)
    u = clamp((n - TOSS) / .5)
    napkin(n, lerp(300, 270, u), lerp(240, 470, u * u), .9)
    if n > TOSS + .4: burst(270, 470, (n - TOSS - .4) * 2, gold, 60, 160)
    k = pop((n - TOSS) / .2)
    if k > 0: label(270, 880, 'TOSSED', 150 * k + 1, red)

def endshot(n):
    caf(n); table()
    actor(270, 420, .95, n, 'shock', [(-150, 220), (150, 220)])
    gap(270, 405, .95) if False else None
    label(270, 880, 'NOOO', 150, red)

def hud(n):
    hudbadge(115, 62, 'WIGGLES', str(wiggles(n)), 1, red, 90)
    hudbadge(425, 62, 'TOOTH FAIRY', '$%d' % money(n), 1, gold, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOUR', 'LOOSE TOOTH', 'CAME OUT AT LUNCH?'], .05, y=178, sizes=[36, 40, 36], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.5, hook, (1, 270, 480)),
    (3.2, mirror, (1, 270, 480)),
    (5.0, bite, (1, 270, 480)),
    (6.55, crunch, (1, 270, 480)),
    (7.05, wrong, (1, 270, 480)),
    (8.05, intapple, (1, 270, 480)),
    (8.95, gapgrin, (1, 270, 480)),
    (10.15, cheer, (1, 270, 480)),
    (11.7, wrap, (1, 270, 480)),
    (13.5, lady, (1, 270, 480)),
    (14.5, trash, (1, 270, 480)),
    (15.8, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 3.5, 4.5, 5.6, 6.8, 7.4, 8.4, 9.3, 10.5, 11.2, 12.2, 13.0, 13.8, 14.3, 14.9, 15.4, 16.0, 16.5, 16.9]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=CRUNCH, test='test' in sys.argv, sheet_times=times, hud=hud)
