"""Ep147: What if you got stuck halfway across the monkey bars?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Got Stuck Halfway Across the Monkey Bars'
FALL = 12.3

def grip(n):
    if n >= 11.3: return 0
    return max(3, int(100 - n * 8.5))
def bars(n): return 4 if n < 5.0 else 4

def park(n, ground=1100):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    for i in range(3): oval(80 + 200 * i, 140 + 20 * (i % 2), 70, 26, paper, None)
    rect(-200, ground, 740, 1160, '#e0c48a', 0, None)

def bars_set(y=240, x0=-200, gap=110, n_=10):
    line([(-200, y - 14), (740, y - 14)], '#2a7ab0', 12); line([(-200, y + 14), (740, y + 14)], '#2a7ab0', 12)
    for i in range(n_): line([(x0 + gap * i, y - 22), (x0 + gap * i, y + 22)], '#ffca44', 10)

def hanger(n, x, y, s, m='squint', shake=0.0, reach=0.0):
    j = shake * 8 * sin(n * 45)
    hands = [(-110 + j, -300), (110 + 160 * reach + j, -300 + 0 * reach)]
    actor(x + j * s, y, s, n, m, hands, legs=8 * sin(n * 3))

def hook(n):
    park(n)
    bars_set(250)
    hanger(n, 270, 250 + 300 * .8, .8, 'squint', 1)
    for i in range(3): sweat(180 + 90 * i, 370, n + i)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'STUCK', 150 * k + 1, red)

def strain(n):
    park(n)
    head(270 + 6 * sin(n * 40), 600, 1.3, n, 'squint')
    for i in range(3): sweat(150 + 120 * i, 440, n + i)

def watching(n):
    park(n)
    for x, r in ((110, 1), (270, 2), (430, 4)):
        actor(x, 500, .55, n, 'smile', role=r, gaze=(0, -16))
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 250, 'WATCHING', 120 * k + 1, sea)

def reach(n):
    park(n)
    bars_set(250, -160, 140)
    u = ease((n - 4.3) / 1.2)
    hanger(n, 220, 250 + 300 * .8, .8, 'squint', .3, u)
    k = pop((n - 4.35) / .25)
    if k > 0: label(270, 880, 'REACH', 150 * k + 1, sea)

def shaking(n):
    park(n)
    bars_set(250)
    hanger(n, 270, 250 + 300 * .8, .8, 'worry', 2)
    k = pop((n - 6.15) / .25)
    if k > 0: label(270, 880, 'SHAKING', 140 * k + 1, red)

def gapview(n, start, word, d):
    park(n)
    line([(-200, 236), (740, 236)], '#2a7ab0', 12); line([(-200, 264), (740, 264)], '#2a7ab0', 12)
    for x in (270 - 260, 270 + 260):
        line([(x, 228), (x, 272)], '#ffca44', 10)
    hanger(n, 270 - d * 200, 250 + 300 * .8, .8, 'worry', 1)
    line([(270 + d * 40, 330), (270 + d * 220, 330)], red, 8)
    poly([(270 + d * 220, 310), (270 + d * 250, 330), (270 + d * 220, 350)], red, None)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 140 * k + 1, red)

def fwd(n):
    park(n)
    bars_set(250, -150, 330)
    hanger(n, 180, 250 + 300 * .8, .8, 'worry', 1)
    line([(300, 360), (430, 360)], red, 8); poly([(430, 340), (460, 360), (430, 380)], red, None)
    k = pop((n - 7.45) / .25)
    if k > 0: label(270, 880, 'TOO FAR', 140 * k + 1, red)

def back(n):
    park(n)
    bars_set(250, 30, 330)
    hanger(n, 360, 250 + 300 * .8, .8, 'worry', 1)
    line([(240, 360), (110, 360)], red, 8); poly([(110, 340), (80, 360), (110, 380)], red, None)
    k = pop((n - 8.75) / .25)
    if k > 0: label(270, 880, 'NO WAY BACK', 100 * k + 1, red)

def slipping(n):
    park(n)
    line([(-200, 400), (740, 400)], '#ffca44', 40)
    u = (n - 9.9) / 1.2
    for d in (-1, 1):
        x = 270 + d * 120
        oval(x, 420 + 40 * u, 70, 60, '#ffb67d')
        for i in range(3): oval(x - 40 + 40 * i, 380 + 40 * u, 18, 26, '#ffb67d')
    for i in range(3): sweat(160 + 110 * i, 520, n + i)
    k = pop((n - 10.0) / .25)
    if k > 0: label(270, 880, 'SLIPPING', 130 * k + 1, red)

def letgo(n):
    park(n)
    bars_set(250)
    actor(270, 250 + 300 * .8 + 20 * ease((n - 11.3) / .4), .8, n, 'shock', [(-200, -150), (200, -150)])
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 880, 'LET GO', 150 * k + 1, gold)

def fall(n):
    park(n)
    bars_set(250)
    u = ease((n - FALL) / .3)
    actor(270, 490 + 20 * u, .8, n, 'shock', [(-200, -200), (200, -200)])
    speedlines(n, paper, 6, 200, 800, 100)
    k = pop((n - FALL) / .2)
    if k > 0: label(270, 880, 'FALL', 160 * k + 1, red)

def inch(n):
    park(n, 700)
    line([(-200, 330), (740, 330)], '#ffca44', 30)
    for d in (-1, 1):
        x = 270 + d * 80
        line([(x, 0), (x, 640)], '#48446a', 60)
        rect(x - 50, 640, x + 60, 690, paper, 20)
    line([(470, 690), (470, 700)], red, 4)
    txt(470, 650, '1 IN', 40, red, 'impact')
    k = pop((n - 13.05) / .25)
    if k > 0: label(270, 880, 'RIGHT THERE', 100 * k + 1, sea)

def endshot(n, word='OH', start=0):
    park(n, 760)
    actor(270, 420, .9, n, 'flat', [(-130, 240), (130, 240)])
    label(270, 880, word, 150, gold)

def end1(n): endshot(n, 'OH.')
def end2(n): endshot(n, 'NOBODY SAW')

def hud(n):
    hudbadge(115, 62, 'GRIP', '%d%%' % grip(n), 1, red, 90)
    hudbadge(425, 62, 'BARS LEFT', '%d' % (4 if n < 12.3 else 0), 1, sea, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU GOT STUCK', 'HALFWAY ACROSS THE', 'MONKEY BARS?'], .05, y=178, sizes=[32, 34, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, strain, (1, 270, 480)),
    (3.15, watching, (1, 270, 480)),
    (4.2, reach, (1, 270, 480)),
    (6.0, shaking, (1, 270, 480)),
    (7.3, fwd, (1, 270, 480)),
    (8.55, back, (1, 270, 480)),
    (9.85, slipping, (1, 270, 480)),
    (11.15, letgo, (1, 270, 480)),
    (12.15, fall, (1, 270, 480)),
    (12.9, inch, (1, 270, 480)),
    (14.4, end1, (1, 270, 480)),
    (15.4, end1, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.5, 2.9, 3.8, 4.6, 5.4, 6.5, 7.6, 8.7, 9.8, 10.4, 10.7, 11.2, 11.8, 12.4, 12.9, 13.3, 13.7, 14.0, 14.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=FALL, test='test' in sys.argv, sheet_times=times, hud=hud)
