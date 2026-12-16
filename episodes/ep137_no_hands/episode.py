"""Ep137: What if you tried to ride your bike with no hands?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Ride Your Bike with No Hands'
ROCK = 12.6

def hands(n):
    if n < 6.45: return 2
    if n < 8.75: return 1
    return 0

def speed(n):
    if n >= 14.1: return 0
    return int(8 + n * .7 + 2 * sin(n * 3))

def street(n, scroll=True):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    off = (n * 300) % 240 if scroll else 0
    for i in range(-2, 6):
        x = i * 240 - off
        rect(x, 360, x + 160, 640, '#ffcf8a', 6); poly([(x - 10, 360), (x + 80, 290), (x + 170, 360)], red)
        rect(x + 60, 520, x + 100, 640, '#ae5b48', 4)
    rect(-200, 640, 740, 1160, '#8a8a96', 0, None)
    for i in range(-2, 8):
        x = i * 140 - (n * 400 % 140 if scroll else 0)
        rect(x, 820, x + 70, 836, paper, 0, None)

def bike(x, y, s, n, spin=True):
    a = n * 12 if spin else 0
    for d in (-1, 1):
        cx = x + d * 120 * s
        oval(cx, y, 70 * s, 70 * s, None, ink, int(12 * s) + 1)
        for k in range(3):
            aa = a + k * 2.09
            line([(cx, y), (cx + 60 * s * cos(aa), y + 60 * s * sin(aa))], '#8a8a96', 3)
    line([(x - 120 * s, y), (x - 20 * s, y - 100 * s), (x + 80 * s, y - 100 * s), (x + 120 * s, y)], red, int(14 * s) + 1)
    line([(x - 20 * s, y - 100 * s), (x, y)], red, int(14 * s) + 1)
    line([(x + 80 * s, y - 100 * s), (x + 90 * s, y - 160 * s)], ink, int(10 * s) + 1)
    line([(x + 60 * s, y - 160 * s), (x + 130 * s, y - 160 * s)], ink, int(12 * s) + 1)
    rect(x - 60 * s, y - 120 * s, x + 10 * s, y - 100 * s, ink, 6)

def rider(n, x, y, s, nh, m='grin', tilt=0):
    ay = y - 270 * s
    up = [(-190, -250), (190, -250)]
    bar = [(150, 200), (220, 200)]
    if nh == 2: hh = bar
    elif nh == 1: hh = [(-200, -150), bar[1]]
    else: hh = up
    bike(x + tilt, y, s, n)
    actor(x - 10 * s + tilt, ay, .55 * s, n, m, hh, legs=20 * sin(n * 8))

def hook(n):
    street(n)
    w = 30 * sin(n * 6)
    rider(n, 270 + w, 700, 1.1, 0, 'shock', 0)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'NO HANDS', 120 * k + 1, red)

def wind(n):
    street(n)
    head(270, 560, 1.3, n, 'grin')
    speedlines(n, paper, 8, 400, 800, 120)

def cruise(n):
    street(n)
    rider(n, 270, 700, 1.1, 2, 'grin')
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 250, 'CRUISING', 120 * k + 1, sea)

def friends(n, clap=False, start=5.15, word='WATCHING'):
    street(n, False)
    for x, r in ((150, 1), (400, 2)):
        hh = [(-60 + 40 * abs(sin(n * 12)), 120), (60 - 40 * abs(sin(n * 12)), 120)] if clap else None
        actor(x, 470, .75, n, 'grin' if clap else 'smile', hh, role=r)
    k = pop((n - start) / .25)
    if k > 0: label(270, 250, word, 120 * k + 1, gold)

def watch(n): friends(n)

def onehand(n):
    street(n)
    rider(n, 270, 700, 1.1, 1, 'grin')
    k = pop((n - 6.45) / .25)
    if k > 0: label(270, 250, 'ONE HAND', 120 * k + 1, sea)

def easy(n):
    street(n)
    head(270, 520, 1.4, n, 'squint')
    k = pop((n - 8.22) / .2)
    if k > 0: label(270, 880, 'EASY', 150 * k + 1, gold)

def zero(n):
    street(n)
    rider(n, 270, 700, 1.1, 0, 'grin')
    k = pop((n - 8.75) / .25)
    if k > 0: label(270, 250, 'ZERO HANDS', 110 * k + 1, red)

def look(n):
    street(n)
    rider(n, 270, 700, 1.1, 0, 'grin')
    for i in range(5): star(80 + 95 * i, 230 + 30 * sin(n * 5 + i), 18, gold)
    k = pop((n - 10.0) / .25)
    if k > 0: label(270, 900, 'LOOK!', 140 * k + 1, gold)

def wobble(n):
    street(n)
    w = 60 * sin(n * 9) * min(1, (n - 10.9) * 1.5)
    rider(n, 270 + w, 700, 1.1, 0, 'shock')
    k = pop((n - 11.0) / .25)
    if k > 0: label(270, 880, 'WOBBLE', 130 * k + 1, red)

def rock(n):
    street(n, False)
    u = (n - 12.4) / 1.4
    bike(lerp(-100, 300, min(1, u * 1.6)), 760, 1.1, n)
    oval(420, 790, 30, 18, '#8a7a6a')
    if u > .55: burst(420, 760, n, gold, 30, 110)
    k = pop((n - 12.6) / .25)
    if k > 0: label(270, 250, 'TINY ROCK', 120 * k + 1, red)

def bush(x, y, s, n):
    for i in range(7):
        a = i * .9
        oval(x + 120 * s * cos(a), y + 50 * s * sin(a), 110 * s, 90 * s, '#4caf50' if i % 2 else '#3e9a44')
    oval(x, y, 150 * s, 110 * s, '#4caf50')

def inbush(n):
    street(n, False)
    u = ease((n - 14.1) / .3)
    head(270, lerp(150, 330, u), 1.0, n, 'shock')
    bush(270, 640, 1.5, n)
    for i in range(6): oval(150 + 50 * i, 240 + 20 * sin(i * 3), 14, 9, '#3e9a44')
    k = pop((n - 14.15) / .25)
    if k > 0: label(270, 880, 'BUSH', 150 * k + 1, sea)

def clap(n): friends(n, True, 15.65, 'CLAP CLAP')

def endshot(n):
    street(n, False)
    head(270, 330, 1.0, n, 'flat')
    for i in range(5): line([(200 + 30 * i, 230), (190 + 35 * i, 180)], '#6a4a2a', 6)
    bush(270, 640, 1.5, n)
    label(270, 880, 'NAILED IT', 120, gold)

def hud(n):
    hudbadge(115, 62, 'HANDS', '%d' % hands(n), 1, sea, 90)
    hudbadge(425, 62, 'SPEED', '%d MPH' % speed(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU TRIED', 'TO RIDE YOUR BIKE', 'WITH NO HANDS?'], .05, y=178, sizes=[34, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, wind, (1, 270, 480)),
    (3.0, cruise, (1, 270, 480)),
    (5.0, watch, (1, 270, 480)),
    (6.3, onehand, (1, 270, 480)),
    (8.1, easy, (1, 270, 480)),
    (8.6, zero, (1, 270, 480)),
    (9.9, look, (1, 270, 480)),
    (10.9, wobble, (1, 270, 480)),
    (12.4, rock, (1, 270, 480)),
    (13.95, inbush, (1, 270, 480)),
    (15.5, clap, (1, 270, 480)),
    (16.8, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.8, 3.7, 4.6, 5.6, 7.2, 7.6, 8.8, 9.6, 10.4, 10.9, 11.4, 12.2, 12.6, 13.3, 13.8, 14.6, 15.2, 15.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=ROCK, test='test' in sys.argv, sheet_times=times, hud=hud)
