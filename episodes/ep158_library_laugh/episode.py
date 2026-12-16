"""Ep158: What if you couldn't stop laughing in the library?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = "What If You Couldn't Stop Laughing in the Library"
SNORT = 7.5

def laugh(n):
    if n < 3.03: return int(10 + n * 4)
    if n < SNORT: return int(lerp(22, 99, (n - 3.03) / 4.5))
    if n < 10.78: return 99
    if n < 12.06: return int(lerp(99, 40, (n - 10.78) / 1.2))
    return int(min(100, lerp(40, 100, (n - 12.06) / .8)))
def shh(n): return 0 if n < 8.96 else (1 if n < 10.78 else 2)

def lib(n):
    rect(-200, -200, 740, 1160, '#f3e2c4', 0, None)
    for row in range(4):
        y = 120 + row * 150
        rect(-200, y + 120, 740, y + 136, '#8a5a3a', 0, None)
        for i in range(16):
            x = -180 + i * 48
            rect(x, y + 30 + (i * 7) % 30, x + 36, y + 120, (red, sea, gold, lilac, grass, pink)[(i + row) % 6], 3, ink, 3)
    rect(-200, 760, 740, 1160, '#c98a5a', 0, None)

def tbl(y=650):
    rect(-40, y, 580, y + 34, '#a86a3a', 8)

def puff(x, y, s, n, red_=0.0):
    j = 4 * sin(n * 50)
    actor(x + j, y, s, n, 'squint', [(-130, 240), (130, 240)])
    c = mixc('#ffb67d', '#ff6a6a', red_)
    for d in (-1, 1): oval(x + j + d * 62 * s, y + 52 * s, 34 * s, 30 * s, c, ink, 4)
    line([(x + j - 14 * s, y + 60 * s), (x + j + 14 * s, y + 60 * s)], ink, 6 * s)

def silly(x, y, s, n, role=2):
    actor(x, y, s, n, 'shock', [(-60, -40), (60, -40)], role=role, gaze=(0, -6))
    oval(x, y + 90 * s, 18 * s, 22 * s, '#ff7aa0', ink, 4)

def hook(n):
    lib(n)
    puff(270, 560, .85, n, .6)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, "DON'T LAUGH", 96 * k + 1, red)

def table_scene(n):
    lib(n)
    rect(190, 330, 350, 390, paper, 6); txt(270, 360, 'QUIET', 34, ink, 'impact')
    actor(130, 500, .65, n, 'smile', [(-60, 200), (60, 200)])
    actor(410, 500, .65, n, 'smile', [(-60, 200), (60, 200)], role=2)
    tbl()
    k = pop((n - 1.6) / .25)
    if k > 0: label(270, 880, 'LIBRARY', 150 * k + 1, sea)

def face(n):
    lib(n)
    silly(270, 430, 1.0 + .03 * sin(n * 8), n)
    k = pop((n - 3.05) / .25)
    if k > 0: label(270, 880, 'SILLY FACE', 110 * k + 1, pink)

def hold(n):
    lib(n)
    j = 3 * sin(n * 40)
    actor(270 + j, 450, .95, n, 'squint', [(-130, 240), (130, 240)])
    for i in range(3): sweat(170 + 100 * i, 260, n + i)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 880, 'HOLD IT', 140 * k + 1, red)

def puffs(n):
    lib(n)
    puff(270, 450, 1.0, n, clamp((n - 6.1) / 1.2))
    k = pop((n - 6.15) / .25)
    if k > 0: label(270, 880, 'PUFF', 150 * k + 1, red)

def snort(n):
    rect(-200, -200, 740, 1160, '#ffd36a', 0, None)
    actor(270, 450, .95, n, 'shock', [(-130, 240), (130, 240)])
    k = pop((n - SNORT) / .2)
    if n > SNORT: burst(270, 485, (n - SNORT) * 2.5, paper, 30, 90)
    if k > 0: label(270, 880, 'SNORT', 150 * k + 1, red)

def stare(n):
    lib(n)
    u = ease((n - 9.0) / .5)
    actor(lerp(330, 300, u), 440 + 30 * u, 1.0, n, 'flat', [(-130, 240), (130, 240)], role=3, gaze=(-10, 4), tilt=-6 * u)
    actor(90, 560, .55, n, 'shock', [(-130, 240), (130, 240)])
    k = pop((n - 9.0) / .25)
    if k > 0: label(270, 880, 'STARE', 150 * k + 1, red)

def cover(n):
    lib(n)
    j = 3 * sin(n * 40)
    actor(270 + j, 450, .95, n, 'squint', [(-40, 70), (40, 70)])
    k = pop((n - 10.8) / .25)
    if k > 0: label(270, 880, 'SHHH', 150 * k + 1, sea)

def again(n):
    lib(n)
    silly(270, 430, 1.05, n)
    for i in range(4): star(90 + 120 * i, 250 + 20 * sin(n * 6 + i), 14, gold)
    k = pop((n - 12.1) / .25)
    if k > 0: label(270, 880, 'AGAIN', 150 * k + 1, pink)

def endshot(n):
    lib(n)
    puff(270, 450, 1.05, n, 1)
    for i in range(3): sweat(160 + 110 * i, 250, n + i)
    label(270, 880, 'NOT AGAIN', 110, red)

def hud(n):
    hudbadge(115, 62, 'LAUGH', '%d%%' % laugh(n), 1, red, 90)
    hudbadge(425, 62, 'SHHH', str(shh(n)), 1, sea, 90)
    if n < 2.55:
        title(n, ["WHAT IF YOU COULDN'T", 'STOP LAUGHING', 'IN THE LIBRARY?'], .05, y=178, sizes=[32, 38, 38], cols=[paper, gold, paper])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.5, table_scene, (1, 270, 480)),
    (2.95, face, (1, 270, 480)),
    (4.75, hold, (1, 270, 480)),
    (6.0, puffs, (1, 270, 480)),
    (7.35, snort, (1, 270, 480)),
    (8.85, stare, (1, 270, 480)),
    (10.65, cover, (1, 270, 480)),
    (11.95, again, (1, 270, 480)),
    (13.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.2, 7.8, 8.4, 9.0, 9.6, 10.2, 10.8, 11.4, 12.0, 12.6, 13.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=SNORT, test='test' in sys.argv, sheet_times=times, hud=hud)
