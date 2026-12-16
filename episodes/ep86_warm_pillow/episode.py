"""Ep86: What if your pillow got too warm at night?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Pillow Got Too Warm at Night'
SKIN = ROLES[0][0]
FLIP1 = 2.9
FLIP2 = 8.6

def temp(n):
    pts = [(0, 82), (FLIP1, 96), (FLIP1 + .3, 60), (6.3, 64), (8.2, 95), (FLIP2, 96), (FLIP2 + .3, 62), (9.9, 95), (15.0, 97), (99, 99)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if n < b: return int(va + (vb - va) * (n - a) / (b - a))

def flips(n):
    return sum(n > t for t in (FLIP1 + .3, FLIP2 + .3))

def pcol(n):
    u = clamp((temp(n) - 60) / 36)
    return mixc('#9fd8ff', paper, u * 2) if u < .5 else mixc(paper, '#ff9a6a', u * 2 - 1)

def heat(x, y, n, s=1):
    if temp(n) < 85: return
    for i in range(3):
        u = (n * 1.5 + i * .33) % 1
        curve((x - 60 * s + i * 60 * s, y - 20 * s - 80 * s * u), (x - 40 * s + i * 60 * s, y - 50 * s - 80 * s * u), (x - 60 * s + i * 60 * s, y - 80 * s - 80 * s * u), red, 6)

def bed(n, m='sleep', gaze=(0, 0), arm=False, foot=False, shiver=0):
    bedroom(n, night=True)
    rect(-200, 640, 740, 1160, '#5b7bd6', 30)
    rect(40, 560, 220, 640, pcol(n), 30)
    heat(130, 560, n)
    head(150 + shiver * sin(n * 60), 600, .8, n, m, gaze)
    rect(200, 600, 740, 760, '#5b7bd6', 30)
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)
    if arm:
        line([(230, 700), (260, 860)], ink, 50); line([(230, 700), (260, 860)], '#15b4ad', 38)
        oval(262, 880, 26, 26, SKIN)
    if foot:
        oval(520 + 6 * sin(n * 6), 650, 40, 26, SKIN)

def pillow(n, s=2.0, squash=1.0):
    c = pcol(n)
    rect(270 - 180 * s / 2, 480 - 80 * s * squash / 2, 270 + 180 * s / 2, 480 + 80 * s * squash / 2, c, 40)
    heat(270, 480 - 80 * s * squash / 2, n, 1.6)

def thermo(x, y, s, n):
    rect(x - 20 * s, y - 160 * s, x + 20 * s, y + 100 * s, paper, 20)
    u = clamp((temp(n) - 50) / 50)
    rect(x - 10 * s, y + 100 * s - 240 * s * u, x + 10 * s, y + 100 * s, red, 10, None)
    dot(x, y + 120 * s, 34 * s, red)

def hook(n): bed(n, 'worry', (0, -10))

def pclose(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    pillow(n, 2.2)
    thermo(440, 520, 1.0, n)

def flip(n, t0, lab, col):
    rect(-200, -200, 740, 1160, '#4a4378', 0, None)
    u = clamp((n - t0) / .4)
    pillow(n, 2.2, max(.05, abs(cos(u * pi))))
    for d in (-1, 1): oval(270 + d * 210, 480, 44, 40, SKIN)
    k = pop((n - t0 - .3) / .25)
    if k > 0: label(270, 860, lab, 90 * k + 1, col)

def flip1(n): flip(n, FLIP1, 'COLD SIDE', '#70e7ff')
def flip2(n): flip(n, FLIP2, 'FLIP AGAIN', gold)

def ahh(n):
    bed(n, 'smile')
    k = pop((n - 4.3) / .25)
    if k > 0: label(240, 400, 'AHHH', 100 * k + 1, '#70e7ff')

def perfect(n):
    rect(-200, -200, 740, 1160, '#9fd8ff', 0, None)
    head(270, 480, 1.35, n, 'smile', gaze=(0, 0))
    for i in range(4):
        a = i * pi / 2 + n
        star(270 + 230 * cos(a), 480 + 230 * sin(a), 22, paper)
    k = pop((n - 5.45) / .25)
    if k > 0: label(270, 860, 'PERFECT', 110 * k + 1, sea)

def twomin(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    pillow(n, 2.0)
    k = pop((n - 6.3) / .25)
    if k > 0: label(270, 230, '2 MINUTES LATER', 70 * k + 1, gold)

def warmagain(n):
    bed(n, 'worry', (0, -10))
    k = pop((n - 7.6) / .25)
    if k > 0: label(240, 400, 'WARM AGAIN', 68 * k + 1, red)

def warm(n):
    rect(-200, -200, 740, 1160, '#ff9a6a', 0, None)
    thermo(270, 470, 1.6, n)
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 870, 'WARM.', 120 * k + 1, red)

def armout(n):
    bed(n, 'squint', arm=True)
    k = pop((n - 11.0) / .25)
    if k > 0: label(240, 400, 'ARM OUT', 100 * k + 1, gold)

def footout(n):
    bed(n, 'squint', arm=True, foot=True)
    k = pop((n - 12.6) / .25)
    if k > 0: label(240, 400, 'FOOT OUT', 100 * k + 1, gold)

def footclose(n):
    rect(-200, -200, 740, 1160, '#4a4378', 0, None)
    rect(-200, 380, 300, 620, '#5b7bd6', 40)
    oval(360 + 10 * sin(n * 6), 500, 100, 64, SKIN)
    for i in range(4): dot(440 + 6 * sin(n * 6), 450 + i * 30, 18, SKIN)
    k = pop((n - 13.5) / .25)
    if k > 0: label(270, 860, 'ONE FOOT', 110 * k + 1, gold)

def cold(n):
    rect(-200, -200, 740, 1160, '#9fd8ff', 0, None)
    head(270 + 8 * sin(n * 60), 480, 1.35, n, 'shock', gaze=(0, 0))
    for i in range(6):
        u = (n * .6 + i * .17) % 1
        star(60 + i * 85, 120 + 760 * u, 14, paper)
    k = pop((n - 15.2) / .25)
    if k > 0: label(270, 860, 'NOW YOU ARE COLD', 66 * k + 1, '#4f8cff')

def blanket(n):
    bed(n, 'smile')
    k = pop((n - 16.5) / .25)
    if k > 0: label(240, 400, 'BLANKET BACK', 62 * k + 1, sea)

def final(n):
    bed(n, 'flat', (0, -10))
    k = pop((n - 17.9) / .25)
    if k > 0: label(240, 400, 'WARM AGAIN', 68 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'PILLOW', f'{temp(n)}°', 1, red, 90)
    hudbadge(425, 62, 'FLIPS', f'{flips(n)}', 1, '#4f8cff', 90)
    if n < 2.6:
        title(n, ['WHAT IF YOUR PILLOW', 'GOT TOO WARM?'], .05, y=178, sizes=[42, 52], cols=[paper, gold])

BZ = (1.3, 240, 560)
SHOTS = [
    (0, hook, BZ),
    (1.3, pclose, (1, 270, 480)),
    (2.6, flip1, (1, 270, 480)),
    (4.2, ahh, BZ),
    (5.35, perfect, (1, 270, 480)),
    (6.2, twomin, (1, 270, 480)),
    (7.45, warmagain, BZ),
    (8.3, flip2, (1, 270, 480)),
    (9.8, warm, (1, 270, 480)),
    (10.75, armout, (1.1, 270, 560)),
    (12.35, footout, (1.0, 270, 520)),
    (13.4, footclose, (1, 270, 480)),
    (14.45, cold, (1, 270, 480)),
    (15.5, cold, (1.15, 270, 500)),
    (16.3, blanket, BZ),
    (17.7, final, BZ),
    (19.1, pclose, (1.05, 290, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.3, 3.0, 3.7, 4.6, 5.3, 6.1, 6.8, 7.6, 8.4, 9.3, 10.1, 11.0, 11.8, 12.6, 13.4, 14.3, 15.2, 16.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.1, test='test' in sys.argv, sheet_times=times, hud=hud)
