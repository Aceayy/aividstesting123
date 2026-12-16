"""Ep18: What if you tried to open a pickle jar?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Tried to Open a Pickle Jar'

def attempts(n): return 1 + sum(n >= t for t in (2.5, 5.0, 7.3, 8.8, 10.0, 10.3, 10.6, 10.9))

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    for i in range(-3, 12):
        for j in range(0, 14): rect(i * 70 + (j % 2) * 35, j * 70, i * 70 + (j % 2) * 35 + 66, j * 70 + 66, '#d8f6e2', 6, None)
    rect(-200, 760, 740, 1160, '#e0a76b', 0, None)
    rect(-200, 740, 740, 780, '#f4e3c0', 6)

def jar(x, y, s, n, shake=0, open_=0):
    tr(x + shake * sin(n * 50), y, s)
    rect(-70, -60, 70, 110, '#bfe9ff', 26, ink, 6)
    for i in range(3): oval(-30 + i * 30, 30 + 20 * (i % 2), 14, 40, '#7bd36a', ink, 3)
    ly = -80 - 90 * open_
    rect(-76, ly, 76, ly + 30, red, 8, ink, 5)
    for i in range(6): line([(-60 + i * 24, ly + 4), (-60 + i * 24, ly + 26)], '#b02a2e', 3)
    tr()

def hook(n):
    kitchen(n)
    actor(270, 440, 1.0, n, 'angry', [(-60, 180 + 10 * sin(n * 40)), (60, 120 + 10 * sin(n * 40))], gaze=(0, 12))
    jar(270, 660, .8, n, 6)
    sweat(380, 400, n, .7)
    oval(270, 440, 0, 0, None, None)

def twist(n):
    kitchen(n)
    jar(270, 520, 2.0, n, 4)
    a = n * 6
    for d in (-1, 1): curve((270 + d * 180, 300), (270, 220 + 20 * sin(a)), (270 - d * 180, 300), gold, 10)
    for d in (-1, 1): oval(270 + d * 140, 360, 50, 46, ROLES[0][0], ink, 5)
    label(270, 820, 'TWIST!', 80, gold)

def nothing(n):
    kitchen(n)
    jar(390, 640, .7, n)
    actor(200, 470, .95, n, 'flat', [(-120, 230), (150, 200)], gaze=(12, 10))
    label(270, 220, 'NOTHING.', 80, red)

def towel(n):
    kitchen(n)
    jar(270, 560, 1.6, n, 4)
    rect(110, 380, 430, 470, '#ff8fb1', 14, ink, 5)
    for i in range(5): line([(130 + i * 60, 390), (130 + i * 60, 460)], paper, 6)
    head(270, 840, .55, n, 'angry', gaze=(0, -14))
    label(270, 200, 'TOWEL', 80, gold)

def hot(n):
    kitchen(n)
    rect(80, 560, 460, 760, '#a0a0b0', 20)
    rect(250, 280, 290, 420, '#a0a0b0', 8); rect(250, 280, 360, 310, '#a0a0b0', 8)
    for i in range(8):
        y = 320 + ((n * 800 + i * 50) % 260)
        line([(345, y), (345, y + 25)], '#4fb6ff', 8)
    jar(345, 640, .7, n)
    for i in range(4):
        k = (n * 1.3 + i * .25) % 1
        txt(200 + i * 60, 520 - 200 * k, '~', 60, paper, 'impact')
    head(130, 420, .65, n, 'squint', gaze=(14, 10))
    label(270, 200, 'HOT WATER', 76, red)

def bang(n):
    kitchen(n)
    u = abs(sin(n * 9))
    jar(270, 700 - 160 * u, 1.1, n)
    if u < .25: burst(270, 760, n, gold, 60, 180); label(270, 380, 'BANG!', 100, red)
    head(110, 300, .6, n, 'angry', gaze=(14, 10))

def tutorials(n):
    rect(-200, -200, 740, 1160, ink, 0, None)
    for i in range(3):
        k = pop((n - 10.0 - i * .3) / .25)
        if k <= 0: continue
        y = 230 + i * 230
        tr(270, y, k)
        rect(-230, -90, 230, 90, '#2a2a40', 16)
        rect(-220, -80, -20, 80, red, 10, None); poly([(-140, -30), (-140, 30), (-90, 0)], paper, None)
        txt(100, -30, 'HOW TO OPEN', 24, paper, 'impact'); txt(100, 10, 'A JAR', 30, gold, 'impact')
        txt(100, 50, f'PART {i + 1}', 20, '#a0a0b0', 'arialbd')
        tr()
    head(450, 880, .5, n, 'worry', gaze=(-10, -14))

def sister(n):
    kitchen(n)
    jar(150, 680, .6, n)
    actor(150, 480, .8, n, 'sad', [(-110, 230), (110, 230)], gaze=(14, 0))
    x = lerp(600, 380, ease((n - 11.9) / 1.2))
    s = sin(n * 10)
    actor(x, 560, .6, n, 'smile', [(-110, 230 - 30 * s), (110, 230 + 30 * s)], role=1, gaze=(-12, 0), legs=15 * s)
    label(270, 220, 'LITTLE SISTER', 64, gold)

def opens(n):
    kitchen(n)
    o = ease((n - 14.16) / .3)
    actor(270, 470, .95, n, 'smile', [(-120, 230), (130, -30)], role=1, gaze=(10, -6))
    jar(270 + 140 * .95, 470 + 100 * .95, .5, n, 0, o)
    if o > .5: burst(270 + 140 * .95, 470 + 30, n, gold, 30, 100); label(270, 210, 'POP!', 100, gold)

def stare(n):
    kitchen(n)
    actor(110, 580, .65, n, 'smile', [(-110, 230), (120, 40)], role=1, gaze=(10, 0))
    jar(110 + 120 * .65, 580 + 40, .35, n, 0, 1)
    tr(110 + 120 * .65, 580 - 30, 1); oval(0, 0, 12, 30, '#7bd36a', ink, 3); tr()
    actor(380, 470, .95, n, 'flat', [(-120, 230), (120, 230)], gaze=(-12, 0))
    label(270, 200, 'ONE HAND.', 80, red)

def hud(n):
    a = attempts(n)
    hudbadge(105, 62, 'ATTEMPTS', str(a), 1, red if a > 4 else '#e08a2e', 80)
    if n < 2.5:
        title(n, ['WHAT IF YOU TRIED TO', 'OPEN A PICKLE JAR?'], .05, y=178, sizes=[42, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.1, 270, 500)),
    (2.5, twist, (1, 270, 480)),
    (4.1, nothing, (1, 270, 480)),
    (5.0, towel, (1, 270, 480)),
    (6.3, nothing, (1.1, 270, 460)),
    (7.05, hot, (1, 270, 480)),
    (8.5, bang, (1, 270, 480)),
    (10.0, tutorials, (1, 270, 480)),
    (11.8, sister, (1, 270, 480)),
    (13.9, opens, (1.05, 270, 470)),
    (15.2, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.6, 14.0, 14.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=14.16, test='test' in sys.argv, sheet_times=times, hud=hud)
