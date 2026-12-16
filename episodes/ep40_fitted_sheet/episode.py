"""Ep40: What if your mom asked you to fold a fitted sheet?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Had to Fold a Fitted Sheet'
MOM = 5
SHEET = '#9fc4ff'

def folded(n):
    if n < 4.4: return int(n * 5)
    if n < 10.4: return max(0, int(22 - (n - 4.4) * 4))
    if n < 13.2: return 0
    return min(100, int((n - 13.2) * 60))

def corners(n):
    if n < 5.6: return 2
    if n < 6.4: return 4
    return 6

def blob(x, y, r, n, k=6, wob=.18, pockets=0):
    pts = []
    for i in range(36):
        a = i / 36 * 2 * pi
        rr = r * (1 + wob * sin(a * 3 + n * 5) + .08 * sin(a * 5 - n * 7))
        pts.append((x + rr * cos(a), y + rr * .8 * sin(a)))
    poly(pts, SHEET, ink, 6)
    for i in range(4):
        a = i * 1.4 + n
        curve((x + r * .5 * cos(a) - 40, y + r * .4 * sin(a)), (x + r * .5 * cos(a), y + r * .4 * sin(a) + 30), (x + r * .5 * cos(a) + 40, y + r * .4 * sin(a)), '#7aa4e8', 5)
    for i in range(pockets):
        a = i / max(1, pockets) * 2 * pi + .3
        px, py = x + r * .95 * cos(a), y + r * .76 * sin(a)
        oval(px, py, 26, 20, '#c9dcff', ink, 4)
        curve((px - 18, py), (px, py + 14), (px + 18, py), ink, 3)

def room(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#ffd89a', 10)
    rect(-200, 820, 740, 1160, '#c48a5a', 0)

def hook(n):
    room(n)
    blob(270, 420, 190, n, wob=.25, pockets=2)
    actor(270, 560, .7, n, 'worry', [(-180, -120 + 20 * sin(n * 9)), (180, -120 - 20 * sin(n * 9))], gaze=(0, -10))
    label(270, 880, 'FOLD THIS', 70, gold)

def flap(n):
    rect(-200, -200, 740, 1160, '#e9d9ff', 0, None)
    blob(270, 480, 230, n, wob=.3, pockets=2)
    label(270, 820, 'THE FITTED SHEET', 64, '#7aa4e8')

def two(n):
    room(n)
    blob(270, 380, 170, n, wob=.12, pockets=2)
    actor(270, 560, .75, n, 'smile', [(-180, -150), (180, -150)], gaze=(0, -10))
    k = pop((n - 3.5) / .25)
    if k > 0: label(270, 880, 'TWO CORNERS', 64 * k + 1, paper)

def easy(n):
    room(n)
    head(270, 480, 1.4, n, 'grin', gaze=(0, 0))
    for i in range(5): star(70 + i * 100, 260 + 20 * sin(n * 6 + i), 16)
    label(270, 820, 'EASY.', 100, grass)

def more(n):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    p = 2 if n < 5.6 else (4 if n < 6.4 else 6)
    blob(270, 480, 220, n, wob=.2, pockets=p)
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 830, '+4 CORNERS?!', 74 * k + 1, red)

def where(n):
    room(n)
    head(270, 500, 1.3, n, 'worry', gaze=(14 * sin(n * 5), -10))
    for i in range(3):
        a = n * 2 + i * 2.1
        txt(270 + 220 * cos(a), 500 + 170 * sin(a), '?', 70, red, 'impact', ink)
    label(270, 840, 'WHERE FROM??', 70, gold)

def flip(n):
    room(n)
    u = (n - 8.6) * 7
    blob(270 + 80 * sin(u), 440 - 60 * abs(sin(u)), 180, n * 3, wob=.3, pockets=6)
    label(270, 840, 'FLIP', 100, paper)

def tuck(n):
    room(n)
    blob(270, 440, 180, n * 2, wob=.15, pockets=6)
    actor(270, 600, .7, n, 'squint', [(-80, -200 + 20 * sin(n * 12)), (80, -200 - 20 * sin(n * 12))], gaze=(0, -10))
    label(270, 880, 'TUCK', 100, paper)

def inside(n):
    room(n)
    blob(270, 520, 230, n * 1.5, wob=.22, pockets=6)
    for i in range(2):
        a = n * 6 + i * 3
        dot(270 + 120 * cos(a), 540 + 60 * sin(a), 30, '#7aa4e8')
    head(270 + 20 * sin(n * 4), 470, .6, n, 'shock', gaze=(0, 0))
    k = pop((n - 11.0) / .25)
    if k > 0: label(270, 180 + 0, "YOU'RE INSIDE IT", 60 * k + 1, red)

def mom_takes(n):
    room(n)
    blob(330, 450, 150, n, wob=.2, pockets=6)
    actor(150, 480, .8, n, 'flat', [(-120, 230), (200, 0)], role=MOM, gaze=(14, 0))
    label(270, 880, 'MOM TAKES IT', 64, gold)

def folds(n):
    room(n)
    u = clamp((n - 13.2) / 1.6)
    actor(270, 440, .9, n, 'smile', [(-150 + 60 * sin(n * 30), 100), (150 - 60 * sin(n * 30), 100)], role=MOM, gaze=(0, 10))
    s = lerp(1.0, .5, u)
    if u < 1: blob(270, 680, 120 * s, n * 4, wob=.3 * (1 - u), pockets=0)
    else:
        rect(170, 620, 370, 700, SHEET, 10)
        line([(180, 660), (360, 660)], '#7aa4e8', 4)
    speedlines(n, paper, 6, 400, 900, 100)
    label(270, 180, f'{max(1, 3 - int((n - 13.2) * 1.9))}...', 90, red) if n > 13.2 else None

def walks(n):
    room(n)
    u = clamp((n - 15.0) / 1.2)
    x = lerp(330, 480, u)
    actor(x, 470, .8, n, 'smile', [(-60, 160), (60, 160)], role=MOM, gaze=(14, 0), legs=25 * sin(n * 8))
    rect(x - 80, 560, x + 80, 620, SHEET, 10)
    head(130, 560, .8, n, 'flat', gaze=(14, 0))
    poly([(40, 420), (220, 420), (205, 490), (160, 465), (110, 495), (55, 465)], SHEET, ink, 5)
    label(270, 880, 'PERFECT.', 80, gold)

def hud(n):
    f = folded(n)
    hudbadge(105, 62, 'FOLDED', f'{f}%', 1, grass if f > 50 else red, 80)
    if n < 2.8:
        title(n, ['WHAT IF YOU FOLDED', 'A FITTED SHEET?'], .05, y=178, sizes=[44, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.5, flap, (1, 270, 480)),
    (3.0, two, (1, 270, 480)),
    (4.3, easy, (1, 270, 480)),
    (5.0, more, (1, 270, 480)),
    (7.0, where, (1, 270, 480)),
    (8.6, flip, (1, 270, 480)),
    (9.5, tuck, (1, 270, 480)),
    (10.4, inside, (1, 270, 480)),
    (12.1, mom_takes, (1, 270, 480)),
    (13.0, folds, (1, 270, 480)),
    (15.0, walks, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.6, 2.4, 3.2, 4.0, 4.6, 5.4, 6.2, 7.0, 7.8, 8.6, 9.4, 10.2, 11.0, 11.8, 12.6, 13.4, 14.2, 15.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=13.2, test='test' in sys.argv, sheet_times=times, hud=hud)
