"""Ep49: What if you walked barefoot on hot sand?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Walked Barefoot on Hot Sand'
SKIN = ROLES[0][0]
SAND = '#ffd27a'

def temp(n):
    return int(95 + n * 6.5)

def beach(n, horizon=420):
    rect(-200, -200, 740, 1160, sky, 0, None)
    dot(440, 150, 60, '#fff1a0')
    for i in range(10): line([(440 + 80 * cos(i * .63 + n), 150 + 80 * sin(i * .63 + n)), (440 + 105 * cos(i * .63 + n), 150 + 105 * sin(i * .63 + n))], gold, 8)
    rect(-200, horizon - 90, 740, horizon, '#2fa8d8', 0, None)
    rect(-200, horizon, 740, 1160, SAND, 0, None)
    for i in range(14): dot((i * 131) % 560 - 10, horizon + 40 + (i * 71) % 600, 4, '#e8b45a')

def steam(x, y, n, k=1, c='#ffffff'):
    for i in range(3):
        ph = (n * 2 + i * .33) % 1
        xx = x + (i - 1) * 40 * k
        curve((xx, y - 10), (xx + 20 * k * sin(n * 6 + i), y - 60 * k * ph - 30), (xx, y - 110 * k * ph - 40), c, int(7 * k) + 1)

def foot(x, y, s, glow=0):
    if glow: oval(x, y + 30 * s, 150 * s, 50 * s, mixc(SAND, red, glow), None)
    oval(x, y, 70 * s, 120 * s, SKIN)
    for i in range(5): oval(x - 50 * s + i * 25 * s, y - 125 * s + abs(i - 1.5) * 6 * s, 13 * s, 14 * s, SKIN, ink, 3)

def hook(n):
    beach(n)
    hop = abs(sin(n * 7)) * 50
    actor(270, 520 - hop, .8, n, 'shock', [(-140, 60), (140, 60)], legs=25 * sin(n * 14))
    steam(270, 840, n, 1.2)

def step(n, t0, word, glow_to, col):
    beach(n, 200)
    u = clamp((n - t0) / .4)
    foot(270, lerp(380, 620, u), 1.6, glow=glow_to * clamp((n - t0 - .4) / .4))
    if u >= 1: steam(270, 520, n, 1.4)
    label(270, 880, word, 70, col)

def step1(n): step(n, 3.45, 'FIRST STEP', .5, paper)
def step2(n): step(n, 5.35, 'SECOND STEP', 1.0, gold)

def ouch(n, t0, word, bg, face, flames=False):
    rect(-200, -200, 740, 1160, bg, 0, None)
    if flames:
        for i in range(7):
            x = i * 90; h = 140 + 50 * sin(n * 12 + i)
            poly([(x - 50, 960), (x + 50, 960), (x, 960 - h * 2)], red)
            poly([(x - 30, 960), (x + 30, 960), (x, 960 - h * 1.3)], gold)
    head(270, 470 + 10 * sin(n * 30), 1.3, n, face, gaze=(0, -10))
    k = pop((n - t0) / .25)
    if k > 0: label(270, 830 if not flames else 220 + 0, word, 90 * k + 1, red if not flames else paper)

def hot1(n): ouch(n, 4.55, 'HOT', '#ffb070', 'worry')
def hot2(n): ouch(n, 6.35, 'VERY HOT', '#ff7a50', 'shock', True)

def run(n):
    beach(n)
    actor(270, 520, .8, n, 'shock', [(-160, 80 + 60 * sin(n * 14)), (160, 80 - 60 * sin(n * 14))], legs=40 * sin(n * 16))
    speedlines(n, paper, 8, 300, 900, 120)
    steam(200, 870, n); steam(340, 870, n)
    label(300, 215 + 40, 'RUN!', 90, red)

def far(n):
    beach(n, 360)
    u = clamp((n - 8.5) / 1.8)
    # towel far away
    tx, ty = 430, 470
    rect(tx - 40, ty - 12, tx + 40, ty + 12, red, 4); line([(tx - 40, ty), (tx + 40, ty)], paper, 4)
    line([(tx, ty - 10), (tx, ty - 120)], ink, 6); poly([(tx, ty - 120), (tx - 90, ty - 80), (tx + 90, ty - 80)], '#4f8cff')
    actor(130, 700, .6, n, 'worry', [(-120, 230), (150, -40)], legs=20 * sin(n * 14), gaze=(14, -6))
    line([(240, 640), (360, 520)], red, 8); poly([(360, 520), (330, 525), (355, 550)], red)
    m = int(200 - 30 * u)
    label(370, 330, f'TOWEL: {m} M', 52, paper)
    label(270, 900, 'SO FAR AWAY', 70, gold)

def shadows(n):
    beach(n, 260)
    spots = [(110, 820), (270, 650), (420, 500)]
    for i, (x, y) in enumerate(spots):
        oval(x, y, 110, 40, '#d9a650', None)
        line([(x, y), (x - 20, y - 260)], ink, 8)
        poly([(x - 20, y - 290), (x - 150, y - 220), (x + 110, y - 220)], [red, sea, lilac][i])
    u = clamp((n - 10.5) / 1.7) * 2
    j = min(1, int(u)); f = u - j
    (ax, ay), (bx, by) = spots[j], spots[j + 1]
    x = lerp(ax, bx, f); y = lerp(ay, by, f) - 160 * sin(pi * f) - 150
    actor(x, y, .45, n, 'shock', [(-140, -40), (140, -40)], legs=30)
    label(270, 880, 'SHADOW TO SHADOW', 58, paper)

def towel(n):
    beach(n)
    rect(80, 700, 460, 860, red, 20)
    for i in range(3): line([(80, 730 + i * 50), (460, 730 + i * 50)], paper, 10)
    u = clamp((n - 12.4) / .5)
    actor(270, lerp(300, 470, ease(u)), .8, n, 'shock' if u < 1 else 'grin', [(-150, 100), (150, 100)], legs=10)
    k = pop((n - 13.1) / .25)
    if k > 0: label(300, 215 + 40, 'MADE IT', 80 * k + 1, grass)

def also(n):
    beach(n)
    g = clamp((n - 14.15) / .4)
    rect(80, 700, 460, 860, mixc(red, '#ff3a10', g), 20)
    for i in range(3): line([(80, 730 + i * 50), (460, 730 + i * 50)], mixc(paper, gold, g), 10)
    hop = abs(sin(n * 9)) * 80 * g
    actor(270, 470 - hop, .8, n, 'shock' if g > .3 else 'grin', [(-150, -60 * g + 100 * (1 - g)), (150, -60 * g + 100 * (1 - g))], legs=30 * g * sin(n * 18))
    if g > 0: steam(270, 720, n, 1.5)
    k = pop((n - 14.3) / .25)
    if k > 0: label(300, 215 + 40, 'ALSO HOT', 90 * k + 1, red)

def hud(n):
    t = temp(n)
    hudbadge(115, 62, 'SAND', f'{t}°F', 1, red if t > 130 else gold, 90)
    if n < 3.4:
        title(n, ['WHAT IF YOU WALKED', 'ON HOT SAND?'], .05, y=178, sizes=[40, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.7, hook, (1.15, 270, 470)),
    (3.4, step1, (1, 270, 480)),
    (4.5, hot1, (1, 270, 480)),
    (5.3, step2, (1, 270, 480)),
    (6.3, hot2, (1, 270, 480)),
    (7.4, run, (1.05, 270, 520)),
    (8.45, far, (1, 270, 480)),
    (10.45, shadows, (1, 270, 480)),
    (12.3, towel, (1, 270, 480)),
    (14.0, also, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.2, 3.8, 4.3, 5.0, 5.6, 6.2, 7.0, 7.6, 8.2, 9.0, 9.6, 10.2, 10.8, 11.6, 12.4, 13.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=14.15, test='test' in sys.argv, sheet_times=times, hud=hud)
