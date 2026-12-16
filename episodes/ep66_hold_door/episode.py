"""Ep66: What if you held the door for someone way too far away?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Held the Door for Someone Way Too Far Away'
RUN = 7.9

def dist(n):
    if n < RUN: return max(0, 60 - n * 1.6)
    return max(0, 60 - RUN * 1.6 - (n - RUN) * 14)

def outside(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(-200, 400, 740, 1160, '#9ad07a', 0, None)
    poly([(250, 400), (300, 400), (560, 1160), (-40, 1160)], '#e6d6b8', None)
    for i in range(3): oval(80 + i * 200, 140 + 20 * i, 60, 24, paper, None)

def building():
    rect(-200, 100, 170, 900, '#d9893a', 0)
    for i in range(6): line([(-200, 160 + i * 120), (170, 160 + i * 120)], '#b86e2a', 4)

def stranger(n, k=1.0):
    d = dist(n)
    f = 1 - d / 60
    s = (.12 + .55 * f) * k
    x = lerp(280, 330, f)
    y = lerp(410, 470, f)
    run = n >= RUN
    actor(x, y, s, n, 'worry' if run else 'smile', [(-140, 120 + 60 * sin(n * 14)), (140, 120 - 60 * sin(n * 14))] if run else None,
          role=2, legs=(35 if run else 15) * sin(n * (16 if run else 7)))
    return x, y, s

def holder(x, y, s, n, m='grin', role=0):
    rect(x - 210 * s, y - 250 * s, x - 150 * s, y + 380 * s, '#7a4a2a', 6)
    rect(x - 200 * s, y - 240 * s, x - 160 * s, y + 370 * s, '#bfe8ff', 4, None)
    actor(x, y, s, n, m, [(-170, 100), (120, 240)], gaze=(16, 0), role=role)

def hook(n):
    outside(n)
    building()
    holder(150, 470, .6, n)
    stranger(n)

def far(n):
    outside(n)
    x, y, s = stranger(n)
    label(270, 880, 'SO FAR AWAY', 72, paper)

def see(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    head(270, 480, 1.25, n, 'flat', gaze=(18, -4))
    k = pop((n - 3.9) / .25)
    if k > 0: label(270, 880, 'THEY ARE COMING', 64 * k + 1, red)

def hold(n):
    outside(n)
    building()
    holder(180, 470, .75, n, 'grin')
    stranger(n)
    k = pop((n - 5.2) / .25)
    if k > 0: label(270, 880, 'HOLD THE DOOR', 72 * k + 1, paper)

def stillfar(n):
    outside(n)
    stranger(n)
    sweat(400, 380, n, .8)
    k = pop((n - 6.45) / .25)
    if k > 0: label(270, 880, 'STILL FAR', 96 * k + 1, red)

def runner(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    speedlines(n, '#ffffff', 10, 150, 850, 90)
    actor(270, 450, .8, n, 'shock', [(-160, 100 + 80 * sin(n * 16)), (160, 100 - 80 * sin(n * 16))], role=2, legs=40 * sin(n * 18))
    k = pop((n - 8.0) / .25)
    if k > 0: label(270, 880, 'NOW THEY RUN', 76 * k + 1, red)

def pretend(n):
    rect(-200, -200, 270, 1160, '#ffe3b0', 0, None)
    rect(270, -200, 740, 1160, '#d9f0ff', 0, None)
    line([(270, 0), (270, 960)], ink, 8)
    head(140, 480, .85, n, 'grin', gaze=(10, 0))
    head(400, 480, .85, n, 'grin', gaze=(-10, 0), role=2)
    sweat(220, 360, n, .8); sweat(480, 360, n, .8)
    k = pop((n - 8.6) / .25)
    if k > 0: label(270, 860, 'TOTALLY NORMAL', 56 * k + 1, ink if False else red)

def thanks(n, who):
    outside(n)
    building()
    holder(180, 470, .75, n, 'grin')
    actor(400, 480, .7, n, 'grin', [(-120, 200), (120, 200)], role=2, talk=who == 2, gaze=(-16, 0))
    if who == 2: bubble(390, 240, 'THANKS', 1, False, 46)
    else: bubble(170, 240, 'THANKS', 1, True, 46)

def thanks1(n): thanks(n, 2)
def thanks2(n): thanks(n, 0)

def why(n):
    outside(n)
    actor(160, 470, .7, n, 'flat', [(-170, -20), (170, -20)], gaze=(14, 0))
    actor(390, 470, .7, n, 'flat', [(-170, -20), (170, -20)], gaze=(-14, 0), role=2)
    label(160, 260, '?', 90, gold); label(390, 260, '?', 90, gold)
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 860, 'NOBODY KNOWS WHY', 54 * k + 1, paper)

def hud(n):
    hudbadge(115, 62, 'DISTANCE', f'{int(dist(n))}m', 1, red, 90)
    hudbadge(425, 62, 'AWKWARD', f'{min(100, int(n * 7))}%', 1, gold, 90)
    if n < 3.7:
        title(n, ['WHAT IF YOU HELD THE DOOR', 'WAY TOO FAR AWAY?'], .05, y=178, sizes=[36, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.3, hook, (1.15, 230, 520)),
    (2.5, far, (1.6, 290, 460)),
    (3.8, see, (1, 270, 480)),
    (5.1, hold, (1, 270, 480)),
    (6.4, stillfar, (1.4, 290, 470)),
    (7.9, runner, (1, 270, 480)),
    (8.9, pretend, (1, 270, 480)),
    (10.2, pretend, (1.08, 270, 560)),
    (11.5, thanks1, (1, 270, 480)),
    (12.6, thanks2, (1, 270, 480)),
    (14.1, why, (1, 270, 480)),
    (15.4, why, (1.1, 270, 560)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.1, 3.8, 4.5, 5.2, 5.9, 6.6, 7.2, 7.8, 8.5, 9.2, 9.9, 10.5, 11.2, 11.9, 12.6, 13.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=7.95, test='test' in sys.argv, sheet_times=times, hud=hud)
