"""Ep150: What if your jacket zipper got stuck?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Jacket Zipper Got Stuck'
ZIP = 14.05
JK = '#e85a5a'; JKD = '#b83a3a'

def zpos(n):
    if n < 4.1: return .05
    if n < 5.6: return .05 + .45 * (n - 4.1) / 1.5
    if n < 8.7: return .5 + .01 * sin(n * 40)
    if n < 9.9: return .5 - .5 * (n - 8.7) / 1.2
    if n < ZIP: return 0
    return min(1, (n - ZIP) / .5)
def recess(n): return max(0, int(15 - n * .9))

def hall(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    rect(-200, 760, 740, 1160, '#d8cbb0', 0, None)

def jacket(x, y, s, z, tug=0.0):
    tr(x, y, s)
    top, bot = -260, 260
    zy = bot - (bot - top) * z
    gap = 60
    poly([(-220, top), (0, top), (0, zy), (-gap, top + 10) if z < .95 else (0, top), (-220, top)], JK) if False else None
    rect(-230, top, 230, bot, JK, 30)
    poly([(-gap * (1 - z) - 8, top), (gap * (1 - z) + 8, top), (8, zy), (-8, zy)], '#48446a', None)
    line([(0, zy), (0, bot)], '#c0c4d0', 8)
    line([(-gap * (1 - z), top), (0, zy)], '#c0c4d0', 6); line([(gap * (1 - z), top), (0, zy)], '#c0c4d0', 6)
    rect(-16, zy - 10 + tug, 16, zy + 50 + tug, '#8a8a96', 8)
    tr()

def hook(n):
    hall(n)
    j = 6 * sin(n * 40)
    actor(270 + j, 400, .9, n, 'squint', [(-130, 240), (20, 220 + 30 * sin(n * 30))])
    for i in range(3): sweat(170 + 100 * i, 250, n + i)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'STUCK', 150 * k + 1, red)

def zclose(n, start=None, word=None, c=red, tug=0.0, shake=0.0):
    hall(n)
    j = shake * 10 * sin(n * 50)
    jacket(270 + j, 470, 1.2, zpos(n), tug)
    oval(270 + j, 470 + 1.2 * (260 - 520 * zpos(n)) + 70, 44, 40, '#ffb67d')
    if word:
        k = pop((n - start) / .25)
        if k > 0: label(270, 880, word, (112 if len(word) > 7 else 140) * k + 1, c)

def z0(n): zclose(n)
def zup(n): zclose(n, 4.1, 'ZIP UP', sea)
def zhalf(n): zclose(n, 5.65, 'HALFWAY', gold)
def zhard(n): zclose(n, 6.65, 'HARDER', red, 10 * sin(n * 30), 1)
def zstuck(n): zclose(n, 7.65, "WON'T MOVE", red, 0, .5)
def zyank(n): zclose(n, 8.65, 'YANK', red, 0, 1)
def zbottom(n): zclose(n, 9.95, 'BOTTOM', red)

def recess_view(n):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    rect(-200, 640, 740, 1160, grass, 0, None)
    for x, r in ((120, 1), (300, 2), (450, 4)):
        actor(x + 30 * sin(n * 3 + x), 480 + 20 * abs(sin(n * 6 + x)), .45, n, 'grin', [(-160, -80), (160, -80)], role=r, legs=20 * sin(n * 6 + x))
    k = pop((n - 2.55) / .25)
    if k > 0: label(270, 250, 'RECESS', 150 * k + 1, sea)

def friend(n):
    hall(n)
    u = ease((n - 11.7) / .8)
    actor(150, 470, .75, n, 'worry')
    actor(lerp(600, 390, u), 470, .75, n, 'smile', role=2, legs=20 * sin(n * 8) * (1 - u))
    k = pop((n - 11.75) / .25)
    if k > 0: label(270, 880, 'HELP', 150 * k + 1, sea)

def onepull(n):
    hall(n)
    jacket(270, 470, 1.2, zpos(n))
    oval(330, 470 + 1.2 * (260 - 520 * zpos(n)) + 70, 44, 40, '#ffe1ad')
    k = pop((n - 13.05) / .25)
    if k > 0: label(270, 880, 'ONE PULL', 130 * k + 1, gold)

def ziiip(n):
    hall(n)
    jacket(270, 470, 1.2, zpos(n))
    if n < ZIP + .6: speedlines(n, paper, 6, 200, 800, 100)
    for i in range(4): star(100 + 110 * i, 220 + 20 * sin(n * 5 + i), 16, gold)
    k = pop((n - ZIP) / .2)
    if k > 0: label(270, 880, 'ZIIIP', 150 * k + 1, sea)

def bell(n):
    rect(-200, -200, 740, 1160, '#ffd36a', 0, None)
    j = 12 * sin(n * 50)
    tr(270 + j, 470, 1.6)
    poly([(-90, 60), (-60, -60), (60, -60), (90, 60)], gold)
    rect(-110, 50, 110, 80, gold, 10)
    oval(0, 100, 20, 20, ink)
    tr()
    k = pop((n - 15.35) / .2)
    if k > 0: label(270, 880, 'RIIING', 140 * k + 1, red)

def endshot(n):
    hall(n)
    actor(270, 420, .9, n, 'flat', [(-130, 240), (130, 240)])
    rect(270 - .9 * 230 * .45, 420 + .9 * 100, 270 + .9 * 230 * .45, 420 + .9 * 280, JK, 20)
    line([(270, 420 + .9 * 100), (270, 420 + .9 * 280)], '#c0c4d0', 6)
    label(270, 880, 'RECESS OVER', 92, red)

def hud(n):
    hudbadge(115, 62, 'ZIPPED', '%d%%' % int(zpos(n) * 100), 1, red, 90)
    hudbadge(425, 62, 'RECESS', '%d MIN' % recess(n), 1, sea, 90)
    if n < 2.1:
        title(n, ['WHAT IF YOUR', 'JACKET ZIPPER', 'GOT STUCK?'], .05, y=178, sizes=[36, 38, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, z0, (1, 270, 480)),
    (2.4, recess_view, (1, 270, 480)),
    (3.95, zup, (1, 270, 480)),
    (5.5, zhalf, (1, 270, 480)),
    (6.5, zhard, (1, 270, 480)),
    (7.5, zstuck, (1, 270, 480)),
    (8.55, zyank, (1, 270, 480)),
    (9.85, zbottom, (1, 270, 480)),
    (10.8, zbottom, (1, 270, 480)),
    (11.65, friend, (1, 270, 480)),
    (12.9, onepull, (1, 270, 480)),
    (13.95, ziiip, (1, 270, 480)),
    (15.2, bell, (1, 270, 480)),
    (16.5, endshot, (1, 270, 480)),
    (17.5, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.8, 4.4, 5.3, 6.1, 7.0, 7.8, 8.8, 9.6, 10.4, 11.4, 12.2, 12.8, 13.4, 14.0, 14.6, 15.2, 15.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=ZIP, test='test' in sys.argv, sheet_times=times, hud=hud)
