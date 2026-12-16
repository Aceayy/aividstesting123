"""Ep155: What if your cousin double bounced you on the trampoline?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos, pi
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Cousin Double Bounced You on the Trampoline'
LAUNCH = 7.0
SPLASH = 13.6
POOL = '#5ac8f0'

def b(n, amp): return amp * abs(sin(pi * n / .8))
def height(n):
    if n < 4.04: return b(n, 3)
    if n < LAUNCH: return b(n, 5)
    if n < 9.2: return lerp(0, 60, ease((n - LAUNCH) / 2.2))
    if n < 12.87: return 60 + 3 * sin(n * 2)
    if n < SPLASH: return lerp(60, 0, ((n - 12.87) / .73) ** 2)
    return 0
def bounces(n): return int(n / .8) + 1 if n < LAUNCH else int(LAUNCH / .8) + 1

def yard(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    oval(90, 150, 60, 22, 'white', None); oval(430, 230, 70, 24, 'white', None)
    rect(-200, 560, 740, 620, '#c98a55', 0, None)
    for i in range(-2, 12): rect(i * 60, 520, i * 60 + 40, 620, '#e0a86e', 4)
    rect(-200, 620, 740, 1160, grass, 0, None)

def tramp(dip=0):
    for x in (110, 430): line([(x, 760), (x - 20, 860)], ink, 10)
    curve((90, 760), (270, 760 + dip * 2), (450, 760), '#2a2d3e', 18)
    line([(80, 760), (460, 760)], '#5aa0ff', 10) if dip == 0 else None
    oval(80, 760, 14, 10, '#5aa0ff'); oval(460, 760, 14, 10, '#5aa0ff')

def jumper(n, x, h, s=.7, m='grin', role=0, arms=1):
    y = 760 - 340 * s - h
    hands = [(-150, -80), (150, -80)] if arms else [(-150, 160), (150, 160)]
    actor(x, y, s, n, m, hands, role=role, legs=20 * sin(n * 6))

def hook(n):
    yard(n); tramp(10 * abs(sin(pi * n / .8)))
    lim = .45 if n < 2.9 else 1
    jumper(n, 140, 20 + b(n, 140 * lim), .6, 'grin')
    jumper(n, 400, b(n + .4, 80 * lim), .75, 'grin', role=2)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'BOUNCE', 140 * k + 1, red)

def jump(n):
    yard(n); tramp(8 * abs(sin(pi * n / .8)))
    jumper(n, 270, 20 + b(n, 120), .7)
    k = pop((n - 3.3) / .25)
    if k > 0: label(270, 880, 'JUMP', 150 * k + 1, sea)

def higher(n):
    yard(n); tramp(10 * abs(sin(pi * n / .8)))
    jumper(n, 270, 20 + b(n, 200), .6)
    k = pop((n - 4.05) / .25)
    if k > 0: label(270, 880, 'HIGHER', 150 * k + 1, sea)

def cousin(n):
    yard(n)
    u = clamp((n - 5.6) / 1.2)
    hit = n > 6.8
    tramp(40 if hit and n < LAUNCH else 6)
    jumper(n, 160, lerp(160, 0, u) if not hit else 0, .55, 'shock')
    jumper(n, 380, lerp(300, 0, u * u) if not hit else 0, .75, 'grin', role=2, arms=0)
    if hit: burst(270, 780, (n - 6.8) * 3, gold, 40, 140)
    k = pop((n - 5.65) / .25)
    if k > 0: label(270, 880, 'TIMING', 150 * k + 1, red)

def launch(n):
    u = ease((n - LAUNCH) / 2.0)
    rect(-200, -200, 740, 1160, sky, 0, None)
    tr(0, u * 500, 1); yard(n); tramp(); tr()
    jumper(n, 380, u * 500 - 0, .5, 'grin', role=2, arms=0) if False else None
    actor(270, 360, .8, n, 'shock', [(-150, -100), (150, -100)], legs=10)
    speedlines(n, paper, 10, 100, 900, 160)
    k = pop((n - 7.7) / .25)
    if k > 0: label(270, 880, 'LAUNCH', 150 * k + 1, gold)

def aerial(n, pool=False):
    rect(-200, -200, 740, 1160, sky, 0, None)
    tr(0, -110, 1)
    rect(-200, 600, 740, 1160, grass, 0, None)
    rect(-200, 700, 740, 760, '#6a6a78', 0, None)
    for i in range(-1, 7):
        x = i * 100 + 20
        rect(x, 640, x + 60, 690, (paper, '#ffd0a0', '#ffb0c0')[i % 3], 3, ink, 3)
        poly([(x - 6, 640), (x + 30, 612), (x + 66, 640)], red, ink, 3)
    if pool: rect(290, 790, 510, 860, POOL, 14, ink, 5)
    tr()
    oval(120, 300, 70, 22, 'white', None); oval(420, 200, 60, 20, 'white', None)

def street(n):
    aerial(n)
    actor(270, 330 + 15 * sin(n * 3), .7, n, 'grin', [(-160, -40), (160, -40)], legs=12 * sin(n * 3))
    k = pop((n - 9.25) / .25)
    if k > 0: label(270, 880, 'WHOLE STREET', 92 * k + 1, sea)

def pool(n):
    aerial(n, True)
    actor(240, 330 + 15 * sin(n * 3), .7, n, 'shock', [(-160, -40), (150, 200)], gaze=(8, 10))
    k = pop((n - 11.1) / .25)
    if k > 0: label(270, 880, 'POOL', 150 * k + 1, POOL)

def fall(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    u = clamp((n - 12.87) / .73)
    rect(-200, lerp(1300, 700, u), 740, 1300, grass, 0, None)
    rect(140, lerp(1360, 760, u), 400, lerp(1600, 900, u), POOL, 20, ink, 5)
    actor(270, 360, .8, n, 'shock', [(-150, -140), (150, -140)], tilt=8 * sin(n * 10))
    speedlines(n, paper, 10, 100, 900, 160)
    k = pop((n - 12.9) / .25)
    if k > 0: label(270, 880, 'UH OH', 150 * k + 1, red)

def splash(n):
    rect(-200, -200, 740, 1160, '#e6f6ff', 0, None)
    rect(-200, 520, 740, 1160, POOL, 0, None)
    for i in range(6): curve((i * 110 - 40, 600), (i * 110 + 15, 585), (i * 110 + 70, 600), paper, 4)
    u = clamp((n - SPLASH) / .6)
    for i in range(9):
        a = -pi / 2 + (i - 4) * .3
        dot(270 + cos(a) * 260 * u, 500 + sin(a) * 300 * u + 260 * u * u, 18 * (1 - u * .5), paper)
    actor(270, lerp(700, 440, ease((n - SPLASH - .3) / .5)), .8, n, 'shock', [(-150, 200), (150, 200)])
    rect(-200, 560, 740, 1160, POOL, 0, None)
    k = pop((n - SPLASH) / .2)
    if k > 0: label(270, 880, 'SPLASH', 150 * k + 1, sea)

def endshot(n):
    rect(-200, -200, 740, 1160, '#e6f6ff', 0, None)
    rect(-200, 560, 740, 1160, POOL, 0, None)
    actor(170, 470, .75, n, 'flat', [(-150, 200), (150, 200)])
    rect(-200, 590, 740, 1160, POOL, 0, None)
    actor(410, 430, .7, n, 'shock', [(-150, 200), (150, 200)], role=3)
    label(270, 880, 'NEIGHBOR', 130, red)

def hud(n):
    hudbadge(115, 62, 'HEIGHT', '%d FT' % height(n), 1, red, 90)
    hudbadge(425, 62, 'BOUNCES', str(bounces(n)), 1, sea, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOUR COUSIN', 'DOUBLE BOUNCED YOU', 'ON THE TRAMPOLINE?'], .05, y=178, sizes=[32, 34, 34], cols=[paper, gold, paper])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.5, hook, (1, 270, 480)),
    (3.15, jump, (1, 270, 480)),
    (3.95, higher, (1, 270, 480)),
    (5.5, cousin, (1, 270, 480)),
    (7.0, launch, (1, 270, 480)),
    (8.4, launch, (1, 270, 480)),
    (9.15, street, (1, 270, 480)),
    (10.95, pool, (1, 270, 480)),
    (12.8, fall, (1, 270, 480)),
    (13.55, splash, (1, 270, 480)),
    (14.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.4, 3.3, 4.0, 4.7, 5.4, 5.9, 6.4, 7.0, 7.6, 8.3, 9.0, 9.8, 10.4, 11.0, 11.6, 12.2, 12.8, 13.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=SPLASH, test='test' in sys.argv, sheet_times=times, hud=hud)
