"""Ep26: What if there was one slice of pizza left?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If There Was One Slice of Pizza Left'
FR = [(0, 'grin'), (2, 'grin'), (4, 'grin'), (1, 'grin')]

def tension(n): return min(100, int(n * 7)) if n < 14.16 else 0
def pieces(n):
    if n < 7.44: return 1
    if n < 8.72: return 2
    if n < 10.7: return 4
    return 8

def table(n):
    rect(-200, -200, 740, 1160, '#ffe0b0', 0, None)
    rect(-200, 560, 740, 1160, '#b0673f', 10)

def box(x, y, s, n, k=1, gone=False):
    tr(x, y, s)
    rect(-170, -120, 170, 120, '#e8c89a', 10, ink, 6)
    rect(-150, -100, 150, 100, '#f4e3c0', 6, None)
    tr()
    if gone: return
    p = pieces(n)
    if p == 1: slice_(x, y, s)
    else:
        for i in range(p):
            a = i / p * 2 * pi
            r = (12 + 40 * (p > 2)) * s
            sz = s * {2: .7, 4: .5, 8: .3}[p]
            slice_(x + r * cos(a), y + r * sin(a), sz)

def slice_(x, y, s):
    tr(x, y, s)
    poly([(-60, -50), (60, -50), (0, 80)], '#ffca44', ink, 5)
    rect(-66, -66, 66, -42, '#d08a3a', 10, ink, 5)
    for a, b in [(-20, -20), (18, -10), (0, 25)]: dot(a, b, 11, red)
    tr()

def heads_row(n, m='grin', gaze=(0, 10), y=300):
    for i, (r, _) in enumerate(FR):
        head(80 + i * 127, y + 6 * sin(n * 4 + i), .45, n, m, gaze=gaze, role=r)

def dog(x, y, s, n):
    tr(x, y, s)
    oval(0, 0, 90, 55, '#d9a066')
    line([(80, -20), (120 + 10 * sin(n * 30), -60)], '#d9a066', 18)
    for i, dx in enumerate((-55, -20, 30, 60)): rect(dx - 10, 30, dx + 10, 90, '#d9a066', 6)
    oval(-95, -50, 52, 45, '#d9a066')
    oval(-130, -80, 18, 34, '#8a5a3a'); oval(-62, -80, 18, 34, '#8a5a3a')
    dot(-110, -56, 7, ink); dot(-80, -56, 7, ink)
    oval(-110, -18, 22, 10, red, ink, 3)
    tr()

def hook(n):
    table(n)
    box(270, 600, 1.6, n)
    for i in range(3):
        k = (n * .8 + i * .33) % 1
        curve((200 + i * 70, 470 - 80 * k), (220 + i * 70, 440 - 80 * k), (200 + i * 70, 410 - 80 * k), paper, 6)
    label(270, 860, 'LAST SLICE', 70, gold)

def friends(n):
    table(n)
    heads_row(n, 'grin', gaze=(0, 12), y=360)
    box(270, 700, 1.1, n)

def greedy(n):
    table(n)
    for i, (r, _) in enumerate(FR):
        u = clamp((n - 3.6 - i * .1) / .4)
        head(80 + i * 127, 360, .45, n, 'worry', gaze=(0, 12), role=r)
        oval(80 + i * 127, lerp(600, 470, u), 26, 24, ROLES[r][0], ink, 4)
    box(270, 700, 1.1, n)
    label(270, 200, 'TOO GREEDY?', 66, red)

def stares(n):
    table(n)
    for i, (r, _) in enumerate(FR):
        x = 80 + i * 127
        oval(x - 28, 320, 26, 30, 'white', ink, 4); oval(x + 28, 320, 26, 30, 'white', ink, 4)
        dot(x - 28, 332, 11, ink); dot(x + 28, 332, 11, ink)
    box(270, 680, 1.3, n)
    label(270, 180, 'EVERYONE STARES', 60, gold)

def knife(n):
    table(n)
    box(270, 620, 1.6, n)
    u = ease((n - 6.4) / .9)
    tr(270, lerp(200, 560, u), 1)
    rect(-14, -200, 14, -60, '#5b3a2a', 8); poly([(-18, -60), (18, -60), (6, 120), (-6, 120)], '#d0d6e0', ink, 4)
    tr()
    label(270, 850, 'SOMEONE CUTS IT', 54, paper)

def halves(n):
    table(n)
    box(270, 620, 1.6, n)
    k = pop((n - 7.45) / .25)
    if k > 0: label(270, 250, 'HALF', 100 * k + 1, gold)

def quarters(n):
    table(n)
    box(270, 620, 1.6, n)
    k = pop((n - 8.75) / .25)
    if k > 0: label(270, 250, 'HALF AGAIN', 80 * k + 1, red)

def crumbs(n):
    table(n)
    box(270, 620, 1.6, n)
    label(270, 250, '8 TINY CRUMBS', 66, gold)

def standoff(n):
    table(n)
    for i, (r, _) in enumerate(FR):
        head(80 + i * 127, 360, .45, n, 'flat', gaze=(0, 12), role=r)
    box(270, 700, 1.1, n)
    label(270, 200, 'NOBODY TOUCHES', 60, red)

def standoff2(n):
    table(n)
    head(150, 420, .9, n, 'squint', gaze=(10, 10), role=2)
    head(400, 420, .9, n, 'squint', gaze=(-10, 10), role=4)
    box(270, 760, .9, n)
    sweat(250, 360, n, .6)

def dog_in(n):
    table(n)
    u = ease((n - 13.8) / .7)
    box(270, 680, 1.2, n, gone=u > .9)
    dog(lerp(700, 330, u), lerp(300, 560, u) - 120 * sin(pi * u), 1.1, n)
    label(270, 200, 'DOG!', 100, red)

def full_dog(n):
    table(n)
    for i, (r, _) in enumerate(FR):
        head(80 + i * 127, 330, .42, n, 'flat', gaze=(0, 12), role=r)
    box(150, 720, .8, n, gone=True)
    dog(380, 640, 1.0, n)
    oval(380 - 110, 640 - 12, 20, 8 + 6 * abs(sin(n * 12)), pink, ink, 3)
    label(270, 170, 'THE WHOLE THING', 56, gold)

def hud(n):
    t = tension(n)
    hudbadge(105, 62, 'TENSION', f'{t}%', 1, red if t > 50 else '#e08a2e', 80)
    hudbadge(435, 62, 'PIECES', str(pieces(n)) if n < 14.4 else '0', 1, '#6c5ce7', 80)
    if n < 2.2:
        title(n, ['WHAT IF ONE SLICE', 'WAS LEFT?'], .05, y=178, sizes=[46, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 520)),
    (2.2, friends, (1, 270, 480)),
    (3.4, greedy, (1, 270, 480)),
    (4.85, stares, (1, 270, 480)),
    (6.35, knife, (1, 270, 480)),
    (7.4, halves, (1.05, 270, 520)),
    (8.7, quarters, (1.05, 270, 520)),
    (9.95, crumbs, (1.1, 270, 540)),
    (11.3, standoff, (1, 270, 480)),
    (12.6, standoff2, (1, 270, 480)),
    (13.8, dog_in, (1, 270, 480)),
    (15.0, full_dog, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 12.6, 13.0, 13.6, 14.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=14.16, test='test' in sys.argv, sheet_times=times, hud=hud)
