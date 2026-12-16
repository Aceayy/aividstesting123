"""Ep120: What if you had to use the bathroom in the middle of a movie?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Use the Bathroom in the Middle of a Movie'
END = 16.5
SEAT = '#a3243b'

def left(n): return max(0, int(14 - n * .85))

def hold(n):
    if n < 13.1: return min(99, int(30 + n * 5.3))
    return 0

def theater(n, glow=1.0):
    rect(-200, -200, 740, 1160, '#14112a', 0, None)
    rect(-20, 100, 560, 400, mixc('#2a2a4a', '#cfe8ff', glow * (.8 + .2 * sin(n * 9))), 10, '#2a2a4a', 8)
    for r in range(3):
        y = 620 + r * 140
        for i in range(-1, 6):
            rect(i * 120 - 40 + r * 30, y, i * 120 + 60 + r * 30, y + 120, SEAT, 20, '#5a1020', 5)

def screen_fight(n):
    cx = 270
    for d in (-1, 1):
        x = cx + d * (90 + 20 * sin(n * 8))
        dot(x, 200, 22, ink); line([(x, 220), (x, 300)], ink, 10)
        line([(x, 240), (x - d * 50, 210 + 20 * sin(n * 12))], ink, 8)
    burst(cx, 230, n * 3 % 1 * 2, gold, 20, 90)

def kidseat(x, y, s, n, m='worry', bounce=0.0, cross=False):
    yb = y - abs(sin(n * 14)) * 30 * bounce
    rect(x - 170 * s, yb - 20 * s, x + 170 * s, yb + 300 * s, SEAT, 30, '#5a1020', 5)
    actor(x, yb, s, n, m, [(-130, 220), (130, 220)], gaze=(0, -16), legs=-40 if cross else 0)

def popcorn(x, y, s):
    rect(x - 40 * s, y - 50 * s, x + 40 * s, y + 50 * s, red, 6)
    for i in range(3): line([(x - 25 * s + 25 * i * s, y - 50 * s), (x - 25 * s + 25 * i * s, y + 50 * s)], paper, 6)
    for i in range(5): oval(x - 32 * s + 16 * i * s, y - 60 * s, 14 * s, 12 * s, '#fff3c4', ink, 3)

def hook(n):
    theater(n)
    screen_fight(n)
    kidseat(270, 470, 1.0, n, 'worry', 1)
    sweat(400, 360, n)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'HOLD IT', 120 * k + 1, gold)

def screenshot(n):
    rect(-200, -200, 740, 1160, '#14112a', 0, None)
    camera(2.0, 270, 260)

def screen_(n):
    theater(n)
    screen_fight(n)
    for i in range(5): head(60 + 105 * i, 640, .35, n, 'shock', role=i % 5, gaze=(0, -16))

def wide(n):
    theater(n)
    kidseat(270, 470, .75, n, 'grin')
    popcorn(380, 620, 1.0)
    for x in (80, 460): head(x, 520, .4, n, 'smile', role=2, gaze=(0, -16))

def bestpart(n):
    theater(n)
    screen_fight(n)
    k = pop((n - 4.5) / .25)
    if k > 0: label(270, 560, 'BEST PART', 120 * k + 1, gold)
    for i in range(5): head(60 + 105 * i, 760, .35, n, 'shock', role=i % 5, gaze=(0, -16))

def gotta(n):
    theater(n, .6)
    head(270, 520, 1.5, n, 'worry', gaze=(0, -16))
    for i in range(3): sweat(160 + 110 * i, 330, n + i)
    k = pop((n - 6.6) / .25)
    if k > 0: label(270, 880, 'GOTTA GO', 120 * k + 1, red)

def holdit(n):
    theater(n, .6)
    kidseat(270, 450, .9, n, 'angry')
    k = pop((n - 8.1) / .25)
    if k > 0: label(270, 900, 'HOLD IT', 130 * k + 1, gold)

def cross(n):
    theater(n, .6)
    kidseat(270, 450, .9, n, 'squint', 0, True)
    k = pop((n - 9.1) / .25)
    if k > 0: label(270, 900, 'LEGS CROSSED', 90 * k + 1, sea)

def bouncy(n):
    theater(n, .6)
    kidseat(270, 450, .9, n, 'worry', 1.2)
    k = pop((n - 10.4) / .25)
    if k > 0: label(270, 900, 'BOUNCE', 130 * k + 1, sky)

def cantwait(n):
    rect(-200, -200, 740, 1160, red if int(n * 6) % 2 else '#14112a', 0, None)
    head(270, 480, 1.6, n, 'shock')
    k = pop((n - 11.9) / .25)
    if k > 0: label(270, 880, 'NOW', 160 * k + 1, gold)

def runout(n):
    theater(n, .6)
    rect(420, 440, 540, 490, grass, 8); txt(480, 466, 'EXIT', 30, paper, 'impact')
    x = 80 + 300 * clamp((n - 13.0) / .9)
    actor(x, 470, .75, n, 'shock', [(-150, 100), (150, 100)], gaze=(16, 0), legs=30 * sin(n * 14))
    speedlines(n, paper, 4, 300, 800)
    k = pop((n - 13.2) / .25)
    if k > 0: label(270, 220, 'GO GO GO', 110 * k + 1, red)

def bathroom(n):
    rect(-200, -200, 740, 1160, '#cfe8ff', 0, None)
    rect(-200, 760, 740, 1160, '#e9e9f2', 0, None)
    rect(330, 250, 510, 760, sea, 8)
    oval(420, 360, 40, 40, paper)
    burst(270, 480, (n - 14.0) * 3, paper)
    k = pop((n - 14.1) / .25)
    if k > 0: label(270, 220, 'WHOOSH', 120 * k + 1, sea)

def runback(n):
    rect(-200, -200, 740, 1160, '#3b3466', 0, None)
    rect(-200, 760, 740, 1160, SEAT, 0, None)
    x = 480 - 300 * clamp((n - 15.2) / 1.1)
    actor(x, 450, .8, n, 'angry', [(-150, 100), (150, 100)], gaze=(-16, 0), legs=30 * sin(n * 14))
    speedlines(n, paper, 6, 250, 800)
    k = pop((n - 15.3) / .25)
    if k > 0: label(270, 220, 'FASTER', 120 * k + 1, red)

def credits(n):
    rect(-200, -200, 740, 1160, '#14112a', 0, None)
    rect(-20, 140, 560, 760, '#0a0a14', 10, '#2a2a4a', 8)
    y0 = 760 - (n - 16.4) * 220
    for i, t in enumerate(['THE END', 'DIRECTOR', 'HERO', 'DRAGON', 'SNACKS']):
        y = y0 + i * 90
        if 170 < y < 740: txt(270, y, t, 50 if i == 0 else 30, paper, 'impact')
    k = pop((n - 16.6) / .25)
    if k > 0: label(270, 880, 'CREDITS', 130 * k + 1, gold)

def clapping(n):
    theater(n, .3)
    for i in range(5):
        x = 60 + 105 * i
        head(x, 600, .4, n, 'grin', role=i % 5)
        cl = abs(sin(n * 14 + i))
        for d in (-1, 1): oval(x + d * 18 * cl, 680, 16, 18, ROLES[i % 5][0])
    k = pop((n - 17.9) / .25)
    if k > 0: label(270, 900, 'CLAP CLAP', 110 * k + 1, gold)

def missed(n):
    rect(-200, -200, 740, 1160, '#14112a', 0, None)
    poly([(170, 200), (370, 200), (540, 900), (0, 900)], '#fff3a0', None)
    actor(270, 440, .9, n, 'flat', [(-150, 220), (150, 220)])
    k = pop((n - 19.0) / .25)
    if k > 0: label(270, 220, 'MISSED IT', 110 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#14112a', 0, None)
    head(270, 480, 1.5, n, 'sad')
    label(270, 870, 'NO SPOILERS', 100, gold)

def hud(n):
    hudbadge(115, 62, 'MOVIE LEFT', '%d MIN' % left(n), 1, sea, 90)
    hudbadge(425, 62, 'HOLD METER', '%d%%' % hold(n), 1, red, 90)
    if n < 3.9:
        title(n, ['WHAT IF YOU HAD TO', 'USE THE BATHROOM', 'MID MOVIE?'], .05, y=178, sizes=[36, 36, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, screen_, (1, 270, 480)),
    (2.8, wide, (1, 270, 480)),
    (4.3, bestpart, (1, 270, 480)),
    (6.3, gotta, (1, 270, 480)),
    (8.0, holdit, (1, 270, 480)),
    (9.0, cross, (1, 270, 480)),
    (10.2, bouncy, (1, 270, 480)),
    (11.8, cantwait, (1, 270, 480)),
    (13.0, runout, (1, 270, 480)),
    (14.0, bathroom, (1, 270, 480)),
    (15.2, runback, (1, 270, 480)),
    (16.4, credits, (1, 270, 480)),
    (17.7, clapping, (1, 270, 480)),
    (18.7, missed, (1, 270, 480)),
    (20.2, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.8, 4.8, 5.8, 7.0, 7.8, 8.8, 9.6, 10.6, 11.6, 12.4, 13.3, 14.1, 14.6, 15.4, 16.4, 17.4, 18.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=END, test='test' in sys.argv, sheet_times=times, hud=hud)
