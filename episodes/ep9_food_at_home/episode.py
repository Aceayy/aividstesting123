"""Ep9: What if your mom said "we have food at home"?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Mom Said We Have Food at Home'

def hunger(n): return min(100, 60 + int(n * 2.4))

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    for i in range(-3, 12):
        for j in range(0, 14): rect(i * 70 + (j % 2) * 35, j * 70, i * 70 + (j % 2) * 35 + 66, j * 70 + 66, '#d8f6e2', 6, None)
    rect(-200, 820, 740, 1160, '#e0a76b', 0, None)

def car(n):
    rect(-200, -200, 740, 1160, '#7ec8ff', 0, None)
    x = 600 - ((n * 260) % 900)
    rect(x, 260, x + 200, 520, '#ff5a4e', 10); txt(x + 100, 320, 'BURGERS', 30, paper, 'impact')
    dot(x + 100, 420, 50, gold); rect(x + 60, 410, x + 140, 430, '#7a3f2a', 6, None)
    rect(-200, 520, 740, 640, '#8a8aa0', 0, None)
    for i in range(6): rect((i * 120 - n * 400) % 760 - 100, 575, (i * 120 - n * 400) % 760 - 40, 585, paper, 2, None)
    rect(-200, -200, 740, 120, '#3a3a50', 0, None); rect(-200, 640, 740, 1160, '#3a3a50', 0, None)
    rect(-200, -200, 30, 1160, '#3a3a50', 0, None); rect(510, -200, 740, 1160, '#3a3a50', 0, None)

def hook(n):
    car(n)
    actor(270, 560, 1.0, n, 'grin', [(-60, -40 + 20 * sin(12 * n)), (190, -40)], gaze=(14, -10), talk=n > .3)
    rect(-200, 860, 740, 1160, '#4a4a66', 20)
    sweat(370, 640, n, .5)

def mom_says(n):
    rect(-200, -200, 740, 1160, '#3a3a50', 0, None)
    rect(30, 120, 510, 500, '#7ec8ff', 30)
    actor(270, 520, 1.0, n, 'flat', [(-120, 120), (120, 120)], role=5, talk=n < 4.4, gaze=(0, 0))
    oval(270, 760, 150, 150, None, ink, 22)
    box(270, 200, ['We have food', 'at home.'], pop((n - 2.4) / .3), paper, 34)

def fridge_open(n):
    kitchen(n)
    u = ease((n - 4.8) / .6)
    rect(230, 120, 500, 820, paper, 20)
    if u > .1:
        poly([(240, 140), (240, 800), (40, 760), (60, 160)], '#fff9c4', None)
    rect(230, 120, lerp(500, 260, u), 820, '#e6f2ff', 20)
    actor(130, 500, .85, n, 'grin', [(-120, 200), (160, 40)], gaze=(14, 0))

def fridge_in(n, items):
    rect(-200, -200, 740, 1160, '#e6f2ff', 0, None)
    for y in (300, 560): rect(40, y, 500, y + 16, '#b8c8e0', 4, None)
    poly([(270, -200), (100, 1160), (440, 1160)], '#fff9c4', None)
    for i in range(items):
        k = pop((n - [6.5, 7.2, 8.25][i]) / .25)
        x = [160, 300, 420][i]
        tr(x, 250 if i != 2 else 510, k)
        if i == 0: oval(0, 0, 38, 48, paper, ink, 5)
        if i == 1: rect(-40, -70, 40, 50, gold, 10, ink, 5); rect(-44, -90, 44, -66, '#a0a0b0', 6, ink, 4); txt(0, -10, 'MUSTARD', 14, ink, 'impact')
        if i == 2: oval(0, 0, 54, 42, '#fff36a', ink, 5)
        tr()
    lab = ['ONE EGG', 'MUSTARD', 'A LEMON'][items - 1]
    label(270, 720, lab, 64, red)
    if items == 3: head(270, 880, .55, n, 'sad', gaze=(0, -10))

def egg(n): fridge_in(n, 1)
def mustard(n): fridge_in(n, 2)
def lemon(n): fridge_in(n, 3)

def flour(n):
    kitchen(n)
    rect(80, 120, 460, 620, '#c48a5a', 14)
    rect(100, 140, 440, 600, '#8a5a3a', 10, None)
    rect(200, 300, 340, 520, paper, 12); txt(270, 410, 'FLOUR', 34, ink, 'impact')
    k = pop((n - 9.8) / .3)
    for i in range(6):
        a = i * pi / 3 + n
        dot(270 + 120 * k * cos(a), 300 + 60 * k * sin(a), 30 * k + 1, '#f4f1ff')
    actor(270, 760, .7, n, 'shock', [(-120, 40), (120, 40)], gaze=(0, -14))

def assemble(n):
    kitchen(n)
    rect(-200, 640, 740, 1160, '#b0673f', 10)
    rect(150, 560, 390, 620, '#e8b56a', 14, ink, 5)
    u = (n * 3) % 1
    curve((330, 380), (300, 460 + 40 * u), (270, 560), red, 16)
    tr(340, 330, 1); rect(-30, -70, 30, 60, red, 12, ink, 5); rect(-12, -100, 12, -70, paper, 4, ink, 3); tr()
    head(120, 330, .7, n, 'squint', gaze=(14, 10))
    label(270, 760, 'SQUIRT', 54, red)

def reveal(n):
    kitchen(n)
    rect(-200, 640, 740, 1160, '#b0673f', 10)
    oval(270, 600, 200, 46, paper, ink, 6)
    rect(160, 520, 380, 570, '#e8b56a', 14, ink, 5)
    rect(170, 500, 370, 522, red, 8, None)
    rect(160, 450, 380, 505, '#e8b56a', 14, ink, 5)
    for i, (x, y) in enumerate([(130, 400), (420, 420), (270, 360)]): star(x, y, 14 + 6 * sin(10 * n + i))
    label(270, 230, '"BURGER"', 80, gold)
    head(270, 790, .6, n, 'grin', gaze=(0, -10))

def mom_fries(n):
    kitchen(n)
    rect(380, 100, 560, 820, '#a0623e', 8)
    u = ease((n - 14.6) / .9)
    x = lerp(560, 380, u)
    munch = abs(sin(n * 9))
    actor(x, 470, .9, n, 'smile', [(-140, 160), (110, 140 - 30 * munch)], role=5, talk=True, gaze=(-12, 0))
    tr(x + 110 * .9, 470 + 100 * .9, 1)
    poly([(-40, -20), (40, -20), (30, 60), (-30, 60)], red, ink, 5)
    for i in range(5): rect(-30 + i * 14, -60 - (i % 2) * 14, -22 + i * 14, -15, gold, 3, ink, 2)
    tr()
    head(110, 770, .65, n, 'flat', gaze=(14, -10))

def stare(n):
    kitchen(n)
    actor(390, 470, .85, n, 'smile', [(-140, 160), (130, 140 - 30 * abs(sin(n * 9)))], role=5, talk=True, gaze=(-12, 0))
    tr(390 + 130 * .85, 470 + 100 * .85, 1); poly([(-40, -20), (40, -20), (30, 60), (-30, 60)], red, ink, 5)
    for i in range(5): rect(-30 + i * 14, -60 - (i % 2) * 14, -22 + i * 14, -15, gold, 3, ink, 2)
    tr()
    actor(130, 560, .8, n, 'flat', [(-110, 200), (130, 120)], gaze=(14, -6))
    tr(130 + 130 * .8, 560 + 120 * .8, 1); rect(-40, -15, 40, 15, '#e8b56a', 8, ink, 4); rect(-36, -4, 36, 4, red, 2, None); tr()

def hud(n):
    h = hunger(n)
    hudbadge(105, 62, 'HUNGER', f'{h}%', 1, red if h > 85 else '#e08a2e', 88)
    if n < 2.12:
        title(n, ['WHAT IF MOM SAID', '"WE HAVE FOOD AT HOME"?'], .05, y=178, sizes=[46, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.1, 270, 520)),
    (2.12, mom_says, (1, 270, 480)),
    (4.52, fridge_open, (1, 270, 480)),
    (6.48, egg, (1, 270, 480)),
    (7.17, mustard, (1, 270, 480)),
    (8.21, lemon, (1, 270, 480)),
    (9.34, flour, (1, 270, 480)),
    (11.44, assemble, (1, 270, 480)),
    (13.0, reveal, (1, 270, 480)),
    (14.56, mom_fries, (1, 270, 480)),
    (16.1, stare, (1.1, 270, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.9, 2.8, 3.6, 4.4, 5.2, 5.9, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=14.56, test='test' in sys.argv, sheet_times=times, hud=hud)
