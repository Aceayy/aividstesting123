"""Ep64: What if you got brain freeze?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Got Brain Freeze'
SKIN = ROLES[0][0]
ICE = '#bfeaff'
BLUE = '#7fb8ff'

def blue_on():
    r = ROLES[0]; ROLES[0] = (BLUE, r[1], r[2], r[3]); return r

def cup(x, y, s, level=1.0, straw=0.0):
    poly([(x - 70 * s, y - 120 * s), (x + 70 * s, y - 120 * s), (x + 52 * s, y + 120 * s), (x - 52 * s, y + 120 * s)], paper)
    top = y + 120 * s - 230 * s * level
    poly([(x - 66 * s, top), (x + 66 * s, top), (x + 52 * s, y + 116 * s), (x - 52 * s, y + 116 * s)], '#4f8cff', None)
    oval(x, y - 125 * s, 78 * s, 18 * s, '#4f8cff')
    line([(x + 20 * s, y - 120 * s), (x - 10 * s, y - 280 * s)], ink, int(22 * s) + 1)
    line([(x + 20 * s, y - 120 * s), (x - 10 * s, y - 280 * s)], red, int(14 * s) + 1)
    if straw > 0:
        line([(x + 20 * s, y - 120 * s), (x + 20 * s - 30 * s * straw, y - 120 * s - 160 * s * straw)], '#4f8cff', int(10 * s) + 1)

def frost(x, y, r, n, k=1.0):
    for i in range(int(10 * k)):
        a = i * .63 + n * .2
        star(x + r * cos(a), y + r * sin(a) * .9, 12 + 4 * (i % 3), paper)

def icecube(x, y, w, h):
    for d in range(3):
        rect(x - w - d * 6, y - h - d * 6, x + w + d * 6, y + h + d * 6, None if False else ICE, 30, None) if d == 0 else None
    line([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h), (x - w, y - h)], '#7fd0ff', 10)
    line([(x - w + 30, y - h + 30), (x - w + 90, y - h + 30)], paper, 10)
    line([(x - w + 30, y - h + 30), (x - w + 30, y - h + 90)], paper, 10)
    for i in range(5):
        xx = x - w + 30 + i * (2 * w - 60) / 4
        poly([(xx - 14, y + h), (xx + 14, y + h), (xx, y + h + 50)], ICE)

def hook(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    actor(220, 450, .8, n, 'squint', [(140, 200), (170, 120)], gaze=(14, 10))
    cup(360, 680, .9, .8, straw=.6 + .3 * sin(n * 10))
    frost(220, 420, 150, n, .6 + .4 * clamp(n / 2))

def sip(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    u = clamp((n - 2.1) / 1.2)
    head(220, 420, 1.05, n, 'squint', gaze=(14, 10))
    cup(380, 720, 1.0, 1 - .5 * u, straw=1)
    k = pop((n - 2.6) / .25)
    if k > 0: label(270, 880, 'ONE BIG SIP', 80 * k + 1, '#4f8cff')

def slurp(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    cup(270, 560, 1.8, .7 - .4 * clamp((n - 3.4) / 1.5), straw=1)
    for i in range(3): label(120 + i * 150, 240 + 30 * sin(n * 8 + i), 'SLURP', 40, '#4f8cff')

def freeze(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    head(270, 470, 1.25, n, 'shock', gaze=(0, 0))
    frost(270, 450, 200, n, 1.2)
    k = pop((n - 5.1) / .25)
    if k > 0: label(270, 880, 'HEAD FREEZES', 74 * k + 1, '#4f8cff')

def actual(n):
    rect(-200, -200, 740, 1160, '#a9dcf7', 0, None)
    icecube(270, 470, 190, 210)
    head(270, 470, 1.05, 0, 'shock', gaze=(0, 0))
    line([(80, 260), (180, 260)], paper, 8)
    k = pop((n - 6.4) / .25)
    if k > 0: label(270, 880, 'ACTUALLY FROZEN', 62 * k + 1, paper)

def forehead(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    actor(270, 460, .85, n, 'squint', [(-30, -150), (150, 200)], gaze=(0, 0), tilt=8 * sin(n * 20))
    frost(270, 420, 170, n, .8)
    k = pop((n - 8.5) / .25)
    if k > 0: label(270, 880, 'HOLD YOUR FOREHEAD', 54 * k + 1, red)

def stop(n):
    rect(-200, -200, 740, 1160, '#c9c9d9', 0, None)
    actor(270, 460, .85, 9.9, 'shock', [(-30, -150), (150, 200)], gaze=(0, 0))
    rect(200, 180, 240, 260, ink, 6, None); rect(300, 180, 340, 260, ink, 6, None)
    k = pop((n - 9.95) / .25)
    if k > 0: label(270, 880, 'STOP MOVING', 80 * k + 1, ink if False else red)

def blueface(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    r = blue_on()
    head(270, 470, 1.3, n, 'shock', gaze=(0, 0))
    ROLES[0] = r
    frost(270, 450, 210, n, 1)
    k = pop((n - 11.3) / .25)
    if k > 0: label(270, 880, 'FACE TURNS BLUE', 66 * k + 1, '#4f8cff')

def again(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    r = blue_on()
    actor(220, 450, .8, n, 'grin', [(140, 200), (170, 120)], gaze=(14, 10))
    ROLES[0] = r
    cup(360, 680, .9, .3, straw=.6 + .3 * sin(n * 10))
    frost(220, 420, 150, n, 1)
    k = pop((n - 13.2) / .25)
    if k > 0: label(270, 880, 'ANOTHER SIP', 76 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'HEAD TEMP', f'{max(0, 98 - int(n * 5))}°F', 1, '#4f8cff', 90)
    if n < 2.1:
        title(n, ['WHAT IF YOU GOT', 'BRAIN FREEZE?'], .05, y=178, sizes=[44, 54], cols=[paper, '#7fd0ff'])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.2, hook, (1.12, 270, 560)),
    (2.1, sip, (1, 270, 480)),
    (3.4, slurp, (1, 270, 480)),
    (5.0, freeze, (1, 270, 480)),
    (6.3, actual, (1, 270, 480)),
    (7.3, actual, (1.15, 270, 540)),
    (8.4, forehead, (1, 270, 480)),
    (9.85, stop, (1, 270, 480)),
    (11.2, blueface, (1, 270, 480)),
    (12.4, blueface, (1.12, 270, 540)),
    (13.1, again, (1, 270, 480)),
    (14.4, again, (1.12, 270, 560)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, .9, 1.6, 2.3, 3.0, 3.6, 4.3, 5.0, 5.6, 6.3, 7.0, 7.6, 8.3, 9.0, 9.6, 10.2, 10.9, 11.5, 12.2, 13.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=5.1, test='test' in sys.argv, sheet_times=times, hud=hud)
