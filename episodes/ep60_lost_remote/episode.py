"""Ep60: What if you lost the TV remote?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Lost the TV Remote'
COUCH = '#4f8cff'; COUCH2 = '#3a6ad0'

def search(n):
    return int(n * 25)

def living(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#f5c993', 8)
    rect(-200, 820, 740, 1160, '#c9805a', 0)

def couch(y=560, lift=0):
    rect(20, y - 220, 520, y, COUCH2, 30)
    rect(-10, y - 140, 70, y + 140, COUCH, 30); rect(470, y - 140, 550, y + 140, COUCH, 30)
    rect(60, y + 40, 480, y + 150, COUCH2, 10)
    rect(60, y - 20 - lift, 270, y + 60 - lift, COUCH, 24)
    rect(270, y - 20, 480, y + 60, COUCH, 24)
    for x in (60, 470): rect(x, y + 150, x + 20, y + 200, '#8a5a3a', 4)

def remote(x, y, s, glow=False):
    if glow:
        for i in range(8):
            a = i * pi / 4
            line([(x + 70 * s * cos(a), y + 70 * s * sin(a)), (x + 110 * s * cos(a), y + 110 * s * sin(a))], gold, 8)
    rect(x - 25 * s, y - 70 * s, x + 25 * s, y + 70 * s, '#2a2a3a', 14 * s)
    dot(x, y - 45 * s, 10 * s, red)
    for r in range(3):
        for c in (-1, 1): dot(x + c * 10 * s, y - 10 * s + r * 22 * s, 6 * s, '#c8c4d8')

def tv(x, y, s, n):
    rect(x - 120 * s, y - 80 * s, x + 120 * s, y + 80 * s, ink, 12 * s)
    rect(x - 105 * s, y - 68 * s, x + 105 * s, y + 68 * s, '#c8c4d8', 6 * s, None)
    for i in range(10):
        yy = y - 60 * s + ((i * 13 + int(n * 30) * 7) % 120) * s
        line([(x - 100 * s, yy), (x + 100 * s, yy)], '#9a9aaa', 3)

def hook(n):
    living(n)
    tv(430, 250, .8, n)
    couch(620)
    actor(270, 470, .75, n, 'worry', [(-140, 230), (140, 230)], gaze=(14 * sin(n * 6), 0))
    for i in range(3): txt(100 + i * 60, 260 + 10 * sin(n * 5 + i), '?', 50, red, 'impact', ink)

def check(n):
    living(n)
    couch(620)
    actor(270, 470, .75, n, 'squint', [(-200, 330), (200, 330)], gaze=(14 * sin(n * 5), 10))
    label(270, 920, 'CHECK THE COUCH', 60, paper)

def nothing(n, t0, word, bg, face):
    rect(-200, -200, 740, 1160, bg, 0, None)
    head(270, 480, 1.3, n, face, gaze=(0, 0))
    k = pop((n - t0) / .25)
    if k > 0: label(270, 850, word, 84 * k + 1, red)

def no1(n): nothing(n, 3.55, 'NOTHING', '#e7dbff', 'flat')

def cushion(n):
    living(n)
    u = ease(clamp((n - 4.4) / .5))
    couch(620, lift=220 * u)
    for i in range(12): dot(80 + (i * 37) % 180, 620 + (i * 17) % 40, 6, '#d9a650')
    actor(390, 520, .6, n, 'squint', [(-200, 40 - 200 * u), (100, 230)], gaze=(-14, 10))
    label(270, 220, 'UNDER THE CUSHIONS', 56, paper)

def crumbs(n):
    rect(-200, -200, 740, 1160, COUCH2, 0, None)
    for i in range(30):
        x = (i * 73) % 500 + 20; y = (i * 131) % 500 + 260
        dot(x, y, 10 + (i % 3) * 4, '#d9a650')
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 860, 'JUST CRUMBS', 80 * k + 1, gold)

def under(n):
    rect(-200, -200, 740, 1160, '#c9805a', 0, None)
    rect(-200, -200, 740, 420, COUCH, 0)
    rect(-200, 420, 740, 640, '#1a1630', 0, None)
    head(270, 760, 1.0, n, 'squint', gaze=(0, -14))
    for i in range(4): dot(60 + i * 140, 520 + 20 * sin(i), 22, '#3a3550')
    label(270, 200, 'UNDER THE COUCH', 64, paper)

def sock_(n):
    rect(-200, -200, 740, 1160, '#c8c4d8', 0, None)
    u = clamp((n - 7.8) / .6)
    y = lerp(700, 470, u)
    rect(220, y - 160, 300, y + 40, '#e6e2f2', 20)
    oval(290, y + 40, 80, 50, '#e6e2f2')
    for i in range(6): dot(200 + (i * 41) % 140, y - 140 + (i * 53) % 200, 8, '#9a9aaa')
    for i in range(3): curve((330 + i * 20, y - 120), (350 + i * 20, y - 150), (340 + i * 20, y - 190), '#9a9aaa', 4)
    calendar(110, 230, .8, 2025, 'LAST YEAR')
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 880, 'A SOCK FROM LAST YEAR', 50 * k + 1, paper)

def giveup(n):
    living(n)
    couch(620)
    u = ease(clamp((n - 10.4) / .6))
    actor(270, lerp(470, 380, u), .75, n, 'sad', [(-140, 230), (140, 230)])
    if u > .3: remote(270, 640, .9)
    k = pop((n - 9.7) / .25)
    if k > 0: label(270, 880, 'YOU GIVE UP', 64 * k + 1, paper)

def reveal(n):
    living(n)
    couch(620)
    remote(270, 620, 1.3, glow=True)
    actor(270, 330, .55, n, 'shock', [(-140, 230), (140, 230)], gaze=(0, 14))
    k = pop((n - 11.6) / .25)
    if k > 0: label(270, 870, 'UNDER YOU', 90 * k + 1, red)

def whole(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 460, 1.2, n, 'shock', gaze=(0, 0))
    remote(270, 790, 1.1, glow=True)
    label(270, 220, 'THE WHOLE TIME', 70, red)

def hud(n):
    s = search(n)
    hudbadge(115, 62, 'SEARCHING', f'{s // 60}:{s % 60:02d}', 1, red if s > 180 else gold, 100)
    if n < 2.3:
        title(n, ['WHAT IF YOU LOST', 'THE TV REMOTE?'], .05, y=178, sizes=[42, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 520)),
    (1.2, hook, (1.15, 270, 560)),
    (2.3, check, (1, 270, 500)),
    (3.5, no1, (1, 270, 480)),
    (4.3, cushion, (1, 270, 480)),
    (5.55, crumbs, (1, 270, 480)),
    (6.7, under, (1, 270, 480)),
    (7.7, sock_, (1, 270, 480)),
    (9.55, giveup, (1, 270, 480)),
    (11.3, reveal, (1, 270, 480)),
    (12.5, whole, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, .9, 1.5, 2.2, 2.8, 3.4, 4.0, 4.6, 5.2, 5.8, 6.4, 7.0, 7.6, 8.2, 8.8, 9.4, 10.0, 10.6, 11.2, 11.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=11.6, test='test' in sys.argv, sheet_times=times, hud=hud)
