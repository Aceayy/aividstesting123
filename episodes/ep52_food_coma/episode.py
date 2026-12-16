"""Ep52: What if you ate a huge lunch right before math class?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Ate a Huge Lunch Before Math Class'
TEACH = 3

def energy(n):
    if n < 7.95: return max(4, int(100 - n * 12))
    if n < 9.0: return int(lerp(60, 30, (n - 7.95) / 1.05))
    if n < 10.6: return max(2, int(30 - (n - 9.0) * 18))
    return 100

def zzz(x, y, n):
    for i in range(3):
        ph = (n * .8 + i / 3) % 1
        txt(x + 60 * ph + 20 * i, y - 140 * ph, 'Z', int(30 + 30 * ph), '#4f8cff', 'impact', paper)

def burger(x, y, s):
    oval(x, y - 30 * s, 90 * s, 50 * s, '#f0a94a')
    rect(x - 95 * s, y - 10 * s, x + 95 * s, y + 10 * s, grass, 6 * s)
    rect(x - 90 * s, y + 8 * s, x + 90 * s, y + 34 * s, '#7a3a1a', 10 * s)
    oval(x, y + 50 * s, 90 * s, 26 * s, '#f0a94a')
    for i in range(5): dot(x - 50 * s + i * 25 * s, y - 50 * s, 4 * s, paper)

def hook(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    rect(-200, 760, 740, 1160, '#c9805a', 0)
    actor(270, 470, .9, n, 'grin', [(-60, 60), (60, 60)], talk=True)
    burger(270, 600 + 6 * sin(n * 10), 1.0)
    for i in range(3): rect(30 + i * 40, 700 - i * 30, 140 + i * 40, 730 - i * 30, ['#ff8fb1', gold, sea][i], 8)
    label(420, 760, 'HUGE LUNCH', 52, red) if n > 1.9 else None

def belly(n):
    classroom(n)
    actor(270, 560, .85, n, 'sleep', [(-150, 200), (150, 200)], legs=20 * sin(n * 6))
    oval(270, 560 + 190 * .85, 130, 90, sea)
    line([(240, 690), (300, 690)], deep, 4)
    label(270, 950, 'MATH CLASS', 64, paper)

def sit(n):
    classroom(n)
    u = clamp((n - 3.95) / .5)
    actor(270, lerp(470, 560, ease(u)), .85, n, 'flat', [(-150, 150), (150, 150)])
    desk(700)
    k = pop((n - 4.3) / .25)
    if k > 0: label(270, 900, 'SIT DOWN', 64 * k + 1, paper)

def weight(x, y, s):
    line([(x, y - 60 * s), (x, y)], ink, 4)
    poly([(x - 40 * s, y), (x + 40 * s, y), (x + 30 * s, y + 60 * s), (x - 30 * s, y + 60 * s)], '#55506e')
    txt(x, y + 32 * s, '10T', int(26 * s), paper, 'impact')

def heavy(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    head(270, 440, 1.3, n, 'squint' if n < 5.8 else 'sleep', gaze=(0, 10))
    u = clamp((n - 5.3) / .4)
    for d in (-1, 1): weight(270 + d * 90, 420 + 180 * ease(u), .9)
    k = pop((n - 6.1) / .25)
    if k > 0: label(270, 860, 'EYES: HEAVY', 70 * k + 1, '#4f8cff')

def drop(n, t0, deep_=1.0, word='HEAD DROPS'):
    classroom(n)
    u = ease(clamp((n - t0) / .5))
    actor(270, 560 + 70 * u * deep_, .85, n, 'sleep', [(-150, 150), (150, 150)], tilt=30 * u * deep_)
    desk(700)
    zzz(400, 400, n)
    if u > .5: label(270, 900, word, 64, '#4f8cff')

def drop1(n): drop(n, 7.0)
def drop2(n): drop(n, 9.3, 1.6, 'AGAIN...')

def snap(n):
    classroom(n)
    j = 10 * sin(n * 50) * clamp(1 - (n - 8.1) / .6)
    actor(270 + j, 520, .85, n, 'shock', [(-150, 150), (150, 150)])
    desk(700)
    burst(270, 520, n, paper, 40, 160) if n < 8.6 else None
    k = pop((n - 8.1) / .2)
    if k > 0: label(270, 240, 'SNAP!', 100 * k + 1, red)

def teacher(n):
    classroom(n)
    actor(320, 520, .9, n, 'squint', [(-200, 120), (120, 230)], role=TEACH, talk=True, gaze=(-14, 0))
    k = pop((n - 10.9) / .25)
    bubble(270, 240 + 20, 'Max?', k, False, 44, 130)
    label(130, 900, 'TEACHER', 52, paper)

def seven(n):
    classroom(n)
    hop = 60 * abs(sin(clamp((n - 12.3) / .4) * pi))
    actor(270, 520 - hop, .9, n, 'shock', [(-140, -150), (140, -150)], talk=True)
    k = pop((n - 12.37) / .2)
    if k > 0: label(270, 250, 'SEVEN!', 110 * k + 1, gold)
    if n > 12.4: burst(270, 250, n, red, 60, 200)

def okay(n):
    classroom(n)
    actor(330, 540, .85, n, 'worry', [(-140, 230), (140, 230)], role=TEACH, gaze=(-14, 0))
    actor(110, 620, .6, n, 'shock', [(-140, 230), (140, 230)], gaze=(14, 0))
    k = pop((n - 14.4) / .25)
    bubble(300, 260, 'Are you okay?', k, False, 34, 190)

def stare(n):
    classroom(n)
    for i in range(4):
        head(80 + i * 125, 760, .5, n, 'shock', gaze=(0, -14), role=[1, 2, 4, 1][i])
    actor(270, 440, .7, n, 'worry', [(-140, 230), (140, 230)])
    sweat(400, 330, n)
    label(270, 210, '...OKAY?', 70, paper)

def hud(n):
    e = energy(n)
    hudbadge(115, 62, 'ENERGY', f'{e}%', 1, grass if e > 50 else red, 90)
    if n < 3.85:
        title(n, ['WHAT IF YOU ATE A HUGE', 'LUNCH BEFORE MATH?'], .05, y=178, sizes=[36, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 520)),
    (1.9, belly, (1.0, 270, 560)),
    (3.85, sit, (1, 270, 520)),
    (5.0, heavy, (1, 270, 480)),
    (6.55, drop1, (1.05, 270, 540)),
    (7.95, snap, (1.05, 270, 520)),
    (9.0, drop2, (1.15, 270, 560)),
    (10.35, teacher, (1, 270, 480)),
    (11.65, seven, (1, 270, 480)),
    (13.1, okay, (1, 270, 500)),
    (14.75, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.0, 4.6, 5.2, 6.0, 6.6, 7.2, 7.8, 8.4, 9.2, 10.0, 10.6, 11.4, 12.2, 13.0, 13.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=12.37, test='test' in sys.argv, sheet_times=times, hud=hud)
