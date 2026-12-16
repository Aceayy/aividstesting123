"""Ep22: What if your mom said "I'll just be five minutes" at the store?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Mom Said Ill Just Be Five Minutes'

def mins(n):
    if n < 6.85: return int(n * .8)
    if n < 8.75: return int(lerp(5, 45, (n - 6.85) / 1.9))
    return min(97, 45 + int((n - 8.75) * 12))

def store(n):
    rect(-200, -200, 740, 1160, '#e6f2ff', 0, None)
    for r in range(3):
        y = 160 + r * 170
        rect(-200, y + 120, 740, y + 140, '#a0a0b0', 4)
        for i in range(10):
            c = [red, gold, grass, '#4f8cff', pink, lilac][(i + r) % 6]
            rect(-180 + i * 75, y + 50, -130 + i * 75, y + 120, c, 6, ink, 3)
    rect(-200, 700, 740, 1160, '#d6d0e0', 0, None)

def cart(x, y, s, items=0):
    tr(x, y, s)
    poly([(-110, -60), (110, -60), (90, 40), (-90, 40)], '#c8d6f0', ink, 6)
    for i in range(4): line([(-80 + i * 55, -55), (-70 + i * 50, 35)], ink, 3)
    line([(110, -60), (150, -110)], ink, 8)
    for d in (-1, 1): oval(d * 70, 70, 18, 18, ink)
    for i in range(items):
        c = [red, gold, grass, '#4f8cff', pink, lilac, '#ff9a5a'][i % 7]
        rect(-90 + (i % 5) * 38, -90 - (i // 5) * 40, -60 + (i % 5) * 38, -55 - (i // 5) * 40, c, 6, ink, 3)
    tr()

def mom(x, y, s, n, m='smile', talk=False, hands=None, gaze=(0, 0)):
    actor(x, y, s, n, m, hands or [(-130, 230), (130, 230)], role=5, talk=talk, gaze=gaze)

def hook(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    rect(-200, 160, 740, 700, '#ff9a5a', 8); rect(60, 270, 480, 340, paper, 12); txt(270, 305, 'SUPERMARKET', 50, red, 'impact')
    rect(140, 400, 400, 700, '#bfe9ff', 6)
    rect(-200, 700, 740, 1160, '#c9c4d6', 0, None)
    mom(270, 560, .9, n, 'smile', talk=1.3 < n < 2.6, hands=[(-130, 230), (140, -20 + 15 * sin(n * 8))])
    bubble(270, 400, "Just 5 minutes!", pop((n - 1.36) / .25), False, 32, 160)

def wait_car(n):
    rect(-200, -200, 740, 1160, '#3a3a50', 0, None)
    rect(30, 120, 510, 520, '#7ec8ff', 30)
    rect(80, 200, 460, 420, '#ff9a5a', 10); txt(270, 260, 'STORE', 50, paper, 'impact', ink, 3)
    actor(270, 560, 1.0, n, 'flat', [(-120, 120), (120, 120)], gaze=(0, -8))
    rect(-200, 800, 740, 1160, '#4a4a66', 20)
    label(270, 880, 'WAITING...', 56, paper)

def grab_cart(n):
    store(n)
    x = lerp(220, 340, clamp((n - 3.75) / 1.8))
    s = sin(n * 8)
    mom(x - 140, 460, .85, n, 'smile', hands=[(-120, 230), (150, 150)], gaze=(12, 0))
    cart(x + 60, 640, .9)
    label(270, 200, 'GRABS A CART', 60, gold)

def friend(n):
    store(n)
    mom(150, 470, .85, n, 'shock' if n < 6.3 else 'grin', hands=[(-120, 230), (140, -60)], gaze=(14, 0))
    actor(410, 470, .85, n, 'grin', [(-140, -60 + 20 * sin(n * 10)), (120, 230)], role=3, gaze=(-14, 0), talk=True)
    k = pop((n - 6.0) / .25)
    if k > 0: label(270, 220, 'HEYYY!', 80 * k + 1, red)

def talking(n):
    store(n)
    mom(150, 470, .85, n, 'grin', talk=True, hands=[(-120, 230), (140, 60 + 30 * sin(n * 6))], gaze=(14, 0))
    actor(410, 470, .85, n, 'grin', [(-140, 60 + 30 * sin(n * 7)), (120, 230)], role=3, gaze=(-14, 0), talk=True)
    for i in range(3):
        k = (n * 1.2 + i * .33) % 1
        txt(170 + i * 100, 320 - 80 * k, 'blah', 30, ink, 'comicbd')
    clockface(270, 200, 1.0, 10, int((n - 6.85) * 120) % 60, n)
    label(270, 820, '40 MINUTES', 66, red)

def filling(n):
    store(n)
    items = min(11, int((n - 8.75) * 8))
    cart(220, 620, 1.3, items)
    mom(470, 470, .7, n, 'grin', hands=[(-140, 100), (120, 230)], gaze=(-14, 6))

def list_(n):
    store(n)
    cart(150, 700, 1.0, 11)
    rect(250, 220, 500, 620, paper, 10)
    txt(375, 260, 'LIST', 36, ink, 'impact')
    txt(375, 330, '- MILK', 32, ink, 'comicbd')
    k = pop((n - 9.9) / .3)
    if k > 0: label(375, 470, '+11 EXTRA', 52 * k + 1, red)
    head(110, 420, .55, n, 'worry', gaze=(14, 10), role=5)

def home(n):
    rect(-200, -200, 740, 1160, '#ffe0b0', 0, None)
    rect(-200, 700, 740, 1160, '#c48a5a', 0, None)
    for i in range(4): rect(40 + i * 120, 560, 140 + i * 120, 720, '#e8c89a', 10); dot(90 + i * 120, 560, 30, [red, gold, grass, pink][i])
    mom(270, 440, .85, n, 'smile', hands=[(-120, 230), (140, 0)], gaze=(10, -10))
    rect(360, 300, 460, 420, paper, 6); txt(410, 330, 'LIST', 22, ink, 'impact'); txt(410, 370, 'MILK', 22, ink, 'comicbd')
    label(270, 180, 'BACK HOME', 64, gold)

def forgot(n):
    rect(-200, -200, 740, 1160, '#ffe0b0', 0, None)
    rect(-200, 700, 740, 1160, '#c48a5a', 0, None)
    mom(150, 480, .85, n, 'shock', hands=[(-120, 230), (140, 60)], gaze=(14, 0))
    actor(410, 520, .75, n, 'flat', [(-110, 230), (110, 230)], gaze=(-14, 0))
    rect(300, 760, 520, 940, paper, 10)
    txt(410, 800, 'LIST', 30, ink, 'impact'); txt(410, 860, 'MILK', 40, ink, 'comicbd')
    oval(410, 860, 80, 40, None, red, 6)
    label(270, 200, 'NO MILK.', 80, red)

def hud(n):
    hudbadge(105, 62, '"5 MINUTES"', f'{mins(n)} MIN', 1, red if mins(n) > 5 else '#e08a2e', 92)
    if n < 2.2:
        title(n, ['WHAT IF MOM SAID', '"JUST 5 MINUTES"?'], .05, y=178, sizes=[46, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 480)),
    (2.2, wait_car, (1, 270, 480)),
    (3.75, grab_cart, (1, 270, 480)),
    (5.55, friend, (1, 270, 480)),
    (6.85, talking, (1, 270, 480)),
    (8.75, filling, (1, 270, 480)),
    (9.9, list_, (1, 270, 480)),
    (11.4, home, (1, 270, 480)),
    (12.75, forgot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, .8, 1.5, 2.2, 2.9, 3.6, 4.3, 5.0, 5.7, 6.4, 7.1, 7.8, 8.5, 9.2, 9.9, 10.6, 11.3, 12.0, 12.4, 12.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=11.68, test='test' in sys.argv, sheet_times=times, hud=hud)
