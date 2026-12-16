"""Ep76: What if you forgot your locker combination?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Forgot Your Locker Combination'
SKIN = ROLES[0][0]
BELL = 12.67
OPEN = 12.9

def bell_left(n):
    return max(0, int(120 - n * 9.5))

def tries(n):
    if n < 6.3: return 0
    if n < 9.0: return 1 if n < 8.0 else 2
    return 2 + int((n - 9.0) * 7)

def dial(x, y, r, n, spin=1.0):
    oval(x, y, r, r, '#c9c9d9')
    oval(x, y, r * .8, r * .8, ink)
    for i in range(12):
        a = i * pi / 6 + n * 6 * spin
        line([(x + r * .65 * cos(a), y + r * .65 * sin(a)), (x + r * .78 * cos(a), y + r * .78 * sin(a))], paper, 4)
    dot(x, y, r * .25, '#c9c9d9')
    poly([(x - 10, y - r - 16), (x + 10, y - r - 16), (x, y - r + 4)], red)

def locker(x, y, s, n, spin=1.0, opened=0.0, dial_on=True):
    rect(x - 110 * s, y - 330 * s, x + 110 * s, y + 330 * s, '#2f5fb0', 10)
    rect(x - 100 * s, y - 320 * s, x + 100 * s, y + 320 * s, '#4f8cff', 8)
    if opened > 0:
        w = 200 * s * (1 - opened)
        rect(x - 100 * s, y - 320 * s, x + 100 * s, y + 320 * s, '#1e1b3a', 0, None)
        rect(x - 60 * s, y - 120 * s, x + 40 * s, y + 20 * s, gold, 10)
        rect(x - 100 * s, y - 320 * s, x - 100 * s + max(w, 20 * s), y + 320 * s, '#4f8cff', 8)
        return
    for i in range(4): line([(x - 60 * s, y - 280 * s + i * 22 * s), (x + 60 * s, y - 280 * s + i * 22 * s)], '#2f5fb0', 6)
    if dial_on: dial(x, y, 55 * s, n, spin)

def hall(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    rect(-200, 760, 740, 1160, '#c9b79a', 0)

def hook(n):
    hall(n)
    locker(380, 470, .9, n)
    actor(170, 450, .75, n, 'worry', [(-150, 220), (230, 40)], gaze=(16, 0))

def clockshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    t = bell_left(n)
    label(270, 440, f'{t // 60}:{t % 60:02d}', 180, red)
    k = pop((n - 3.0) / .25)
    if k > 0: label(270, 860, 'UNTIL THE BELL', 70 * k + 1, ink if False else '#d4537e')

def spin(n):
    rect(-200, -200, 740, 1160, '#4f8cff', 0, None)
    dial(270, 480, 220, n, 2)
    oval(470, 560, 60, 50, SKIN)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 860, 'SPIN THE DIAL', 74 * k + 1, paper)

def wrong(n, t0):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    k = pop((n - t0) / .25)
    if k > 0:
        line([(130, 180), (410, 860)], red, int(40 * k) + 1)
        line([(410, 180), (130, 860)], red, int(40 * k) + 1)
    head(270, 520, 1.1, n, 'shock', gaze=(0, 0))
    if k > 0: label(270, 880, 'WRONG', 110 * k + 1, red)

def wrong1(n): wrong(n, 6.35)
def wrong2(n): wrong(n, 9.05)

def birthday(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    rect(140, 440, 400, 620, '#ffb6c6', 20)
    rect(140, 400, 400, 460, paper, 20)
    for i in range(3):
        rect(195 + i * 70, 320, 215 + i * 70, 400, '#4f8cff', 4)
        oval(205 + i * 70, 300 + 4 * sin(n * 12 + i), 12, 20, gold)
    label(270, 720, '12 - 25 - 14', 70, '#d4537e')
    k = pop((n - 7.3) / .25)
    if k > 0: label(270, 220 + 20, 'YOUR BIRTHDAY?', 66 * k + 1, red)

def numbers(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    head(270, 480, 1.1, n, 'worry', gaze=(0, 0))
    for i in range(10):
        a = i * .63 + n * 2.6
        label(270 + 230 * cos(a), 480 + 290 * sin(a) * .85, str((i * 7 + int(n * 9)) % 40), 52, gold)
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 850, 'EVERY NUMBER', 70 * k + 1, paper)

def bell(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    w = 20 * sin(n * 40)
    poly([(270 + w - 120, 560), (270 + w + 120, 560), (270 + w + 80, 320), (270 + w - 80, 320)], gold)
    oval(270 + w, 300, 60, 40, gold)
    dot(270 + 2 * w, 590, 30, '#b8860b')
    for i in range(3):
        curve((420 + i * 25, 360), (450 + i * 25, 440), (420 + i * 25, 520), ink, 6)
        curve((120 - i * 25, 360), (90 - i * 25, 440), (120 - i * 25, 520), ink, 6)
    k = pop((n - BELL) / .25)
    if k > 0: label(270, 860, 'RIIIIING', 96 * k + 1, red)

def opens(n):
    hall(n)
    u = ease(clamp((n - OPEN) / .6))
    locker(330, 470, 1.0, n, opened=max(u, .01))
    actor(120, 470, .7, n, 'shock', [(-150, 200), (150, 200)], gaze=(16, 0))
    k = pop((n - 13.6) / .25)
    if k > 0: label(270, 880, 'NEVER LOCKED', 82 * k + 1, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    head(270, 480, 1.3, n, 'flat', gaze=(16, 0))
    label(270, 880, 'OH.', 110, '#4f8cff')

def hud(n):
    t = bell_left(n)
    hudbadge(115, 62, 'BELL IN', f'{t // 60}:{t % 60:02d}', 1, red, 90)
    hudbadge(425, 62, 'TRIES', f'{tries(n)}', 1, gold, 90)
    if n < 2.75:
        title(n, ['WHAT IF YOU FORGOT YOUR', 'LOCKER COMBO?'], .05, y=178, sizes=[36, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.12, 280, 460)),
    (2.75, clockshot, (1, 270, 480)),
    (4.3, spin, (1, 270, 480)),
    (5.9, wrong1, (1, 270, 480)),
    (6.9, birthday, (1, 270, 480)),
    (8.6, wrong2, (1, 270, 480)),
    (9.6, numbers, (1, 270, 480)),
    (11.0, numbers, (1.1, 270, 480)),
    (12.0, bell, (1, 270, 480)),
    (12.9, opens, (1, 270, 480)),
    (14.3, deadpan, (1, 270, 480)),
    (15.4, opens, (1.1, 260, 560)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.6, 6.2, 6.9, 7.6, 8.3, 9.0, 9.7, 10.4, 11.1, 11.8, 12.5, 13.2, 14.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=11.2, test='test' in sys.argv, sheet_times=times, hud=hud)
