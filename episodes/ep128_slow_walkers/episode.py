"""Ep128: What if you got stuck behind slow walkers in the hallway?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Got Stuck Behind Slow Walkers in the Hallway'
BELL = 16.0
WALK = [(1, -1), (2, 0), (4, 1)]

def bellin(n): return max(0, int(40 - n * 2.5))

def dist(n): return max(0, int(50 - n * 2.6))

def hall(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    for i in range(-3, 12):
        x = i * 70 - (n * 20) % 70
        rect(x, 200, x + 64, 720, '#4f8cff', 4, '#2f5aa5', 4)
        for j in range(3): line([(x + 16, 240 + j * 14), (x + 48, 240 + j * 14)], '#2f5aa5', 3)
    rect(-200, 720, 740, 1160, '#d8cbb0', 0, None)

def walkers(n, shift=0.0, s=.7, y=480):
    for i, (r, d) in enumerate(WALK):
        x = 270 + d * 150 + shift
        actor(x, y + 6 * sin(n * 2 + i), s, n, 'flat', [(-130, 230), (130, 230)], role=r, legs=6 * sin(n * 2 + i))

def peeker(n, dx=0.0, m='angry'):
    head(270 + dx, 300, .5, n, m)

def hook(n):
    hall(n)
    peeker(n, 120 * sin(n * 4), 'angry')
    walkers(n, 30 * sin(n * 4))
    k = pop((n - .1) / .25)
    if k > 0: label(270, 870, 'MOVE', 150 * k + 1, red)

def frustrated(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    head(270, 480, 1.5, n, 'angry')
    for i in range(3): sweat(160 + 110 * i, 320, n + i)

def bellclock(n):
    hall(n)
    clockface(270, 470, 2.0, 8, 59, n)
    k = pop((n - 3.7) / .25)
    if k > 0: label(270, 880, 'BELL SOON', 120 * k + 1, red)

def longhall(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    poly([(-200, 1160), (740, 1160), (300, 420), (240, 420)], '#d8cbb0', None)
    poly([(-200, 100), (240, 400), (240, 430), (-200, 1000)], '#4f8cff', '#2f5aa5', 4)
    poly([(740, 100), (300, 400), (300, 430), (740, 1000)], '#4f8cff', '#2f5aa5', 4)
    rect(250, 380, 290, 430, '#ae5b48', 2)
    actor(270, 760, .5, n, 'worry', gaze=(0, -16))
    k = pop((n - 5.6) / .25)
    if k > 0: label(270, 850, 'DOWN THE HALL', 85 * k + 1, sea)

def sidebyside(n):
    hall(n)
    walkers(n, 0, .75, 450)
    k = pop((n - 8.1) / .25)
    if k > 0: label(270, 220, 'SIDE BY SIDE', 100 * k + 1, gold)

def superslow(n):
    hall(n * .1)
    walkers(n * .2, 0, .75, 450)
    tr(270, 840, 1)
    oval(0, 0, 60, 50, '#c98a5a'); oval(-70, 30, 50, 18, '#9fd8b0'); line([(-100, 20), (-110, -10)], ink, 4)
    tr()
    k = pop((n - 10.15) / .2)
    if k > 0: label(270, 220, 'SUPER SLOW', 100 * k + 1, sea)

def goside(n, start, d, word):
    hall(n)
    u = ease((n - start) / .5)
    peeker(n, d * 200 * u, 'grin' if u < 1 else 'angry')
    walkers(n, 0)
    k = pop((n - start) / .25)
    if k > 0: label(270, 870, word, 120 * k + 1, sea)

def drift(n, start, d, word):
    hall(n)
    u = ease((n - start) / .5)
    peeker(n, d * 200, 'angry' if u > .5 else 'grin')
    walkers(n, d * 140 * u)
    k = pop((n - start) / .25)
    if k > 0: label(270, 870, word, 110 * k + 1, red)

def left1(n): goside(n, 10.9, -1, 'GO LEFT')
def drift1(n): drift(n, 12.45, -1, 'BLOCKED')
def right1(n): goside(n, 13.45, 1, 'GO RIGHT')
def drift2(n): drift(n, 15.0, 1, 'NOPE')

def bellring(n):
    rect(-200, -200, 740, 1160, '#ffd36a', 0, None)
    j = 12 * sin(n * 50)
    tr(270 + j, 470, 1.6)
    poly([(-90, 60), (-60, -60), (60, -60), (90, 60)], gold)
    rect(-110, 50, 110, 80, gold, 10)
    oval(0, 100, 20, 20, ink)
    tr()
    for i in range(3):
        r = 140 + i * 50 + (n * 160) % 50
        curve((270 - r, 330), (270 - r - 30, 470), (270 - r, 610), red, 6)
        curve((270 + r, 330), (270 + r + 30, 470), (270 + r, 610), red, 6)
    k = pop((n - BELL) / .2)
    if k > 0: label(270, 880, 'RIIING', 140 * k + 1, red)

def classroomdoor(n):
    hall(n)
    rect(330, 240, 520, 720, '#ae5b48', 8)
    rect(360, 270, 490, 330, sea, 6); txt(425, 300, 'ROOM 12', 26, paper, 'impact')
    u = ease((n - 17.0) / 1.2)
    for i, (r, d) in enumerate(WALK):
        x = lerp(100 + 90 * i, 425, u)
        if u < .95: actor(x, 470, .45 * (1 - .4 * u), n, 'flat', role=r)
    actor(120, 450, .7, n, 'shock', gaze=(16, 0))
    k = pop((n - 17.2) / .25)
    if k > 0: label(270, 870, 'YOUR CLASS', 110 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    head(270, 480, 1.5, n, 'flat')
    label(270, 870, 'LATE', 160, red)

def hud(n):
    hudbadge(115, 62, 'BELL IN', '%d SEC' % bellin(n), 1, red, 90)
    hudbadge(425, 62, 'TO CLASS', '%d M' % dist(n), 1, sea, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU GOT STUCK', 'BEHIND SLOW WALKERS', 'IN THE HALLWAY?'], .05, y=178, sizes=[34, 36, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, frustrated, (1, 270, 480)),
    (2.8, bellclock, (1, 270, 480)),
    (5.3, longhall, (1, 270, 480)),
    (6.6, longhall, (1.25, 270, 560)),
    (7.9, sidebyside, (1, 270, 480)),
    (10.0, superslow, (1, 270, 480)),
    (10.8, left1, (1, 270, 480)),
    (12.3, drift1, (1, 270, 480)),
    (13.3, right1, (1, 270, 480)),
    (14.8, drift2, (1, 270, 480)),
    (15.9, bellring, (1, 270, 480)),
    (16.9, classroomdoor, (1, 270, 480)),
    (18.7, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.6, 4.7, 5.7, 6.6, 7.4, 8.4, 9.1, 9.8, 10.5, 11.3, 11.9, 12.7, 13.4, 14.1, 14.8, 15.6, 16.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=BELL, test='test' in sys.argv, sheet_times=times, hud=hud)
