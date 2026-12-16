"""Ep102: What if you had a staring contest with your little brother?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had a Staring Contest with Your Little Brother'
GO = 5.3
BLINK = 18.6
ACHOO = 17.3

def stare_t(n):
    if n < GO: return '0.0 S'
    return f'{(min(n, BLINK) - GO) * 1.15:.1f} S'

def dry(n):
    return min(99, int(10 + n * 5)) if n < BLINK else 0

def room(n, c='#bfe3ff'):
    rect(-200, -200, 740, 1160, c, 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], mixc(c, '#ffffff', .25), 8)

def zap(n, x0=230, x1=310, y=480):
    pts = [(x0 + (x1 - x0) * i / 6, y + (25 if i % 2 else -25) * sin(n * 30 + i)) for i in range(7)]
    line(pts, gold, 8)

def faceoff(n, m1='shock', m2='shock', s=1.0, y=480, jit=0.0):
    head(130 + jit * sin(n * 40), y, .9 * s, n, m1, gaze=(16, 0))
    head(420 - jit * sin(n * 40), y + 10, .8 * s, n, m2, gaze=(-16, 0), role=4)

def hook(n):
    room(n, '#ffd9a8')
    faceoff(n)
    zap(n)

def sitting(n):
    room(n)
    rect(-200, 760, 740, 1160, '#c9805a', 0)
    actor(130, 470, .62, n, 'shock', [(-120, 220), (120, 220)], gaze=(16, 0))
    actor(410, 490, .55, n, 'shock', [(-120, 220), (120, 220)], gaze=(-16, 0), role=4)
    zap(n, 220, 330, 440)

def bro(n):
    room(n, '#ffe9b5')
    head(270, 500, 1.35, n, 'grin', gaze=(-10, 0), role=4)

def count1(n):
    room(n, '#2f2a4a')
    w = '3' if n < 4.0 else '2'
    t0 = 3.6 if w == '3' else 4.0
    k = pop((n - t0) / .2)
    label(270, 520, w, int(260 * max(k, .01)) + 1, gold)

def count2(n):
    room(n, '#2f2a4a')
    if n < GO:
        k = pop((n - 4.64) / .2)
        label(270, 520, '1', int(260 * max(k, .01)) + 1, gold)
    else:
        k = pop((n - GO) / .2)
        burst(270, 500, (n - GO) * 2, red)
        label(270, 520, 'GO!', int(200 * max(k, .01)) + 1, red)

def burning(n):
    room(n, '#ffd9a8')
    head(270, 520, 1.35, n, 'shock', gaze=(0, 0))
    for d in (-1, 1):
        for i in range(3):
            u = (n * 2 + i * .33) % 1
            dot(270 + d * (140 + 20 * i), 600 - 160 * u, 18 * (1 - u) + 5, [red, '#ff8a3d', gold][i])
    k = pop((n - 6.9) / .25)
    if k > 0: label(270, 880, 'BURNING', 110 * k + 1, red)

def watering(n):
    room(n, '#ffd9a8')
    head(270, 520, 1.35, n, 'shock', gaze=(0, 0))
    for d in (-1, 1):
        for i in range(4):
            u = (n * 1.5 + i * .25) % 1
            dot(270 + d * 70, 540 + 260 * u, 12, '#7fc8ff')
    k = pop((n - 8.0) / .25)
    if k > 0: label(270, 880, 'WATERING', 100 * k + 1, sea)

def fly(n):
    room(n, '#ffd9a8')
    head(270, 520, 1.35, n, 'shock', gaze=(0, -8))
    u = clamp((n - 9.2) / .9)
    a = n * 9
    fx = lerp(270 + 200 * cos(a), 270, u)
    fy = lerp(300 + 100 * sin(a * 1.3), 560, u)
    dot(fx, fy, 14, ink)
    for d in (-1, 1): oval(fx + d * 14, fy - 12, 12, 8, '#e8f4ff', ink, 3)
    k = pop((n - 10.1) / .25)
    if k > 0: label(270, 880, 'BZZZ', 120 * k + 1, ink)

def noblink(n):
    room(n, '#ffd9a8')
    head(270, 520 + 6 * sin(n * 40), 1.5, n, 'shock', gaze=(0, 0))
    dot(270, 590, 12, ink)
    k = pop((n - 10.9) / .25)
    if k > 0: label(270, 220, "DON'T BLINK", 100 * k + 1, red)

def funny(n):
    room(n, '#ffe9b5')
    t = 20 * sin(n * 8)
    head(270 + t, 500, 1.35, n, 'grin', gaze=(-14 * sin(n * 6), 10), role=4, talk=True)
    rect(250 + t, 610, 290 + t, 660 + 10 * sin(n * 10), '#ff6b8a', 18)
    for d in (-1, 1): oval(270 + t + d * 170, 500, 34, 50, ROLES[4][0])
    k = pop((n - 12.6) / .25)
    if k > 0: label(270, 880, 'FUNNY FACE', 100 * k + 1, gold)

def holdin(n):
    room(n, '#ffd9a8')
    head(270 + 6 * sin(n * 50), 520, 1.35, n, 'shock', gaze=(0, 0))
    for d in (-1, 1): oval(270 + d * 100, 600, 40, 30, '#ff9a9a', None)
    k = pop((n - 13.8) / .25)
    if k > 0: label(270, 880, 'HOLD IT', 120 * k + 1, sea)

def redeye(n):
    room(n, mixc('#ffd9a8', '#ff6b6b', .4 + .3 * sin(n * 10)))
    head(270, 520, 1.35, n, 'shock', gaze=(0, 0))
    for d in (-1, 1):
        for i in range(3):
            line([(270 + d * (52 + 6 * i), 575 + 12 * i), (270 + d * (82 + 6 * i), 585 + 8 * i)], red, 4)
    k = pop((n - 15.3) / .25)
    if k > 0: label(270, 880, 'RED EYES', 110 * k + 1, red)

def ahh(n):
    room(n, '#ffe9b5')
    head(270, 520 - 20 * clamp((n - 16.6) / .6), 1.35, n, 'squint', gaze=(0, -10), role=4, talk=True)
    k = pop((n - 16.7) / .25)
    if k > 0: label(270, 220, 'AH... AH...', 100 * k + 1, gold)

def achoo(n):
    room(n, '#ffe9b5')
    head(270, 540, 1.35, n, 'sleep', gaze=(0, 0), role=4)
    if n > ACHOO:
        burst(270, 640, (n - ACHOO) * 2, '#7fc8ff')
        for i in range(8):
            a = i * .785
            r = 300 * clamp((n - ACHOO) * 2)
            dot(270 + r * cos(a), 640 + r * sin(a) * .6, 10, '#bfeaff')
    k = pop((n - ACHOO) / .25)
    if k > 0: label(270, 220, 'ACHOO!', 130 * k + 1, sea)

def bothblink(n):
    room(n, '#ffd9a8')
    m = 'sleep' if BLINK < n < BLINK + .5 else 'shock'
    faceoff(n, m, m)
    k = pop((n - BLINK) / .25)
    if k > 0: label(270, 880, 'BLINK', 120 * k + 1, red)

def tie(n):
    room(n, '#ffd9a8')
    faceoff(n, 'flat', 'flat')
    label(270, 220, 'TIE', 160, gold)
    label(270, 860, 'REMATCH', 110, red)

def hud(n):
    hudbadge(115, 62, 'STARE TIME', stare_t(n), 1, sea, 90)
    hudbadge(425, 62, 'EYES DRY', f'{dry(n)}%', 1, red, 90)
    if n < 3.4:
        title(n, ['WHAT IF YOU HAD A STARING', 'CONTEST WITH YOUR BROTHER?'], .05, y=178, sizes=[32, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, sitting, (1, 270, 480)),
    (2.4, bro, (1, 270, 480)),
    (3.5, count1, (1, 270, 480)),
    (4.6, count2, (1, 270, 480)),
    (6.0, burning, (1, 270, 480)),
    (7.6, watering, (1, 270, 480)),
    (9.0, fly, (1, 270, 480)),
    (10.6, noblink, (1, 270, 480)),
    (11.7, funny, (1, 270, 480)),
    (13.4, holdin, (1, 270, 480)),
    (14.6, redeye, (1, 270, 480)),
    (16.0, ahh, (1, 270, 480)),
    (17.1, achoo, (1, 270, 480)),
    (18.1, bothblink, (1, 270, 480)),
    (19.4, tie, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.3, 3.3, 4.2, 5.0, 5.8, 6.7, 7.6, 8.5, 9.4, 10.3, 11.2, 12.1, 13.0, 14.0, 14.8, 15.6, 16.6, 17.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=BLINK, test='test' in sys.argv, sheet_times=times, hud=hud)
