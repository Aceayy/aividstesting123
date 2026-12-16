"""Ep162: What if you poured a giant bowl of cereal and there was no milk?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Poured a Giant Bowl of Cereal and There Was No Milk'
DROP = 10.58
CC = ['#ffb347', '#ff6a6a', '#ffe36a', '#8adf6a', '#6ab0ff', '#d07aff']

def bowlpct(n): return int(min(100, 10 + n * 15))
def milk(n):
    if n < 8.02: return '??'
    if n < DROP: return '1%'
    return '0%'

def kitchen(n):
    rect(-200, -200, 740, 1160, '#d9f0e6', 0, None)
    for i in range(-2, 10): rect(i * 80, -200, i * 80 + 76, 300, '#e6f6ee', 0, '#c6e0d4', 3)
    rect(-200, 660, 740, 1160, '#c98a5a', 0, None)
    rect(-200, 640, 740, 680, '#e6d0b0', 0, ink, 4)

def bowl(x, y, s, fill, n=0, dry=False):
    tr(x, y, s)
    if fill > 0:
        for i in range(int(18 * fill)):
            a = i * 2.4
            r = (i % 6) * 18
            oval(cos(a) * r * 1.4, -10 - fill * 60 + sin(a) * 12 - (i // 6) * 18 * fill, 14, 12, CC[i % 6], ink, 3)
    D_ = None
    poly([(-130, -20), (130, -20), (90, 80), (-90, 80)], paper)
    rect(-130, -26, 130, -14, '#6ab0ff', 6, ink, 4)
    tr()

def box(x, y, s=1, tilt=False):
    tr(x, y, s)
    if tilt: poly([(-60, -90), (70, -130), (110, 30), (-20, 70)], red)
    else: rect(-60, -110, 60, 70, red, 6)
    txt(10 if tilt else 0, -20, 'O\'S', 34, gold, 'impact', ink)
    tr()

def carton(x, y, s=1, rot=0):
    tr(x, y, s)
    if rot:
        rect(-36, -40, 36, 70, paper, 4); poly([(-36, 70), (0, 105), (36, 70)], '#5aa0ff')
        rect(-36, 0, 36, 30, '#5aa0ff', 0, None); txt(0, 15, 'MILK', 16, paper, 'impact')
    else:
        rect(-36, -40, 36, 70, paper, 4); poly([(-36, -40), (0, -75), (36, -40)], '#5aa0ff')
        rect(-36, 0, 36, 30, '#5aa0ff', 0, None); txt(0, 15, 'MILK', 16, paper, 'impact')
    tr()

def hook(n):
    kitchen(n)
    actor(140, 470, .7, n, 'grin', [(160, 40), (-130, 240)])
    box(330, 380 + 6 * sin(n * 10), 1.1, True)
    for i in range(6):
        u = (n * 2 + i / 6) % 1
        oval(350 + 10 * sin(i * 3), 450 + 160 * u, 10, 9, CC[i], ink, 2)
    bowl(360, 640, .9, bowlpct(n) / 100)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'CEREAL', 150 * k + 1, gold)

def fill(n, start=None, word=None):
    kitchen(n)
    for i in range(8):
        u = (n * 1.6 + i / 8) % 1
        oval(270 + 30 * sin(i * 3), 200 + 300 * u, 14, 12, CC[i % 6], ink, 3)
    bowl(270, 620, 1.7, bowlpct(n) / 100)
    if word:
        k = pop((n - start) / .25)
        if k > 0: label(270, 880, word, 120 * k + 1, gold)

def fill1(n): fill(n)
def fill2(n): fill(n, 4.4, 'TO THE TOP')

def fridge(n):
    rect(-200, -200, 740, 1160, '#d9f0e6', 0, None)
    u = ease((n - 6.75) / .5)
    rect(90, 150, 450, 820, '#f0f4f8', 16)
    rect(100, 160, 440, 810, '#fff8d0', 10, None)
    for y in (330, 500, 670): line([(100, y), (440, y)], '#c0c8d0', 6)
    carton(200, 440, 1.2)
    rect(lerp(90, 450, 0), 150, lerp(450, 470, u), 820, '#e0e6ee', 16) if u < .98 else None
    actor(470, 560, .5, n, 'grin', [(-130, 240), (-150, 60)])
    k = pop((n - 6.8) / .25)
    if k > 0: label(270, 880, 'FRIDGE', 150 * k + 1, sea)

def light(n):
    kitchen(n)
    u = ease((n - 8.05) / .4)
    actor(270, 450, .9, n, 'shock', [(-150, 240), (150, -60 - 40 * u)])
    carton(270 + 150 * .9, 450 - (60 + 40 * u) * .9 - 60, 1.0)
    k = pop((n - 8.05) / .25)
    if k > 0: label(270, 880, 'LIGHT', 150 * k + 1, red)

def shake(n):
    kitchen(n)
    j = 30 * sin(n * 40)
    carton(270 + j, 330, 1.8, 1)
    bowl(270, 640, 1.4, 1)
    k = pop((n - 9.6) / .25)
    if k > 0: label(270, 880, 'SHAKE', 150 * k + 1, red)

def drop(n):
    rect(-200, -200, 740, 1160, '#ffe36a', 0, None)
    carton(270, 230, 1.6, 1)
    u = clamp((n - DROP) / .8)
    y = lerp(420, 560, u * u)
    poly([(270, y - 40), (296, y + 10), (244, y + 10)], paper, ink, 4); oval(270, y + 12, 27, 25, paper, ink, 4)
    bowl(270, 720, 1.5, 1)
    k = pop((n - DROP) / .25)
    if k > 0: label(270, 880, 'ONE DROP', 130 * k + 1, red)

def look(n):
    kitchen(n)
    actor(170, 460, .85, n, 'flat', [(-130, 240), (130, 240)], gaze=(14, 0))
    k = pop((n - 11.9) / .25)
    if k > 0: label(270, 880, 'WAIT...', 150 * k + 1, red)

def brother(n):
    kitchen(n)
    t = 8 * sin(n * 6)
    actor(270, 440, .85, n, 'squint', [(-130, 240), (40, 40)], role=4, tilt=-8)
    rect(270 + 55 * .85 - 26, 440 + 40 + t, 270 + 55 * .85 + 26, 440 + 130 + t, '#e6f6ff', 6, ink, 4)
    rect(270 + 55 * .85 - 20, 440 + 100 + t, 270 + 55 * .85 + 20, 440 + 124 + t, paper, 4, None)
    oval(270, 440 + 40 * .85, 40 * .85, 10 * .85, paper, ink, 3)
    k = pop((n - 13.7) / .25)
    if k > 0: label(270, 880, 'GULP', 150 * k + 1, sea)

def endshot(n):
    kitchen(n)
    actor(270, 420, .9, n, 'flat', [(-150, 200), (150, 200)])
    bowl(270, 640, 1.2, 1)
    if int(n * 4) % 2: txt(420, 330, 'CRUNCH', 36, paper, 'impact', ink)
    label(270, 880, 'DRY', 150, red)

def hud(n):
    hudbadge(115, 62, 'BOWL', '%d%%' % bowlpct(n), 1, gold, 90)
    hudbadge(425, 62, 'MILK', milk(n), 1, '#5aa0ff', 90)
    if n < 3.95:
        title(n, ['WHAT IF YOU POURED', 'A GIANT BOWL OF CEREAL', 'AND THERE WAS NO MILK?'], .05, y=178, sizes=[34, 30, 30], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.9, fill1, (1, 270, 480)),
    (4.25, fill2, (1, 270, 480)),
    (5.6, fill2, (1, 270, 480)),
    (6.65, fridge, (1, 270, 480)),
    (7.95, light, (1, 270, 480)),
    (9.45, shake, (1, 270, 480)),
    (10.45, drop, (1, 270, 480)),
    (11.75, look, (1, 270, 480)),
    (13.55, brother, (1, 270, 480)),
    (15.0, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.9, 2.8, 3.6, 4.4, 5.2, 6.0, 6.6, 7.2, 7.8, 8.4, 9.2, 9.8, 10.4, 11.0, 11.6, 12.4, 13.0, 13.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=DROP, test='test' in sys.argv, sheet_times=times, hud=hud)
