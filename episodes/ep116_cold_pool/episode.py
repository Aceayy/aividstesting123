"""Ep116: What if your friends said the pool was warm?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Friends Said the Pool Was Warm'
TOE = 7.95
JUMP = 11.4
ICE = '#cdefff'

def temp(n):
    if n < TOE: return '%d°F' % (60 + int(n * 37) % 30)
    return '41°F'

def brave(n):
    if n < JUMP: return '%d%%' % min(100, int(n * 9))
    return 'FROZEN'

def pool(n, y=620):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    dot(450, 150, 40, '#fff4b7')
    rect(-200, y - 40, 740, y, '#f4f4f4', 4)
    rect(-200, y, 740, 1160, '#3fa9f5', 0, None)
    for i in range(6):
        yy = y + 50 + i * 80
        curve((-200 + (n * 40 % 80), yy), (0, yy + 14 * sin(n * 3 + i)), (740, yy), '#8fd3ff', 6)

def friends(n, m='grin', y=420, dry=False):
    for i, (x, r) in enumerate([(110, 1), (430, 2)]):
        actor(x, y, .6, n, m, [(-130, -60 + 40 * sin(n * 8 + i)), (130, 230)], role=r)

def icecube(x, y, w, h):
    rect(x - w, y - h, x + w, y + h, ICE, 20, '#8fc8e8', 8)
    line([(x - w + 30, y - h + 30), (x - w + 90, y - h + 30)], paper, 8)

def hook(n):
    pool(n, 700)
    u = (n * .8) % 1
    actor(270, 330 + 60 * sin(n * 3), .75, n, 'grin', [(-160, -80), (160, -80)], legs=30)
    for i in range(6): oval(100 + 70 * i, 700 + 10 * sin(n * 9 + i), 30, 14, paper, None)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, "IT'S WARM", 110 * k + 1, red)

def wave_(n):
    pool(n)
    friends(n, 'grin', 380)
    k = pop((n - 1.5) / .25)
    if k > 0: label(270, 880, 'COME IN', 120 * k + 1, sea)

def arrive(n):
    pool(n)
    x = 130 + 140 * clamp((n - 2.6) / 1.6)
    actor(x, 380, .75, n, 'grin', [(-140, 200), (150, 200)], gaze=(16, 6), legs=15 * sin(n * 10))
    k = pop((n - 3.2) / .25)
    if k > 0: label(270, 220, 'POOL DAY', 110 * k + 1, gold)

def yell(n):
    pool(n)
    friends(n, 'grin', 380)
    k = pop((n - 4.7) / .25)
    if k > 0: bubble(270, 230, "IT'S SO WARM", k, False, 34, 220)

def toe(n):
    pool(n, 560)
    u = ease((n - 6.8) / .7)
    rect(150, 200, 330, 520 + 60 * u, '#48446a', 40)
    oval(240, 540 + 60 * u, 90, 40, ROLES[0][0])
    for i in range(5): oval(180 + 30 * i, 575 + 60 * u, 13, 15, ROLES[0][0], ink, 3)
    if u > .9:
        for i in range(3):
            r = 60 + i * 50 + (n * 120) % 50
            oval(240, 620, r, r * .25, None if False else '#3fa9f5', '#8fd3ff', 4)
    k = pop((n - 7.1) / .25)
    if k > 0: label(270, 880, 'ONE TOE', 120 * k + 1, sea)

def freezing(n):
    rect(-200, -200, 740, 1160, ICE, 0, None)
    head(270, 470, 1.5 + .03 * sin(n * 60), n, 'shock')
    for i in range(5): poly([(80 + 95 * i, 130), (110 + 95 * i, 130), (95 + 95 * i, 220 + 30 * (i % 2))], paper, '#8fc8e8', 4)
    k = pop((n - TOE) / .2)
    if k > 0: label(270, 870, 'FREEZING', 120 * k + 1, deep)

def justjump(n):
    pool(n)
    friends(n, 'grin', 380)
    k = pop((n - 8.8) / .25)
    if k > 0: bubble(270, 230, 'JUST JUMP', k, False, 34, 200)

def count(n):
    pool(n)
    friends(n, 'grin', 380)
    c = min(3, 1 + int((n - 10.0) / .35))
    s = 1 + .2 * ((n - 10.0) / .35 % 1)
    label(270, 640, str(c), int(220 * s), gold)

def jump(n):
    pool(n, 720)
    u = clamp((n - 11.2) / .9)
    actor(270, 260 + 330 * u * u, .75, n, 'grin' if u < .6 else 'shock', [(-160, -100), (160, -100)], legs=30)
    rect(-200, 735, 740, 1160, '#3fa9f5', 0, None)
    if u > .8:
        for i in range(8): oval(270 + 200 * cos(i * .8) * u, 730 - 30 * abs(sin(i * .8)), 22, 18, paper, None)
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 900, 'CANNONBALL', 90 * k + 1, red)

def iceshot(n):
    pool(n, 640)
    rect(50, 250, 490, 800, ICE, 24, '#8fc8e8', 8)
    actor(270, 410, .75, n, 'shock', [(-150, -60), (150, -60)])
    for i in range(3): line([(90 + 120 * i, 280), (130 + 120 * i, 330)], paper, 10)
    k = pop((n - 12.4) / .25)
    if k > 0: label(270, 880, 'ICE CUBE', 120 * k + 1, deep)

def lookup(n):
    rect(-200, -200, 740, 1160, ICE, 0, None)
    head(270, 500, 1.5, n, 'worry', gaze=(0, -18))
    for i in range(4): line([(80 + 120 * i, 250), (120 + 120 * i, 300)], paper, 10)
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 870, 'LOOK UP', 120 * k + 1, deep)

def drypals(n):
    pool(n, 700)
    for i, (x, r) in enumerate([(130, 1), (410, 2)]):
        actor(x, 380, .7, n, 'grin', [(-130, 230), (130, 230)], role=r)
        rect(x - 90, 520, x + 90, 600, [pink, gold][i], 10)
    head(270, 790, .5, n, 'sad', gaze=(0, -18))
    k = pop((n - 15.3) / .25)
    if k > 0: label(270, 220, 'TOTALLY DRY', 90 * k + 1, gold)

def laughing(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    for i, (x, r) in enumerate([(150, 1), (390, 2)]):
        head(x, 470 + 10 * sin(n * 12 + i), .9, n, 'grin', role=r)
    label(270, 870, 'GOT YOU', 130, red)

def endshot(n):
    rect(-200, -200, 740, 1160, ICE, 0, None)
    head(270, 480, 1.5 + .02 * sin(n * 60), n, 'flat')
    label(270, 870, 'BRRR', 160, deep)

def hud(n):
    hudbadge(115, 62, 'WATER', temp(n), 1, sea, 90)
    hudbadge(425, 62, 'BRAVERY', brave(n), 1, red, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOUR FRIENDS', 'SAID THE POOL WAS WARM?'], .05, y=178, sizes=[36, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, wave_, (1, 270, 480)),
    (2.6, arrive, (1, 270, 480)),
    (4.5, yell, (1, 270, 480)),
    (6.6, toe, (1, 270, 480)),
    (7.9, freezing, (1, 270, 480)),
    (8.6, justjump, (1, 270, 480)),
    (9.9, count, (1, 270, 480)),
    (11.1, jump, (1, 270, 480)),
    (12.2, iceshot, (1, 270, 480)),
    (14.0, lookup, (1, 270, 480)),
    (15.0, drypals, (1, 270, 480)),
    (16.4, laughing, (1, 270, 480)),
    (17.6, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.4, 3.4, 4.3, 5.2, 6.1, 7.1, 7.7, 8.8, 9.4, 10.0, 10.7, 11.4, 12.3, 13.3, 14.0, 14.6, 15.4, 15.9]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=JUMP, test='test' in sys.argv, sheet_times=times, hud=hud)
