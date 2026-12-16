"""Ep123: What if you found money in your old jeans?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Found Money in Your Old Jeans'
FOUND = 7.5
MOM = 15.4
CASH = '#7bd36a'

def wallet(n):
    if n < 1.3: return min(20, int(n * 18))
    if n < FOUND: return 0
    if n < 16.9: return 20
    return 0

def plans(n):
    if n < 11.8: return 0
    return sum(1 for t in (11.85, 12.35, 13.35) if n >= t)

def bill(x, y, s, n=0, glow=False):
    tr(x, y, s)
    rect(-110, -50, 110, 50, CASH, 8, '#3a8a3a', 5)
    oval(0, 0, 34, 34, '#a8e89a', '#3a8a3a', 4)
    txt(0, 2, '20', 28, '#2a6a2a', 'impact')
    for d in (-1, 1): txt(d * 78, 2, '$', 26, '#2a6a2a', 'impact')
    tr()

def jeans(x, y, s):
    tr(x, y, s)
    poly([(-90, -120), (90, -120), (110, 180), (20, 180), (0, -20), (-20, 180), (-110, 180)], '#3d6fb5')
    rect(-90, -130, 90, -100, '#2f5a95', 4)
    tr()

def room(n):
    bedroom(n)

def hook(n):
    room(n)
    actor(270, 470, .9, n, 'grin', [(-160, -80), (160, -80)])
    bill(270 + 160 * .9, 470 - 80 * .9 - 50, .7, n)
    for i in range(5):
        u = (n * 1.2 + i * .2) % 1
        bill(60 + 105 * i, 140 + 700 * u, .3)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'FREE MONEY', 110 * k + 1, CASH)

def pockethand(n):
    rect(-200, -200, 740, 1160, '#3d6fb5', 0, None)
    rect(80, 300, 460, 700, '#2f5a95', 30, '#1f3a6a', 8)
    u = ease((n - 1.4) / .8)
    oval(270, 640 - 200 * u, 90, 70, ROLES[0][0])
    if u > .5: bill(270, 520 - 200 * u, .9)

def closet(n):
    rect(-200, -200, 740, 1160, '#c4a07a', 0, None)
    rect(60, 200, 480, 820, '#8a5a3a', 10)
    line([(70, 260), (470, 260)], ink, 8)
    jeans(270, 470, 1.0)
    for i in range(6): dot(150 + 50 * i + 10 * sin(n * 3 + i), 300 + 70 * (i % 3) + 15 * sin(n * 2 + i), 6, '#e8dcc8')
    k = pop((n - 3.2) / .25)
    if k > 0: label(270, 900, 'OLD JEANS', 110 * k + 1, sky)

def puton(n):
    room(n)
    actor(270, 440 - 40 * abs(sin(n * 8)), .9, n, 'grin', [(-150, 160), (150, 160)], legs=20 * sin(n * 8))
    k = pop((n - 4.3) / .25)
    if k > 0: label(270, 220, 'STILL FITS', 110 * k + 1, sea)

def feel(n):
    rect(-200, -200, 740, 1160, '#3d6fb5', 0, None)
    rect(80, 300, 460, 700, '#2f5a95', 30, '#1f3a6a', 8)
    oval(270, 520 + 10 * sin(n * 10), 90, 70, ROLES[0][0])
    k = pop((n - 6.0) / .25)
    if k > 0: label(270, 220, 'WAIT', 150 * k + 1, gold)

def twenty(n):
    rect(-200, -200, 740, 1160, '#fff3c4', 0, None)
    burst(270, 480, (n - FOUND) * 2, gold, 80, 340)
    bill(270, 480, 2.2 + .05 * sin(n * 8))
    k = pop((n - FOUND) / .25)
    if k > 0: label(270, 880, 'TWENTY BUCKS', 90 * k + 1, CASH)

def rich(n):
    rect(-200, -200, 740, 1160, CASH, 0, None)
    head(270, 500, 1.4, n, 'grin')
    rect(270 - 140, 470 - 30, 270 + 140, 470 + 20, ink, 10)
    poly([(170, 330), (200, 260), (235, 310), (270, 240), (305, 310), (340, 260), (370, 330)], gold)
    for i in range(5): bill(60 + 105 * i, 140 + 700 * ((n * 1.2 + i * .2) % 1), .3)
    k = pop((n - 9.1) / .2)
    if k > 0: label(270, 880, 'RICH', 160 * k + 1, gold)

def thinking(n):
    room(n)
    actor(150, 500, .75, n, 'grin', [(-130, 220), (130, 60)], gaze=(16, -16))
    oval(370, 300, 160, 120, paper)
    for i in range(3): dot(250 - 30 * i, 420 + 25 * i, 14 - 3 * i, paper)
    txt(370, 300, 'SHOPPING LIST', 30, ink, 'impact')
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 900, 'THE PLAN', 120 * k + 1, sea)

def pizza(x, y, s):
    poly([(x - 90 * s, y - 70 * s), (x + 90 * s, y - 70 * s), (x, y + 110 * s)], gold)
    rect(x - 95 * s, y - 90 * s, x + 95 * s, y - 60 * s, '#d9a066', 12)
    for dx, dy in ((-30, -30), (25, -20), (0, 30)): dot(x + dx * s, y + dy * s, 14 * s, red)

def game(x, y, s):
    rect(x - 80 * s, y - 110 * s, x + 80 * s, y + 110 * s, '#4f8cff', 10)
    star(x, y - 10 * s, 50 * s, gold)
    txt(x, y + 80 * s, 'GAME', 30 * s, paper, 'impact')

def candy(x, y, s):
    oval(x, y, 60 * s, 40 * s, pink)
    for d in (-1, 1): poly([(x + d * 55 * s, y), (x + d * 100 * s, y - 35 * s), (x + d * 100 * s, y + 35 * s)], pink)

def item(n, fn, start, word, c):
    rect(-200, -200, 740, 1160, '#fff3c4', 0, None)
    k = pop((n - start) / .2)
    fn(270, 470, 1.8 * max(.01, k))
    if k > 0: label(270, 880, word, 115 * k + 1, c)

def ipizza(n): item(n, pizza, 11.85, 'PIZZA', red)
def igame(n): item(n, game, 12.35, 'NEW GAME', sea)
def icandy(n): item(n, candy, 13.35, 'CANDY', pink)

def momin(n):
    room(n)
    actor(140, 470, .8, n, 'grin', [(-130, 220), (150, -40)], gaze=(16, 0))
    bill(140 + 150 * .8, 470 - 40 * .8 - 40, .5)
    x = 620 - 200 * clamp((n - 13.9) / .9)
    actor(x, 430, .85, n, 'smile', [(-150, 220), (150, 220)], role=5, gaze=(-16, 0))
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 220, 'MOM', 140 * k + 1, pink)

def mytwenty(n):
    room(n)
    u = ease((n - 16.4) / .5)
    actor(140, 470, .8, n, 'shock', [(-130, 220), (150, -40 + 60 * u)], gaze=(16, 0))
    actor(400, 430, .85, n, 'grin', [(-150, lerp(220, -40, u)), (150, 220)], role=5, gaze=(-16, 0), talk=True)
    bill(lerp(140 + 150 * .8, 400 - 150 * .85, u), lerp(400, 430 - 40 * .85 - 30, u), .5)
    k = pop((n - MOM) / .25)
    if k > 0: bubble(270, 220, 'OH GOOD, MY TWENTY', k, False, 32, 240)

def broke(n):
    rect(-200, -200, 740, 1160, '#cfd6e4', 0, None)
    head(270, 480, 1.5, n, 'flat')
    for d in (-1, 1): oval(270 + d * 170, 720, 50, 30, ROLES[0][0])
    label(270, 880, 'BROKE AGAIN', 110, red)

def hud(n):
    hudbadge(115, 62, 'WALLET', '$%d' % wallet(n), 1, CASH, 90)
    hudbadge(425, 62, 'PLANS', str(plans(n)), 1, sea, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOU FOUND MONEY', 'IN YOUR OLD JEANS?'], .05, y=178, sizes=[34, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, pockethand, (1, 270, 480)),
    (2.6, closet, (1, 270, 480)),
    (4.0, puton, (1, 270, 480)),
    (5.6, feel, (1, 270, 480)),
    (7.4, twenty, (1, 270, 480)),
    (9.0, rich, (1, 270, 480)),
    (9.7, thinking, (1, 270, 480)),
    (11.8, ipizza, (1, 270, 480)),
    (12.3, igame, (1, 270, 480)),
    (13.2, icandy, (1, 270, 480)),
    (13.8, momin, (1, 270, 480)),
    (15.3, mytwenty, (1, 270, 480)),
    (17.0, broke, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.5, 3.6, 4.6, 5.6, 6.6, 7.4, 8.2, 9.0, 9.8, 10.5, 11.0, 11.4, 12.0, 12.7, 13.4, 14.1, 14.8, 15.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=MOM, test='test' in sys.argv, sheet_times=times, hud=hud)
