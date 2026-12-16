"""Ep134: What if you got a splinter and your mom found out?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Got a Splinter and Your Mom Found Out'
POP = 14.2

def tools(n): return sum(n >= t for t in (7.2, 8.45, 9.45, 10.5))
def panic(n):
    if n >= POP: return max(0, int(99 - (n - POP) * 200))
    return min(99, int(10 + n * 6.5))

def room(n, c='#ffe0e8'):
    rect(-200, -200, 740, 1160, c, 0, None)
    rect(-200, 760, 740, 1160, '#c98f6a', 0, None)

def finger(x, y, s, n, splinter=True):
    tr(x, y, s)
    rect(-60, -260, 60, 80, '#ffb67d', 55)
    oval(0, -200, 36, 30, '#ffe0c8', '#d98f62', 3)
    if splinter: line([(-8, -110), (10, -140)], '#6a4a2a', 5)
    tr()

def tweezers(x, y, s):
    tr(x, y, s)
    line([(-14, -140), (-3, 60)], '#9aa4b4', 10); line([(14, -140), (3, 60)], '#9aa4b4', 10)
    tr()

def needle(x, y, s):
    tr(x, y, s)
    line([(0, -140), (0, 80)], '#9aa4b4', 7); oval(0, -125, 5, 12, None if False else '#ffe0e8', '#9aa4b4', 3)
    tr()

def lamp(x, y, s, n, on=True):
    if on:
        poly([(x - 40 * s, y + 40 * s), (x + 40 * s, y + 40 * s), (x + 220 * s, y + 500 * s), (x - 220 * s, y + 500 * s)], '#fff6b0', None)
    tr(x, y, s)
    poly([(-80, 40), (80, 40), (50, -50), (-50, -50)], '#5aa0ff')
    line([(0, -50), (0, -200)], ink, 10)
    tr()

def mom(n, x, y, s, m='squint', hands=None, glasses=False, talk=False):
    actor(x, y, s, n, m, hands, role=5, talk=talk)
    if glasses:
        yy = y + s * (sin(n * 4) * 3)
        for d in (-1, 1): oval(x + d * 42 * s, yy, 40 * s, 40 * s, None, ink, 7)
        line([(x - 4 * s, yy), (x + 4 * s, yy)], ink, 6)

def hook(n):
    room(n)
    lamp(130, 160, 1.0, n)
    mom(n, 150, 480, .7, 'squint', [(-130, 240), (180, 120)], glasses=True)
    tweezers(150 + .7 * 180 + 10, 480 + .7 * 70, .8)
    actor(400, 480, .7, n, 'shock', [(-160, 150), (130, -200)], talk=True)
    for i in range(3): sweat(330 + 50 * i, 360, n + i)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'SPLINTER', 130 * k + 1, red)

def fing1(n):
    room(n)
    finger(270, 760, 1.4, n)

def tiny(n):
    room(n)
    finger(270, 880, 2.4, n)
    k = pop((n - 3.6) / .2)
    if k > 0: label(270, 250, 'TINY', 150 * k + 1, sea)

def barely(n):
    room(n)
    finger(270, 900, 2.4, n)
    oval(270, 560, 130, 130, None, ink, 14)
    line([(360, 650), (470, 760)], ink, 22)
    k = pop((n - 4.35) / .25)
    if k > 0: label(270, 250, 'BARELY', 140 * k + 1, gold)

def grab(n):
    room(n)
    u = ease((n - 5.9) / .4)
    mom(n, 150, 470, .75, 'squint', [(-130, 240), (lerp(130, 250, u), 160)])
    actor(400, 470, .75, n, 'worry', [(lerp(-130, -200, u), 160), (130, 240)])
    k = pop((n - 5.9) / .25)
    if k > 0: label(270, 880, 'GRAB', 150 * k + 1, red)

def toolshot(n, start, fn, word, c):
    room(n)
    mom(n, 270, 470, .85, 'squint', [(-130, 240), (190, 60)], glasses=n >= 9.45)
    fn(270 + .85 * 190 + 15, 470 + .85 * 20, 1.0)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 130 * k + 1, c)

def tw(n): toolshot(n, 7.2, tweezers, 'TWEEZERS', sea)
def nd(n): toolshot(n, 8.45, needle, 'NEEDLE', red)

def gl(n):
    room(n)
    mom(n, 270, 470, 1.0, 'flat', glasses=True)
    k = pop((n - 9.45) / .25)
    if k > 0: label(270, 880, 'GLASSES', 130 * k + 1, gold)

def lp(n):
    room(n, '#2a2540')
    lamp(270, 150, 1.2, n, n > 10.6)
    mom(n, 270, 520, .8, 'squint', glasses=True)
    k = pop((n - 10.5) / .25)
    if k > 0: label(270, 880, 'BIG LAMP', 130 * k + 1, gold)

def yell(n):
    room(n)
    j = 8 * sin(n * 40)
    head(270 + j, 480, 1.5, n, 'shock', talk=True)
    for i in range(4): sweat(120 + 100 * i, 300, n + i)
    k = pop((n - 11.75) / .25)
    if k > 0: label(270, 880, 'AAAAH', 150 * k + 1, red)

def untouched(n):
    room(n)
    mom(n, 150, 470, .75, 'flat', [(-130, 240), (190, 160)], glasses=True)
    tweezers(150 + .75 * 190 + 10, 470 + .75 * 100, .7)
    actor(400, 470, .75, n, 'shock', [(-170, 160), (130, -200)], talk=True)
    k = pop((n - 12.9) / .25)
    if k > 0: label(270, 250, 'NOT YET', 120 * k + 1, sea)

def pull(n):
    room(n)
    finger(270, 900, 2.0, n, splinter=n < POP)
    u = ease((n - POP) / .3)
    tweezers(270, 470 - 200 * u, 1.4)
    if n > POP: line([(260, 620 - 200 * u), (285, 580 - 200 * u)], '#6a4a2a', 8)
    if n > POP: burst(270, 600, n, gold, 40, 120)
    k = pop((n - POP) / .2)
    if k > 0: label(270, 250, 'POP', 150 * k + 1, red)

def onesec(n):
    room(n)
    clockface(270, 470, 2.2, 12, int((n - 15) * 6) % 60, n)
    label(270, 880, '1 SEC', 150, gold)

def nopain(n):
    room(n)
    actor(270, 470, .9, n, 'flat', [(-130, 240), (150, -60)])
    k = pop((n - 16.2) / .25)
    if k > 0: label(270, 880, 'NO PAIN', 140 * k + 1, sea)

def endshot(n):
    room(n)
    head(270, 480, 1.4, n, 'squint')
    label(270, 880, 'NOTHING', 140, red)

def hud(n):
    hudbadge(115, 62, 'TOOLS', '%d' % tools(n), 1, sea, 90)
    hudbadge(425, 62, 'PANIC', '%d%%' % panic(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU GOT', 'A SPLINTER AND YOUR', 'MOM FOUND OUT?'], .05, y=178, sizes=[36, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, fing1, (1, 270, 480)),
    (3.0, tiny, (1, 270, 480)),
    (4.2, barely, (1, 270, 480)),
    (5.8, grab, (1, 270, 480)),
    (7.1, tw, (1, 270, 480)),
    (8.35, nd, (1, 270, 480)),
    (9.4, gl, (1, 270, 480)),
    (10.4, lp, (1, 270, 480)),
    (11.65, yell, (1, 270, 480)),
    (12.85, untouched, (1, 270, 480)),
    (14.05, pull, (1, 270, 480)),
    (15.0, onesec, (1, 270, 480)),
    (16.1, nopain, (1, 270, 480)),
    (17.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.8, 3.8, 4.9, 6.3, 7.6, 8.8, 9.8, 11.0, 12.2, 13.4, 14.4, 15.4, 16.6, 17.0, 17.6, 18.0, 18.3, 18.5, 18.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=POP, test='test' in sys.argv, sheet_times=times, hud=hud)
