"""Ep55: What if you were about to sneeze?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Sneeze Disappeared'

def meter(n):
    if n < 6.5: return int(n / 6.5 * 95)
    if n < 9.3: return 95 + int((n - 6.5) / 2.8 * 4)
    if n < 12.9: return 0
    return min(100, int((n - 12.9) / 2.1 * 100))

def feather(x, y, s, n):
    a = .3 * sin(n * 12)
    tx, ty = x + 180 * s * cos(a), y - 60 * s + 180 * s * sin(a)
    for i in range(7):
        u = i / 6
        px, py = lerp(x, tx, u), lerp(y, ty, u)
        oval(px, py, 34 * s * (1 - abs(u - .5)), 16 * s, paper, '#c8c4d8', 3)
    line([(x - 20 * s, y + 6 * s), (tx, ty)], '#c8c4d8', 4)

def tears(x, y, n):
    for d in (-1, 1):
        for i in range(3):
            ph = (n * 1.5 + i / 3) % 1
            dot(x + d * 75, y + 20 + 160 * ph, 12, '#6ec8ff')

def hook(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    head(270, 520, 1.3, n, 'squint', gaze=(0, 0))
    for i in range(3): line([(270 - 30 + i * 30, 590 + 10 * sin(n * 20 + i)), (270 - 40 + i * 40, 640 + 10 * sin(n * 20 + i))], red, 5)
    feather(320, 590, 1.0, n)

def tickle(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    head(270, 480, 1.3, n, 'squint', gaze=(0, 0))
    feather(330, 560, 1.1, n)
    k = pop((n - 2.4) / .25)
    if k > 0: label(270, 850, 'NOSE TICKLES', 66 * k + 1, red)

def water(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    head(270, 480, 1.3, n, 'worry', gaze=(0, -10))
    tears(270, 480, n)
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 850, 'EYES WATER', 70 * k + 1, '#4f8cff')

def ah(n, t0, word, tilt, big):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270 + tilt, 520 - tilt, 1.3, n, 'shock', gaze=(0, -14))
    k = pop((n - t0) / .25)
    if k > 0: label(270, 220 + 0, word, big * k + 1, gold)

def ah1(n): ah(n, 4.75, 'AH...', 10, 80)
def ah2(n): ah(n, 5.5, 'AHH...', 30, 110)

def waits(n):
    classroom(n)
    for i in range(4):
        head(80 + i * 125, 760, .5, n, 'flat', gaze=(0, -14), role=[1, 2, 4, 3][i])
    actor(270, 440, .7, n, 'shock', [(-140, 230), (140, 230)], gaze=(0, -14))
    k = pop((n - 6.7) / .25)
    if k > 0: label(270, 220 + 0, 'EVERYONE WAITS', 62 * k + 1, paper)

def light(n):
    rect(-200, -200, 740, 1160, '#2a2450', 0, None)
    rect(230, -200, 310, 120, '#a0a0b0', 0)
    poly([(170, 120), (370, 120), (330, 60), (210, 60)], '#a0a0b0')
    dot(270, 130, 40, '#fff6c4')
    for i in range(7):
        a = pi / 2 + (i - 3) * .2
        line([(270, 150), (270 + 700 * cos(a), 150 + 700 * sin(a))], '#fff1a0', 8)
    head(270, 640, 1.1, n, 'squint', gaze=(0, -14))
    label(270, 900, 'LOOK AT THE LIGHT', 58, gold)

def nothing(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    head(270, 480, 1.3, n, 'flat', gaze=(0, 0))
    k = pop((n - 9.35) / .25)
    if k > 0: label(270, 850, 'NOTHING.', 90 * k + 1, '#9a6aff')

def gone(n):
    rect(-200, -200, 740, 1160, '#c8c4d8', 0, None)
    head(270, 480, 1.3, n, 'sad', gaze=(0, 10))
    u = clamp((n - 10.3) / .8)
    oval(420 + 100 * u, 300 - 200 * u, 60, 40, paper, ink, 4)
    txt(420 + 100 * u, 300 - 200 * u, 'achoo', 22, '#9a9aaa', 'impact')
    k = pop((n - 10.5) / .25)
    if k > 0: label(270, 850, "IT'S GONE", 84 * k + 1, paper)

def later(n):
    rect(-200, -200, 740, 1160, '#9a6aff', 0, None)
    u = clamp((n - 11.3) / 1.2)
    clockface(270, 430, 3.2, 10, int(5 * u) * 1, n)
    label(270, 760, '5 MINUTES LATER', 64 * pop((n - 11.35) / .25) + 1, gold)

def quiet(n):
    classroom(n)
    for i in range(4):
        x = 80 + i * 125
        head(x, 720, .5, n, 'squint', gaze=(0, 14), role=[1, 2, 4, 3][i])
        line([(x - 20, 820), (x + 20 + 6 * sin(n * 10 + i), 800)], ink, 5)
    actor(270, 440, .7, n, 'worry', [(-140, 230), (140, 230)], gaze=(0, 0))
    rect(360, 150, 520, 230, paper, 10)
    txt(440, 190, 'SHHH!', 40, red, 'impact')
    for i in range(3): line([(130 + i * 140, 980), (130 + i * 140 + 60 * clamp((n - 13.3) / 1.5), 980)], ink, 2)
    k = pop((n - 13.3) / .25)
    if k > 0: label(270, 960 - 60, 'QUIETEST MOMENT EVER', 50 * k + 1, paper)

def achoo(n):
    classroom(n)
    u = clamp((n - 15.2) / .3)
    for i in range(4):
        head(80 + i * 125, 760 - 40 * u, .5, n, 'shock' if u > 0 else 'squint', gaze=(0, -14), role=[1, 2, 4, 3][i])
    actor(270 + 8 * sin(n * 40) * u, 440, .75, n, 'shock', [(-160, -60), (160, -60)])
    if u > 0:
        burst(270, 500, n, paper, 50, 260)
        for i in range(6):
            a = i * pi / 3 + .3
            rect(270 + 300 * u * cos(a) - 30, 500 + 300 * u * sin(a) - 40, 270 + 300 * u * cos(a) + 30, 500 + 300 * u * sin(a) + 40, paper, 4)
        label(270, 220, 'ACHOO!', 120 * pop((n - 15.2) / .2) + 1, red)

def hud(n):
    m = meter(n)
    hudbadge(115, 62, 'SNEEZE', f'{m}%', 1, red if m > 80 else gold, 90)
    if n < 2.1:
        title(n, ['WHAT IF YOUR SNEEZE', 'DISAPPEARED?'], .05, y=178, sizes=[38, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (2.1, tickle, (1, 270, 480)),
    (3.4, water, (1, 270, 480)),
    (4.65, ah1, (1, 270, 480)),
    (5.45, ah2, (1.1, 270, 480)),
    (6.5, waits, (1, 270, 480)),
    (7.95, light, (1, 270, 480)),
    (9.2, nothing, (1, 270, 480)),
    (10.1, gone, (1, 270, 480)),
    (11.25, later, (1, 270, 480)),
    (12.9, quiet, (1, 270, 480)),
    (14.95, achoo, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 4.8, 5.6, 6.2, 7.0, 7.8, 8.6, 9.2, 10.0, 10.6, 11.4, 12.2, 13.0, 13.6, 14.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=15.2, test='test' in sys.argv, sheet_times=times, hud=hud)
