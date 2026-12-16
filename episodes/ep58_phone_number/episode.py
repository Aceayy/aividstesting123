"""Ep58: What if you had to remember a phone number with no paper?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Remember a Phone Number'
NUM = '5552947'
MOM = 5

def brain(n):
    return max(0, int(100 - n * 3)) if n < 11.4 else 0

def hallway(n):
    rect(-200, -200, 740, 1160, '#c9f0e0', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#bde6d4', 8)
    rect(-200, 800, 740, 1160, '#c48a5a', 0)

def wallphone(x, y, s):
    rect(x - 60 * s, y - 100 * s, x + 60 * s, y + 100 * s, '#f0e8d8', 14 * s)
    rect(x - 80 * s, y - 120 * s, x - 50 * s, y + 60 * s, red, 14 * s)
    for r in range(3):
        for c in range(3): dot(x - 20 * s + c * 25 * s, y - 40 * s + r * 30 * s, 9 * s, ink)
    curve((x - 65 * s, y + 60 * s), (x - 90 * s, y + 160 * s), (x - 40 * s, y + 220 * s), ink, 4)

def cloud(x, y, k):
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(x + a * k, y + b * k, (r + 6) * k, ink)
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(x + a * k, y + b * k, r * k, paper)

def swirl(cx, cy, n, r=200, digits=NUM, col=None):
    for i, d in enumerate(digits):
        a = n * 2 + i * 2 * pi / len(digits)
        txt(cx + r * cos(a), cy + r * .5 * sin(a), d, 54, col or [red, gold, sea, lilac][i % 4], 'impact', ink)

def hook(n):
    hallway(n)
    head(270, 600, 1.1, n, 'squint', gaze=(0, 0))
    swirl(270, 600, n, 230)

def tells(n):
    hallway(n)
    actor(380, 480, .8, n, 'smile', [(-150, 120), (120, 230)], role=MOM, talk=True, gaze=(-14, 0))
    actor(120, 560, .6, n, 'shock', [(-110, 230), (110, 230)], gaze=(14, 0))
    k = pop((n - 3.9) / .25)
    bubble(300, 200 + 60, '555-2947', k, False, 44, 170)
    label(380, 910, 'MOM', 50, paper)

def repeat_(n):
    hallway(n)
    head(270, 680, 1.0, n, 'squint', gaze=(0, -14))
    cloud(270, 360, 1.5)
    shown = NUM[: 1 + int((n * 6) % 7)]
    txt(270, 360, shown[:3] + '-' + shown[3:] if len(shown) > 3 else shown, 60, ink, 'impact')
    label(270, 950 - 30, 'REPEAT IT', 66, paper)

def digits(n):
    rect(-200, -200, 740, 1160, '#2a2450', 0, None)
    ts = [6.72, 7.09, 7.52, 8.16]
    for i, (t, d) in enumerate(zip(ts, '5552')):
        k = pop((n - t) / .2)
        if k > 0: txt(105 + i * 110, 480, d, int(150 * k) + 1, [red, gold, sea, lilac][i], 'impact', paper, 6)
    if n > 8.3:
        sweat(450, 340, n)
        txt(270, 700, '...', 120, paper, 'impact')

def walk(n):
    hallway(n)
    wallphone(470, 400, 1.0)
    u = clamp((n - 9.0) / 1.0)
    x = lerp(60, 230, u)
    actor(x, 480, .7, n, 'squint', [(-110, 230), (110, 230)], legs=20 * sin(n * 8), talk=True, gaze=(14, 0))
    swirl(x, 260, n, 120, '5552947')
    label(270, 920, 'WALK TO THE PHONE', 56, paper)

def hi(n):
    hallway(n)
    u = clamp((n - 10.2) / .8)
    actor(lerp(600, 370, u), 480, .75, n, 'grin', [(-120, 230), (160, -40 + 30 * sin(n * 12))], role=2, hat=True, legs=20 * sin(n * 8) * (1 - u), gaze=(-14, 0))
    for d in (-1, 1): oval(lerp(600, 370, u) + d * 18, 480 + 34, 19, 8, '#4a2a1a', None)
    actor(140, 480, .7, n, 'squint', [(-110, 230), (110, 230)], gaze=(14, 0))
    swirl(140, 270, n, 110)
    k = pop((n - 10.6) / .25)
    bubble(400, 240, 'Hi!', k, False, 44, 80)

def hiback(n):
    hallway(n)
    actor(270, 480, .85, n, 'grin', [(-120, 230), (170, -40 + 30 * sin(n * 12))], talk=True)
    u = clamp((n - 11.6) / .8)
    for i, d in enumerate(NUM):
        a = i * 2 * pi / 7
        r = 120 + 500 * u
        txt(270 + r * cos(a), 250 + r * .5 * sin(a) - 200 * u, d, 54, [red, gold, sea, lilac][i % 4], 'impact', ink)
    k = pop((n - 11.4) / .25)
    bubble(270, 160 + 100, 'Hi!', k, True, 44, 80)

def gone(n):
    rect(-200, -200, 740, 1160, '#c8c4d8', 0, None)
    head(270, 640, 1.0, n, 'flat', gaze=(0, -14))
    cloud(270, 340, 1.4)
    txt(270, 340, '???', 70, '#9a9aaa', 'impact')
    k = pop((n - 13.3) / .25)
    if k > 0: label(270, 870, 'GONE FOREVER', 70 * k + 1, red)

def dial(n):
    hallway(n)
    wallphone(470, 400, 1.0)
    actor(260, 480, .8, n, 'worry', [(-110, 230), (170, -60)], gaze=(14, 0))
    rect(390, 360, 420, 480, red, 12)
    sweat(130, 330, n)
    label(270, 220, '555-????', 80, paper)

def hud(n):
    b = brain(n)
    hudbadge(115, 62, 'MEMORY', f'{b}%', 1, grass if b > 50 else red, 90)
    if n < 3.65:
        title(n, ['WHAT IF YOU HAD TO', 'REMEMBER A NUMBER?'], .05, y=178, sizes=[40, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.8, hook, (1.1, 270, 580)),
    (3.65, tells, (1, 270, 480)),
    (5.05, repeat_, (1, 270, 480)),
    (6.6, digits, (1, 270, 480)),
    (8.0, digits, (1.1, 270, 480)),
    (8.9, walk, (1, 270, 480)),
    (10.1, hi, (1, 270, 480)),
    (11.25, hiback, (1, 270, 480)),
    (12.4, gone, (1, 270, 480)),
    (13.8, dial, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 4.8, 5.4, 6.2, 6.8, 7.4, 8.0, 8.8, 9.4, 10.0, 10.6, 11.2, 11.8, 12.6, 13.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=11.6, test='test' in sys.argv, sheet_times=times, hud=hud)
