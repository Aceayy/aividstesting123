"""Ep111: What if your birthday candles wouldn't go out?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = "What If Your Birthday Candles Wouldn't Go Out"
SPLAT = 12.4
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1
ROLES.append(('#c98a5c', '#2b2b2b', '#e0a030', '#5a3a20'))
UNCLE = len(ROLES) - 1
FROST = '#ffd1e3'

def lit(n):
    if n < 1.3: return min(8, int(n * 7))
    if n < 5.1: return 8
    if n < 7.6: return 0
    if n < 9.4: return 8
    if n < 10.16: return 0
    if n < 11.6: return 8
    if n < 12.0: return 0
    return 8

def power(n):
    if n < 4.2: return int(n * 3)
    if n < 8.9: return 40
    if n < 11.1: return 70
    return min(100, int(70 + (n - 11.1) * 60))

def cake(x, y, s, n, frost=True):
    tr(x, y, s)
    rect(-170, 0, 170, 160, '#ff8fb1', 20)
    rect(-170, 60, 170, 80, paper, 6, None)
    if frost:
        rect(-180, -20, 180, 30, FROST, 20)
        for i in range(6): oval(-150 + 60 * i, 32, 18, 16, FROST, None)
    tr()
    on = lit(n)
    for i in range(8):
        cx = x + (-140 + 40 * i) * s
        rect(cx - 8 * s, y - 90 * s, cx + 8 * s, y - 20 * s, [sky, gold, grass, red][i % 4], 4, ink, 3)
        if i < on:
            f = 1 + .15 * sin(n * 25 + i)
            oval(cx, y - 112 * s, 12 * s, 20 * s * f, '#ffb020', ink, 3)
            oval(cx, y - 108 * s, 5 * s, 10 * s * f, '#fff3a0', None)
        else:
            curve((cx, y - 95 * s), (cx + 15 * s * sin(n * 6 + i), y - 130 * s), (cx, y - 165 * s), '#b8b8c8', 4)

def party(n):
    rect(-200, -200, 740, 1160, '#c9b8ff', 0, None)
    for i in range(7):
        x = i * 90 - 10
        curve((x, 90), (x + 45, 140), (x + 90, 90), [red, gold, sea, pink][i % 4], 8)
    rect(-200, 700, 740, 1160, '#e9a066', 0, None)
    rect(-200, 680, 740, 720, paper, 6)

def puff(x, y, s, n, power_=1.0):
    head(x, y, s, n, 'shock')
    for d in (-1, 1): oval(x + d * 100 * s, y + 75 * s, 26 * s * power_, 22 * s * power_, '#ff9b9b', None)

def wind(x, y, s, n, k=1.0):
    for i in range(5):
        u = (n * 3 + i * .2) % 1
        line([(x, y + (i - 2) * 30 * s), (x + 160 * s * k * u + 30, y + (i - 2) * 40 * s * u)], paper, 8)

def hook(n):
    party(n)
    cake(270, 600, 1.4, n)
    u = clamp(n / 1.3)
    mx = 270 + (-140 + 40 * min(7, int(n * 7))) * 1.4
    line([(mx, 600 - 112 * 1.4 - 10), (mx + 120, 360)], '#8a6a4a', 10)
    k = pop((n - .2) / .25)
    if k > 0: label(270, 880, 'MAKE A WISH', 90 * k + 1, gold)

def faceclose(n):
    party(n)
    head(270, 430, 1.25, n, 'grin')
    cake(270, 760, 1.2, n)

def singing(n):
    party(n)
    for i, (x, r) in enumerate([(90, 5), (270, DAD), (450, UNCLE)]):
        head(x, 420 + 8 * sin(n * 6 + i), .55, n, 'grin', role=r, talk=True)
        rect(x - 70, 500, x + 70, 680, ROLES[r][2], 26)
        txt(x + 50, 320 - 20 * ((n * 2 + i * .3) % 1), '♪', 40, ink)
    cake(270, 800, .6, n)
    k = pop((n - 3.1) / .25)
    if k > 0: label(270, 230, 'HAPPY BIRTHDAY', 80 * k + 1, red)

def blow(n, start, kk, txt_=None, c=sky):
    party(n)
    puff(170, 450, .95, n, kk)
    cake(400, 760, .75, n)
    wind(260, 540, 1, n, kk)
    if txt_:
        k = pop((n - start) / .25)
        if k > 0: label(270, 220, txt_, 110 * k + 1, c)

def blow1(n): blow(n, 4.3, 1.0, 'BLOW', sky)

def outshot(n):
    party(n)
    cake(270, 600, 1.4, n)
    k = pop((n - 5.2) / .25)
    if k > 0: label(270, 880, 'ALL OUT', 110 * k + 1, grass)

def claps(n):
    party(n)
    for i, (x, r) in enumerate([(90, 5), (270, DAD), (450, UNCLE)]):
        head(x, 420, .55, n, 'grin', role=r)
        rect(x - 70, 500, x + 70, 680, ROLES[r][2], 26)
        cl = abs(sin(n * 12 + i))
        for d in (-1, 1): oval(x + d * 25 * cl, 560, 22, 26, ROLES[r][0])
    cake(270, 800, .6, n)
    k = pop((n - 6.4) / .25)
    if k > 0: label(270, 230, 'YAAAY', 120 * k + 1, gold)

def relight(n):
    party(n)
    cake(270, 600, 1.4, n)
    if n > 7.6: burst(270, 440, (n - 7.6) * 2, gold)
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 880, 'RELIT', 120 * k + 1, red)

def blow2(n): blow(n, 9.1, 1.5, 'HARDER', red)

def again(n):
    party(n)
    cake(270, 600, 1.4, n)
    k = pop((n - 10.3) / .25)
    if k > 0: label(270, 880, 'AGAIN', 130 * k + 1, red)

def megablow(n):
    rect(-200, -200, 740, 1160, '#ff9b9b', 0, None)
    speedlines(n, paper, 10, 100, 900)
    puff(270, 480, 1.5 + .05 * sin(n * 40), n, 1.6)
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 870, 'FULL POWER', 100 * k + 1, red)

def splat(n):
    party(n)
    u = ease((n - SPLAT + .3) / .4)
    cake(160, 780, .6, n, u < .1)
    head(400, 440, .9, n, 'shock', role=UNCLE)
    rect(400 - 90, 520, 400 + 90, 700, ROLES[UNCLE][2], 30)
    if u < 1:
        oval(lerp(160, 400, u), lerp(760, 460, u), 50, 30, FROST)
    else:
        for bx, by in ((-60, -60), (0, -70), (60, -55), (-80, 60), (75, 55), (0, 25)): oval(400 + bx * .9, 440 + by * .9, 30, 22, FROST, None)
        burst(400, 450, (n - SPLAT - .1) * 2, FROST)
    k = pop((n - SPLAT) / .25)
    if k > 0: label(270, 220, 'SPLAT', 130 * k + 1, pink)

def uncle(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.5, n, 'flat', role=UNCLE)
    for bx, by in ((-60, -60), (0, -70), (60, -55), (-80, 60), (75, 55), (0, 25)): oval(270 + bx * 1.5, 480 + by * 1.5, 48, 34, FROST, None)
    for i in range(3): oval(220 + 50 * i, 660 + ((n * 2 + i * .3) % 1) * 160, 14, 18, FROST, None)
    k = pop((n - 13.9) / .25)
    if k > 0: label(270, 870, 'UNCLE', 120 * k + 1, pink)

def stilllit(n):
    party(n)
    cake(270, 600, 1.4, n, False)
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 880, 'STILL LIT', 120 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 460, 1.5, n, 'flat')
    label(270, 870, 'TRICK CANDLES', 90, gold)

def hud(n):
    hudbadge(115, 62, 'CANDLES LIT', '%d/8' % lit(n), 1, red, 90)
    hudbadge(425, 62, 'BLOW POWER', '%d%%' % power(n), 1, sea, 90)
    if n < 2.8:
        title(n, ['WHAT IF YOUR BIRTHDAY', "CANDLES WOULDN'T GO OUT?"], .05, y=178, sizes=[36, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, faceclose, (1, 270, 480)),
    (2.8, singing, (1, 270, 480)),
    (4.2, blow1, (1, 270, 480)),
    (5.1, outshot, (1, 270, 480)),
    (6.2, claps, (1, 270, 480)),
    (7.5, relight, (1, 270, 480)),
    (8.9, blow2, (1, 270, 480)),
    (10.1, again, (1, 270, 480)),
    (11.1, megablow, (1, 270, 480)),
    (12.1, splat, (1, 270, 480)),
    (13.8, uncle, (1, 270, 480)),
    (14.7, stilllit, (1, 270, 480)),
    (15.6, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, .9, 1.5, 2.3, 3.0, 3.8, 4.4, 5.0, 5.6, 6.3, 7.0, 7.8, 8.5, 9.2, 9.9, 10.4, 11.0, 11.8, 12.6, 13.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=SPLAT, test='test' in sys.argv, sheet_times=times, hud=hud)
