"""Ep136: What if you pushed a door that said pull?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
ROLES.append(('#ffd2b0', '#c0c0c8', '#8a6ab0', '#5a4a80'))
MAN, LADY = len(ROLES) - 2, len(ROLES) - 1

TITLE = 'What If You Pushed a Door That Said Pull'
LOCK = 11.9

def pushes(n): return sum(n >= t for t in (5.9, 7.65, 10.9))
def opens(n): return max(1, int(60 - n * 3.6))

def street(n):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    rect(-200, 780, 740, 1160, '#a8a8b4', 0, None)

def door(x, y, s, n, sign=True, rattle=0.0, lock=False, kid=None):
    j = rattle * 6 * sin(n * 60)
    tr(x + j, y, s)
    rect(-170, -330, 170, 330, '#555a70', 14)
    rect(-150, -310, 150, 310, '#d8f0ff', 6, '#555a70', 4)
    tr()
    if kid: kid()
    tr(x + j, y, s)
    line([(-110, -260), (-40, -190)], paper, 10); line([(-110, -200), (-80, -170)], paper, 8)
    rect(100, -60, 120, 80, '#c0c4d0', 8)
    if sign:
        rect(-90, 160, 70, 220, red, 8); txt(-10, 190, 'PULL', 40, paper, 'impact')
    if lock:
        rect(80, 110, 140, 160, gold, 8); curve((90, 110), (110, 70), (130, 110), ink, 8)
    tr()

def glassfront(n):
    rect(-200, -200, 740, 1160, '#3a3f55', 0, None)

def kid_through(n, m, x=270, y=470, s=.8, hands=None, lean=0):
    actor(x + lean, y, s, n, m, hands)

def hook(n):
    street(n)
    door(270, 520, 1.15, n, rattle=1, kid=lambda: kid_through(n, 'squint', hands=[(-170, 110), (170, 110)], lean=10 * sin(n * 20)))
    for i in range(3): sweat(160 + 110 * i, 300, n + i)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'PUSH?', 150 * k + 1, red)

def strain(n):
    street(n)
    head(270 + 5 * sin(n * 30), 560, 1.4, n, 'squint')
    for i in range(3): sweat(150 + 120 * i, 400, n + i)

def walkup(n):
    street(n)
    rect(-200, 100, 740, 780, '#ffd36a', 0, None)
    rect(60, 150, 480, 260, red, 16); txt(270, 205, 'STORE', 70, paper, 'impact')
    rect(150, 330, 390, 780, '#d8f0ff', 6, '#555a70', 10)
    u = ease((n - 3.0) / 1.8)
    actor(lerp(-60, 270, u) if u < 1 else 270, 600 - 0, .55 * (1 + .1 * u), n, 'grin', legs=10 * sin(n * 8))
    k = pop((n - 3.1) / .25)
    if k > 0: label(270, 880, 'STORE', 140 * k + 1, gold)

def watching(n):
    street(n)
    actor(150, 470, .75, n, 'flat', role=MAN, gaze=(10, 0))
    actor(400, 470, .75, n, 'flat', role=LADY, gaze=(-10, 0))
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 250, 'WATCHING', 120 * k + 1, sea)

def push(n, start, word, sw=False, c=sea):
    street(n)
    door(270, 520, 1.15, n, rattle=1, kid=lambda: kid_through(n, 'squint' if sw else 'grin', hands=[(-170, 110), (170, 110)], lean=8 * sin(n * 25)))
    if sw:
        for i in range(3): sweat(160 + 110 * i, 300, n + i)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 140 * k + 1, c)

def p1(n): push(n, 5.9, 'PUSH')
def stuck(n): push(n, 6.65, 'STUCK', False, red)
def p2(n): push(n, 7.65, 'HARDER', True, red)

def nothing(n):
    street(n)
    door(270, 520, 1.15, n, kid=lambda: kid_through(n, 'flat'))
    k = pop((n - 8.62) / .2)
    if k > 0: label(270, 880, 'NOTHING', 130 * k + 1, sea)

def sign(n, start, word):
    street(n)
    door(270, 30, 2.6, n)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 130 * k + 1, gold)

def readsign(n): sign(n, 9.15, 'READ IT')
def pullword(n): sign(n, 10.4, 'PULL')

def pull(n):
    street(n)
    door(270, 520, 1.15, n, rattle=1, kid=lambda: kid_through(n, 'grin', hands=[(-120, 0), (170, 120)], lean=-10 * abs(sin(n * 20))))
    k = pop((n - 10.9) / .25)
    if k > 0: label(270, 880, 'PULL', 150 * k + 1, sea)

def locked(n):
    street(n)
    door(270, 470, 1.6, n, sign=False, lock=True, rattle=1)
    burst(270 + 1.6 * 110, 470 + 1.6 * 135, n, red, 60, 150)
    k = pop((n - LOCK) / .2)
    if k > 0: label(270, 880, 'LOCKED', 140 * k + 1, red)

def hours(n):
    street(n)
    rect(90, 250, 450, 700, paper, 16)
    txt(270, 320, 'OPEN', 60, ink, 'impact')
    txt(270, 440, '9:00 AM', 80, red, 'impact')
    txt(270, 560, 'TO 9 PM', 50, ink, 'impact')
    k = pop((n - 12.65) / .25)
    if k > 0: label(270, 880, 'OPENS AT 9', 120 * k + 1, gold)

def nowclock(n):
    street(n)
    clockface(270, 470, 2.2, 8, 59, n)
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 880, '8:59', 150 * k + 1, red)

def endshot(n):
    street(n)
    door(270, 520, 1.15, n, sign=True, lock=True, kid=lambda: kid_through(n, 'flat', hands=[(-120, 240), (120, 0)]))
    label(270, 880, '1 MINUTE', 120, sea)

def hud(n):
    hudbadge(115, 62, 'PUSHES', '%d' % pushes(n), 1, sea, 90)
    hudbadge(425, 62, 'OPENS IN', '%d SEC' % opens(n), 1, red, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOU PUSHED', 'A DOOR THAT', 'SAID PULL?'], .05, y=178, sizes=[34, 38, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, strain, (1, 270, 480)),
    (3.0, walkup, (1, 270, 480)),
    (4.8, watching, (1, 270, 480)),
    (5.8, p1, (1, 270, 480)),
    (6.55, stuck, (1, 270, 480)),
    (7.55, p2, (1, 270, 480)),
    (8.55, nothing, (1, 270, 480)),
    (9.05, readsign, (1, 270, 480)),
    (10.3, pullword, (1.15, 270, 440)),
    (10.8, pull, (1, 270, 480)),
    (11.8, locked, (1, 270, 480)),
    (12.55, hours, (1, 270, 480)),
    (14.05, nowclock, (1, 270, 480)),
    (15.2, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 3.0, 4.4, 5.3, 6.0, 7.0, 7.6, 8.4, 9.1, 9.6, 10.4, 10.7, 11.3, 11.8, 12.5, 13.2, 13.6, 14.0, 14.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=LOCK, test='test' in sys.argv, sheet_times=times, hud=hud)
