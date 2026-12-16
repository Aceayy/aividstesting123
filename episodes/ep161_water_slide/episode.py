"""Ep161: What if you went down the tallest water slide in the park?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Went Down the Tallest Water Slide in the Park'
GO = 8.96
LAND = 12.4
POOL = '#5ac8f0'
ROLES.append(('#c98a6a', '#2a1e2a', red, '#a8282d'))
GUARD = len(ROLES) - 1

def stairs(n):
    if n < 5.2: return int(min(200, n * 38))
    return 200
def speed(n):
    if n < GO: return 0
    if n < 11.66: return int(lerp(5, 45, clamp((n - GO) / 1.2)))
    if n < LAND: return int(lerp(45, 20, (n - 11.66) / .74))
    return 0

def sky_bg(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    oval(100 + 20 * sin(n * .5), 200, 60, 20, 'white', None); oval(430, 300, 70, 22, 'white', None)

def staircase(n, scroll):
    for i in range(-2, 14):
        y = 900 - i * 80 + (scroll * 80) % 80
        x = 60 + i * 30 - (scroll * 30) % 30
        rect(x - 200, y, x + 250, y + 20, '#e0e0e8', 4, ink, 3)
    line([(380, -200), (380, 1160)], '#9aa0b0', 10)

def climber(n, x, y, s, m):
    actor(x, y, s, n, m, [(120, -40), (-150, 200)], legs=30 * sin(n * 10))

def hook(n):
    sky_bg(n)
    staircase(n, n * 3)
    climber(n, 230, 540, .75, 'worry')
    for i in range(3): sweat(150 + 80 * i, 430, n + i)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'TALLEST', 150 * k + 1, red)

def tube(n, scale=1.0, kid=False):
    sky_bg(n)
    rect(-200, 880, 740, 1160, grass, 0, None)
    for i in range(7):
        y = 880 - i * 120
        line([(120, y), (120, y - 120)], '#9aa0b0', 10); line([(420, y), (420, y - 120)], '#9aa0b0', 10)
    pts = []
    for i in range(40):
        t = i / 39
        pts.append((270 + 170 * sin(t * 9), 120 + 760 * t))
    line(pts, '#ff8a3a', 46); line(pts, '#ffb06a', 26)

def tower(n):
    tube(n)
    k = pop((n - 1.7) / .25)
    if k > 0: label(270, 880, 'WATER SLIDE', 100 * k + 1, sea)

def climb(n):
    sky_bg(n)
    staircase(n, n * 4)
    climber(n, 250, 470, .85, 'squint')
    for i in range(3): sweat(160 + 90 * i, 350, n + i)
    k = pop((n - 3.9) / .25)
    if k > 0: label(270, 880, '200 STAIRS', 110 * k + 1, gold)

def lookdown(n):
    rect(-200, -200, 740, 1160, grass, 0, None)
    for i in range(6):
        x = 60 + i * 90
        rect(x - 15, 200 + (i * 47) % 500, x + 15, 230 + (i * 47) % 500, '#4aa83a', 4, None)
    s = 1 + .05 * sin(n * 3)
    rect(220 * s, 420, 320 * s, 500, POOL, 10, ink, 3)
    line([(250, 300), (270, 430)], '#ff8a3a', 14)
    for i in range(5): dot(150 + i * 60, 600 + 20 * sin(i), 6, ink)
    oval(270, 470, 260, 260, None, ink, 0) if False else None
    k = pop((n - 5.45) / .25)
    if k > 0: label(270, 880, 'LOOK DOWN', 120 * k + 1, red)

def shaking(n):
    sky_bg(n)
    rect(-200, 700, 740, 1160, '#e0e0e8', 0, ink, 4)
    oval(400, 690, 100, 40, '#ff8a3a')
    j = 8 * sin(n * 50)
    actor(240 + j, 400, .9, n, 'shock', [(-130, 240), (130, 240)], legs=14 * sin(n * 50))
    k = pop((n - 6.45) / .25)
    if k > 0: label(270, 880, 'SHAKING', 140 * k + 1, red)

def guard(n):
    sky_bg(n)
    rect(-200, 700, 740, 1160, '#e0e0e8', 0, ink, 4)
    actor(130, 470, .7, n, 'shock', [(-130, 240), (130, 240)])
    actor(390, 430, .85, n, 'flat', [(-170, -20), (130, 240)], role=GUARD)
    dot(390, 430 + 70 * .85, 8, gold)
    k = pop((n - 7.7) / .25)
    if k > 0: label(270, 880, 'GO', 150 * k + 1, red)

def slide(n):
    rect(-200, -200, 740, 1160, '#ff8a3a', 0, None)
    for i in range(10):
        y = (i * 110 + n * 1400) % 1300 - 200
        curve((-200, y), (270, y + 80), (740, y), '#ffb06a', 30)
    for i in range(8):
        dot(100 + i * 50, 700 + 30 * sin(n * 20 + i), 10, POOL)
    actor(270, 420, .9, n, 'shock', [(-150, -120), (150, -120)], tilt=-8)
    speedlines(n, paper, 8, 100, 900, 180)
    k = pop((n - GO) / .25)
    if k > 0: label(270, 880, 'WHOOSH', 150 * k + 1, paper)

def fly(n):
    sky_bg(n)
    u = clamp((n - 10.3) / 1.4)
    tr(0, 0, 1)
    line([(-200, 780), (60, 780)], '#ff8a3a', 46)
    tr()
    actor(lerp(170, 360, u), 430 - 120 * sin(u * 3.14), .75, n, 'shock', [(-150 + 30 * sin(n * 20), -120), (150, -120 + 30 * sin(n * 20))], legs=25 * sin(n * 14), tilt=20 * u)
    k = pop((n - 10.3) / .25)
    if k > 0: label(270, 880, 'AIRBORNE', 130 * k + 1, gold)

def kiddie(n):
    sky_bg(n)
    rect(-200, 640, 740, 1160, '#f6e6c4', 0, None)
    oval(270, 720, 240, 70, POOL, ink, 6)
    for x in (130, 410):
        actor(x, 610, .45, n, 'shock', [(-130, 240), (130, 240)], role=4)
    u = clamp((n - 11.86) / .55)
    actor(270, lerp(-100, 520, u * u), .6, n, 'shock', [(-150, -120), (150, -120)])
    k = pop((n - 11.9) / .25)
    if k > 0: label(270, 880, 'KIDDIE POOL', 100 * k + 1, POOL)

def splash(n, end=False):
    sky_bg(n)
    rect(-200, 640, 740, 1160, '#f6e6c4', 0, None)
    oval(270, 720, 240, 70, POOL, ink, 6)
    for x in (110, 430):
        actor(x, 610, .45, n, 'flat', [(-130, 240), (130, 240)], role=4)
    actor(270, 520, .6, n, 'flat', [(-150, 200), (150, 200)])
    rect(70, 700, 470, 800, POOL, 0, None)
    oval(270, 720, 240, 70, None, ink, 6)
    tr(380, 700, 1); oval(0, 0, 26, 20, gold); oval(18, -20, 14, 13, gold); poly([(30, -22), (44, -18), (30, -14)], '#ff8a3a', ink, 2); tr()
    if n < LAND + .6:
        burst(270, 700, (n - LAND) * 2, paper, 60, 200)
    if end: label(270, 230, 'OOPS', 150, red)
    else:
        k = pop((n - LAND) / .2)
        if k > 0: label(270, 230, 'SPLASH', 150 * k + 1, sea)

def splash1(n): splash(n)
def splash2(n): splash(n, True)

def hud(n):
    hudbadge(115, 62, 'STAIRS', str(stairs(n)), 1, sea, 90)
    hudbadge(425, 62, 'SPEED', '%d MPH' % speed(n), 1, red, 90)
    if n < 3.4:
        title(n, ['WHAT IF YOU WENT DOWN', 'THE TALLEST', 'WATER SLIDE?'], .05, y=178, sizes=[32, 40, 40], cols=[paper, gold, paper])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.6, tower, (1, 270, 480)),
    (3.7, climb, (1, 270, 480)),
    (5.3, lookdown, (1, 270, 480)),
    (6.3, shaking, (1, 270, 480)),
    (7.55, guard, (1, 270, 480)),
    (8.85, slide, (1, 270, 480)),
    (10.2, fly, (1, 270, 480)),
    (11.75, kiddie, (1, 270, 480)),
    (12.35, splash1, (1, 270, 480)),
    (13.6, splash2, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.8, 3.6, 4.4, 5.0, 5.6, 6.4, 7.2, 7.8, 8.4, 9.0, 9.6, 10.2, 10.6, 11.0, 11.4, 11.9, 12.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=LAND, test='test' in sys.argv, sheet_times=times, hud=hud)
