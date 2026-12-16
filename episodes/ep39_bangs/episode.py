"""Ep39: What if you tried to cut your own bangs?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Tried to Cut Your Own Bangs'
MOM = 5
HAIR = ROLES[0][1]

def lens(n):
    """(left, right) bang length in head units."""
    L = R = 62 - 3 * clamp(n / 3.6)
    if n >= 3.8: L = 22
    if n >= 7.6: R = 8
    if n >= 8.25: R = L = 8
    if n >= 10.6: R = L = 2
    return L, R

def cm(n): return round(sum(lens(n)) / 2 / 10, 1)

def bangs(x, y, s, n):
    L, R = lens(n)
    tr(x, y, s)
    for side, ln in ((-1, L), (1, R)):
        pts = [(0, -96), (side * 100, -96)]
        for i in range(6):
            px = side * (100 - i * 18)
            pts.append((px, -96 + ln + (8 if i % 2 else 0)))
        pts.append((0, -96 + ln))
        poly(pts, HAIR, ink, 4)
    tr()

def mhead(x, y, s, n, m='worry', gaze=(0, 0), hat=False):
    head(x, y, s, n, m, gaze, hat)
    if not hat: bangs(x, y, s, n)

def scissors(x, y, s, n, snap=None):
    o = .35 + .25 * sin(n * 20) if snap is None else snap
    tr(x, y, s)
    for d in (-1, 1):
        a = -pi / 2 + d * o
        line([(0, 0), (90 * cos(a), 90 * sin(a))], '#a0a0b0', 12)
        oval(-40 * cos(a), -40 * sin(a) + 30, 18, 18, None, red, 8)
    dot(0, 0, 8, ink)
    tr()

def hair_fall(x, y, n, t0):
    if n < t0: return
    for i in range(8):
        u = (n - t0) * 400
        dot(x - 60 + i * 17, y + u * (.6 + (i % 3) * .3), 5, HAIR)

def bathroom(n):
    rect(-200, -200, 740, 1160, '#c9f0e0', 0, None)
    for i in range(-3, 12):
        for j in range(-3, 20): rect(i * 70, j * 70, i * 70 + 66, j * 70 + 66, '#d8f6ea', 4, None)
    rect(60, 120, 480, 760, '#af633c', 20)
    rect(80, 140, 460, 740, '#bfe6ff', 12)
    rect(-200, 780, 740, 1160, paper, 0)

def hook(n):
    bathroom(n)
    mhead(270, 460, 1.3, n, 'squint')
    scissors(370, 300, 1.0, n)
    hair_fall(270, 360, n, 0.4)
    label(270, 860, 'SNIP SNIP...', 64, red)

def tiny(n):
    bathroom(n)
    mhead(270, 480, 1.4, n, 'smile')
    scissors(380 + 10 * sin(n * 4), 300, 1.0, n)
    label(270, 860, 'JUST A TINY TRIM', 60, paper)

def snip(n):
    bathroom(n)
    mhead(270, 480, 1.4, n, 'shock' if n > 3.9 else 'squint')
    scissors(200, 330, 1.0, n, .05 if n > 3.75 else .6)
    hair_fall(200, 370, n, 3.8)
    if n > 3.75: label(270, 860, 'SNIP!', 110 * pop((n - 3.75) / .2) + 1, red)

def uneven(n):
    bathroom(n)
    mhead(270, 480, 1.4, n, 'worry', gaze=(-14, -14))
    tr(270, 480, 1.4); line([(-60, -62), (60, -50)], red, 5); tr()
    k = pop((n - 5.3) / .25)
    if k > 0: label(270, 860, 'ONE SIDE SHORTER', 60 * k + 1, red)

def fix(n):
    bathroom(n)
    mhead(270, 480, 1.4, n, 'angry', gaze=(14, -14))
    scissors(lerp(260, 350, clamp((n - 6.1) / .8)), 320, 1.0, n)
    label(270, 860, 'FIX THE OTHER SIDE', 56, gold)

def snip2(n):
    bathroom(n)
    sh = 6 * sin(n * 40)
    mhead(270 + sh, 480, 1.4, n, 'squint')
    cl = (7.6 < n < 7.9) or (8.25 < n < 8.55)
    scissors(330 if n < 8.2 else 210, 330, 1.0, n, .05 if cl else .6)
    hair_fall(330, 370, n, 7.6); hair_fall(210, 370, n, 8.25)
    txt_ = 'SNIP!' if n < 8.2 else 'SNIP! SNIP!'
    label(270, 860, txt_, 90, red)

def both(n):
    bathroom(n)
    mhead(270, 480, 1.4, n, 'flat')
    k = pop((n - 9.5) / .25)
    if k > 0: label(270, 860, 'BOTH SHORT', 80 * k + 1, gold)

def really(n):
    rect(-200, -200, 740, 1160, '#ff8a8a', 0, None)
    for i in range(12):
        a = i * pi / 6 + n
        line([(270, 480), (270 + 600 * cos(a), 480 + 600 * sin(a))], '#ff9f9f', 40)
    mhead(270 + 6 * sin(n * 40), 500, 1.5, n, 'shock')
    label(270, 860, 'REALLY SHORT', 80, paper)

def mom_in(n):
    rect(-200, -200, 740, 1160, '#c9f0e0', 0, None)
    rect(330, 140, 520, 800, '#7a3f2a', 8)
    rect(-200, 800, 740, 1160, paper, 0)
    u = ease((n - 11.9) / .6)
    actor(lerp(560, 400, u), 470, .8, n, 'smile', [(-120, 230), (120, 230)], role=MOM, gaze=(-14, 0), legs=20 * sin(n * 8) * (1 - u))
    mhead(140, 480, .8, n, 'worry', gaze=(14, 0))
    label(270, 900, 'MOM WALKS IN', 64, gold)

def mom_look(n):
    rect(-200, -200, 740, 1160, '#c9f0e0', 0, None)
    head(270, 480, 1.4, n, 'flat', gaze=(0, 0), role=MOM)
    for i in range(3): curve((420 + i * 22, 330), (435 + i * 22, 370), (420 + i * 22, 410), ink, 5)
    label(270, 840, '...', 100, paper)

def mom_go(n):
    rect(-200, -200, 740, 1160, '#c9f0e0', 0, None)
    rect(330, 140, 520, 800, '#7a3f2a', 8)
    rect(-200, 800, 740, 1160, paper, 0)
    u = clamp((n - 14.0) / 1.0)
    actor(lerp(300, 560, u), 470, .8, n, 'flat', [(-120, 230), (120, 230)], role=MOM, gaze=(14, 0), legs=25 * sin(n * 8))
    mhead(120, 480, .8, n, 'worry', gaze=(14, 0))
    label(270, 230, 'GOING TO FIND A HAT', 50, paper)

def hatted(n):
    bathroom(n)
    mhead(270, 480, 1.4, n, 'flat', hat=True)
    k = pop((n - 15.3) / .25)
    for i in range(4): star(90 + i * 120, 230 + 20 * sin(n * 6 + i), 14)
    if k > 0: label(270, 860, 'NEW LOOK', 80 * k + 1, gold)

def hud(n):
    hudbadge(105, 62, 'BANGS', f'{cm(n)} CM', 1, grass if cm(n) > 4 else red, 80)
    if n < 2.3:
        title(n, ['WHAT IF YOU CUT', 'YOUR OWN BANGS?'], .05, y=178, sizes=[46, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.5, tiny, (1, 270, 480)),
    (3.6, snip, (1, 270, 480)),
    (4.4, uneven, (1, 270, 480)),
    (6.0, fix, (1, 270, 480)),
    (7.5, snip2, (1, 270, 480)),
    (8.8, both, (1, 270, 480)),
    (10.5, really, (1, 270, 480)),
    (11.8, mom_in, (1, 270, 480)),
    (12.9, mom_look, (1, 270, 480)),
    (13.9, mom_go, (1, 270, 480)),
    (15.2, hatted, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.6, 2.4, 3.2, 3.6, 4.2, 5.0, 5.8, 6.6, 7.2, 7.8, 8.6, 9.4, 10.2, 11.0, 11.8, 12.6, 13.4, 14.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=13.2, test='test' in sys.argv, sheet_times=times, hud=hud)
