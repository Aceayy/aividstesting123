"""Ep33: What if your charger was just out of reach from your bed?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Charger Was Just Out of Reach'
SKIN = ROLES[0][0]
SHIRT = ROLES[0][2]

def gap(n):
    if n < 5.2: return 5.0 - 3.0 * clamp(n / 5.2)
    if n < 7.9: return 2.0
    if n < 13.9: return 2.0 - 1.9 * clamp((n - 7.9) / 6)
    return 0.0

def plug(x, y, s=1):
    tr(x, y, s)
    rect(-18, -14, 18, 14, paper, 4)
    for d in (-1, 1): rect(d * 8 - 3, -28, d * 8 + 3, -14, '#a0a0b0', 1, None)
    tr()
    curve((x, y + 14 * s), (x + 40, y + 120), (x + 90, y + 160), ink, 6)

def bed(n, face='squint', reach=0, leg=0, plug_xy=(470, 600)):
    bedroom(n)
    rect(-40, 520, 340, 880, '#af633c', 14)
    rect(-30, 540, 330, 640, paper, 10)
    oval(70, 560, 70, 34, '#e6e2f2', ink, 5)
    # arm
    sx, sy = 170, 600
    hx, hy = sx + 60 + reach, 600
    line([(sx, sy), (hx, hy)], ink, 40); line([(sx, sy), (hx, hy)], SHIRT, 30)
    oval(hx + 12, hy, 22, 18, SKIN, ink, 4)
    for i in range(3): rect(hx + 26, hy - 14 + i * 10, hx + 46, hy - 6 + i * 10, SKIN, 4, ink, 2)
    rect(100, 600, 340, 720, '#7ec8ff', 16)
    if leg:
        lx, ly = 320 + leg, 700
        line([(300, 680), (lx, ly)], ink, 44); line([(300, 680), (lx, ly)], '#48446a', 34)
        oval(lx + 18, ly, 28, 20, SKIN, ink, 4)
    head(90, 540, .5, n, face, gaze=(14, 0))
    rect(410, 640, 560, 880, '#8a4a2a', 10)
    plug(*plug_xy)

def hook(n):
    bed(n, 'worry', 80 + 40 * clamp(n / 1.6) + 6 * sin(n * 20))
    label(380, 450, 'SO CLOSE', 50, red)

def close(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    hx = 160 + 15 * sin(n * 18)
    line([(-100, 520), (hx, 520)], ink, 80); line([(-100, 520), (hx, 520)], SHIRT, 64)
    oval(hx + 30, 520, 50, 40, SKIN, ink, 5)
    for i in range(3): rect(hx + 60, 490 + i * 22, hx + 120, 506 + i * 22, SKIN, 6, ink, 3)
    plug(410, 520, 2.4)
    line([(hx + 130, 620), (350, 620)], red, 6)
    label(270, 720, 'JUST OUT OF REACH', 54, gold)

def stretch(n):
    bed(n, 'angry', 150 + 6 * sin(n * 30))
    for i in range(3): line([(320, 540 - i * 20), (360, 540 - i * 20)], ink, 4)
    label(270, 380, 'STRETCH...', 70, paper)

def ruler(n):
    rect(-200, -200, 740, 1160, '#e9d9ff', 0, None)
    hx = 90
    line([(-100, 480), (hx, 480)], ink, 80); line([(-100, 480), (hx, 480)], SHIRT, 64)
    oval(hx + 30, 480, 50, 40, SKIN, ink, 5)
    for i in range(3): rect(hx + 60, 450 + i * 22, hx + 120, 466 + i * 22, SKIN, 6, ink, 3)
    plug(440, 480, 2.4)
    rect(210, 600, 400, 660, gold, 6)
    for i in range(9): line([(220 + i * 22, 600), (220 + i * 22, 620 + (10 if i % 4 == 0 else 0))], ink, 3)
    k = pop((n - 5.0) / .25)
    if k > 0: label(270, 780, '2 INCHES SHORT', 64 * k + 1, red)

def no_option(n):
    rect(-200, -200, 740, 1160, '#c9d6f0', 0, None)
    oval(270, 600, 240, 110, '#e6e2f2', ink, 6)
    head(270, 480, 1.2, n, 'flat', gaze=(0, 0))
    k = pop((n - 6.8) / .25)
    label(270, 180, 'GET UP?', 70, paper)
    if k > 0: label(270, 820, 'NOT AN OPTION', 70 * k + 1, red)

def leg(n):
    u = clamp((n - 7.9) / 1.2)
    bed(n, 'squint', 150, leg=lerp(0, 90, u) + 5 * sin(n * 25), plug_xy=(470, 690))
    label(270, 400, 'PLAN B: LEG', 64, gold)

def toes(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    line([(-100, 560), (150, 520)], ink, 100); line([(-100, 560), (150, 520)], '#48446a', 84)
    w = 10 * sin(n * 14)
    oval(230, 520, 100, 60, SKIN, ink, 6)
    for i in range(5):
        tx = 310 + 8 * i + (w if i % 2 else -w)
        oval(tx, 470 + i * 24, 26, 14, SKIN, ink, 4)
    plug(420, 520, 1.6)
    label(270, 230, 'TOES = FINGERS', 64, gold)

def gymnast(n):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    a = 12 * sin(n * 3)
    actor(270, 400, .8, n, 'grin', [(-260, -40), (220, -200)], gaze=(0, 0), legs=70, tilt=a)
    for i, x in enumerate((120, 270, 420)):
        k = pop((n - 11.8 - i * .2) / .25)
        if k > 0:
            rect(x - 50, 760, x + 50, 860, paper, 8)
            txt(x, 810, '10', 60 * k + 1, ink, 'impact')
    label(270, 150, 'GYMNAST MODE', 64, '#ff8ad0')

def grab(n):
    u = clamp((n - 13.3) / .6)
    bed(n, 'grin' if u >= 1 else 'angry', lerp(150, 200, u), plug_xy=(lerp(470, 445, u), 600))
    if n > 13.9:
        burst(450, 600, (n - 13.9) * 1.5, gold, 60, 160)
        label(270, 420, 'GOT IT!', 90 * pop((n - 13.9) / .25) + 1, grass)

def full(n):
    rect(-200, -200, 740, 1160, '#3a3a50', 0, None)
    rect(60, 70, 480, 940, ink, 40)
    rect(76, 100, 464, 910, '#c9f0d6', 26, None)
    batt(270, 420, 4, 100)
    k = pop((n - 16.1) / .25)
    txt(270, 600, '100%', 110, grass, 'impact', ink, 6)
    if k > 0: label(270, 780, 'ALREADY FULL', 64 * k + 1, red)

def stare(n):
    bedroom(n)
    rect(-40, 600, 580, 960, '#af633c', 14)
    rect(-30, 620, 570, 700, paper, 10)
    actor(270, 400, .85, n, 'flat', [(-120, 220), (130, 120)], gaze=(0, 0))
    plug(270 + 130 * .85, 400 + 120 * .85 - 30, 1.2)
    for i in range(3): curve((390 + i * 22, 300), (405 + i * 22, 340), (390 + i * 22, 380), ink, 5)
    label(270, 880, 'WORTH IT', 80, gold)

def hud(n):
    g = gap(n)
    hudbadge(105, 62, 'GAP', f'{g:.1f} IN', 1, grass if g == 0 else red, 80)
    if n < 3.3:
        title(n, ['WHAT IF YOUR CHARGER', 'WAS JUST OUT OF REACH?'], .05, y=178, sizes=[42, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.15, 270, 420)),
    (1.6, close, (1, 270, 480)),
    (3.3, stretch, (1.15, 270, 420)),
    (4.6, ruler, (1, 270, 480)),
    (6.0, no_option, (1, 270, 480)),
    (7.9, leg, (1.15, 270, 420)),
    (9.2, toes, (1, 270, 480)),
    (11.0, gymnast, (1, 270, 480)),
    (13.2, grab, (1.15, 270, 420)),
    (14.7, full, (1, 270, 480)),
    (16.3, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.2, 4.0, 4.6, 5.4, 6.2, 7.0, 7.8, 8.8, 9.6, 10.4, 11.2, 12.0, 12.8, 13.6, 14.4, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=16.1, test='test' in sys.argv, sheet_times=times, hud=hud)
