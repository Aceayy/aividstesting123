"""Ep154: What if you ate the sourest candy in the world?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Ate the Sourest Candy in the World'
POP = 4.9
WIN = 10.5
LIME = '#8ee04a'

def sour(n):
    if n < POP: return int(n * 3)
    if n < 7.0: return int(lerp(15, 100, (n - POP) / 2.1))
    if n < WIN: return 100
    if n < 12.3: return 0
    return int(min(100, (n - 12.3) * 120))
def secs(n):
    if n < 8.69: return 0
    return min(10, int((n - 8.69) / 1.62 * 10) + 1)

def room(n):
    rect(-200, -200, 740, 1160, '#c9f0a8', 0, None)
    for i in range(-2, 10): rect(i * 90, -200, i * 90 + 45, 1160, '#bde79a', 0, None)
    rect(-200, 800, 740, 1160, '#9fc77e', 0, None)

def candy(x, y, s=1):
    tr(x, y, s)
    oval(0, 0, 34, 34, LIME)
    for a, b in ((-14, -10), (10, -16), (6, 12), (-10, 14), (16, 4)): dot(a, b, 4, paper)
    tr()

def pucker(x, y, s, n, tears=False):
    j = 6 * sin(n * 50)
    actor(x + j, y, s, n, 'squint', [(-150, 140), (150, 140)])
    oval(x + j, y + 60 * s, 12 * s, 14 * s, ink, None)
    for d in (-1, 1):
        line([(x + j + d * 110 * s, y - 40 * s), (x + j + d * 135 * s, y - 55 * s)], ink, 5 * s)
        line([(x + j + d * 110 * s, y + 20 * s), (x + j + d * 135 * s, y + 35 * s)], ink, 5 * s)
    if tears:
        for d in (-1, 1):
            for i in range(3):
                u = (n * 2 + i / 3) % 1
                dot(x + j + d * (60 + 30 * u) * s, y + (20 + 160 * u) * s, 9 * s, '#70e7ff')

def hook(n):
    room(n)
    pucker(270, 510, .9, n)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'SOUR', 150 * k + 1, LIME)

def close(n):
    rect(-200, -200, 740, 1160, '#ffe36a', 0, None)
    candy(270, 470, 4.5 + .2 * sin(n * 6))
    for i in range(5): star(70 + 100 * i, 760 + 20 * sin(n * 5 + i), 16, paper)
    k = pop((n - 1.7) / .25)
    if k > 0: label(270, 880, 'SOUREST', 140 * k + 1, red)

def dare(n):
    room(n)
    actor(150, 470, .8, n, 'worry', [(-130, 240), (40, 150)])
    candy(150 + 40 * .8, 470 + 150 * .8, .8)
    actor(400, 470, .8, n, 'grin', [(-180, 20 + 10 * sin(n * 10)), (130, 240)], role=2)
    k = pop((n - 3.3) / .25)
    if k > 0: label(270, 880, 'I DARE YOU', 100 * k + 1, red)

def popin(n):
    room(n)
    u = ease((n - 4.6) / .35)
    actor(270, 440, .95, n, 'shock' if u < 1 else 'flat', [(lerp(40, 10, u), lerp(160, 60, u)), (-130, 240)])
    if u < 1: candy(270 + lerp(40, 10, u) * .95, 440 + lerp(160, 64, u) * .95, .95)
    k = pop((n - 4.6) / .25)
    if k > 0: label(270, 880, 'POP', 150 * k + 1, LIME)

def squeeze(n):
    room(n)
    pucker(270, 450, 1.05, n)
    k = pop((n - 5.9) / .25)
    if k > 0: label(270, 880, 'SQUEEZE', 140 * k + 1, red)

def water(n):
    room(n)
    pucker(270, 450, 1.05, n, True)
    k = pop((n - 7.15) / .25)
    if k > 0: label(270, 880, 'TEARS', 150 * k + 1, sea)

def hold(n):
    room(n)
    s = secs(n)
    k = pop((n - 8.69 - (s - 1) * .162) / .12) if s else 0
    if s: txt(270, 330, str(s), int(240 * k) + 1, gold, 'impact', ink, 10)
    pucker(270, 560, .6, n, True)
    label(270, 880, 'HOLD ON', 130, red)

def win(n):
    room(n)
    j = 20 * abs(sin(n * 8))
    actor(200, 460 - j, .8, n, 'grin', [(-150, -100), (150, -100)])
    actor(420, 480, .7, n, 'shock', [(-60, 60 + 30 * sin(n * 20)), (60, 60 - 30 * sin(n * 20))], role=2)
    for i in range(4): star(80 + 130 * i, 230 + 20 * sin(n * 5 + i), 18, gold)
    k = pop((n - WIN) / .25)
    if k > 0: label(270, 880, 'YOU WIN', 140 * k + 1, gold)

def another(n):
    room(n)
    u = ease((n - 11.8) / .7)
    actor(150, 470, .8, n, 'shock', [(-130, 240), (130, 240)])
    actor(400, 470, .8, n, 'grin', [(lerp(-60, -170, u), 120), (130, 240)], role=2)
    candy(400 + lerp(-60, -170, u) * .8, 470 + 120 * .8, .9)
    k = pop((n - 11.85) / .25)
    if k > 0: label(270, 880, 'ANOTHER', 140 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe36a', 0, None)
    actor(270, 430, .95, n, 'shock', [(-150, 220), (150, 220)])
    candy(270, 660, 1.6 + .2 * sin(n * 8))
    label(270, 880, 'ROUND TWO', 100, red)

def hud(n):
    hudbadge(115, 62, 'SOUR', '%d%%' % sour(n), 1, '#5aa02a', 90)
    hudbadge(425, 62, 'SECONDS', str(secs(n)), 1, red, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOU ATE', 'THE SOUREST CANDY', 'IN THE WORLD?'], .05, y=178, sizes=[36, 36, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.6, close, (1, 270, 480)),
    (3.2, dare, (1, 270, 480)),
    (4.5, popin, (1, 270, 480)),
    (5.8, squeeze, (1, 270, 480)),
    (7.05, water, (1, 270, 480)),
    (8.6, hold, (1, 270, 480)),
    (9.6, hold, (1, 270, 480)),
    (10.4, win, (1, 270, 480)),
    (11.7, another, (1, 270, 480)),
    (12.9, endshot, (1, 270, 480)),
    (13.9, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 3.0, 4.2, 4.6, 5.3, 6.2, 7.2, 7.9, 8.3, 8.8, 9.2, 9.6, 10.0, 10.6, 11.2, 11.8, 12.4, 13.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=POP, test='test' in sys.argv, sheet_times=times, hud=hud)
