"""Ep57: What if your little brother found the bubble wrap first?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Little Brother Found the Bubble Wrap'
BRO = 4
WRAP = '#d9f0ff'
DOG = '#b9774a'

def pops(n):
    if n < 9.4: return int(n * 2.2)
    return int(9.4 * 2.2) + min(100, int((n - 9.4) * 400))

def sheet(x, y, w, h, n, popped=()):
    rect(x - w, y - h, x + w, y + h, WRAP, 10, '#8ab8e0', 4)
    i = 0
    for r in range(int(h * 2 // 46)):
        for c in range(int(w * 2 // 46)):
            bx, by = x - w + 23 + c * 46, y - h + 23 + r * 46
            if i in popped: oval(bx, by, 16, 6, '#b8d8f0', None)
            else:
                dot(bx, by, 17, '#ffffff'); oval(bx, by, 17, 17, None, '#8ab8e0', 3)
            i += 1

def dog(x, y, s, n):
    tr(x, y, s)
    oval(90, -40, 50, 45, DOG)
    oval(120, -20, 22, 16, '#e7b08a'); dot(132, -28, 8, ink)
    oval(70, -75, 18, 30, '#7a4a2a')
    dot(100 + 3 * sin(n * 30), -50, 7, ink)
    tr()

def room(n):
    bedroom(n)

def hook(n):
    room(n)
    actor(270, 520, .75, n, 'grin', [(-100, 260), (100, 260)], role=BRO)
    sheet(270, 760, 200, 70, n, popped=tuple(range(int(n * 2.2))))
    if int(n * 4.4) % 2: txt(400, 640, 'POP', 40, red, 'impact', paper)

def close(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    sheet(270, 560, 250, 200, n, popped=tuple(range(int(n * 2.2))))
    for d in (-1, 1): oval(270 + d * 120, 700, 60, 55, ROLES[BRO][0])
    label(270, 880, 'BUBBLE WRAP', 70, '#4f8cff')

def poppop(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    ts = [3.05, 3.6, 4.1]
    done = tuple(i for i, t in enumerate([3.05, 3.6, 4.1]) if n > t)
    sheet(270, 500, 250, 200, n, popped=tuple(range(6)) + tuple(6 + 5 * d for d in done))
    for i, t in enumerate(ts):
        k = pop((n - t) / .2)
        if k > 0: label(130 + i * 140, 240 + (i % 2) * 40, 'POP!', 64 * k + 1, [red, gold, sea][i])
    oval(150 + 140 * len(done), 600, 50, 45, ROLES[BRO][0])

def ask(n):
    room(n)
    actor(140, 520, .7, n, 'grin', [(-120, 230), (170, 120)], talk=True, gaze=(14, 0))
    actor(410, 600, .6, n, 'squint', [(-100, 230), (100, 230)], role=BRO, gaze=(-14, 0))
    sheet(410, 790, 120, 46, n)
    k = pop((n - 4.9) / .25)
    bubble(220, 230 + 40, 'Can I have one?', k, True, 32, 200)

def no(n):
    rect(-200, -200, 740, 1160, '#ffd0d0', 0, None)
    head(270, 500, 1.25, n, 'angry', role=BRO, gaze=(0, 0))
    k = pop((n - 6.4) / .2)
    if k > 0: label(270, 860, 'NO.', 130 * k + 1, red)

def roll(x, y, s):
    oval(x - 150 * s, y, 50 * s, 90 * s, WRAP, '#8ab8e0', 4)
    rect(x - 150 * s, y - 90 * s, x + 150 * s, y + 90 * s, WRAP, 0, None)
    line([(x - 150 * s, y - 90 * s), (x + 150 * s, y - 90 * s)], '#8ab8e0', 4); line([(x - 150 * s, y + 90 * s), (x + 150 * s, y + 90 * s)], '#8ab8e0', 4)
    for c in range(6):
        for r in range(3): dot(x - 120 * s + c * 50 * s, y - 50 * s + r * 50 * s, 14 * s, '#ffffff')
    oval(x + 150 * s, y, 50 * s, 90 * s, '#ffffff', '#8ab8e0', 4)

def sit(n):
    room(n)
    roll(270, 780, 1.1)
    u = clamp((n - 7.4) / .9)
    actor(270, lerp(560, 420, sin(u * pi / 2)), .65, n, 'grin', [(-150, -60), (150, -60)], role=BRO, legs=30)
    label(270, 210 + 0, 'THE WHOLE ROLL', 60, paper)

def air(n):
    room(n)
    roll(270, 780, 1.1)
    u = clamp((n - 8.4) / .9)
    actor(270, lerp(420, 560, u * u), .65, n, 'grin', [(-150, -100), (150, -100)], role=BRO, legs=30)
    speedlines(n, paper, 5, 300, 500, 100)

def boom(n):
    rect(-200, -200, 740, 1160, '#ffffff' if n < 9.55 else '#ffcf8a', 0, None)
    roll(270, 800, 1.1)
    actor(270, 590, .65, n, 'grin', [(-150, -100), (150, -100)], role=BRO)
    burst(270, 760, n, gold, 60, 300)
    for i in range(10):
        a = i * .63
        r = 200 + 100 * ((n * 3 + i * .1) % 1)
        txt(270 + r * cos(a), 520 + r * sin(a) * .8, 'POP', 36, [red, sea, gold][i % 3], 'impact', paper)
    k = pop((n - 9.4) / .2)
    if k > 0: label(270, 220, '100 POPS', 96 * k + 1, red)

def ears(n):
    room(n)
    actor(270 + 10 * sin(n * 40), 470, .85, n, 'shock', [(-110, -10), (110, -10)])
    for i in range(3):
        r = 180 + 60 * ((n * 3 + i / 3) % 1)
        curve((270 - r, 400), (270, 400 - r), (270 + r, 400), paper, 6)
    label(270, 900, 'AT ONCE', 80, red)

def bed_scene(n):
    rect(-200, -200, 740, 1160, '#4a4378', 0, None)
    rect(-200, 800, 740, 1160, '#c9805a', 0)
    rect(20, 460, 520, 620, '#4f8cff', 20)
    rect(30, 400, 200, 470, paper, 20)
    rect(20, 620, 520, 800, '#1a1630', 0, None)
    for d in (40, 480): rect(d, 620, d + 30, 800, '#8a5a3a', 0)
    dog(60, 760, 1.5, n)
    label(270, 230, 'THE DOG', 70, paper)

def dog_close(n):
    rect(-200, -200, 740, 1160, '#1a1630', 0, None)
    rect(-200, -200, 740, 220, '#4f8cff', 0)
    for d in (-1, 1):
        x = 270 + d * 90
        dot(x, 520, 60, paper); dot(x + 5 * sin(n * 30), 525, 30, ink)
    oval(270, 650, 50, 30, '#7a4a2a')
    for i in range(3): line([(80 + i * 20, 400 + i * 40), (120 + i * 20, 400 + i * 40)], paper, 4)
    label(270, 880, 'HIDING UNDER THE BED', 50, gold)

def hud(n):
    hudbadge(115, 62, 'POPS', f'{pops(n)}', 1, '#4f8cff', 80)
    if n < 2.95:
        title(n, ['WHAT IF YOUR BROTHER', 'FOUND THE BUBBLE WRAP?'], .05, y=178, sizes=[38, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 520)),
    (1.5, close, (1, 270, 480)),
    (2.95, poppop, (1, 270, 480)),
    (4.7, ask, (1, 270, 480)),
    (6.2, no, (1, 270, 480)),
    (7.2, sit, (1, 270, 480)),
    (8.4, air, (1, 270, 480)),
    (9.35, boom, (1, 270, 480)),
    (10.4, ears, (1, 270, 480)),
    (11.4, bed_scene, (1, 270, 480)),
    (12.9, dog_close, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, .9, 1.5, 2.2, 2.8, 3.2, 3.6, 4.2, 4.8, 5.4, 6.2, 6.8, 7.4, 8.0, 8.6, 9.2, 9.8, 10.6, 11.4, 12.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=9.4, test='test' in sys.argv, sheet_times=times, hud=hud)
