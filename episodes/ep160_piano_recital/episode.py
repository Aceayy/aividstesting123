"""Ep160: What if you forgot your song at the piano recital?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Forgot Your Song at the Piano Recital'
BLANK = 6.87
CLAP = 12.06

def nerves(n):
    if n < BLANK: return int(20 + n * 9)
    if n < 8.15: return 99
    if n < CLAP: return int(lerp(99, 40, (n - 8.15) / 3.9))
    return int(max(0, lerp(40, 0, (n - CLAP) / .8)))
def eyes(n): return min(48, int(n * 7)) if n < 4.85 else 48 + int(max(0, (n - 4.85)) * 0)

def stage(n, spot=True):
    rect(-200, -200, 740, 1160, '#2a1e3a', 0, None)
    for side in (-1, 1):
        x0 = 270 + side * 330
        poly([(x0 - 150, -200), (x0 + 150, -200), (x0 + side * -40, 900), (x0 + side * 150, 900)], '#c0303a', None)
        for i in range(4): line([(x0 - 120 + i * 70, -200), (x0 - 120 + i * 70 + side * -60, 900)], '#a0202a', 8)
    rect(-200, 760, 740, 1160, '#8a5a3a', 0, None)
    if spot: poly([(220, -200), (320, -200), (480, 790), (60, 790)], '#fff4b0', None)

def lid(x, y, s=1):
    tr(x, y, s)
    poly([(-200, -40), (120, -40), (200, -160), (40, -200), (-200, -120)], ink, '#3a3a4a', 4)
    tr()

def piano(x, y, s=1, front=True):
    tr(x, y, s)
    rect(-200, -40, 200, 30, ink, 6, '#3a3a4a', 4)
    rect(-190, -30, 190, 0, paper, 2, ink, 2)
    for i in range(14): line([(-190 + i * 27, -30), (-190 + i * 27, 0)], ink, 2)
    for i in range(14):
        if i % 7 not in (2, 6): rect(-180 + i * 27, -30, -168 + i * 27, -12, ink, 0, None)
    line([(-170, 30), (-170, 160)], ink, 12); line([(170, 30), (170, 160)], ink, 12)
    tr()

def crowd(n, clap=False, y0=820):
    for row in range(2):
        for i in range(8):
            x = -20 + i * 82 + row * 41
            y = y0 + row * 90
            oval(x, y, 38, 40, '#1a1428', '#0a0814', 3)
            if clap:
                u = abs(sin(n * 14 + i))
                oval(x - 30 + 10 * u, y - 50, 12, 14, '#1a1428', None); oval(x + 30 - 10 * u, y - 50, 12, 14, '#1a1428', None)
            else:
                dot(x - 12, y - 6, 8, paper); dot(x + 12, y - 6, 8, paper)
                dot(x - 12 + 2 * sin(n), y - 6, 4, ink); dot(x + 12 + 2 * sin(n), y - 6, 4, ink)

def note(x, y, c=gold, s=1):
    tr(x, y, s); oval(0, 0, 16, 12, c); line([(14, 0), (14, -50)], ink, 5); line([(14, -50), (34, -40)], ink, 5); tr()

def hook(n):
    stage(n)
    lid(270, 690, .9)
    actor(270, 500, .75, n, 'shock', [(-100, 150 + 6 * sin(n * 30)), (100, 150 - 6 * sin(n * 30))])
    piano(270, 690, .9)
    for i in range(3): sweat(180 + 90 * i, 380, n + i)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'FROZEN', 150 * k + 1, red)

def keys(n):
    rect(-200, -200, 740, 1160, '#2a1e3a', 0, None)
    piano(270, 620, 2.4)
    for d in (-1, 1):
        j = 6 * sin(n * 30 + d)
        oval(270 + d * 110 + j, 540 + j, 50, 40, '#ffb67d', ink, 5)
    k = pop((n - 1.6) / .25)
    if k > 0: label(270, 880, 'RECITAL', 150 * k + 1, gold)

def walk(n):
    stage(n)
    lid(380, 690, .7); piano(380, 690, .7)
    u = ease((n - 3.3) / 1.3)
    actor(lerp(-40, 200, u), 470, .65, n, 'worry', [(-130, 240), (130, 240)], legs=20 * sin(n * 9) * (1 - u))
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 880, 'STAGE', 150 * k + 1, sea)

def watching(n):
    rect(-200, -200, 740, 1160, '#2a1e3a', 0, None)
    for r in range(6):
        for i in range(7):
            x = 20 + i * 85 + (r % 2) * 42
            y = 230 + r * 110
            oval(x, y, 36, 38, '#4a3a5a', '#1a1428', 3)
            dot(x - 12, y - 4, 9, paper); dot(x + 12, y - 4, 9, paper)
            dot(x - 12 + 3 * sin(n * 2), y - 3, 4, ink); dot(x + 12 + 3 * sin(n * 2), y - 3, 4, ink)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 880, 'WATCHING', 130 * k + 1, red)

def sit(n):
    stage(n)
    u = ease((n - 5.9) / .5)
    lid(270, 690, .9)
    actor(270, lerp(460, 500, u), .75, n, 'worry', [(-100, 150), (100, 150)])
    piano(270, 690, .9)
    k = pop((n - 5.9) / .25)
    if k > 0: label(270, 880, 'SIT', 150 * k + 1, sea)

def blank(n):
    stage(n)
    actor(270, 520, .8, n, 'flat', [(-100, 150), (100, 150)], gaze=(0, -6))
    oval(270, 280, 150, 80, paper, ink, 5)
    dot(160, 360, 14, paper); dot(190, 390, 9, paper)
    txt(270, 280, '...', 60, ink, 'impact')
    k = pop((n - BLANK) / .25)
    if k > 0: label(270, 880, 'BLANK', 150 * k + 1, paper)

def play(n, start=8.15, word='PLAY', grin='grin'):
    stage(n)
    j = 10 * sin(n * 20)
    lid(270, 690, .9)
    actor(270, 500, .75, n, grin, [(-100 + j, 150), (100 - j, 150)])
    piano(270, 690, .9)
    for i in range(4):
        u = (n * .8 + i / 4) % 1
        note((70, 450, 110, 420)[i] + 20 * sin(u * 6), 620 - 400 * u, (gold, pink, sea, lilac)[i])
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, (150 if len(word) < 6 else 110) * k + 1, gold)

def play1(n): play(n, 8.2, 'PLAY', 'squint')
def play2(n): play(n, 9.3, 'DING DING', 'grin')

def truck(n):
    rect(-200, -200, 740, 1160, '#bfe3ff', 0, None)
    rect(-200, 700, 740, 1160, '#8a8a96', 0, None)
    x = 270 + 20 * sin(n * 3)
    rect(x - 200, 420, x + 200, 640, paper, 20)
    rect(x + 60, 450, x + 180, 540, '#bfe3ff', 8)
    rect(x - 180, 440, x + 30, 520, pink, 10, None)
    txt(x - 75, 480, 'ICE CREAM', 30, paper, 'impact', ink)
    oval(x - 120, 650, 44, 44, ink); oval(x + 120, 650, 44, 44, ink)
    for i in range(4):
        u = (n * .9 + i / 4) % 1
        note(90 + i * 120, 380 - 200 * u, (gold, pink, sea, lilac)[i])
    k = pop((n - 10.55) / .25)
    if k > 0: label(270, 880, 'ICE CREAM', 100 * k + 1, pink)

def clap(n, end=False):
    stage(n)
    b = abs(sin(n * 4))
    actor(270, 430 + 20 * b, .75, n, 'grin', [(-130, 240), (130, 240)], tilt=-10 * b)
    crowd(n, True, 760)
    if end:
        for i in range(8):
            u = (n * .6 + i / 8) % 1
            star(30 + i * 70, 150 + 500 * u, 12, (gold, pink, sea)[i % 3])
        label(270, 200, 'BRAVO', 150, gold)
    else:
        k = pop((n - CLAP) / .25)
        if k > 0: label(270, 200, 'CLAP CLAP', 120 * k + 1, gold)

def clap1(n): clap(n)
def clap2(n): clap(n, True)

def hud(n):
    hudbadge(115, 62, 'NERVES', '%d%%' % nerves(n), 1, red, 90)
    hudbadge(425, 62, 'EYES ON YOU', str(eyes(n)), 1, lilac, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOU FORGOT', 'YOUR SONG AT THE', 'PIANO RECITAL?'], .05, y=178, sizes=[34, 34, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.5, keys, (1, 270, 480)),
    (3.2, walk, (1, 270, 480)),
    (4.75, watching, (1, 270, 480)),
    (5.75, sit, (1, 270, 480)),
    (6.75, blank, (1, 270, 480)),
    (8.05, play1, (1, 270, 480)),
    (9.2, play2, (1, 270, 480)),
    (10.4, truck, (1, 270, 480)),
    (11.95, clap1, (1, 270, 480)),
    (13.2, clap2, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.8, 3.6, 4.4, 4.9, 5.6, 6.3, 7.1, 7.6, 8.2, 8.8, 9.4, 10.0, 10.6, 11.0, 11.4, 11.9, 12.3]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=BLANK, test='test' in sys.argv, sheet_times=times, hud=hud)
