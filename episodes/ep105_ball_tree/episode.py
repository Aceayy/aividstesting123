"""Ep105: What if your ball got stuck in a tree?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Ball Got Stuck in a Tree'
DROP = 15.3
STUCK_T = [0, 4.0, 7.15, 9.25, 11.85]
POS = [(200, 370), (335, 300), (150, 270), (365, 430), (260, 235)]

def count(n):
    c = sum(1 for t in STUCK_T if n >= t)
    return c - (1 if n >= DROP else 0)

def patience(n):
    return max(0, int(100 - n * 5.5))

def item(i, x, y, s=1.0, n=0):
    if i == 0:
        dot(x, y, 34 * s, '#ff8a3d'); line([(x - 30 * s, y), (x + 30 * s, y)], ink, 4); curve((x, y - 34 * s), (x + 14 * s, y), (x, y + 34 * s), ink, 4)
    elif i in (1, 2):
        rect(x - 40 * s, y - 20 * s, x + 30 * s, y + 10 * s, red, 14)
        rect(x - 44 * s, y + 6 * s, x + 44 * s, y + 20 * s, paper, 8)
    elif i == 3:
        rect(x - 16 * s, y - 50 * s, x + 16 * s, y + 40 * s, '#7fc8ff', 12)
        rect(x - 10 * s, y - 64 * s, x + 10 * s, y - 50 * s, sea, 4)
    else:
        rect(x - 50 * s, y - 50 * s, x + 50 * s, y + 50 * s, '#9f7bff', 20)
        rect(x - 30 * s, y, x + 30 * s, y + 36 * s, '#7d5be0', 10)

def tree(n, upto=0.0, wind=0.0, ball=True):
    sx = 14 * wind * sin(n * 12)
    rect(220, 520, 320, 900, '#8a5a3a', 14)
    for (dx, dy, r) in [(0, 340, 230), (-120, 420, 140), (130, 420, 140), (0, 220, 150)]:
        dot(270 + dx + sx, dy, r, '#4fbf5a')
    for (dx, dy, r) in [(-60, 300, 60), (90, 360, 50), (-130, 420, 40)]:
        dot(270 + dx + sx, dy, r, '#6cd46a')
    for i, t in enumerate(STUCK_T):
        if upto >= t and (i > 0 or ball):
            item(i, POS[i][0] + sx, POS[i][1], 1, n)

def park(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    rect(-200, 820, 740, 1160, '#7bd36a', 0)

def kid(x, y, s, n, m='angry', hands=None, role=0, g=(0, -14), legs=0, socks=0):
    actor(x, y, s, n, m, hands, role=role, gaze=g, legs=legs)

def thrown(i, n, t0, x0, y0):
    u = clamp((n - t0) / .6)
    if 0 < u < 1:
        x = lerp(x0, POS[i][0], u)
        y = lerp(y0, POS[i][1], u) - 200 * sin(u * 3.14)
        item(i, x, y, .8, n)

def hook(n):
    park(n)
    tree(n, 0)
    h = 60 * abs(sin(n * 7))
    kid(150, 640 - h, .55, n, 'angry', [(-150, -100), (150, -100)])

def lookup(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    head(270, 560, 1.35, n, 'worry', gaze=(0, -16))
    item(0, 420, 220 + 8 * sin(n * 3), 1.4, n)

def throw_shot(n, i, t0, m='angry', role=0, word=None, wt=0):
    park(n)
    tree(n, t0 - .01)
    u = clamp((n - t0 + .3) / .3)
    kid(130, 660, .5, n, m, [(-150, 220), (170 - 40 * u, 120 - 260 * u)], role=role)
    thrown(i, n, t0, 130 + 85, 660 - 70)
    if word:
        k = pop((n - wt) / .25)
        if k > 0: label(270, 880, word, 110 * k + 1, sea)

def throw1(n): throw_shot(n, 1, 3.0, word='THROW', wt=2.8)
def throw2(n): throw_shot(n, 2, 6.0, word='OTHER SHOE', wt=6.0)
def throw3(n): throw_shot(n, 3, 8.2, word='BOTTLE', wt=8.4)
def throw4(n): throw_shot(n, 4, 10.7, 'grin', 2, 'BACKPACK', 10.9)

def crown(n, t, word, c=red):
    park(n)
    tree(n, n)
    if n > t: burst(POS[STUCK_T.index(t)][0], POS[STUCK_T.index(t)][1], (n - t) * 2, gold)
    k = pop((n - t) / .25)
    if k > 0: label(270, 600, word, (110 if len(word) < 7 else 70) * k + 1, c)

def crown1(n): crown(n, 4.0, 'STUCK')
def crown2(n): crown(n, 7.15, 'STUCK')
def crown3(n): crown(n, 9.25, 'STUCK')
def crown4(n): crown(n, 11.85, 'ALSO STUCK')

def staring(n):
    park(n)
    kid(150, 470, .7, n, 'flat')
    kid(400, 480, .65, n, 'flat', role=2)
    for x in (150, 400): rect(x - 50, 720, x + 50, 735, paper, 6)

def wind(n):
    park(n)
    speedlines(n, paper, 10, 120, 800)
    tree(n, n, 1)
    k = pop((n - 14.0) / .25)
    if k > 0: label(270, 880, 'WHOOSH', 120 * k + 1, sea)

def drop(n):
    park(n)
    tree(n, n, .5, n < DROP - .5)
    u = clamp((n - DROP + .5) / .5)
    if n > DROP - .5:
        item(0, 200, lerp(370, 640, u * u), 1, n)
    kid(200, 720, .5, n, 'shock' if n > DROP else 'flat', [(-150, -60), (150, -60)])
    if n > DROP: burst(200, 640, (n - DROP) * 2, gold)
    k = pop((n - DROP) / .25)
    if k > 0: label(270, 220, 'BONK', 120 * k + 1, red)

def holdball(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    kid(230, 440, .85, n, 'grin', [(-150, 220), (170, 60)], g=(0, -16))
    item(0, 230 + 170 * .85, 440 + 30, 1.1, n)

def stillstuck(n):
    park(n)
    tree(n, 20, 0, False)
    kid(120, 700, .45, n, 'flat', [(-150, 220), (150, 120)])
    item(0, 120 + 150 * .45, 700 + 50, .6, n)
    kid(430, 705, .42, n, 'flat', role=2)
    k = pop((n - 17.2) / .25)
    if k > 0: label(270, 880, 'STILL UP THERE', 80 * k + 1, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 460, 1.3, n, 'flat', gaze=(0, -10))
    label(270, 860, 'WORTH IT', 120, gold)

def hud(n):
    hudbadge(115, 62, 'IN THE TREE', str(count(n)), 1, red, 90)
    hudbadge(425, 62, 'PATIENCE', f'{patience(n)}%', 1, sea, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOUR BALL GOT', 'STUCK IN A TREE?'], .05, y=178, sizes=[38, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, lookup, (1, 270, 480)),
    (2.5, throw1, (1, 270, 480)),
    (3.9, crown1, (1.4, 270, 370)),
    (5.6, throw2, (1, 270, 480)),
    (7.0, crown2, (1.4, 270, 370)),
    (7.8, throw3, (1, 270, 480)),
    (9.1, crown3, (1.4, 270, 370)),
    (10.0, throw4, (1, 270, 480)),
    (11.6, crown4, (1.4, 270, 370)),
    (12.9, staring, (1, 270, 480)),
    (13.6, wind, (1, 270, 480)),
    (14.7, drop, (1, 270, 480)),
    (16.0, holdball, (1, 270, 480)),
    (17.0, stillstuck, (1, 270, 480)),
    (18.5, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.3, 3.0, 3.7, 4.5, 5.3, 6.2, 6.9, 7.7, 8.4, 9.3, 10.2, 11.0, 11.8, 12.7, 13.6, 14.6, 15.4, 16.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=DROP, test='test' in sys.argv, sheet_times=times, hud=hud)
