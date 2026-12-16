"""Ep104: What if you played hide and seek and found the perfect spot?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Found the Perfect Hide and Seek Spot'
FORGOT = 18.7
DARK = 13.1

def hiding(n):
    if n < 4.8: return '0 MIN'
    return f'{int((n - 4.8) * 8)} MIN'

def hunger(n):
    return min(100, int(15 + n * 5))

def room(n, dark=0.0):
    rect(-200, -200, 740, 1160, mixc('#ffd9a8', '#1e1b3a', dark), 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], mixc('#f5c993', '#26224a', dark), 8)
    rect(-200, 820, 740, 1160, mixc('#c9805a', '#2a2440', dark), 0)

def basket(x, y, s, front=True):
    c = '#e0b070'
    rect(x - 130 * s, y - 120 * s, x + 130 * s, y + 120 * s, c, 20)
    for i in range(5): line([(x - 120 * s, y - 90 * s + i * 50 * s), (x + 120 * s, y - 90 * s + i * 50 * s)], '#b88a48', 5)
    for i in range(6): line([(x - 100 * s + i * 40 * s, y - 115 * s), (x - 100 * s + i * 40 * s, y + 115 * s)], '#c89a58', 3)
    rect(x - 140 * s, y - 130 * s, x + 140 * s, y - 100 * s, '#b88a48', 12)

def clothes_top(x, y, s, n):
    for i, c in enumerate([red, sea, gold, '#9f7bff']):
        oval(x - 80 * s + i * 55 * s, y - 120 * s + 6 * sin(n * 2 + i), 40 * s, 22 * s, c)

def peek(x, y, s, n, m='squint', g=(0, 0), sock=True):
    head(x, y - 195 * s, .8 * s, n, m, gaze=g)
    basket(x, y, s)
    clothes_top(x, y, s, n)
    if sock: rect(x - 20 * s, y - 345 * s, x + 60 * s, y - 315 * s, red, 10)

def hook(n):
    room(n)
    peek(270, 600, 1.3, n, 'shock', (18 * sin(n * 6), 0))

def counting(n, t0=1.3, show=False):
    room(n)
    rect(380, 200, 560, 820, '#f2c29a', 0)
    actor(300, 440, .78, n, 'sleep', [(-40, -20), (40, -20)], role=2, gaze=(0, 0), talk=True)
    if show:
        num = min(10, max(1, int((n - 5.9) / 1.5 * 10) + 1))
        k = pop(((n - 5.9) % .15) / .1)
        label(270, 220, str(num), 150, gold)

def counting1(n): counting(n)
def counting2(n): counting(n, show=True)

def wide(n):
    room(n)
    basket(400, 700, .8)
    clothes_top(400, 700, .8, n)
    actor(150, 440, .72, n, 'grin', [(-150, 220), (170, 100)], gaze=(16, 6))
    k = pop((n - 2.9) / .25)
    if k > 0: label(270, 880, 'PERFECT SPOT', 90 * k + 1, sea)

def squeeze(n):
    room(n)
    u = clamp((n - 3.9) / 1.4)
    head(270 + 10 * sin(n * 20), 470 + 40 * u, .9, n, 'angry' if u < 1 else 'grin')
    basket(270, 700, 1.1)
    clothes_top(270, 700, 1.1, n)
    k = pop((n - 4.2) / .25)
    if k > 0 and n < 4.95: label(270, 220, 'SQUEEZE', 110 * k + 1, red)

def steps(n):
    room(n)
    basket(150, 720, .8)
    clothes_top(150, 720, .8, n)
    x = 560 - 300 * clamp((n - 7.5) / 1.3)
    for d, ph in ((-1, 0), (1, 3.14)):
        lift = max(0, 40 * sin(n * 10 + ph))
        rect(x + d * 40 - 40, 500, x + d * 40 + 20, 780 - lift, '#48446a', 18)
        rect(x + d * 40 - 50, 760 - lift, x + d * 40 + 50, 800 - lift, paper, 14)
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 220, 'STEP STEP', 100 * k + 1, ink)

def lookaround(n):
    room(n)
    basket(430, 720, .7)
    clothes_top(430, 720, .7, n)
    actor(170, 440, .75, n, 'worry', [(-150, 220), (150, 220)], role=2, gaze=(-16 * sin(n * 3), 0))
    k = pop((n - 9.3) / .25)
    if k > 0: label(270, 220, 'NOT FOUND', 100 * k + 1, red)

def waithour(n):
    room(n)
    clockface(270, 440, 1.4, int(n * 6) % 12, int(n * 120) % 60, n)
    peek(270, 760, .8, n, 'flat', (0, -10))
    k = pop((n - 10.6) / .25)
    if k > 0: label(270, 240, '1 HOUR', 100 * k + 1, red)

def legsleep(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    rect(60, 400, 420, 520, '#48446a', 40)
    rect(380, 380, 500, 540, paper, 30)
    for i in range(8):
        a = n * 6 + i * .8
        star(100 + i * 45, 460 + 70 * sin(a), 10 + 4 * sin(a * 2), gold)
    k = pop((n - 12.0) / .25)
    if k > 0: label(270, 880, 'PINS + NEEDLES', 80 * k + 1, red)

def dark(n):
    u = clamp((n - DARK) / .6)
    room(n, u)
    basket(270, 700, 1.1)
    for d in (-1, 1): dot(270 + d * 30, 560, 12, paper)
    k = pop((n - 13.4) / .25)
    if k > 0: label(270, 220, 'DARK', 120 * k + 1, gold)

def pizza_smell(n):
    room(n, .8)
    peek(270, 740, 1.0, n, 'squint', (-10, 0))
    for i in range(3):
        pts = [(560 - 60 * j, 420 + 30 * i + 20 * sin(n * 5 + j + i)) for j in range(6)]
        line(pts, '#ffd27a', 8)
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 220, 'PIZZA?', 120 * k + 1, gold)

def climb(n):
    room(n, .5)
    u = clamp((n - 15.5) / .7)
    actor(270, 560 - 160 * u, .7, n, 'shock', [(-170, -60), (170, -60)], gaze=(0, 0))
    basket(270, 760, 1.0)
    for i in range(3):
        oval(170 + 90 * i, 640 - 200 * u + 60 * i * u, 40, 20, [red, sea, gold][i])

def dinner(n):
    rect(-200, -200, 740, 1160, '#fff2c8', 0, None)
    rect(-200, 820, 740, 1160, '#c9805a', 0)
    rect(40, 620, 500, 660, '#af633c', 10)
    for x in (70, 450): rect(x, 660, x + 20, 820, '#8a5a3a', 4)
    for i, (x, r) in enumerate([(110, 5), (270, 2), (430, 4)]):
        head(x, 480, .55, n, 'grin', role=r, gaze=(0, 0), talk=int(n * 4 + i) % 2 == 0)
        rect(x - 55, 540, x + 55, 630, ROLES[r][2], 24)
    poly([(200, 600), (340, 600), (270, 560)], '#ffcc55')
    for i in range(3): dot(240 + 30 * i, 590, 8, red)
    k = pop((n - 17.0) / .25)
    if k > 0: label(270, 220, 'DINNER', 120 * k + 1, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    rect(220, 220, 380, 280, red, 20)
    k = pop((n - FORGOT) / .25)
    if k > 0: label(270, 860, 'FORGOTTEN', 110 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'HIDING FOR', hiding(n), 1, sea, 90)
    hudbadge(425, 62, 'HUNGER', f'{hunger(n)}%', 1, red, 90)
    if n < 3.8:
        title(n, ['WHAT IF YOU FOUND THE', 'PERFECT HIDING SPOT?'], .05, y=178, sizes=[36, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, counting1, (1, 270, 480)),
    (2.6, wide, (1, 270, 480)),
    (3.8, squeeze, (1, 270, 480)),
    (5.0, squeeze, (1.2, 270, 560)),
    (5.9, counting2, (1, 270, 480)),
    (7.5, steps, (1, 270, 480)),
    (8.9, lookaround, (1, 270, 480)),
    (10.1, waithour, (1, 270, 480)),
    (11.4, legsleep, (1, 270, 480)),
    (12.9, dark, (1, 270, 480)),
    (14.1, pizza_smell, (1, 270, 480)),
    (15.4, climb, (1, 270, 480)),
    (16.4, dinner, (1, 270, 480)),
    (18.5, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.4, 3.3, 4.3, 5.2, 6.1, 7.0, 7.9, 8.7, 9.6, 10.4, 11.3, 12.1, 13.0, 13.9, 14.7, 15.6, 16.6, 17.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=FORGOT, test='test' in sys.argv, sheet_times=times, hud=hud)
