"""Ep135: What if your pencil kept breaking in the sharpener?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Pencil Kept Breaking in the Sharpener'
SNAPS = [6.7, 8.45, 9.4]
DOWN = 11.95

def plen(n):
    L = 190 - n * 1.2
    for t, cut in zip(SNAPS, (40, 45, 50)):
        if n >= t: L -= cut
    return max(30, L)

def tleft(n): return max(0, int(60 - n * 5))

def pencil(x, y, L, s=1, snapped=False):
    tr(x, y, s)
    rect(-L, -16, 0, 16, gold, 3)
    rect(-L - 24, -16, -L, 16, pink, 6)
    rect(-L - 4, -17, -L + 6, 17, '#b0b6c4', 0)
    if snapped:
        poly([(0, -16), (14, -4), (0, 16)], '#f2d3a0')
    else:
        poly([(0, -16), (34, 0), (0, 16)], '#f2d3a0'); poly([(22, -6), (34, 0), (22, 6)], ink, None)
    tr()

def sharpener(x, y, s=1):
    tr(x, y, s)
    rect(-10, -45, 100, 45, '#5aa0ff', 10)
    oval(-10, 0, 18, 22, ink, None)
    tr()

def desk_scene(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    desk(640)

def hook(n):
    desk_scene(n)
    actor(270, 400, .65, n, 'shock', [(-130, 240), (130, 240)])
    sharpener(330, 700, 1.4)
    pencil(310, 700, plen(n), 1.4, True)
    burst(330, 700, n, red, 40, 130)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'SNAP', 150 * k + 1, red)

def atdesk(n):
    desk_scene(n)
    actor(270, 430, .8, n, 'worry', [(-130, 240), (130, 240)])
    rect(140, 680, 400, 760, paper, 6)

def clock1(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    clockface(270, 470, 2.2, 12, 59 - int((n - 3) * 3), n)
    k = pop((n - 3.1) / .25)
    if k > 0: label(270, 880, '1 MIN LEFT', 120 * k + 1, red)

def paper_close(n, start, word):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    tr(270, 520, 1)
    rect(-200, -280, 200, 280, paper, 10)
    txt(-110, -220, 'NAME:', 34, ink, 'impact'); line([(-50, -200), (170, -200)], ink, 4)
    for i in range(6): line([(-160, -120 + 60 * i), (160, -120 + 60 * i)], '#c8d0e0', 4)
    tr()
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 130 * k + 1, sea)

def blankp(n): paper_close(n, 4.3, 'BLANK')

def sharpen(n, start, word):
    desk_scene(n)
    rect(-200, 300, 740, 640, '#ffdda1', 0, None)
    j = 4 * sin(n * 40)
    sharpener(320, 470 + j, 2.0)
    pencil(300, 470 + j, plen(n), 1.6)
    for i in range(5):
        u = (n * 2 + i / 5) % 1
        curve((330 + 60 * u, 560 + 120 * u), (350 + 70 * u, 600 + 120 * u), (330 + 90 * u, 620 + 140 * u), '#f2d3a0', 5)
    k = pop((n - start) / .25)
    if k > 0: label(270, 250, word, 120 * k + 1, sea)

def sh1(n): sharpen(n, 5.4, 'SHARPEN')
def sh2(n): sharpen(n, 7.15, 'AGAIN')
def sh3(n): sharpen(n, 8.9, 'AGAIN')

def snap(n, t):
    rect(-200, -200, 740, 1160, '#ff9a9a', 0, None)
    j = 10 * sin(n * 50)
    sharpener(320 + j, 470, 2.0)
    pencil(300 + j, 470, plen(n), 1.6, True)
    u = ease((n - t) / .3)
    tr(330 + 120 * u, 400 - 180 * u, 2.6); poly([(0, -14), (30, 0), (0, 14)], '#f2d3a0'); poly([(20, -5), (30, 0), (20, 5)], ink, None); tr()
    burst(330, 470, n, gold, 50, 150)
    k = pop((n - t) / .2)
    if k > 0: label(270, 880, 'SNAP', 150 * k + 1, red)

def sn1(n): snap(n, SNAPS[0])
def sn2(n): snap(n, SNAPS[1])
def sn3(n): snap(n, SNAPS[2])

def thumb(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    tr(270, 560, 1)
    rect(-150, -100, -30, 200, '#ffb67d', 50)
    oval(-90, -60, 40, 34, '#ffe0c8', '#d98f62', 3)
    tr()
    pencil(310, 520, plen(n), 2.0, True)
    k = pop((n - 9.85) / .25)
    if k > 0: label(270, 250, 'THUMB SIZE', 110 * k + 1, gold)

def thumb2(n):
    thumb(n)
    k = pop((n - 10.95) / .25)
    if k > 0: label(270, 880, 'SO SHORT', 120 * k + 1, red)

def pdown(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    actor(270, 470, .9, n, 'flat', [(-130, 240), (200, -100)], role=3, talk=n < 13.2)
    k = pop((n - 11.95) / .25)
    if k > 0:
        tr(270, 240, k); rect(-200, -45, 200, 45, paper, 20); txt(0, 0, 'PENCILS DOWN', 40, ink, 'impact'); tr()

def noname(n): paper_close(n, 13.5, 'NO NAME')

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    actor(270, 470, .9, n, 'sad', [(-130, 240), (140, 120)])
    pencil(270 + .9 * 140 + 50, 470 + .9 * 120, 30, 1.2, True)
    label(270, 880, 'TINY PENCIL', 95, red)

def hud(n):
    hudbadge(115, 62, 'PENCIL', '%d CM' % (plen(n) / 10), 1, gold, 90)
    hudbadge(425, 62, 'TIME LEFT', '%d SEC' % tleft(n), 1, red, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOUR PENCIL', 'KEPT BREAKING IN', 'THE SHARPENER?'], .05, y=178, sizes=[34, 36, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, atdesk, (1, 270, 480)),
    (3.0, clock1, (1, 270, 480)),
    (4.2, blankp, (1, 270, 480)),
    (5.3, sh1, (1, 270, 480)),
    (6.62, sn1, (1, 270, 480)),
    (7.1, sh2, (1, 270, 480)),
    (8.38, sn2, (1, 270, 480)),
    (8.85, sh3, (1, 270, 480)),
    (9.33, sn3, (1, 270, 480)),
    (9.8, thumb, (1, 270, 480)),
    (10.9, thumb2, (1, 270, 480)),
    (11.9, pdown, (1, 270, 480)),
    (13.4, noname, (1, 270, 480)),
    (14.8, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.8, 3.9, 5.0, 6.0, 6.6, 7.5, 7.8, 8.25, 8.6, 9.2, 9.8, 10.5, 11.0, 11.8, 12.4, 13.0, 13.6, 14.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=SNAPS[2], test='test' in sys.argv, sheet_times=times, hud=hud)
