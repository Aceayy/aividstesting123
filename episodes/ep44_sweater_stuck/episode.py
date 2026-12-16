"""Ep44: What if your sweater got stuck on your head?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Sweater Got Stuck on Your Head'
KNIT = sea

def room(n, wall='#ffd9a8'):
    rect(-200, -200, 740, 1160, wall, 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#f5c993', 8)
    rect(-200, 800, 740, 1160, '#c48a5a', 0)
    rect(-200, 790, 740, 812, '#8a5a3a', 0, None)

def hood(x, y, s, n, stage=1.0):
    """sweater blob covering the head. stage 0 = just the neck hole, 1 = whole head."""
    tr(x, y, s)
    hy = lerp(-120, 0, stage)
    hh = lerp(70, 150, stage)
    oval(0, hy, 140, hh, KNIT)
    for i in range(-3, 4): line([(i * 34, hy - hh * .8), (i * 34, hy + hh * .8)], deep, 5)
    oval(0, hy - hh * .2 + 8 * sin(n * 9), 40, 12, deep, None)
    tr()

def stuck_guy(x, y, s, n, up=True, tilt=0, stage=1.0):
    hands = [(-110, -210 + 15 * sin(n * 10)), (110, -210 + 15 * sin(n * 10 + 1))] if up else [(-120, 230), (120, 230)]
    actor(x, y, s, n, 'shock', hands, legs=22 * sin(n * 9), tilt=tilt)
    hood(x + tilt, y, s, n, stage)

def hook(n):
    room(n)
    stuck_guy(270, 560, .8, n, stage=.7 + .1 * sin(n * 6))
    speedlines(n, paper, 6, 300, 800, 80)

def pull(n):
    room(n)
    u = clamp((n - 2.8) / 1.0)
    actor(270, 470, .85, n, 'grin' if u < .5 else 'worry', [(-100, -170), (100, -170)], legs=0)
    hood(270, 470, .85, n, u * .6)
    label(270, 860, 'PULL IT OVER', 64, paper)

def halfway(n):
    room(n)
    stuck_guy(270, 470, .85, n, stage=.6)
    k = pop((n - 4.1) / .25)
    if k > 0: label(300, 215, 'STOPS HALFWAY', 64 * k + 1, red)
    if n > 4.3: sweat(430, 330, n)

def arms(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    stuck_guy(270, 560, 1.05, n, stage=1.0)
    label(270, 880, 'ARMS STUCK UP', 64, gold)

def dark(n):
    rect(-200, -200, 740, 1160, '#0f5a63', 0, None)
    for i in range(-4, 14): line([(i * 50 + 10 * sin(n * 3 + i), -200), (i * 50, 1160)], '#0a4850', 12)
    for i in range(6):
        a = n * 1.5 + i
        dot(270 + 180 * cos(a), 480 + 260 * sin(a * 1.3), 6, '#3fd6c9')
    label(270, 480, "CAN'T SEE", 84, paper)
    label(270, 640, '(ANYTHING)', 44, '#3fd6c9')

def spin(n):
    room(n)
    a = (n - 9.0) * 14
    stuck_guy(270, 470, .85, n, tilt=60 * sin(a))
    for i in range(8):
        r = 300; b = a * .5 + i * pi / 4
        curve((270 + r * cos(b), 520 + r * sin(b)), (270 + r * cos(b + .3), 520 + r * sin(b + .3)), (270 + r * cos(b + .6), 520 + r * sin(b + .6)), paper, 10)
    label(300, 215, 'SPIN!', 80, gold)

def wall(n):
    room(n, '#ffc98a')
    rect(400, -200, 740, 800, '#b77a52', 0)
    for r in range(12):
        for c in range(3): rect(400 + c * 120 + (r % 2) * 60, -200 + r * 85, 520 + c * 120 + (r % 2) * 60, -115 + r * 85, None, 0, '#8a5a3a', 5)
    u = clamp((n - 9.95) / .5)
    bonk = n > 10.45
    x = lerp(120, 230, u) - (30 * clamp((n - 10.45) / .3) if bonk else 0)
    stuck_guy(x, 470, .85, n, tilt=-15 if bonk else 0)
    if bonk:
        burst(395, 380, n, gold, 40, 140)
        for i in range(3): star(330 + 60 * cos(n * 5 + i * 2.1), 250 + 30 * sin(n * 5 + i * 2.1), 22)
        label(270, 860, 'BONK', 90 * pop((n - 10.45) / .2) + 1, red)

def lamp(n):
    room(n)
    u = clamp((n - 11.5) / .6)
    ang = u * 1.45
    bx, by = 380, 790
    tx, ty = bx + 360 * sin(ang), by - 360 * cos(ang)
    line([(bx, by), (tx, ty)], ink, 20); line([(bx, by), (tx, ty)], '#a0a0b0', 12)
    rect(bx - 60, by - 20, bx + 60, by + 10, '#a0a0b0', 10)
    poly([(tx - 80 * cos(ang) - 30 * sin(ang), ty - 80 * sin(ang) + 30 * cos(ang)),
          (tx + 80 * cos(ang) - 30 * sin(ang), ty + 80 * sin(ang) + 30 * cos(ang)),
          (tx + 50 * cos(ang) + 60 * sin(ang), ty + 50 * sin(ang) - 60 * cos(ang)),
          (tx - 50 * cos(ang) + 60 * sin(ang), ty - 50 * sin(ang) - 60 * cos(ang))], gold)
    stuck_guy(170, 470, .8, n, tilt=20 * sin(n * 5))
    if u >= 1:
        burst(700 if False else 600, 760, n, paper, 30, 110)
        label(300, 215, 'CRASH', 84 * pop((n - 12.1) / .2) + 1, red)

def brother(n):
    room(n)
    stuck_guy(380, 470, .8, n)
    u = clamp((n - 12.9) / 1.2)
    actor(lerp(-60, 140, u), 560, .62, n, 'flat', [(-110, 230), (110, 230)], role=4, legs=20 * sin(n * 8) * (1 - u), gaze=(14, 0))
    label(300, 215, 'LITTLE BROTHER', 60, paper)

def photo(n):
    room(n)
    stuck_guy(380, 470, .8, n)
    actor(140, 560, .62, n, 'grin', [(-110, 230), (150, -60)], role=4, gaze=(14, -6))
    phone(235, 520, .3)
    f = clamp(1 - (n - 14.6) / .35) if n > 14.6 else 0
    if f > 0: rect(-200, -200, 740, 1160, '#ffffff', 0, None) if f > .7 else burst(240, 520, n, paper, 30, 160)
    if n > 14.7: label(300, 215, 'CLICK', 84, gold)

def leaves(n):
    room(n)
    stuck_guy(380, 470, .8, n)
    u = clamp((n - 15.4) / 1.0)
    actor(lerp(140, -120, u), 560, .62, n, 'grin', [(-110, 230), (110, 230)], role=4, legs=20 * sin(n * 8), gaze=(-14, 0))
    k = pop((n - 15.6) / .25)
    if k > 0: label(300, 215, 'AND LEAVES', 70 * k + 1, red)

def posted(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    rect(110, 180, 430, 820, ink, 40)
    rect(130, 230, 410, 770, sky, 10)
    stuck_guy(270, 430, .5, n)
    k = pop((n - 16.15) / .25)
    if k > 0: label(270, 720, 'POSTED', 70 * k + 1, red)
    for i in range(3):
        u = clamp((n - 16.2 - i * .15) / .6)
        if u > 0: txt(200 + i * 70, 700 - 300 * u, '+1', 40, red, 'impact', paper)

def hud(n):
    s = min(99, int(n * 6.2))
    hudbadge(115, 62, 'STRUGGLE', f'{s}%', 1, red if s > 50 else gold, 100)
    if n < 2.6:
        title(n, ['WHAT IF YOUR SWEATER', 'GOT STUCK?'], .05, y=178, sizes=[38, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 480)),
    (1.4, hook, (1.25, 270, 470)),
    (2.75, pull, (1, 270, 480)),
    (3.95, halfway, (1.05, 270, 470)),
    (5.3, arms, (1, 270, 480)),
    (7.3, dark, (1, 270, 480)),
    (9.0, spin, (1, 270, 480)),
    (9.95, wall, (1, 270, 480)),
    (11.35, lamp, (1, 270, 480)),
    (12.9, brother, (1, 270, 480)),
    (14.4, photo, (1, 270, 480)),
    (15.35, leaves, (1, 270, 480)),
    (16.05, posted, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 3.2, 3.8, 4.6, 5.8, 7.0, 7.8, 9.4, 10.2, 10.8, 11.8, 12.4, 13.4, 14.2, 14.8, 15.2, 15.8, 16.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=10.45, test='test' in sys.argv, sheet_times=times, hud=hud)
