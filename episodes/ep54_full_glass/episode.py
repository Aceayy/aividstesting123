"""Ep54: What if you had to carry a full glass of water?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Carry a Full Glass of Water'
WATER = '#6ec8ff'

def water_pct(n):
    if n < 6.5: return 100
    if n < 14.5: return 97
    return max(20, int(97 - (n - 14.5) * 150))

def dist(n):
    if n < 4.9: return 5.0
    return max(0.0, 5.0 - (n - 4.9) / 7.4 * 5.0)

def kitchen(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#c4ecff', 8)
    rect(-200, 800, 740, 1160, '#e0a070', 0)
    for i in range(-3, 12): line([(i * 80, 800), (i * 80 - 60, 1160)], '#c98a5a', 4)

def glass(x, y, s, n, level=1.0, slosh=1.0):
    top = y - 120 * s; bot = y + 120 * s
    wl = bot - 240 * s * level
    a = 10 * s * slosh * sin(n * 9)
    poly([(x - 70 * s, wl - a), (x + 70 * s, wl + a), (x + 55 * s, bot), (x - 55 * s, bot)], WATER, None)
    line([(x - 75 * s, top), (x - 55 * s, bot), (x + 55 * s, bot), (x + 75 * s, top)], ink, max(3, int(7 * s)))
    line([(x - 40 * s, top + 30 * s), (x - 30 * s, bot - 40 * s)], '#ffffff', max(2, int(6 * s)))

def carrier(x, y, s, n, face='worry', legs=0, gl=True, slosh=1.0):
    actor(x, y, s, n, face, [(-70, 235), (70, 235)], legs=legs, gaze=(0, 14))
    if gl: glass(x, y + 200 * s, .5 * s / .85, n, 1.0, slosh)

def hook(n):
    kitchen(n)
    carrier(270, 470, .85, n, 'worry', legs=12 * sin(n * 5))
    for i in range(3): dot(240 + 30 * i, 600 - 10 * abs(sin(n * 6 + i)), 5, WATER)

def close(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    glass(270, 580, 1.5, n, .98, 1.5)
    for d in (-1, 1): oval(270 + d * 130, 660, 50, 45, ROLES[0][0])
    label(270, 880, 'FULL TO THE BRIM', 60, '#4f8cff')

def fill(n):
    kitchen(n)
    u = clamp((n - 3.2) / 1.5)
    rect(200, 120, 340, 160, '#a0a0b0', 10); rect(310, 120, 340, 230, '#a0a0b0', 8)
    if u < 1: line([(325, 230), (325, 560 - 300 * u)], WATER, 18)
    glass(320, 600, 1.2, n, .1 + .88 * u, .3)
    k = pop((n - 4.1) / .25)
    if k > 0: label(270, 880, 'TO THE VERY TOP', 64 * k + 1, paper)

def step(n):
    kitchen(n)
    u = clamp((n - 5.1) / .8)
    carrier(270, 470, .85, n, 'worry', legs=30 * sin(u * pi))
    k = pop((n - 5.4) / .25)
    if k > 0: label(270, 900, 'ONE STEP', 70 * k + 1, paper)

def drop(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    glass(270, 420, 1.5, n, .98, 1.0)
    u = clamp((n - 6.5) / .7)
    dx, dy = 380, 260 + 500 * u * u
    if u < 1: poly([(dx, dy - 30), (dx - 18, dy + 10), (dx + 18, dy + 10)], WATER); dot(dx, dy + 10, 18, WATER)
    else:
        oval(380, 780, 70, 14, WATER, None)
        for i in range(5): dot(320 + i * 30, 750 - 20 * sin(i), 6, WATER)
    k = pop((n - 7.0) / .25)
    if k > 0: label(270, 900, 'A DROP SPILLS', 64 * k + 1, red)

def slow(n, word, t0, snail=False):
    kitchen(n)
    carrier(270, 470, .85, n, 'squint', legs=8 * sin(n * 2), slosh=.4)
    if snail:
        x = 80 + (n - t0) * 30
        oval(x, 770, 50, 30, '#c094ff'); oval(x, 760, 30, 30, '#ffca44'); dot(x + 50, 775, 12, '#9ee07a')
        line([(x + 55, 765), (x + 65, 735)], ink, 3)
        label(x + 20, 700, 'SNAIL', 30, paper)
    k = pop((n - t0 - .1) / .25)
    if k > 0: label(270, 220 + 0, word, 80 * k + 1, gold)

def slow1(n): slow(n, 'SLOWER', 7.8)
def slow2(n): slow(n, 'SLOWER.', 9.2, True)

def breathe(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    head(270, 460, 1.3, n, 'flat', gaze=(0, 14))
    for d in (-1, 1): oval(270 + d * 95, 540, 40, 34, '#ff9a8a', None)
    glass(270, 830, .8, n, .97, .2)
    k = pop((n - 10.4) / .25)
    if k > 0: label(270, 220 + 0, "DON'T BREATHE", 68 * k + 1, red)

def table(n):
    kitchen(n)
    rect(330, 600, 600, 640, '#af633c', 6); rect(350, 640, 380, 800, '#af633c', 4)
    u = clamp((n - 11.9) / 1.0)
    carrier(lerp(120, 250, u), 470, .85, n, 'squint' if u < 1 else 'grin', legs=8 * sin(n * 3) * (1 - u), slosh=.3)
    k = pop((n - 12.6) / .25)
    if k > 0: label(270, 900, 'MADE IT', 80 * k + 1, grass)

def put(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    rect(-200, 700, 740, 760, '#af633c', 8)
    u = ease(clamp((n - 13.35) / .8))
    glass(270, lerp(430, 580, u), 1.3, n, .97, .2)
    oval(160, lerp(500, 650, u), 50, 45, ROLES[0][0]); oval(380, lerp(500, 650, u), 50, 45, ROLES[0][0])
    label(270, 220, 'GENTLY...', 70, paper)

def spill(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    rect(-200, 700, 740, 760, '#af633c', 8)
    u = clamp((n - 14.5) / .5)
    glass(270, 580, 1.3, n, .97 - .5 * u, 3.0)
    for i in range(10):
        a = -pi / 2 + (i - 4.5) * .3
        r = 260 * u
        dot(270 + r * cos(a) * 1.4, 440 + r * sin(a) + 200 * u * u, 16, WATER)
    if u > .3: oval(270, 700, 320 * u, 30, WATER, None)
    k = pop((n - 14.8) / .2)
    if k > 0: label(270, 220, 'SPILLS ANYWAY', 70 * k + 1, red)

def wet(n):
    kitchen(n)
    actor(270, 470, .85, n, 'shock', [(-150, 60), (150, 60)])
    for i in range(6): dot(180 + i * 35, 600 + 25 * ((n * 3 + i * .3) % 1) * 4, 7, WATER)
    oval(270, 830, 260, 40, WATER, None)
    rect(-200, 805, 740, 815, '#c98a5a', 0, None) if False else None
    label(270, 220, 'HOW?!', 90, red)

def hud(n):
    hudbadge(115, 62, 'WATER', f'{water_pct(n)}%', 1, '#4f8cff', 90)
    hudbadge(425, 62, 'TABLE', f'{dist(n):.1f} M', 1, grass, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU CARRIED', 'A FULL GLASS?'], .05, y=178, sizes=[40, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.6, close, (1, 270, 480)),
    (3.1, fill, (1, 270, 480)),
    (4.9, step, (1, 270, 480)),
    (6.35, drop, (1, 270, 480)),
    (7.7, slow1, (1, 270, 480)),
    (9.15, slow2, (1, 270, 480)),
    (10.2, breathe, (1, 270, 480)),
    (11.85, table, (1, 270, 480)),
    (13.3, put, (1, 270, 480)),
    (14.4, spill, (1, 270, 480)),
    (15.6, wet, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 4.8, 5.6, 6.4, 7.2, 7.8, 8.6, 9.4, 10.2, 11.0, 11.6, 12.4, 13.0, 13.8, 14.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=14.5, test='test' in sys.argv, sheet_times=times, hud=hud)
