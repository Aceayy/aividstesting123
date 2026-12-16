"""Ep77: What if you wore your shirt inside out all day?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Wore Your Shirt Inside Out All Day'
SKIN = ROLES[0][0]

def seen(n):
    return int(n * 11)

def clock(n):
    m = int(8 * 60 + n * 28)
    h = (m // 60 - 1) % 12 + 1
    return f'{h}:{m % 60:02d}'

def insideout(x, y, s, n):
    # tag under the chin + seam lines on the shirt
    rect(x - 30 * s, y + 102 * s, x + 30 * s, y + 156 * s, paper, 4, red, 4)
    line([(x - 18 * s, y + 120 * s), (x + 18 * s, y + 120 * s)], '#8d8aa8', 3)
    line([(x - 18 * s, y + 136 * s), (x + 10 * s, y + 136 * s)], '#8d8aa8', 3)
    for d in (-1, 1):
        line([(x + d * 92 * s, y + 120 * s), (x + d * 92 * s, y + 260 * s)], paper, 4)
    line([(x - 90 * s, y + 250 * s), (x + 90 * s, y + 250 * s)], paper, 4)

def kid(x, y, s, n, m='smile', hands=None, legs=0):
    actor(x, y, s, n, m, hands, legs=legs)
    insideout(x, y, s, n)

def hall(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    for i in range(-2, 8): rect(i * 120 - (n * 50) % 120, 200, i * 120 + 70 - (n * 50) % 120, 560, '#7fa6d6', 8)
    rect(-200, 640, 740, 1160, '#c9b79a', 0)

def hook(n):
    hall(n)
    kid(270, 400, .85, n, 'grin', legs=25 * sin(n * 7))

def tagclose(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    kid(270, 450, 1.25, n, 'grin')

def school(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(40, 160, 500, 720, '#d9893a', 10)
    rect(180, 420, 360, 720, '#7a4a2a', 10)
    label(270, 260, 'SCHOOL', 70, paper)
    rect(-200, 720, 740, 1160, '#8fd06a', 0)
    kid(270, 560, .5, n, 'grin', legs=20 * sin(n * 7))
    k = pop((n - 3.9) / .25)
    if k > 0: label(270, 880, 'WALK IN', 96 * k + 1, red)

def nobody(n):
    rect(-200, -200, 740, 1160, '#f6a665', 0, None)
    for i, (x, y, r) in enumerate([(140, 360, 1), (400, 360, 2), (140, 650, 4), (400, 650, 3)]):
        head(x, y, .7, n + i, 'flat', gaze=(0, 10), role=r)
    k = pop((n - 5.5) / .25)
    if k > 0: label(270, 880, 'NOBODY SAYS ANYTHING', 46 * k + 1, paper)

def lunch(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    kid(270, 400, .8, n, 'grin', [(-150, 230), (150, 230)])
    rect(-200, 640, 740, 1160, '#c98a5a', 0)
    rect(150, 650, 390, 720, '#8d8aa8', 10)
    oval(220, 670, 40, 20, '#ffd45a'); oval(320, 670, 40, 20, '#2bb673')
    k = pop((n - 6.9) / .25)
    if k > 0: label(270, 880, 'LUNCH', 104 * k + 1, red)

def nothing(n, t0):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    head(270, 480, 1.3, n, 'smile', gaze=(0, 0))
    k = pop((n - t0) / .25)
    if k > 0: label(270, 880, 'NOTHING', 104 * k + 1, '#4f8cff')

def nothing1(n): nothing(n, 8.0)
def nothing2(n): nothing(n, 10.2)

def gym(n):
    rect(-200, -200, 740, 1160, '#ffd2c8', 0, None)
    rect(-200, 680, 740, 1160, '#e6b77a', 0)
    j = abs(sin(n * 7))
    kid(270, 400 - 50 * j, .8, n, 'grin', [(-170, -60 + 220 * (1 - j)), (170, -60 + 220 * (1 - j))], legs=40 * j)
    k = pop((n - 8.8) / .25)
    if k > 0: label(270, 880, 'GYM CLASS', 92 * k + 1, red)

def mirror(n):
    rect(-200, -200, 740, 1160, '#c7f0e0', 0, None)
    rect(80, 160, 460, 820, '#b86e2a', 30)
    rect(110, 190, 430, 790, '#d9f0ff', 20)
    kid(270, 380, .75, n, 'smile')
    for i in range(3): line([(150 + i * 30, 230 + i * 30), (190 + i * 30, 230 + i * 30)], paper, 6)
    k = pop((n - 11.9) / .25)
    if k > 0: label(270, 900 - 20, 'THE MIRROR', 86 * k + 1, red)

def tag(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    kid(270, 360, 1.3, n, 'shock')
    k = pop((n - 13.0) / .25)
    if k > 0: label(270, 880, 'UNDER YOUR CHIN', 66 * k + 1, paper)

def knew(n):
    rect(-200, -200, 740, 1160, '#f6a665', 0, None)
    for i, (x, y, r) in enumerate([(140, 360, 1), (400, 360, 2), (140, 650, 4), (400, 650, 3)]):
        head(x, y, .7, n + i, 'grin', gaze=(0, 0), role=r)
    k = pop((n - 16.5) / .25)
    if k > 0: label(270, 880, 'EVERYONE KNEW', 74 * k + 1, red)

def ending(n):
    rect(-200, -200, 740, 1160, '#c7f0e0', 0, None)
    kid(270, 400, .85, n, 'flat', [(-40, 60), (60, 260)])
    label(270, 880, 'ALL DAY', 104, red)

def hud(n):
    hudbadge(115, 62, 'PEOPLE SAW', f'{seen(n)}', 1, red, 90)
    hudbadge(425, 62, 'TIME', clock(n), 1, gold, 90)
    if n < 3.5:
        title(n, ['WHAT IF YOUR SHIRT WAS', 'INSIDE OUT ALL DAY?'], .05, y=178, sizes=[36, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.12, 270, 480)),
    (2.4, tagclose, (1, 270, 480)),
    (3.5, school, (1, 270, 480)),
    (4.9, nobody, (1, 270, 480)),
    (6.2, lunch, (1, 270, 480)),
    (7.7, nothing1, (1, 270, 480)),
    (8.6, gym, (1, 270, 480)),
    (10.0, nothing2, (1, 270, 480)),
    (10.9, mirror, (1, 270, 480)),
    (12.4, tag, (1, 270, 480)),
    (13.7, tag, (1.05, 290, 470)),
    (14.9, knew, (1, 270, 480)),
    (16.2, knew, (1.08, 270, 500)),
    (17.3, ending, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=13.0, test='test' in sys.argv, sheet_times=times, hud=hud)
