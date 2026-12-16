"""Ep21: What if your teacher said "That's fine, I'll wait"?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Teacher Said Ill Wait'

def silence(n):
    if n < 6.6: return int(n * 6)
    if n < 8.1: return int(lerp(40, 300, (n - 6.6) / 1.5))
    return 300 + int((n - 8.1) * 20)
def sstr(n):
    s = silence(n); return f'{s // 60}:{s % 60:02d}'

CROSS = [(-50, 170), (50, 150)]

def teacher(x, y, s, n, m='flat', talk=False, tap=True):
    actor(x, y, s, n, m, CROSS, role=3, talk=talk, gaze=(0, 0), legs=8 * abs(sin(n * 8)) if tap else 0)

def rows(n, m='flat', jitter=0, gaze=(0, -6)):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    for r in range(3):
        for c in range(4):
            x, y = 90 + c * 120 + (r % 2) * 30, 330 + r * 190
            j = jitter * sin(n * 40 + r + c)
            head(x + j, y, .42, 0.5 if m == 'flat' else n, m if (r, c) != (1, 1) else ('shock' if m == 'shock' else 'worry'), gaze=gaze, role=[0, 1, 2, 4][(r + c) % 4])
        rect(-200, 410 + r * 190, 740, 450 + r * 190, '#c48a5a', 6)

def hook(n):
    classroom(n)
    teacher(270, 560, 1.05, n, 'flat', talk=1.5 < n < 2.3)
    bubble(270, 300, "That's fine.", pop((n - 1.52) / .25), False, 34, 130)

def wait(n):
    classroom(n)
    teacher(270, 480, 1.0, n, 'flat', talk=n < 3.3)
    bubble(270, 280, "I'll wait.", pop((n - 2.28) / .25), False, 40, 120)
    for d in (-1, 1): line([(270 + d * 60, 870), (270 + d * 90, 860)], ink, 4)

def nobody_moves(n):
    rows(n)
    label(270, 180, 'NOBODY MOVES', 64, red)

def breathes(n):
    classroom(n)
    head(270, 500, 1.4, n, 'squint', gaze=(0, 0))
    for d in (-1, 1): oval(270 + d * 95, 560, 46, 40, '#ff8a8a', None)
    tr(270, 500, 1.4); line([(-16, 62), (16, 62)], ink, 7); tr()
    label(270, 200, 'NOBODY BREATHES', 58, gold)

def five_min(n):
    classroom(n)
    clockface(270, 470, 2.4, 9, int((n - 6.4) * 200) % 60, n)
    label(270, 800, '+5 MINUTES', 76, red)

def still(n):
    classroom(n)
    teacher(300, 480, .95, n, 'flat')
    head(90, 820, .6, n, 'worry', gaze=(12, -10))
    label(270, 230, 'STILL WAITING', 66, gold)
    txt(270 + 60, 860, 'tap', 30, ink, 'arialbd') if int(n * 4) % 2 else None

def pencil(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    desk(560)
    u = clamp((n - 10.6) / .8)
    y = lerp(300, 640, u * u)
    a = u * 3
    tr(270, y, 1)
    line([(-90 * cos(a), -90 * sin(a)), (90 * cos(a), 90 * sin(a))], gold, 22)
    tr()
    if u >= 1: burst(270, 650, n, red, 30, 120); label(270, 220, 'CLACK', 90, red)
    else: label(270, 220, 'SLOW MO', 50, paper)

def gasp(n):
    rows(n, 'shock', 3, gaze=(0, 6))
    k = pop((n - 12.48) / .25)
    if k > 0: label(270, 180, 'GASP!', 100 * k + 1, red)

def bell(n):
    classroom(n)
    sh = 6 * sin(n * 60)
    tr(270 + sh, 470, 1.6)
    oval(0, 0, 90, 90, '#d9a066', ink, 6); oval(0, 0, 70, 70, gold, ink, 4); dot(0, 0, 16, ink)
    tr()
    for d in (-1, 1):
        for i in range(3): curve((270 + d * (170 + i * 30), 400), (270 + d * (190 + i * 30), 470), (270 + d * (170 + i * 30), 540), ink, 6)
    label(270, 760, 'RIIING', 90, red)

def leaving(n):
    classroom(n)
    teacher(400, 480, .85, n, 'flat')
    for i in range(3):
        x = lerp(200 - i * 60, -200 - i * 60, clamp((n - 14.9 - i * .15) / .9))
        s = sin(n * 18 + i)
        actor(x, 560, .6, n, 'grin', [(-120 * s, 200), (120 * s, 200)], role=[0, 2, 4][i], gaze=(-12, 0), legs=30 * s)
    speedlines(n, paper, 6, 500, 900, 120)

def alone(n):
    classroom(n)
    teacher(270, 480, .9, n, 'flat')
    for i in range(3): rect(40 + i * 170, 860, 160 + i * 170, 900, '#c48a5a', 6)
    label(270, 230, 'STILL WAITING', 66, red)

def hud(n):
    hudbadge(105, 62, 'SILENCE', sstr(n), 1, red if silence(n) > 60 else '#6c5ce7', 80)
    if n < 2.0:
        title(n, ['WHAT IF YOUR TEACHER', 'SAID "I\'LL WAIT"?'], .05, y=178, sizes=[42, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 470)),
    (2.0, wait, (1.08, 270, 480)),
    (3.4, nobody_moves, (1, 270, 480)),
    (4.8, breathes, (1, 270, 480)),
    (6.4, five_min, (1, 270, 480)),
    (8.2, still, (1, 270, 480)),
    (10.1, pencil, (1, 270, 480)),
    (11.4, gasp, (1, 270, 480)),
    (13.5, bell, (1, 270, 480)),
    (14.85, leaving, (1, 270, 480)),
    (16.2, alone, (1.08, 270, 470)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6, 6.4, 7.2, 8.0, 8.8, 9.6, 10.4, 11.2, 12.0, 12.8, 13.6, 14.4, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.84, test='test' in sys.argv, sheet_times=times, hud=hud)
