"""Ep15: What if you tried to sneak a snack at 2 AM?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Snuck a Snack at 2 AM'

def noise(n):
    v = 3 + 2 * abs(sin(n * 3))
    for t, amp in ((5.0, 40), (6.3, 60), (12.0, 110)):
        if n > t: v += amp * max(.35, 1 - (n - t) * .6)
    return min(120, int(v))

def dark(n):
    rect(-200, -200, 740, 1160, '#2a2650', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#262246', 10)
    rect(-200, 820, 740, 1160, '#3a3060', 0, None)

def dad(x, y, s, n, m='smile', munch=True):
    actor(x, y, s, n, m, [(-120, 230), (110, 40 - 40 * abs(sin(n * 9)) if munch else 40)], role=4, gaze=(-10, 0), talk=munch)
    tr(x, y, s)
    curve((-60, 30), (0, 10), (60, 30), ink, 14)
    tr()

def chips(x, y, s, shake=0):
    tr(x + shake, y, s)
    poly([(-60, -90), (60, -90), (70, 90), (-70, 90)], red, ink, 5)
    rect(-64, -100, 64, -80, '#ffd27a', 4, ink, 4)
    txt(0, 0, 'CHIPS', 30, paper, 'impact', ink, 3)
    tr()

def hook(n):
    dark(n)
    x = 270 + 30 * sin(n * 3)
    actor(x, 470, 1.05, n, 'flat', [(-90, 40 + 20 * sin(n * 6)), (90, 40 - 20 * sin(n * 6))], gaze=(14 * sin(n * 2), 0), pj=True, legs=15 * sin(n * 6))
    clockface(440, 300, .8, 2, 0, n)

def stairs(n):
    dark(n)
    for i in range(7): rect(-200 + i * 110, 300 + i * 90, 740, 330 + i * 90, '#6a4a7a', 4)
    u = clamp((n - 2.9) / 2.0)
    x, y = lerp(110, 380, u), lerp(260, 560, u)
    actor(x, y, .6, n, 'worry', [(-100, 30), (100, 30)], gaze=(10, 6), pj=True, legs=20 * sin(n * 6))
    label(270, 830, 'TIPTOE...', 60, paper)

def creak(n, big=False):
    dark(n)
    for i in range(4): rect(-200 + i * 160, 500 + i * 120, 740, 540 + i * 120, '#6a4a7a', 4)
    rect(200, 470, 340, 520, paper, 18)
    line([(200, 520), (340, 520)], ink, 6)
    k = pop((n - (6.3 if big else 5.0)) / .25)
    if k > 0:
        burst(270, 500, n, gold, 40, 160 if big else 110)
        label(270, 320, 'CREAK!!' if big else 'CREAK', (100 if big else 80) * k + 1, red)
    if big: head(270, 800, .7, n, 'squint', gaze=(0, 0))

def creak1(n): creak(n)
def creak2(n): creak(n, True)

def kitchen_dark(n):
    rect(-200, -200, 740, 1160, '#223050', 0, None)
    rect(-200, 760, 740, 1160, '#2a2a40', 0, None)

def fridge(n):
    kitchen_dark(n)
    u = ease((n - 7.6) / .6)
    if u > .05: poly([(330, 140), (330, 820), (-200, 1160), (-200, -200)], mixc('#223050', '#fff9c4', u), None)
    rect(330, 120, 520, 820, '#e6f2ff', 20)
    rect(330, 120, lerp(520, 345, u), 820, '#c8d6f0', 20)
    actor(160, 470, .85, n, 'worry', [(140, 180), (-120, 220)], gaze=(14, 0), pj=True)

def blinding(n):
    rect(-200, -200, 740, 1160, '#fffbe0', 0, None)
    for i in range(16):
        a = i * pi / 8 + n * .5
        poly([(270, 480), (270 + 900 * cos(a), 480 + 900 * sin(a)), (270 + 900 * cos(a + .12), 480 + 900 * sin(a + .12))], '#fff36a', None)
    dot(270, 480, 160, paper)
    actor(270, 520, .95, n, 'squint', [(-60, -10), (60, -10)], gaze=(0, 0), pj=True)
    label(270, 180, 'BRIGHTER THAN THE SUN', 46, red)

def grab(n):
    kitchen_dark(n)
    poly([(540, 0), (540, 960), (0, 960), (0, 0)], '#3a4060', None)
    k = ease((n - 11.0) / .5)
    actor(220, 470, .9, n, 'grin', [(-120, 220), (lerp(200, 140, k), lerp(-40, 120, k))], gaze=(14, 0), pj=True)
    chips(lerp(420, 360, k), lerp(300, 560, k), .9)

def crinkle(n):
    kitchen_dark(n)
    sh = 8 * sin(n * 60)
    chips(270, 520, 1.6, sh)
    for i, (x, y, w_) in enumerate([(130, 230, 'CRINKLE'), (410, 300, 'CRACKLE'), (150, 800, 'CRUNCH')]):
        k = pop((n - 12.1 - i * .5) / .25)
        if k > 0: label(x, y, w_, 54 * k + 1, [gold, red, paper][i])
    burst(270, 520, n, gold, 160, 230)

def turn(n):
    kitchen_dark(n)
    actor(270, 470, 1.1, n, 'shock' if n > 14.8 else 'grin', [(-120, 200), (120, 120)], gaze=(-14, 0), pj=True)
    chips(270 + 120 * 1.1, 470 + 120 * 1.1, .5)

def dad_reveal(n):
    kitchen_dark(n)
    rect(-200, 640, 740, 700, '#8a5a3a', 6)
    dad(300, 400, 1.0, n, 'smile')
    chips(410, 520, .55)
    head(90, 800, .6, n, 'shock', gaze=(14, -10))
    label(300, 150, 'DAD?!', 80, gold)

def munch(n):
    kitchen_dark(n)
    dad(380, 440, .85, n, 'smile')
    chips(470, 540, .45)
    actor(140, 520, .8, n, 'flat', [(-110, 220), (110, 220)], gaze=(14, 0), pj=True)
    for i in range(5):
        k = (n * 2 + i * .2) % 1
        dot(430 + 40 * sin(i * 2), 520 + 120 * k, 6, '#ffd27a')
    txt(270, 200, 'CRUNCH CRUNCH', 50, gold, 'impact', ink, 4)

def hud(n):
    v = noise(n)
    hudbadge(105, 62, 'NOISE', f'{v} dB', 1, red if v > 60 else '#6c5ce7', 92)
    if n < 2.85:
        title(n, ['WHAT IF YOU SNUCK', 'A SNACK AT 2 AM?'], .05, y=178, sizes=[46, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 480)),
    (1.45, hook, (1.3, 330, 420)),
    (2.85, stairs, (1, 270, 480)),
    (4.9, creak1, (1, 270, 480)),
    (6.2, creak2, (1.1, 270, 480)),
    (7.3, fridge, (1, 270, 480)),
    (8.6, blinding, (1, 270, 480)),
    (10.75, grab, (1, 270, 480)),
    (12.0, crinkle, (1, 270, 480)),
    (14.1, turn, (1.05, 270, 480)),
    (15.35, dad_reveal, (1, 270, 480)),
    (16.75, munch, (1.05, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.7, 6.4, 7.1, 7.8, 8.5, 9.2, 9.9, 10.6, 11.3, 12.0, 13.2, 14.4, 15.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.64, test='test' in sys.argv, sheet_times=times, hud=hud)
