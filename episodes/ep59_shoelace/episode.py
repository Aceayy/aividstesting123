"""Ep59: What if your shoelace came untied during a race?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Shoelace Came Untied in a Race'
TRACK = '#d9603a'

def finish(n):
    return max(0, int(100 - n * 7.6))

def track(n, scroll=True):
    rect(-200, -200, 740, 1160, sky, 0, None)
    rect(-200, 420, 740, 520, '#9ee07a', 0, None)
    rect(-200, 520, 740, 1160, TRACK, 0, None)
    for i in range(4): line([(-200, 600 + i * 140), (740, 600 + i * 140)], paper, 6)
    off = (n * 600) % 200 if scroll else 0
    for i in range(6): line([(i * 200 - off, 560), (i * 200 - off - 40, 590)], '#e98a60', 8)
    for i in range(5):
        x = (i * 180 - n * 150 * (1 if scroll else 0)) % 900 - 100
        rect(x, 380, x + 120, 420, '#c8c4d8', 6); dot(x + 30, 370, 14, ROLES[i % 6][1]); dot(x + 90, 370, 14, ROLES[(i + 2) % 6][1])

def runner(x, y, s, n, face='grin', role=0, fast=1.0):
    actor(x, y, s, n, face, [(-150 + 40 * sin(n * 14 * fast), 140), (150 - 40 * sin(n * 14 * fast), 140)], role=role, legs=45 * sin(n * 14 * fast))

def lace(x, y, s, n, wild=1.0):
    for d in (-1, 1):
        a = n * 12 * wild + d
        p3 = ((x, y), (x + d * 60 * s + 30 * s * sin(a), y + 40 * s), (x + d * 100 * s + 60 * s * sin(a * 1.3), y + 80 * s + 30 * s * cos(a)))
        curve(*p3, ink, max(5, int(14 * s)))
        curve(*p3, gold, max(3, int(8 * s)))

def hook(n):
    track(n)
    runner(300, 560, .7, n, 'grin')
    runner(90, 640, .5, n, 'worry', role=1)
    speedlines(n, paper, 6, 500, 900, 120)

def whistle(n):
    rect(-200, -200, 740, 1160, '#9ee07a', 0, None)
    head(220, 520, 1.1, n, 'squint', role=3, gaze=(14, 0))
    rect(330, 560, 420, 600, '#a0a0b0', 10); dot(430, 580, 30, '#a0a0b0')
    if n > 3.2:
        burst(470, 580, n, gold, 40, 160)
        label(330, 250, 'TWEET!', 90 * pop((n - 3.2) / .2) + 1, red)

def first(n):
    track(n)
    runner(380, 560, .65, n, 'grin')
    runner(140, 620, .5, n, 'worry', role=1)
    runner(20, 700, .45, n, 'angry', role=2)
    k = pop((n - 4.6) / .25)
    if k > 0: label(330, 220, '1ST PLACE', 80 * k + 1, gold)

def shoe(x, y, s):
    oval(x, y, 120 * s, 60 * s, paper)
    rect(x - 120 * s, y + 20 * s, x + 120 * s, y + 60 * s, red, 20 * s)
    for i in range(3): line([(x - 40 * s + i * 30 * s, y - 40 * s), (x - 20 * s + i * 30 * s, y - 10 * s)], ink, 4)

def loose(n):
    track(n)
    shoe(270, 600, 1.8)
    lace(250, 560, 1.8, n, clamp((n - 5.6) / .6))
    k = pop((n - 5.8) / .25)
    if k > 0: label(270, 250, 'LACE: LOOSE', 76 * k + 1, red)

def keep(n):
    track(n)
    runner(300, 560, .7, n, 'worry')
    lace(270 + 40, 830, .9, n)
    label(270, 220, 'KEEP RUNNING', 66, paper)

def flops(n):
    track(n)
    shoe(270, 620, 1.6 + .1 * sin(n * 14))
    lace(250, 580, 2.2, n, 1.8)
    for i, w in enumerate(['FLOP', 'FLOP', 'FLOP']):
        if n > 7.9 + i * .4: txt(120 + i * 150, 330 + 40 * (i % 2), w, 50, [gold, paper, sea][i], 'impact', ink)
    label(270, 920, 'EVERYWHERE', 70, gold)

def step(n):
    track(n)
    shoe(200, 640, 1.3)
    lace(190, 610, 1.3, n * .3, .2)
    u = ease(clamp((n - 9.4) / .4))
    shoe(380, lerp(450, 690, u), 1.3)
    if u >= 1:
        burst(320, 690, n, paper, 30, 120)
        label(270, 250, 'STEP', 100 * pop((n - 9.8) / .2) + 1, red)

def fly(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(5): oval((i * 170 - n * 400) % 800 - 100, 200 + i * 130, 90, 40, '#ffffff', None)
    u = clamp((n - 10.25) / .9)
    actor(270, 480 - 60 * sin(u * pi), .75, n, 'shock', [(-200, 0), (200, 0)], legs=0, tilt=0)
    speedlines(n, paper, 8, 300, 800, 160)
    k = pop((n - 10.45) / .25)
    if k > 0: label(270, 900, 'YOU FLY', 90 * k + 1, gold)

def land(n):
    track(n, False)
    rect(420, 300, 440, 700, ink, 4); rect(-200, 600, 440, 610, paper, 0, None) if n < 11.9 else None
    u = ease(clamp((n - 11.3) / .9))
    x = lerp(-100, 380, u)
    head(x, 640, .6, n, 'shock', gaze=(14, 0))
    rect(x - 240, 610, x - 50, 690, ROLES[0][2], 30)
    if n > 11.9:
        line([(440, 600), (520, 560)], paper, 8); line([(420, 600), (380, 660)], paper, 8)
        burst(420, 620, n, gold, 30, 120)
        label(270, 250, 'FINISH LINE', 76 * pop((n - 11.9) / .25) + 1, grass)

def rivals(n):
    track(n, False)
    for i, r in enumerate([1, 2, 4]):
        head(110 + i * 160, 560, .6, n, 'shock', gaze=(0, 10), role=r)
    head(270, 840, .55, n, 'flat', gaze=(0, -14))
    label(270, 280, 'WHAT?!', 90, red)

def podium(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    rect(120, 640, 420, 1160, gold, 10)
    txt(270, 760, '1', 140, paper, 'impact', ink, 6)
    actor(270, 400, .7, n, 'flat', [(-120, 230), (120, 230)])
    rect(200, 470, 340, 490, red, 4, None) if False else None
    line([(230, 500), (270, 560), (310, 500)], red, 8)
    dot(270, 580, 30, gold); oval(270, 580, 30, 30, None, ink, 5)
    for i in range(4): star(90 + i * 120, 200 + 20 * sin(n * 5 + i), 24)
    k = pop((n - 13.8) / .25)
    if k > 0: label(270, 880, 'FIRST PLACE', 76 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'FINISH', f'{finish(n)} M', 1, grass, 90)
    hudbadge(425, 62, 'PLACE', '1ST', 1, gold, 80)
    if n < 3.05:
        title(n, ['WHAT IF YOUR SHOELACE', 'CAME UNTIED?'], .05, y=178, sizes=[38, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 560)),
    (1.55, hook, (1.2, 300, 600)),
    (3.05, whistle, (1, 270, 480)),
    (4.1, first, (1, 270, 520)),
    (5.5, loose, (1, 270, 480)),
    (6.75, keep, (1, 270, 540)),
    (7.65, flops, (1, 270, 480)),
    (9.3, step, (1, 270, 480)),
    (10.2, fly, (1, 270, 480)),
    (11.25, land, (1, 270, 480)),
    (12.5, rivals, (1, 270, 480)),
    (13.7, podium, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.0, 4.6, 5.4, 6.0, 6.8, 7.4, 8.2, 8.8, 9.6, 10.2, 10.8, 11.4, 12.2, 12.8, 13.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=10.25, test='test' in sys.argv, sheet_times=times, hud=hud)
