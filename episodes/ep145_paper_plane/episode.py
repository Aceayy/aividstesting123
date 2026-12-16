"""Ep145: What if you threw a paper airplane in class?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *
ROLES.append(('#e79a70', '#6a6a70', '#5a4a3a', '#3a2a20'))
PRIN = len(ROLES) - 1

TITLE = 'What If You Threw a Paper Airplane in Class'
NAME = 14.05

def dist(n):
    if n < 6.2: return 0
    return min(212, int((n - 6.2) * 35))
def trouble(n):
    if n >= NAME: return 100
    return min(95, int(5 + n * 5))

def plane(x, y, s, a=0.0):
    tr(x, y, s)
    poly([(-80, 0), (80, -6), (-50, -40)], paper)
    poly([(-80, 0), (80, -6), (-40, 30)], '#e8e4d8')
    line([(-80, 0), (80, -6)], ink, 4)
    tr()

def hook(n):
    classroom(n)
    desk(700)
    actor(130, 560, .55, n, 'shock', gaze=(16, -10))
    plane(lerp(100, 450, (n / 1.5) % 1), 400 - 40 * sin(n * 3), 1.5)
    speedlines(n, paper, 5, 300, 500, 100)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'TOO FAR', 140 * k + 1, red)

def atdesk(n):
    classroom(n)
    desk(700)
    actor(270, 480, .85, n, 'grin', [(-130, 240), (130, 240)])

def board(n):
    classroom(n)
    actor(330, 500, .85, n, 'flat', [(-130, 240), (-230, -60)], role=3, gaze=(-16, -6))
    k = pop((n - 3.1) / .25)
    if k > 0: label(270, 880, 'BACK TURNED', 95 * k + 1, sea)

def fold(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    desk(560)
    u = (n * 3) % 1
    plane(270, 480, 2.2 + .2 * sin(n * 12))
    for d in (-1, 1): oval(270 + d * 190, 520, 50, 46, '#ffb67d')
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 880, 'FOLD FAST', 120 * k + 1, gold)

def throw(n):
    classroom(n)
    desk(700)
    u = ease((n - 6.15) / .4)
    actor(200, 480, .8, n, 'grin', [(-130, 240), (lerp(100, 220, u), lerp(-180, 0, u))])
    if u > .5: plane(lerp(380, 520, u), 380, 1.0)
    k = pop((n - 6.15) / .25)
    if k > 0: label(270, 880, 'THROW', 150 * k + 1, red)

def perfect(n):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    plane(270, 480 + 20 * sin(n * 3), 2.4)
    speedlines(n, paper, 8)
    for i in range(4): star(100 + 110 * i, 300 + 20 * sin(n * 5 + i), 16, gold)
    k = pop((n - 7.2) / .25)
    if k > 0: label(270, 880, 'PERFECT', 140 * k + 1, sea)

def overdesks(n):
    classroom(n)
    for i, (x, r) in enumerate(((90, 1), (270, 2), (450, 4))):
        head(x, 620, .55, n, 'shock', (0, -14), role=r)
    desk(700)
    u = (n - 8.05) / 1.0
    plane(lerp(-60, 600, u), 420, 1.2)
    k = pop((n - 8.2) / .25)
    if k > 0: label(270, 880, 'OVER DESKS', 115 * k + 1, gold)

def door(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    rect(150, 220, 400, 760, '#ae5b48', 10); rect(170, 240, 380, 740, '#dcecd2', 0, None)
    u = (n - 9.05) / 1.0
    plane(270, lerp(700, 420, u), lerp(1.4, .5, u))
    rect(-200, 760, 740, 1160, '#c98f6a', 0, None)
    k = pop((n - 9.2) / .25)
    if k > 0: label(270, 880, 'OUT THE DOOR', 105 * k + 1, red)

def hall(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    poly([(-200, 1160), (740, 1160), (300, 420), (240, 420)], '#d8cbb0', None)
    poly([(-200, 100), (240, 400), (240, 430), (-200, 1000)], '#4f8cff', '#2f5aa5', 4)
    poly([(740, 100), (300, 400), (300, 430), (740, 1000)], '#4f8cff', '#2f5aa5', 4)
    u = (n - 10.05) / 1.0
    plane(270, lerp(560, 420, u), lerp(1.4, .3, u))
    k = pop((n - 10.2) / .25)
    if k > 0: label(270, 880, 'DOWN THE HALL', 95 * k + 1, sea)

def office(n):
    rect(-200, -200, 740, 1160, '#d8e4ff', 0, None)
    rect(80, 170, 460, 250, '#5a4a3a', 10); txt(270, 210, 'PRINCIPAL', 44, gold, 'impact')
    actor(270, 470, .85, n, 'flat', [(-130, 240), (130, 240)], role=PRIN)
    rect(-200, 680, 740, 1160, '#8a5a3a', 0, None)
    u = ease((n - 11.2) / .6)
    plane(lerp(-80, 300, u), lerp(400, 660, u), 1.0)
    k = pop((n - 11.25) / .25)
    if k > 0: label(270, 880, 'LANDED', 140 * k + 1, red)

def speaker(n, name=False):
    classroom(n)
    j = 4 * sin(n * 40)
    tr(270 + j, 470, 1.6)
    rect(-110, -110, 110, 110, '#c8c0b0', 18)
    for i in range(5): line([(-70, -60 + 30 * i), (70, -60 + 30 * i)], ink, 6)
    tr()
    for d in (-1, 1):
        for i in range(2): curve((270 + d * (220 + 30 * i), 380), (270 + d * (250 + 30 * i), 470), (270 + d * (220 + 30 * i), 560), red, 6)
    if not name:
        k = pop((n - 12.5) / .25)
        if k > 0: label(270, 880, 'BZZZT', 150 * k + 1, red)
    else:
        k = pop((n - NAME) / .25)
        if k > 0:
            tr(270, 230, k); rect(-230, -45, 230, 45, paper, 20); txt(0, 0, 'MAX, TO THE OFFICE', 38, ink, 'impact'); tr()

def sp1(n): speaker(n)
def sp2(n): speaker(n, True)

def endshot(n):
    classroom(n)
    head(270, 480, 1.4, n, 'shock')
    label(270, 880, 'BUSTED', 150, red)

def hud(n):
    hudbadge(115, 62, 'FLIGHT', '%d FT' % dist(n), 1, sea, 90)
    hudbadge(425, 62, 'TROUBLE', '%d%%' % trouble(n), 1, red, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOU THREW', 'A PAPER AIRPLANE', 'IN CLASS?'], .05, y=178, sizes=[34, 36, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, atdesk, (1, 270, 480)),
    (2.95, board, (1, 270, 480)),
    (4.75, fold, (1, 270, 480)),
    (6.05, throw, (1, 270, 480)),
    (7.05, perfect, (1, 270, 480)),
    (8.05, overdesks, (1, 270, 480)),
    (9.05, door, (1, 270, 480)),
    (10.05, hall, (1, 270, 480)),
    (11.05, office, (1, 270, 480)),
    (12.4, sp1, (1, 270, 480)),
    (13.9, sp2, (1, 270, 480)),
    (15.1, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.5, 2.7, 3.5, 4.4, 5.5, 6.3, 7.3, 8.1, 9.0, 9.9, 10.4, 11.0, 11.6, 12.3, 12.7, 13.1, 13.5, 13.8, 14.1]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=NAME, test='test' in sys.argv, sheet_times=times, hud=hud)
