"""Ep107: What if you showed the class a magic trick?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Showed the Class a Magic Trick'
FAIL = 10.2
GONE = 18.3
SK = ROLES[0][0]

def watching(n):
    return min(24, int(n * 4))

def cool(n):
    if n < FAIL: return min(99, int(40 + n * 5.5))
    if n < GONE: return max(0, int(95 - (n - FAIL) * 30))
    return 100

def coin(x, y, s, n, spin=True):
    w = abs(cos(n * 4)) if spin else 1
    oval(x, y, 34 * s * max(.2, w), 34 * s, gold)
    if w > .5: txt(x, y + 2 * s, '1', int(30 * s), '#b8860b', 'impact')

def tophat(x, y, s):
    rect(x - 70 * s, y - 20 * s, x + 70 * s, y, ink, 6)
    rect(x - 45 * s, y - 120 * s, x + 45 * s, y - 10 * s, ink, 8)
    rect(x - 45 * s, y - 40 * s, x + 45 * s, y - 24 * s, red, 2, None)

def magician(x, y, s, n, m='grin', hands=None, g=(0, 0)):
    actor(x, y, s, n, m, hands, gaze=g)
    tophat(x, y - 120 * s, s)

def fist(x, y, s, closed=1.0):
    oval(x, y, 70 * s, 60 * s, SK)
    for i in range(4):
        oval(x - 50 * s + i * 34 * s, y - 50 * s * closed - 20 * s * (1 - closed), 18 * s, 26 * s, SK, ink, 4)

def classroom_kids(n, m='shock', y=600):
    for i, (x, r) in enumerate([(80, 1), (210, 2), (340, 4), (470, 3)]):
        head(x, y + 6 * sin(n * 3 + i), .5, n, m, role=r if r != 3 else 0, gaze=(0, -6))
        rect(x - 55, y + 70, x + 55, y + 200, ROLES[r if r != 3 else 0][2], 24)

def hook(n):
    classroom(n)
    magician(230, 470, .85, n, 'grin', [(-150, 220), (170, -60)])
    coin(230 + 170 * .85, 470 - 60 * .85 - 40, 1.4, n)
    for i in range(3): star(330 + 60 * i, 300 + 20 * sin(n * 6 + i), 16)

def audience(n):
    classroom(n)
    classroom_kids(n, 'shock' if n > 1.8 else 'smile')
    k = pop((n - 1.6) / .25)
    if k > 0: label(270, 880, 'OOOH', 110 * k + 1, gold)

def coinclose(n):
    rect(-200, -200, 740, 1160, '#2f2a4a', 0, None)
    for i in range(10):
        a = i * .628 + n
        line([(270 + 200 * cos(a), 480 + 200 * sin(a)), (270 + 260 * cos(a), 480 + 260 * sin(a))], gold, 6)
    coin(270, 480, 3.5, n)
    for d in (-1, 1): oval(270 + d * 110, 600, 50, 40, SK)

def watch(n):
    classroom(n)
    magician(270, 480, .95, n, 'squint', [(-150, 220), (170, 0)])
    coin(270 + 170 * .95, 480 - 40, 1.0, n, False)
    k = pop((n - 4.6) / .25)
    if k > 0: bubble(270, 300, 'WATCH CLOSELY', k, True, 34, 210)

def hide(n):
    rect(-200, -200, 740, 1160, '#2f2a4a', 0, None)
    u = clamp((n - 6.2) / .6)
    if u < .7: coin(270, 470, 1.8, n, False)
    fist(270, 520, 2.2, u)
    k = pop((n - 6.8) / .25)
    if k > 0: label(270, 860, 'HIDE IT', 110 * k + 1, gold)

def wave(n):
    classroom(n)
    a = 50 * sin(n * 10)
    magician(270, 470, .85, n, 'grin', [(-170 + a, -80), (170, 140)])
    for i in range(5):
        u = (n * 2 + i * .2) % 1
        star(270 - 170 * .85 + a * .85 - 60 + 120 * u, 410 - 100 * u, 14 + 8 * (1 - u))
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 880, 'ABRACADABRA', 70 * k + 1, '#c879ff')

def openhand(n):
    rect(-200, -200, 740, 1160, '#2f2a4a', 0, None)
    u = clamp((n - 9.1) / .8)
    if u > .3: coin(270, 470, 1.8, n, False)
    fist(270, 540, 2.2, 1 - u)
    for i in range(3): label(120 + 150 * i, 220, 'DRUM', 40, paper)

def still(n):
    rect(-200, -200, 740, 1160, '#2f2a4a', 0, None)
    fist(270, 560, 2.2, 0)
    coin(270, 470, 1.8, n, False)
    if n > FAIL: burst(270, 470, (n - FAIL) * 2, red)
    k = pop((n - FAIL) / .25)
    if k > 0: label(270, 860, 'STILL THERE', 90 * k + 1, red)

def bored(n):
    classroom(n)
    classroom_kids(n, 'flat')
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 300, 'TRY AGAIN', 100 * k + 1, sea)

def fall(n):
    classroom(n)
    magician(200, 440, .8, n, 'shock', [(-150, 220), (170, 0)], g=(16, 16))
    u = clamp((n - 12.4) / .5)
    cx = 200 + 170 * .8 + 120 * u
    cy = 440 + u * u * 400
    coin(cx, min(cy, 820), 1.0, n)
    k = pop((n - 12.7) / .25)
    if k > 0: label(270, 220, 'CLINK', 110 * k + 1, gold)

def roll(n):
    classroom(n)
    x = 60 + 380 * clamp((n - 13.4) / 1.3)
    coin(x, 800, 1.0, n)
    magician(x - 220, 440, .7, n, 'shock', [(170, 200), (170, 140)], g=(16, 16))
    speedlines(n, paper, 3, 760, 840)
    k = pop((n - 13.6) / .25)
    if k > 0: label(270, 220, 'ROLLING', 110 * k + 1, sea)

def toteacher(n):
    classroom(n)
    u = clamp((n - 14.8) / 1.2)
    coin(60 + 300 * u, 760, 1.0, n, u < 1)
    actor(430, 420, .8, n, 'smile', [(-150, 220), (150, 220)], role=3, gaze=(-16, 16))
    k = pop((n - 15.6) / .25)
    if k > 0: label(270, 220, 'TO THE TEACHER', 80 * k + 1, red)

def pickup(n):
    classroom(n)
    actor(300, 440, .85, n, 'grin', [(-160, 0), (150, 220)], role=3, gaze=(-16, 0))
    coin(300 - 160 * .85, 440 - 40, 1.2, n)

def pocket(n):
    classroom(n)
    u = clamp((n - 17.8) / .5)
    actor(300, 440, .85, n, 'grin', [(-160 + 120 * u, 0 + 220 * u), (150, 220)], role=3, gaze=(-16, 0))
    if n < GONE: coin(300 + (-160 + 120 * u) * .85, 440 + (220 * u) * .85 - 40 * (1 - u), 1.2, n)
    else: burst(300 - 34, 440 + 190, (n - GONE) * 2, '#c879ff')
    k = pop((n - GONE) / .25)
    if k > 0: label(270, 220, 'GONE', 130 * k + 1, '#c879ff')

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    tophat(270, 480 - 170, 1.35)
    label(270, 860, 'REAL MAGIC', 100, '#c879ff')

def hud(n):
    hudbadge(115, 62, 'WATCHING', str(watching(n)), 1, sea, 90)
    hudbadge(425, 62, 'COOL POINTS', str(cool(n)), 1, red, 90)
    if n < 2.7:
        title(n, ['WHAT IF YOU SHOWED THE', 'CLASS A MAGIC TRICK?'], .05, y=178, sizes=[36, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, audience, (1, 270, 480)),
    (2.6, coinclose, (1, 270, 480)),
    (3.9, watch, (1, 270, 480)),
    (5.9, hide, (1, 270, 480)),
    (7.4, wave, (1, 270, 480)),
    (8.7, openhand, (1, 270, 480)),
    (10.0, still, (1, 270, 480)),
    (11.1, bored, (1, 270, 480)),
    (12.2, fall, (1, 270, 480)),
    (13.4, roll, (1, 270, 480)),
    (14.7, toteacher, (1, 270, 480)),
    (16.4, pickup, (1, 270, 480)),
    (17.5, pocket, (1, 270, 480)),
    (18.8, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.2, 3.2, 4.1, 5.0, 5.8, 6.6, 7.4, 8.3, 9.2, 10.0, 10.8, 11.6, 12.5, 13.4, 14.2, 15.0, 15.9, 16.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=GONE, test='test' in sys.argv, sheet_times=times, hud=hud)
