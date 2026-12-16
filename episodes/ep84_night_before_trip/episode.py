"""Ep84: What if you had to sleep the night before a big trip?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Sleep the Night Before a Big Trip'
ALARM = 19.35

def mins(n):
    pts = [(0, 20 * 60 + 50), (3.1, 21 * 60), (10.2, 23 * 60 + 30), (14.96, 26 * 60), (16.44, 27 * 60), (19.25, 28 * 60 + 40), (19.35, 31 * 60), (99, 31 * 60 + 3)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if n < b: return int(va + (vb - va) * (n - a) / (b - a))

def tstr(n):
    m = mins(n) % (24 * 60)
    h = m // 60
    ap = 'PM' if h >= 12 else 'AM'
    h12 = h % 12 or 12
    return f'{h12}:{m % 60:02d} {ap}'

def thoughts(n):
    return sum(n > t for t in (5.9, 11.9, 15.0, 16.5))

def bed(n, m='sleep', eyes_y=600, gaze=(0, 0)):
    rect(-200, 640, 740, 1160, '#5b7bd6', 30)
    rect(40, 560, 220, 640, paper, 30)
    head(150, eyes_y, .8, n, m, gaze)
    rect(200, 600, 740, 760, '#5b7bd6', 30)
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)

def suitcase(x, y, s, open_=False):
    if open_:
        rect(x - 150 * s, y - 220 * s, x + 150 * s, y - 20 * s, '#2f5fb0', 20)
        rect(x - 150 * s, y - 20 * s, x + 150 * s, y + 120 * s, '#4f8cff', 20)
        rect(x - 130 * s, y, x + 130 * s, y + 100 * s, '#1e1b3a', 10, None)
        return
    rect(x - 150 * s, y - 110 * s, x + 150 * s, y + 120 * s, '#4f8cff', 24)
    rect(x - 50 * s, y - 160 * s, x + 50 * s, y - 110 * s, None, 14, ink, int(10 * s) + 2)
    line([(x - 60 * s, y - 110 * s), (x - 60 * s, y + 120 * s)], '#2f5fb0', 10)
    line([(x + 60 * s, y - 110 * s), (x + 60 * s, y + 120 * s)], '#2f5fb0', 10)
    rect(x + 70 * s, y - 60 * s, x + 140 * s, y, gold, 6)

def brain(x, y, s, n):
    j = 4 * sin(n * 14)
    oval(x + j, y, 150 * s, 110 * s, '#ff9ab8')
    for i in range(4):
        curve((x - 110 * s + i * 60 * s + j, y - 50 * s), (x - 80 * s + i * 60 * s + j, y), (x - 110 * s + i * 60 * s + j, y + 50 * s), '#d4537e', 6)
    dot(x - 50 * s + j, y - 10 * s, 14 * s, ink); dot(x + 50 * s + j, y - 10 * s, 14 * s, ink)

def clockbig(n, col=paper):
    label(270, 480, tstr(n), 120, col)

def hook(n):
    bedroom(n, night=True)
    bed(n, 'shock', 600, gaze=(0, -10))
    suitcase(420, 470, .6)
    k = .5 + .5 * sin(n * 6)
    for i in range(3): dot(260 + i * 40, 470 - 10 * k * (i % 2), 10, paper)

def trip(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    suitcase(270, 520, 1.3)
    label(270, 860, 'BIG TRIP', 110, red)

def early(n):
    bedroom(n, night=True)
    bed(n, 'smile')
    k = pop((n - 3.3) / .25)
    if k > 0: label(240, 400, 'BED AT 9', 74 * k + 1, gold)

def close(n):
    rect(-200, -200, 740, 1160, '#4a4378', 0, None)
    head(270, 480, 1.35, n, 'sleep', gaze=(0, 0))
    k = pop((n - 4.6) / .25)
    if k > 0: label(270, 860, 'EYES CLOSED', 84 * k + 1, paper)

def socks_q(n):
    bedroom(n, night=True)
    bed(n, 'shock', 600, gaze=(0, -10))
    brain(380, 320, .7, n)
    k = pop((n - 6.8) / .25)
    if k > 0: bubble(270, 470, 'DID YOU PACK SOCKS?', k, False, 30, 230)

def brainshot(n, txt_, t0):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    brain(270, 470, 1.4, n)
    k = pop((n - t0) / .25)
    if k > 0: label(270, 830, txt_, 86 * k + 1, gold)

def brain1(n): brainshot(n, 'SOCKS?!', 7.1)

def check(n):
    bedroom(n, night=True)
    suitcase(300, 620, 1.2, open_=True)
    for d in (-1, 1): oval(300 + d * 60 + 20 * sin(n * 18 + d), 600, 40, 36, ROLES[0][0])
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 870, 'CHECK', 110 * k + 1, red)

def packed(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    suitcase(270, 600, 1.5, open_=True)
    for d in (-1, 1):
        x = 270 + d * 70
        poly([(x - 30, 560), (x + 10, 560), (x + 10, 660), (x + 60, 680), (x + 50, 720), (x - 30, 700)], paper)
        line([(x - 30, 580), (x + 10, 580)], red, 8)
    k = pop((n - 9.3) / .25)
    if k > 0: label(270, 860, 'PACKED. OBVIOUSLY.', 64 * k + 1, sea)

def backbed(n):
    bedroom(n, night=True)
    bed(n, 'squint')
    k = pop((n - 10.25) / .25)
    if k > 0: label(240, 400, 'BACK TO BED', 64 * k + 1, gold)

def brain2(n): brainshot(n, 'PLANE SNACKS?!', 12.9)

def snacks(n):
    bedroom(n, night=True)
    bed(n, 'shock', 600, gaze=(0, -10))
    for i in range(3):
        x = 330 + i * 70
        rect(x - 28, 280 + 10 * sin(n * 5 + i), x + 28, 360 + 10 * sin(n * 5 + i), [red, gold, sea][i], 10)
    k = pop((n - 13.4) / .25)
    if k > 0: label(270, 450, 'WIDE AWAKE', 74 * k + 1, red)

def twoam(n):
    rect(-200, -200, 740, 1160, '#151c44', 0, None)
    clockbig(n, gold)
    k = pop((n - 15.0) / .25)
    if k > 0: label(270, 860, 'STILL AWAKE', 80 * k + 1, paper)

def threeam(n):
    rect(-200, -200, 740, 1160, '#2e1b3a', 0, None)
    head(270, 480, 1.35, n, 'worry', gaze=(0, -6))
    for d in (-1, 1):
        oval(270 + d * 61, 540, 30, 10, '#9a6fd0', None)
    label(270, 860, tstr(n), 96, red)

def asleep(n):
    bedroom(n, night=True)
    bed(n, 'sleep')
    for i in range(3):
        z = (n * 1.2 + i * .33) % 1
        label(250 + 50 * z + i * 10, 480 - 140 * z, 'Z', int(40 + 30 * z), paper)
    k = pop((n - 18.2) / .25)
    if k > 0: label(240, 380, 'FINALLY', 80 * k + 1, sea)

def ring(n):
    bedroom(n)
    bed(n, 'shock', 600)
    sh = 8 * sin(n * 60)
    tr(400 + sh, 430, .9)
    for d in (-1, 1): oval(d * 55, -70, 28, 24, gold, ink, 5)
    oval(0, 0, 90, 90, red, ink, 6); oval(0, 0, 70, 70, paper, ink, 4)
    tr()
    txt(400 + sh, 430, '7:00', 40, ink, 'impact')
    for d in (-1, 1):
        for i in range(3): curve((400 + d * (110 + i * 22), 390), (400 + d * (125 + i * 22), 430), (400 + d * (110 + i * 22), 470), ink, 5)
    k = pop((n - ALARM) / .25)
    if k > 0: label(270, 250, 'BEEP BEEP', 90 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'TIME', tstr(n), 1, '#4f8cff', 90)
    hudbadge(425, 62, 'THOUGHTS', f'{thoughts(n)}', 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU HAD TO SLEEP', 'BEFORE A BIG TRIP?'], .05, y=178, sizes=[34, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.35, 230, 560)),
    (2.4, trip, (1, 270, 480)),
    (3.1, early, (1.3, 240, 560)),
    (4.4, close, (1, 270, 480)),
    (5.7, socks_q, (1.15, 270, 520)),
    (6.9, brain1, (1, 270, 480)),
    (8.2, check, (1, 270, 480)),
    (9.0, packed, (1, 270, 480)),
    (10.1, backbed, (1.3, 240, 560)),
    (11.7, brain2, (1, 270, 480)),
    (13.2, snacks, (1.2, 260, 520)),
    (14.9, twoam, (1, 270, 480)),
    (16.4, threeam, (1, 270, 480)),
    (17.45, asleep, (1.3, 240, 560)),
    (19.2, ring, (1, 270, 480)),
    (20.4, ring, (1.15, 290, 470)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.2, 2.9, 3.9, 4.9, 5.6, 6.4, 7.3, 8.0, 8.8, 9.7, 10.5, 11.3, 12.2, 13.3, 14.3, 15.5, 16.8, 18.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=ALARM, test='test' in sys.argv, sheet_times=times, hud=hud)
