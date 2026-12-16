"""Ep31: What if you tried to carry all the groceries in one trip?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Carried All the Groceries in One Trip'

def grip(n): return max(1, 100 - int(n * 6.5)) if n < 14.0 else 0

def bag(x, y, s=1, c='#d9a866', k=0):
    tr(x, y, s)
    line([(-25, -70), (0, -100), (25, -70)], ink, 6)
    rect(-45, -70, 45, 50, c, 8)
    oval([-20, 15, 0][k % 3] , -78, 16, 14, [grass, red, gold][k % 3], ink, 3)
    tr()

def jug(x, y, s=1):
    tr(x, y, s)
    rect(-35, -40, 35, 60, paper, 12); rect(-12, -60, 12, -38, '#3f7fff', 4)
    txt(0, 15, 'MILK', 20, '#3f7fff', 'impact')
    tr()

def driveway(n):
    rect(-200, -200, 740, 1160, '#9fd8ff', 0, None)
    rect(-200, 620, 740, 1160, '#b8b8c4', 0, None)
    for i in range(5): oval(80 + i * 120, 120 + 10 * sin(n + i), 40, 18, paper, None)

def car(x, y):
    rect(x - 200, y - 120, x + 200, y + 60, red, 30)
    rect(x - 160, y - 200, x + 120, y - 110, '#bfe6ff', 20)
    oval(x - 120, y + 70, 45, 45, ink); oval(x + 120, y + 70, 45, 45, ink)

def loaded(x, y, s, n, face='worry', jugmouth=False, shake=0, cols=None):
    sh = shake * sin(n * 40)
    hands = [(-150, 210), (150, 210)]
    actor(x + sh, y, s, n, face, hands, gaze=(0, 0))
    for d in (-1, 1):
        for i in range(2):
            bag(x + sh + d * (150 + i * 30) * s, y + (270 + i * 40) * s, s * 1.1, cols or '#d9a866', i + (d > 0))
    if jugmouth: jug(x + sh, y + 140 * s, s * 1.0)

def hook(n):
    driveway(n)
    car(270, 640)
    loaded(270, 420, .8, n, 'worry', shake=4)
    for i in range(int(n * 3) % 5): bag(80 + i * 90, 880, .7, '#d9a866', i)

def stack(n):
    driveway(n)
    rect(-200, 300, 740, 560, '#ffcf9a', 0)
    for i in range(min(7, int((n - 1.6) * 5) + 1)):
        bag(80 + i * 64, 470 + 10 * sin(n * 8 + i), .9, '#d9a866', i)
    label(270, 720, 'ONE TRIP ONLY', 70, red)

def two_each(n):
    driveway(n)
    loaded(270, 400, .9, n, 'squint', shake=3)
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 200, '2 + 2 BAGS', 70 * k + 1, gold)

def teeth(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    sh = 5 * sin(n * 40)
    head(270 + sh, 420, 1.3, n, 'squint', gaze=(0, 0))
    line([(270 + sh, 510), (270 + sh, 560)], ink, 6)
    jug(270 + sh, 620, 1.6)
    k = pop((n - 5.0) / .25)
    if k > 0: label(270, 860, '+ MILK JUG', 70 * k + 1, '#9fd0ff')

def fingers(n):
    rect(-200, -200, 740, 1160, '#e9d9ff', 0, None)
    u = clamp((n - 6.8) / 1.2)
    c = mixc('#ffc49c', '#8a4ad0', u)
    tr(270, 520, 1.8 + .04 * sin(n * 30))
    oval(0, 90, 95, 75, c, ink, 6)
    rect(-30, 120, 30, 260, c, 10)
    for i in range(4): rect(-80 + i * 40, -60, -44 + i * 40, 60, c, 16)
    oval(-105, 60, 26, 50, c, ink, 5)
    line([(-140, -10), (140, -10)], ink, 16); line([(-140, -10), (140, -10)], '#f4f1ff', 8)
    for i in range(4): rect(-80 + i * 40, -60, -44 + i * 40, -16, c, 16)
    tr()
    label(270, 180, 'FINGERS', 60, paper)
    if u > .5: label(270, 290, 'PURPLE', 90 * pop((n - 7.5) / .25) + 1, '#b37aff')

def numb(n):
    driveway(n)
    loaded(270, 400, .9, n, 'worry', jugmouth=True, shake=6)
    for d in (-1, 1): txt(270 + d * 160, 330, '?', 70, '#b37aff', 'impact', ink)
    label(270, 200, "CAN'T FEEL HANDS", 58, red)

def trips(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    rect(110, 300, 430, 560, paper, 20)
    txt(270, 430, '2 TRIPS?', 70, ink, 'impact')
    if n > 11.4:
        for d in (-1, 1): line([(120, 430 + d * 120), (420, 430 - d * 120)], '#ff4a4aaa', 12)
    head(270, 760, .7, n, 'squint', gaze=(0, -14))

def never(n):
    rect(-200, -200, 740, 1160, '#ff8a8a', 0, None)
    for i in range(12):
        a = i * pi / 6 + n
        line([(270, 480), (270 + 600 * cos(a), 480 + 600 * sin(a))], '#ff9f9f', 40)
    head(270 + 4 * sin(n * 40), 480, 1.3, n, 'angry', gaze=(0, 0))
    label(270, 830, 'NEVER.', 110 * pop((n - 11.8) / .25) + 1, gold)

def door(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    rect(330, 150, 520, 800, '#7a3f2a', 8); dot(360, 480, 12, gold)
    rect(-200, 800, 740, 1160, '#b8b8c4', 0, None)
    x = lerp(120, 200, clamp((n - 12.6) / 1.2))
    loaded(x, 360, .8, n, 'grin', jugmouth=True, shake=3)
    label(390, 110, 'THE DOOR!', 56, grass)

def keys(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    rect(90, 200, 450, 720, '#48446a', 30)
    rect(150, 260, 390, 520, '#3a3658', 20, ink)
    k = pop((n - 14.7) / .3)
    if k > 0:
        tr(270, 400, 1.4 * k)
        oval(-40, 0, 40, 40, gold, ink, 6); oval(-40, 0, 16, 16, '#3a3658', ink, 4)
        rect(0, -10, 110, 10, gold, 4); rect(70, 10, 85, 34, gold, 2); rect(95, 10, 108, 28, gold, 2)
        tr()
        for i in range(6): star(130 + i * 56, 230 + 30 * sin(n * 6 + i), 12)
    label(270, 830, 'KEYS: IN POCKET', 64, red)

def stare(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    rect(330, 150, 520, 800, '#7a3f2a', 8); dot(360, 480, 12, gold)
    rect(-200, 800, 740, 1160, '#b8b8c4', 0, None)
    loaded(200, 380, .8, n, 'flat', jugmouth=True, shake=5)
    for i in range(3): curve((330 + i * 22, 300), (345 + i * 22, 340), (330 + i * 22, 380), ink, 5)
    label(270, 900, 'LOCKED OUT', 70, red)

def hud(n):
    hudbadge(105, 62, 'GRIP', f'{grip(n)}%', 1, red if grip(n) < 50 else grass, 80)
    if n < 3.4:
        title(n, ['WHAT IF YOU CARRIED', 'ALL GROCERIES IN 1 TRIP?'], .05, y=178, sizes=[42, 36], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.6, stack, (1, 270, 480)),
    (3.4, two_each, (1, 270, 480)),
    (4.8, teeth, (1, 270, 480)),
    (6.5, fingers, (1, 270, 480)),
    (8.3, numb, (1, 270, 480)),
    (10.1, trips, (1, 270, 480)),
    (11.7, never, (1, 270, 480)),
    (12.65, door, (1, 270, 480)),
    (13.95, keys, (1, 270, 480)),
    (15.6, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.9, 2.8, 3.7, 4.4, 5.3, 6.0, 7.0, 7.9, 8.8, 9.7, 10.5, 11.3, 12.0, 12.9, 14.2, 15.0, 15.8, 16.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=14.8, test='test' in sys.argv, sheet_times=times, hud=hud)
