"""Ep141: What if it snowed all night but school wasn't canceled?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = "What If It Snowed All Night but School Wasn't Canceled"
CANCEL = 14.8

def snow_in(n): return int(4 + n * .9)
def refreshes(n): return sum(n >= t for t in (8.45, 9.2, 9.65))

def snowfall(n, k=1.0, dense=24):
    for i in range(dense):
        x = (i * 97 + 40 * sin(n + i)) % 600 - 30
        y = (i * 53 + n * 120 * k) % 1000 - 20
        dot(x, y, 5 + (i % 3) * 2, paper)

def outside(n, depth=0):
    rect(-200, -200, 740, 1160, '#c8d6ea', 0, None)
    rect(-200, 700 - depth, 740, 1160, '#f6f8ff', 0, None)
    oval(100, 700 - depth, 200, 40, '#f6f8ff', None); oval(420, 700 - depth, 220, 50, '#f6f8ff', None)

def puffy(n, x, y, s, layers=3, m='flat'):
    cols = ['#e85a5a', '#5aa0ff', '#f2b84b']
    for i in reversed(range(layers)):
        w = (130 + 26 * (i + 1)) * s
        rect(x - w, y + (90 - 12 * i) * s, x + w, y + (290 + 14 * i) * s, cols[i % 3], 60 * s)
    actor(x, y, s, n, m, [(-150 - 20 * layers, 230), (150 + 20 * layers, 230)])
    oval(x, y - 120 * s, 120 * s, 50 * s, '#e85a5a')
    dot(x, y - 175 * s, 22 * s, paper)

def stop_sign(x, y):
    line([(x, y), (x, y + 420)], '#8a8a96', 10)
    rect(x - 60, y - 40, x + 60, y + 40, sea, 12); txt(x, y, 'BUS', 36, paper, 'impact')

def hook(n):
    outside(n, 60)
    stop_sign(440, 300)
    puffy(n, 230, 430, .8, 3, 'worry')
    rect(-200, 800, 740, 1160, '#f6f8ff', 0, None)
    snowfall(n)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'NO SNOW DAY?', 78 * k + 1, red)

def window(n, start=None, word=None):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    rect(60, 330, 480, 800, '#af633c', 14)
    rect(80, 350, 460, 780, '#e8eef8', 4)
    rect(80, 680, 460, 780, paper, 0, None)
    tr(0, 0, 1)
    for i in range(18):
        x = 90 + (i * 61 + 20 * sin(n + i)) % 360
        y = 360 + (i * 47 + n * 90) % 400
        dot(x, y, 6, paper)
    tr()
    line([(270, 350), (270, 780)], '#af633c', 10); line([(80, 565), (460, 565)], '#af633c', 10)
    if word:
        k = pop((n - start) / .25)
        if k > 0: label(270, 900, word, 140 * k + 1, sea)

def win1(n): window(n)
def white(n): window(n, 4.35, 'WHITE')

def wake(n):
    bedroom(n)
    rect(40, 640, 500, 760, '#5a7ad0', 30)
    actor(270, 430, .8, n, 'squint', [(-160, -200), (160, -200)])
    rect(-200, 700, 740, 1160, '#5a7ad0', 0, None)
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 900, 'WAKE UP', 140 * k + 1, gold)

def schoollist(n, start, word, spin=False, canceled=False):
    rect(-200, -200, 740, 1160, '#2a2540', 0, None)
    phone(270, 500, 2.4)
    txt(270, 260, 'CLOSED TODAY', 34, ink, 'impact')
    names = ['OAK HILL', 'PINE GROVE', 'RIVER ELEM', 'MAPLE MID'] if not canceled else ['YOUR SCHOOL']
    for i, nm in enumerate(names):
        rect(130, 310 + 70 * i, 410, 365 + 70 * i, '#ffe1e1' if canceled else '#e6e2f2', 12, None)
        txt(270, 337 + 70 * i, nm, 30, red if canceled else ink, 'impact')
    if spin:
        for i in range(8):
            a = i * .785 + n * 8
            dot(270 + 50 * cos(a), 680 + 50 * sin(a), 8 + i, '#8a82c8')
    k = pop((n - start) / .25)
    if k > 0: label(270, 900, word, 130 * k + 1, red if not canceled else gold)

def list1(n): schoollist(n, 5.4, 'THE LIST')
def notthere(n): schoollist(n, 6.95, 'NOT THERE')
def ref1(n): schoollist(n, 8.45, 'REFRESH', True)
def ref2(n): schoollist(n, 9.2, 'AGAIN', True)

def nothing(n):
    rect(-200, -200, 740, 1160, '#2a2540', 0, None)
    head(270, 480, 1.4, n, 'flat')
    k = pop((n - 9.65) / .2)
    if k > 0: label(270, 880, 'NOTHING', 140 * k + 1, red)

def jackets(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    layers = 1 + min(2, int((n - 10.1) * 2))
    puffy(n, 270, 430, .95, layers, 'flat')
    k = pop((n - 10.15) / .25)
    if k > 0: label(270, 900, 'X%d JACKETS' % layers, 92 * k + 1, sea)

def waiting(n):
    d = (n - 11.6) * 60
    outside(n, 60 + d)
    stop_sign(440, 300)
    puffy(n, 230, 430, .8, 3, 'flat')
    rect(-200, 820 - d, 740, 1160, '#f6f8ff', 0, None)
    snowfall(n, 1.4, 34)
    k = pop((n - 11.7) / .25)
    if k > 0: label(270, 880, 'WAITING', 130 * k + 1, sea)

def buzz(n):
    outside(n, 120)
    j = 10 * sin(n * 60)
    phone(270 + j, 480, 1.8)
    rect(160 + j, 400, 380 + j, 470, sea, 14, None); txt(270 + j, 435, 'NEW MESSAGE', 28, paper, 'impact')
    for d in (-1, 1):
        for i in range(2): line([(270 + d * (170 + 30 * i), 380), (270 + d * (190 + 30 * i), 580)], ink, 6)
    snowfall(n)
    k = pop((n - 13.5) / .25)
    if k > 0: label(270, 880, 'BZZZ', 150 * k + 1, red)

def canceled(n): schoollist(n, CANCEL, 'CANCELED', canceled=True)

def endshot(n):
    outside(n, 200)
    head(270, 480, 1.3, n, 'flat')
    for i in range(6): dot(180 + 35 * i, 330 + 10 * sin(i), 14, paper)
    rect(-200, 700, 740, 1160, '#f6f8ff', 0, None)
    snowfall(n)
    label(270, 880, 'TOO LATE', 130, red)

def hud(n):
    hudbadge(115, 62, 'SNOW', '%d IN' % snow_in(n), 1, sea, 90)
    hudbadge(425, 62, 'REFRESHES', '%d' % refreshes(n), 1, red, 90)
    if n < 2.9:
        title(n, ['WHAT IF IT SNOWED', 'ALL NIGHT BUT SCHOOL', "WASN'T CANCELED?"], .05, y=178, sizes=[34, 32, 36], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, win1, (1, 270, 480)),
    (3.2, wake, (1, 270, 480)),
    (4.25, white, (1, 270, 480)),
    (5.25, list1, (1, 270, 480)),
    (6.8, notthere, (1, 270, 480)),
    (8.35, ref1, (1, 270, 480)),
    (9.1, ref2, (1, 270, 480)),
    (9.6, nothing, (1, 270, 480)),
    (10.05, jackets, (1, 270, 480)),
    (11.6, waiting, (1, 270, 480)),
    (13.4, buzz, (1, 270, 480)),
    (14.7, canceled, (1, 270, 480)),
    (15.6, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.9, 3.9, 4.8, 6.1, 7.4, 8.0, 8.5, 8.9, 9.6, 10.3, 11.1, 11.8, 12.4, 12.9, 13.3, 13.7, 14.1, 14.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=CANCEL, test='test' in sys.argv, sheet_times=times, hud=hud)
