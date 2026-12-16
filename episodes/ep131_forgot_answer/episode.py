"""Ep131: What if you raised your hand and then forgot the answer?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Raised Your Hand and Then Forgot the Answer'
BLANK = 9.7

def brain(n):
    if n < BLANK: return max(80, 100 - int(n * 2))
    return max(0, int(80 - (n - BLANK) * 300))

def eyes(n): return int(24 * min(1, max(0, (n - 8.69) / .8)))

def hand_up(n, x, y, s, m, role=0):
    actor(x, y, s, n, m, [(-120, 240), (150, -260 + 10 * sin(n * 8))], role=role)

def tq(n, start, x=270, y=220):
    k = pop((n - start) / .25)
    if k > 0:
        tr(x, y, k)
        rect(-150, -50, 150, 50, paper, 20)
        txt(0, 0, '7 x 8 = ?', 46, ink, 'impact')
        tr()

def hook(n):
    classroom(n)
    hand_up(n, 270, 470, .85, 'shock')
    for i in range(4):
        u = (n * .8 + i / 4) % 1
        txt(140 + 90 * i, 360 - 120 * u, '?', 50 + 20 * u, red, 'impact')
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'FORGOT', 140 * k + 1, red)

def teacher(n, m='smile', talk=False, point=False):
    classroom(n)
    hands = [(-120, 240), (240, 60)] if point else None
    actor(270, 520, .9, n, m, hands, role=3, talk=talk)

def t_look(n): teacher(n, 'smile')

def t_ask(n):
    teacher(n, 'smile', talk=n < 4.9)
    tq(n, 3.6)

def easy(n):
    classroom(n)
    desk(700)
    actor(270, 510, .9, n, 'grin')
    k = pop((n - 5.15) / .25)
    if k > 0: label(270, 250, 'EASY', 150 * k + 1, gold)

def shoot(n):
    classroom(n)
    desk(700)
    u = ease((n - 6.45) / .3)
    actor(270, 470, .9, n, 'grin', [(-120, 240), (lerp(140, 150, u), lerp(240, -260, u))])
    if u > .5: speedlines(n, paper, 6, 100, 400, 80)
    k = pop((n - 6.45) / .25)
    if k > 0: label(270, 880, 'HAND UP', 120 * k + 1, sea)

def picks(n):
    teacher(n, 'grin', talk=n < 8.4, point=True)
    k = pop((n - 7.7) / .25)
    if k > 0: label(270, 880, 'YOU', 160 * k + 1, red)

def turn(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    u = (n - 8.69) / .8
    for row in range(2):
        for i in range(3):
            j = row * 3 + i
            x = 110 + 160 * i
            y = 330 + 280 * row
            if u * 6 > j: head(x, y, .65, n, 'shock', role=[1, 2, 4, 2, 1, 4][j])
            else:
                tr(x, y, .65); oval(0, -40, 110, 110, ['#5a3b2a', '#c26b3a', '#3a2a20'][j % 3]); tr()
    k = pop((n - 8.75) / .25)
    if k > 0: label(270, 880, 'EVERYONE', 120 * k + 1, gold)

def blank(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    head(270, 560, 1.3, n, 'flat')
    tr(270, 260, 1)
    for d, r in [(-150, 30), (-110, 45)]: pass
    oval(0, 0, 190, 110, paper)
    tr()
    dot(150, 360, 20, paper); dot(190, 400, 13, paper)
    if n > 10.2:
        txt(270, 260, '...', 60, '#bbb3a0', 'impact')
    k = pop((n - BLANK) / .25)
    if k > 0: label(270, 880, 'BLANK', 150 * k + 1, sea)

def silence(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    clockface(270, 440, 1.8, 10, int((n - 10.9) * 5) % 60, n)
    s = min(10, int((n - 10.98) * 9.2) + 1)
    label(270, 880, '%d SEC' % s, 140, red)

def forgot(n):
    classroom(n)
    desk(700)
    actor(270, 470, .9, n, 'worry', talk=n < 13.3)
    for i in range(3): sweat(170 + 100 * i, 330, n + i)
    k = pop((n - 12.3) / .25)
    if k > 0:
        tr(270, 220, k); rect(-170, -45, 170, 45, paper, 20); txt(0, 0, 'I FORGOT', 44, ink, 'impact'); tr()

def neighbor(n):
    classroom(n)
    desk(700)
    actor(150, 480, .7, n, 'worry', gaze=(14, 0))
    actor(395, 480, .7, n, 'grin', [(-110, 240), (110, -200)], role=2, talk=n < 15.9)
    k = pop((n - 13.6) / .25)
    if k > 0:
        tr(395, 220, k); rect(-90, -45, 90, 45, paper, 20); txt(0, 0, '56!', 50, ink, 'impact'); tr()

def praise(n):
    classroom(n)
    actor(270, 520, .9, n, 'grin', [(-120, 240), (170, 40)], role=3, talk=True)
    for i in range(4): star(120 + 100 * i, 280 + 30 * sin(n * 5 + i), 22, gold)
    k = pop((n - 15.05) / .25)
    if k > 0: label(270, 880, 'CORRECT', 130 * k + 1, gold)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    head(270, 480, 1.4, n, 'flat')
    label(270, 880, 'MY ANSWER', 105, red)

def endshot2(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    head(270 + 25 * sin(n * 12), 480, 1.4, n, 'sad')
    label(270, 880, 'MY ANSWER', 105, red)

def hud(n):
    hudbadge(115, 62, 'BRAIN', '%d%%' % brain(n), 1, sea, 90)
    hudbadge(425, 62, 'EYES ON YOU', '%d' % eyes(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU RAISED', 'YOUR HAND AND THEN', 'FORGOT THE ANSWER?'], .05, y=178, sizes=[34, 34, 36], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, t_look, (1, 270, 480)),
    (3.0, t_ask, (1, 270, 480)),
    (5.0, easy, (1, 270, 480)),
    (6.35, shoot, (1, 270, 480)),
    (7.6, picks, (1, 270, 480)),
    (8.6, turn, (1, 270, 480)),
    (9.65, blank, (1, 270, 480)),
    (10.9, silence, (1, 270, 480)),
    (12.2, forgot, (1, 270, 480)),
    (13.45, neighbor, (1, 270, 480)),
    (15.0, praise, (1, 270, 480)),
    (16.1, endshot, (1, 270, 480)),
    (17.3, endshot2, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.8, 4.2, 5.5, 6.9, 8.0, 9.2, 10.3, 11.5, 12.8, 14.3, 15.4, 16.5, 17.6, 18.1, 2.5, 3.3, 9.0, 13.6, 18.3]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=BLANK, test='test' in sys.argv, sheet_times=sorted(times), hud=hud)
