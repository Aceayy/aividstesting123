"""Ep63: What if the vending machine ate your money?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If the Vending Machine Ate Your Money'
SKIN = ROLES[0][0]
TIP = 10.9

def hall(n):
    rect(-200, -200, 740, 1160, '#cfe9d8', 0, None)
    for i in range(-3, 12): rect(i * 90, -200, i * 90 + 6, 1160, '#bcdcc8', 0, None)
    rect(-200, 800, 740, 1160, '#9aa7c4', 0)

def rot(px, py, cx, cy, a):
    return (cx + (px - cx) * cos(a) - (py - cy) * sin(a), cy + (px - cx) * sin(a) + (py - cy) * cos(a))

def tbox(x0, y0, x1, y1, c, cx, cy, a, l=5):
    poly([rot(x, y, cx, cy, a) for x, y in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]], c, ink, l)

def chips(x, y, s, a=0, cx=0, cy=0):
    tbox(x - 32 * s, y - 40 * s, x + 32 * s, y + 40 * s, gold, cx, cy, a)
    tbox(x - 18 * s, y - 14 * s, x + 18 * s, y + 14 * s, red, cx, cy, a, 3)

def machine(x, y, s, n, a=0, stuck=1.0, wob=0):
    # x,y = bottom center. a = tilt (radians) around bottom-left corner
    cx, cy = x - 150 * s, y
    x += wob
    tbox(x - 150 * s, y - 600 * s, x + 150 * s, y, '#e8453c', cx, cy, a)
    tbox(x - 125 * s, y - 570 * s, x + 60 * s, y - 170 * s, '#bfe8ff', cx, cy, a)
    for r in range(3):
        yy = y - 520 * s + r * 130 * s
        for c in range(3):
            xx = x - 95 * s + c * 60 * s
            if r == 2 and c == 1:
                chips(xx + 20 * s * stuck, yy + 20 * s, .8 * s, a, cx, cy)
            else:
                chips(xx, yy + 20 * s, .7 * s, a, cx, cy)
        tbox(x - 125 * s, yy + 62 * s, x + 60 * s, yy + 68 * s, '#8d8aa8', cx, cy, a, 2)
    tbox(x + 80 * s, y - 540 * s, x + 130 * s, y - 300 * s, '#3a3550', cx, cy, a)
    for i in range(3):
        tbox(x + 90 * s, y - 520 * s + i * 60 * s, x + 120 * s, y - 490 * s + i * 60 * s, gold, cx, cy, a, 3)
    tbox(x - 125 * s, y - 130 * s, x + 60 * s, y - 50 * s, '#3a3550', cx, cy, a)

def hook(n):
    hall(n)
    machine(360, 840, .95, n, wob=6 * sin(n * 20))
    actor(130, 470, .75, n, 'worry', [(160, 60), (150, 200)], gaze=(16, 0))
    chips(340, 570, 1.0)

def glass(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    for r in range(3):
        for c in range(3):
            chips(130 + c * 140, 360 + r * 200 + 10 * sin(n * 3 + r + c), 1.4)
        rect(40, 460 + r * 200, 500, 472 + r * 200, '#8d8aa8', 4)

def dollar(n):
    rect(-200, -200, 740, 1160, '#e8453c', 0, None)
    rect(170, 380, 370, 440, '#3a3550', 10)
    u = ease(clamp((n - 3.5) / 1.2))
    y = lerp(700, 420, u)
    rect(180, y, 360, y + 230, '#7fc97a', 14)
    label(270, y + 115, '$1', 70, paper)
    oval(270, y + 280, 60, 55, SKIN)
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 230, 'PUT IN A DOLLAR', 60 * k + 1, paper)

def button(n):
    rect(-200, -200, 740, 1160, '#3a3550', 0, None)
    press = abs(sin(n * 6)) > .5
    for i in range(3):
        rect(150, 260 + i * 170, 390, 390 + i * 170, gold if not (i == 1 and press) else '#ffe9a0', 20)
        label(270, 325 + i * 170, ['A1', 'B2', 'C3'][i], 60, red)
    oval(460 - (30 if press else 0), 495, 70, 50, SKIN)
    if press: burst(390, 495, .5, paper, 30, 80)
    k = pop((n - 5.0) / .25)
    if k > 0: label(270, 880, 'PRESS THE BUTTON', 58 * k + 1, paper)

def coil(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    u = ease(clamp((n - 6.4) / .8))
    x = lerp(200, 350, u)
    for i in range(6): curve((60 + i * 70, 600), (95 + i * 70, 520), (130 + i * 70, 600), '#8d8aa8', 10)
    rect(40, 600, 500, 620, '#8d8aa8', 4)
    chips(x, 500, 1.6)
    k = pop((n - 6.5) / .25)
    if k > 0: label(270, 880, 'STUCK', 110 * k + 1, red)

def edge(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(-100, 600, 330, 620, '#8d8aa8', 4)
    a = .25 + .12 * sin(n * 8)
    chips(330, 520, 1.8, a, 330, 600)
    line([(330, 600), (330, 900)], '#6c82d6', 4)
    sweat(430, 300, n, 1.2)
    k = pop((n - 8.1) / .25)
    if k > 0: label(270, 230, 'RIGHT AT THE EDGE', 56 * k + 1, red)

def shake(n):
    hall(n)
    w = 20 * sin(n * 30)
    machine(360, 840, .95, n, wob=w)
    actor(150, 470, .75, n, 'angry', [(170 + w, -40), (170 + w, 100)], gaze=(16, 0))
    for i in range(3): line([(530 - i * 14, 300 + i * 40), (530 - i * 14, 380 + i * 40)], ink, 5)
    k = pop((n - 9.5) / .25)
    if k > 0: label(270, 880, 'SHAKE IT', 90 * k + 1, paper)

def tips(n):
    hall(n)
    u = ease(clamp((n - TIP) / 1.0))
    machine(420, 840, .95, n, a=-.45 * u)
    actor(130, 470, .75, n, 'shock', [(-160, -80), (160, -80)], gaze=(16, -10))
    k = pop((n - TIP) / .25)
    if k > 0: label(270, 230, 'IT TIPS', 96 * k + 1, red)

def pinned(n):
    hall(n)
    machine(470, 840, .95, n, a=-.33)
    actor(130, 520, .75, n, 'squint', [(150, -120), (170, -20)], gaze=(10, -10), tilt=-10)
    sweat(80, 360, n, 1)
    k = pop((n - 12.2) / .25)
    if k > 0: label(270, 880, 'CHIPS: STUCK', 70 * k + 1, gold)

def you(n):
    rect(-200, -200, 740, 1160, '#e8453c', 0, None)
    head(220, 480, 1.25, n, 'squint', gaze=(-10, 0))
    rect(360, -100, 640, 1100, '#c9302a', 0)
    oval(370, 560, 50, 60, SKIN)
    k = pop((n - 13.8) / .25)
    if k > 0: label(270, 880, 'YOU: STUCK', 86 * k + 1, paper)

def hud(n):
    hudbadge(115, 62, 'PATIENCE', f'{max(0, 100 - int(n * 6.5))}%', 1, red, 90)
    hudbadge(425, 62, 'MONEY IN', '$0' if n < 4.3 else '$1', 1, gold, 90)
    if n < 3.1:
        title(n, ['WHAT IF THE VENDING', 'MACHINE ATE YOUR MONEY?'], .05, y=178, sizes=[38, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.4, hook, (1.12, 300, 520)),
    (2.5, glass, (1, 270, 480)),
    (3.4, dollar, (1, 270, 480)),
    (4.85, button, (1, 270, 480)),
    (6.3, coil, (1, 270, 480)),
    (7.9, edge, (1, 270, 480)),
    (9.4, shake, (1, 270, 480)),
    (10.9, tips, (1, 270, 480)),
    (12.1, pinned, (1, 270, 480)),
    (13.7, you, (1, 270, 480)),
    (15.0, pinned, (1.1, 300, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.6, 2.3, 3.0, 3.6, 4.3, 5.0, 5.6, 6.3, 7.0, 7.6, 8.3, 9.0, 9.6, 10.2, 10.8, 11.4, 12.2, 13.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=11.2, test='test' in sys.argv, sheet_times=times, hud=hud)
