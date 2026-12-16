"""Ep125: What if you played the claw machine one more time?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Played the Claw Machine One More Time'
DROP = 9.3
BRO = 15.7
BEAR = '#c98a5a'

def spent(n):
    if n < 3.3: return 0
    if n < 10.5: return 1
    if n < 12.3: return 2
    return min(10, int(2 + (n - 12.3) * 8))

def grip(n):
    if n < 1.4: return int(60 + 30 * sin(n * 6))
    if n < 6.4: return 0
    if n < DROP: return int(80 - (n - 6.4) * 20)
    return 0

def bear(x, y, s):
    tr(x, y, s)
    for d in (-1, 1): oval(d * 50, -80, 26, 26, BEAR)
    oval(0, 40, 80, 80, BEAR)
    oval(0, -40, 66, 58, BEAR)
    oval(0, -20, 26, 18, '#e8c28a', None)
    dot(-22, -52, 7, ink); dot(22, -52, 7, ink); dot(0, -26, 7, ink)
    tr()

def claw(x, y, s, closed=0.0, rope_top=150):
    line([(x, rope_top), (x, y - 40 * s)], ink, 5)
    rect(x - 30 * s, y - 50 * s, x + 30 * s, y - 10 * s, SILV, 8)
    for d in (-1, 0, 1):
        ox = d * (60 - 30 * closed) * s
        line([(x + d * 20 * s, y - 10 * s), (x + ox, y + 50 * s), (x + ox * .6, y + 80 * s)], SILV, 10)

SILV = '#b9c2d6'

def machine(n, x=270, y=470, s=1.0, prizes=True):
    tr(x, y, s)
    rect(-230, -330, 230, 380, '#ff4f8a', 30)
    rect(-200, -290, 200, 220, '#dff4ff', 14, ink, 6)
    rect(-200, 240, 200, 350, '#c43a6a', 14)
    tr()
    if prizes:
        for i in range(5):
            px = x + (-150 + 75 * i) * s
            oval(px, y + 170 * s, 40 * s, 36 * s, [gold, sky, grass, pink, lilac][i])

def ball(x, y, r):
    oval(x, y, r, r, '#ff5ad1')
    oval(x - r * .3, y - r * .3, r * .25, r * .2, paper, None)

def hook(n):
    machine(n, 270, 500, 1.15)
    sw = 15 * sin(n * 5)
    claw(270 + sw, 330, 1.2, .7, 120)
    bear(270 + sw, 440, .7)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 875, 'ONE MORE TRY', 85 * k + 1, gold)

def pressed(n):
    rect(-200, -200, 740, 1160, '#dff4ff', 0, None)
    head(270, 480, 1.5, n, 'angry', gaze=(0, -6))
    for i in range(4): line([(40 + 140 * i, 160), (100 + 140 * i, 220)], paper, 10)

def arcade(n):
    rect(-200, -200, 740, 1160, '#2b1e4a', 0, None)
    rect(-200, 800, 740, 1160, '#3b2e6a', 0, None)
    machine(n, 340, 460, .85)
    actor(110, 470, .7, n, 'grin', [(-130, 220), (160, 150)], gaze=(16, 0))
    bear(340, 600, .4)
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 875, 'ONE DOLLAR', 100 * k + 1, CASH)

CASH = '#7bd36a'

def lineup(n):
    machine(n, 270, 480, 1.1)
    x = 270 + 120 * sin((n - 4.7) * 2.5)
    claw(x, 230, 1.0, 0, 160)
    bear(300, 640, .55)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 875, 'LINE IT UP', 110 * k + 1, sea)

def grab(n):
    machine(n, 270, 480, 1.1)
    u = ease((n - 6.4) / .6)
    claw(300, 300 + 250 * u, 1.0, u, 160)
    bear(300, 640, .55)
    k = pop((n - 6.6) / .25)
    if k > 0: label(270, 875, 'GOT IT', 120 * k + 1, grass)

def lift(n):
    machine(n, 270, 480, 1.1)
    u = ease((n - 8.0) / .9)
    claw(300, 550 - 300 * u, 1.0, .7, 160)
    bear(300, 640 - 300 * u, .55)
    k = pop((n - 8.1) / .25)
    if k > 0: label(270, 875, 'UP UP UP', 110 * k + 1, gold)

def drop(n):
    machine(n, 270, 480, 1.1)
    u = clamp((n - DROP) / .5)
    claw(300, 250, 1.0, .7 - .7 * u, 160)
    bear(300, 340 + 300 * u * u, .55)
    k = pop((n - DROP - .2) / .25)
    if k > 0: label(270, 875, 'DROPPED', 120 * k + 1, red)

def coin(n):
    rect(-200, -200, 740, 1160, '#c43a6a', 0, None)
    rect(200, 380, 340, 560, ink, 10)
    rect(255, 410, 285, 530, '#555', 4)
    u = ease((n - 10.5) / .5)
    oval(270, 250 + 200 * u, 50, 50, gold, '#b8860b', 6)
    txt(270, 252 + 200 * u, '$1', 30, '#8a6a10', 'impact')
    k = pop((n - 10.6) / .25)
    if k > 0: label(270, 880, 'ONE MORE', 130 * k + 1, gold)

def same(n):
    machine(n, 270, 480, 1.1)
    u = clamp((n - 11.6) / .4)
    claw(300, 250, 1.0, .7 - .7 * u, 160)
    bear(300, 340 + 300 * u * u, .55)
    k = pop((n - 11.55) / .2)
    if k > 0: label(270, 875, 'AGAIN', 140 * k + 1, red)

def tenbucks(n):
    rect(-200, -200, 740, 1160, '#2b1e4a', 0, None)
    actor(270, 440, .9, n, 'worry', [(-150, 220), (150, 220)])
    for i in range(3): sweat(170 + 100 * i, 320, n + i)
    for i in range(min(10, int((n - 12.2) * 8))):
        oval(70 + (i % 5) * 100, 820 + (i // 5) * 50, 40, 20, gold, '#b8860b', 4)
    k = pop((n - 12.4) / .25)
    if k > 0: label(270, 220, 'TEN DOLLARS', 100 * k + 1, CASH)

def tiny(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    oval(270, 560, 200, 120, ROLES[0][0])
    for i in range(4): oval(140 + 85 * i, 450, 36, 60, ROLES[0][0], ink, 4)
    ball(270, 520, 26 + 3 * sin(n * 10))
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 220, 'A TINY BALL', 110 * k + 1, pink)

def bro(n):
    rect(-200, -200, 740, 1160, '#2b1e4a', 0, None)
    rect(-200, 800, 740, 1160, '#3b2e6a', 0, None)
    u = ease((n - BRO) / .5)
    actor(290, 500, .7, n, 'grin', [(-150, 160), (150, 160)], role=4)
    bear(290, 730, 1.3 * max(.05, u))
    if u > .9: burst(290, 450, (n - BRO - .5) * 2, gold, 60, 220)
    k = pop((n - BRO) / .25)
    if k > 0: label(270, 220, 'FIRST TRY', 110 * k + 1, gold)

def you(n):
    rect(-200, -200, 740, 1160, '#2b1e4a', 0, None)
    actor(270, 440, .9, n, 'flat', [(-150, 220), (150, 160)])
    ball(270 + 150 * .9, 440 + 160 * .9 - 30, 16)
    k = pop((n - 17.6) / .25)
    if k > 0: label(270, 880, 'COOL BALL', 120 * k + 1, pink)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    y = 760 - 400 * abs(sin(n * 4))
    ball(270, y, 70)
    label(270, 900, 'BOING', 140, pink)

def hud(n):
    hudbadge(115, 62, 'SPENT', '$%d' % spent(n), 1, CASH, 90)
    hudbadge(425, 62, 'CLAW GRIP', '%d%%' % grip(n), 1, red, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOU PLAYED THE', 'CLAW MACHINE ONE MORE TIME?'], .05, y=178, sizes=[34, 30], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, pressed, (1, 270, 480)),
    (2.8, arcade, (1, 270, 480)),
    (4.7, lineup, (1, 270, 480)),
    (6.3, grab, (1, 270, 480)),
    (7.9, lift, (1, 270, 480)),
    (9.2, drop, (1, 270, 480)),
    (10.4, coin, (1, 270, 480)),
    (11.4, same, (1, 270, 480)),
    (12.2, tenbucks, (1, 270, 480)),
    (14.0, tiny, (1, 270, 480)),
    (15.5, bro, (1, 270, 480)),
    (17.4, you, (1, 270, 480)),
    (18.8, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.6, 4.6, 5.6, 6.6, 7.4, 8.2, 9.2, 10.1, 10.6, 11.3, 12.1, 12.8, 13.6, 14.4, 15.3, 16.3, 17.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=BRO, test='test' in sys.argv, sheet_times=times, hud=hud)
