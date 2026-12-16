"""Ep119: What if you asked for just a little off the top?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Asked for Just a Little Off the Top'
BALD = 15.9
ROLES.append(('#c98a5c', '#2b2b2b', '#e0e0e8', '#4a4a5a'))
BARB = len(ROLES) - 1
SK = ROLES[0][0]
CHUNKS = [9.8, 11.1, 12.1]

def hair(n):
    if n < 1.3: return max(60, int(100 - n * 30))
    c = sum(1 for t in CHUNKS if n >= t)
    if n >= 12.8: return 0
    return 100 - 30 * c

def rpm(n): return int(3000 + 400 * sin(n * 9) + (n > 8.4) * 2000)

def kidhead(x, y, s, n, m='worry', h=100, g=(0, 0)):
    head(x, y, s, n, m, gaze=g)
    # patches of skin where hair was cut
    spots = [(-60, -110, 55, 45), (40, -120, 60, 45), (0, -150, 70, 40), (-95, -70, 30, 40), (95, -70, 30, 40)]
    cut = 0 if h >= 100 else (5 if h <= 0 else int((100 - h) / 20) + 1)
    for dx, dy, rx, ry in spots[:cut]:
        oval(x + dx * s, y + dy * s, rx * s, ry * s, SK, None)
    if h <= 0:
        oval(x, y - 105 * s, 118 * s, 85 * s, SK, None)
        curve((x - 118 * s, y - 80 * s), (x, y - 220 * s), (x + 118 * s, y - 80 * s), ink, 6)
        curve((x - 40 * s, y - 150 * s), (x - 20 * s, y - 165 * s), (x, y - 155 * s), paper, 4)

def cape(x, y, s):
    poly([(x - 60 * s, y + 70 * s), (x + 60 * s, y + 70 * s), (x + 200 * s, y + 420 * s), (x - 200 * s, y + 420 * s)], '#e05a8a')

def barber(x, y, s, n, m='grin', hands=None, talk=False):
    actor(x, y, s, n, m, hands, role=BARB, talk=talk)
    rect(x - 34 * s, y + 34 * s, x + 34 * s, y + 46 * s, '#2b2b2b', 6, None)

def clippers(x, y, s, n):
    j = 3 * sin(n * 80)
    tr(x + j, y, s)
    rect(-30, -90, 30, 60, '#3a3f55', 14)
    rect(-34, -110, 34, -86, SILV, 4)
    for i in range(5): line([(-28 + 14 * i, -110), (-28 + 14 * i, -122)], ink, 4)
    tr()

SILV = '#c8d0e0'

def shop(n):
    rect(-200, -200, 740, 1160, '#ffe3c4', 0, None)
    for i in range(-2, 10):
        rect(i * 80, 760, i * 80 + 40, 800, ink, 0, None); rect(i * 80 + 40, 800, i * 80 + 80, 840, ink, 0, None)
    rect(-200, 760, 740, 1160, '#f4f4f4', 0, None)
    for i in range(-3, 10):
        for j in range(5): rect(i * 80 + 40 * (j % 2), 760 + j * 40, i * 80 + 40 * (j % 2) + 40, 800 + j * 40, ink, 0, None)
    rect(470, 120, 510, 380, paper, 18)
    for i in range(5): line([(470, 130 + i * 55 + (n * 60) % 55), (510, 150 + i * 55 + (n * 60) % 55)], red, 8)

def hair_fall(n, start, x=270, y=300):
    u = clamp((n - start) / .7)
    if 0 < u < 1:
        for i in range(3):
            oval(x - 40 + 40 * i, y + 500 * u * u + 20 * i, 40, 22, ROLES[0][1], None)

def hook(n):
    shop(n)
    cape(270, 470, 1.3)
    kidhead(270, 470, 1.3, n, 'shock', hair(n), (0, -16))
    clippers(270 + 60 * sin(n * 3), 330, 1.0, n)
    for i in range(4):
        u = (n * 1.5 + i * .25) % 1
        oval([60, 110, 430, 480][i], 330 + 400 * u, 22, 12, ROLES[0][1], None)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'JUST A LITTLE', 100 * k + 1, gold)

def barbclose(n):
    shop(n)
    barber(270, 430, .95, n, 'grin', [(-150, 220), (170, -40)])
    clippers(270 + 170 * .95, 430 - 40 * .95 - 20, .9, n)

def nervous(n):
    shop(n)
    cape(270, 480, 1.3)
    kidhead(270, 480, 1.3, n, 'worry', 100)
    sweat(420, 330, n)

def sit(n):
    shop(n)
    rect(150, 620, 390, 700, '#c0392b', 16)
    rect(240, 700, 300, 800, SILV, 6)
    cape(270, 470, .75)
    kidhead(270, 470, .75, n, 'smile', 100, (-16, 0))
    barber(100, 430, .75, n, 'grin', [(-140, 220), (150, 100)])
    k = pop((n - 3.8) / .25)
    if k > 0: label(270, 900, 'BARBER CHAIR', 90 * k + 1, red)

def say(n):
    shop(n)
    cape(270, 520, 1.1)
    kidhead(270, 520, 1.1, n, 'smile', 100)
    k = pop((n - 5.5) / .25)
    if k > 0: bubble(270, 220, 'JUST A LITTLE OFF THE TOP', k, True, 30, 240)

def nod(n):
    shop(n)
    barber(270, 440 + 25 * abs(sin(n * 9)), .95, n, 'grin', [(-150, 220), (150, 220)])
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 880, 'NOD', 150 * k + 1, sea)

def buzz(n):
    shop(n)
    clippers(270, 560, 2.2, n)
    for i in range(3):
        r = 60 + i * 40 + (n * 100) % 40
        curve((270 - r, 300), (270, 300 - r * .4), (270 + r, 300), gold, 6)
    k = pop((n - 8.6) / .25)
    if k > 0: label(270, 880, 'BZZZZZ', 130 * k + 1, gold)

def chunk(n, start, word):
    shop(n)
    cape(270, 470, 1.2)
    kidhead(270, 470, 1.2, n, 'shock', hair(n), (0, -16))
    clippers(400, 300, .9, n)
    hair_fall(n, start, 470, 330)
    k = pop((n - start) / .2)
    if k > 0: label(270, 900, word, 110 * k + 1, red)

def chunk1(n): chunk(n, 9.8, 'CHUNK')
def chunk2(n): chunk(n, 11.1, 'ANOTHER')
def chunk3(n): chunk(n, 12.1, 'AND ANOTHER')

def spin(n):
    rect(-200, -200, 740, 1160, '#ffe3c4', 0, None)
    for i in range(10):
        a = i * .628 + n * 6
        line([(270 + 160 * cos(a), 480 + 160 * sin(a)), (270 + 300 * cos(a), 480 + 300 * sin(a))], paper, 10)
    w = 150 * abs(cos(n * 8)) + 20
    rect(270 - w, 300, 270 + w, 620, '#c0392b', 30)
    rect(240, 620, 300, 760, SILV, 6)
    k = pop((n - 12.9) / .25)
    if k > 0: label(270, 880, 'SPIN', 140 * k + 1, red)

def mirror(n):
    shop(n)
    rect(40, 180, 500, 800, '#bfe8ff', 30, '#c9a06a', 16)
    cape(270, 470, .95)
    kidhead(270, 470, .95, n, 'squint', 0, (0, 0))
    k = pop((n - 14.5) / .25)
    if k > 0: label(270, 880, 'THE MIRROR', 110 * k + 1, sky)

def bald(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    kidhead(270, 500, 1.5, n, 'shock', 0)
    burst(270, 330, (n - BALD) * 2, gold)
    k = pop((n - BALD) / .2)
    if k > 0: label(270, 880, 'BALD', 160 * k + 1, red)

def growback(n):
    shop(n)
    a = 20 * sin(n * 8)
    barber(270, 440, .95, n, 'grin', [(-150, 220), (160, -100 + a)], talk=True)
    k = pop((n - 16.8) / .25)
    if k > 0: bubble(270, 220, "IT'LL GROW BACK", k, False, 34, 230)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    kidhead(270, 500, 1.5, n, 'flat', 0)
    label(270, 880, 'NEW LOOK', 130, gold)

def hud(n):
    hudbadge(115, 62, 'CLIPPERS', '%d RPM' % rpm(n), 1, sea, 90)
    hudbadge(425, 62, 'HAIR LEFT', '%d%%' % hair(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU ASKED FOR', 'JUST A LITTLE OFF', 'THE TOP?'], .05, y=178, sizes=[34, 38, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, barbclose, (1, 270, 480)),
    (2.6, nervous, (1, 270, 480)),
    (3.6, sit, (1, 270, 480)),
    (5.3, say, (1, 270, 480)),
    (7.6, nod, (1, 270, 480)),
    (8.4, buzz, (1, 270, 480)),
    (9.7, chunk1, (1, 270, 480)),
    (11.0, chunk2, (1, 270, 480)),
    (12.0, chunk3, (1, 270, 480)),
    (12.8, spin, (1, 270, 480)),
    (14.3, mirror, (1, 270, 480)),
    (15.9, bald, (1, 270, 480)),
    (16.6, growback, (1, 270, 480)),
    (18.2, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.4, 3.4, 4.3, 5.3, 6.4, 7.2, 7.9, 8.8, 9.7, 10.6, 11.3, 12.0, 12.8, 13.5, 14.2, 14.9, 15.6, 16.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=BALD, test='test' in sys.argv, sheet_times=times, hud=hud)
