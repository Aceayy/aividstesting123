"""Ep56: What if you had to wait for your pizza to cool down?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Wait for Your Pizza to Cool'
SKIN = ROLES[0][0]

def temp(n):
    return int(480 - n * 4)

def slice_(x, y, s, bite=False):
    pts = [(x - 90 * s, y - 120 * s), (x + 90 * s, y - 120 * s), (x, y + 140 * s)]
    poly(pts, '#ffd45a')
    rect(x - 100 * s, y - 150 * s, x + 100 * s, y - 110 * s, '#d9893a', 18 * s)
    for dx, dy in [(-35, -70), (30, -60), (0, 0), (-10, 70)]: dot(x + dx * s, y + dy * s, 18 * s, red)
    if bite:
        for dx in (-40, 0, 40): dot(x + dx * s, y - 140 * s, 26 * s, '#ffd9a8')

def steam(x, y, n, k=1):
    for i in range(3):
        ph = (n * 1.8 + i * .33) % 1
        xx = x + (i - 1) * 40 * k
        curve((xx, y), (xx + 20 * k * sin(n * 6 + i), y - 60 * k * ph - 30), (xx, y - 120 * k * ph - 40), '#ffffff', int(7 * k) + 1)

def kitchen(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#f7d79c', 8)
    rect(-200, 780, 740, 1160, '#c9805a', 0)

def flames(x, y, n, k=1.0):
    for i in range(5):
        h = (70 + 30 * sin(n * 16 + i)) * k
        poly([(x - 60 * k + i * 30 * k - 20 * k, y), (x - 60 * k + i * 30 * k + 20 * k, y), (x - 60 * k + i * 30 * k, y + h)], red)
        poly([(x - 60 * k + i * 30 * k - 10 * k, y), (x - 60 * k + i * 30 * k + 10 * k, y), (x - 60 * k + i * 30 * k, y + h * .6)], gold)

def hook(n):
    kitchen(n)
    actor(270, 470, .85, n, 'worry', [(-60, 230), (60, 230)], gaze=(0, 14))
    slice_(270, 770, .9)
    steam(270, 650, n, 1.0)

def oven(n):
    kitchen(n)
    rect(60, 300, 480, 760, '#55506e', 20)
    u = ease(clamp((n - 3.2) / .6))
    rect(90, 330, 450, 560, '#ff8a3a', 10)
    rect(90, 560 + 120 * u, 450, 740, '#3a3550', 10) if u < .5 else None
    tx = lerp(270, 270, u); ty = lerp(450, 820, u)
    rect(tx - 160, ty - 10, tx + 160, ty + 10, '#a0a0b0', 4)
    oval(tx, ty - 30, 140, 40, '#ffd45a')
    for i in range(5): dot(tx - 90 + i * 45, ty - 32, 12, red)
    if u > .5: steam(270, ty - 70, n, 1.4)
    label(270, 210, 'FRESH FROM THE OVEN', 54, paper)

def smell(n):
    kitchen(n)
    actor(170, 470, .8, n, 'sleep', [(-120, 230), (120, 230)], gaze=(14, 0))
    for i in range(3):
        y = 400 + i * 40
        curve((470, y + 120), (360, y - 40 + 20 * sin(n * 4 + i)), (240, y + 30), '#ffb06a', 8)
    oval(470, 700, 80, 24, '#ffd45a')
    k = pop((n - 5.5) / .25)
    if k > 0: label(270, 900, 'SMELLS AMAZING', 62 * k + 1, gold)

def float_(n):
    kitchen(n)
    y = 470 - 40 * abs(sin(n * 2))
    actor(270, y, .8, n, 'grin', [(-160, 60), (160, 60)], legs=0)
    for i in range(4): star(80 + i * 130, 260 + 20 * sin(n * 4 + i), 22)
    label(270, 900, 'MMMMM', 80, gold)

def know(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(170, 520, 1.0, n, 'squint', gaze=(14, 0))
    rect(400, 200, 450, 700, paper, 24)
    rect(412, 260 + 80 * sin(n * 2) * 0, 438, 690, red, 12, None)
    dot(425, 720, 50, red)
    for i in range(5): line([(450, 260 + i * 90), (470, 260 + i * 90)], ink, 4)
    k = pop((n - 7.5) / .25)
    if k > 0: label(270, 900, 'YOU KNOW IT\'S HOT', 60 * k + 1, red)

def bite(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    u = clamp((n - 8.4) / .4)
    head(270, 470, 1.2, n, 'shock' if u < 1 else 'squint', gaze=(0, 14))
    slice_(270, lerp(840, 760, u), 1.0, bite=u >= 1)
    k = pop((n - 8.7) / .25)
    if k > 0: label(270, 160 + 60, 'BITE ANYWAY', 66 * k + 1, paper)

def fire(n):
    rect(-200, -200, 740, 1160, '#ff7a50', 0, None)
    head(270, 440, 1.3, n, 'shock', gaze=(0, 0))
    flames(270, 540, n, 1.6)
    k = pop((n - 9.7) / .25)
    if k > 0: label(270, 860, 'MOUTH ON FIRE', 66 * k + 1, paper)

def hop(n):
    kitchen(n)
    h = abs(sin(n * 9)) * 80
    actor(270, 470 - h, .85, n, 'shock', [(-160, -40), (160, -40)], legs=30 * sin(n * 18))
    flames(270, 520 - h, n, 1.0)
    label(270, 210, 'HOT HOT HOT', 74, red)

def blow(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    head(170, 480, 1.0, n, 'squint', gaze=(14, 10))
    slice_(430, 560, .8, bite=True)
    for i in range(4):
        x0 = 280 + ((n * 2 + i * .25) % 1) * 100
        line([(x0, 480 + (i - 1.5) * 30), (x0 + 50, 480 + (i - 1.5) * 30)], '#ffffff', 8)
    label(270, 860, 'BLOW ON IT', 70, paper)

def fan(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    head(270, 480, 1.25, n, 'shock', gaze=(0, 0))
    a = sin(n * 30) * .5
    hx, hy = 430 + 40 * sin(n * 30), 600
    oval(hx, hy, 50, 60, SKIN)
    for i in range(3): curve((hx - 80, hy - 60 + i * 50), (hx - 110, hy - 40 + i * 50), (hx - 80, hy - 20 + i * 50), ink, 5)
    label(270, 860, 'FAN IT', 84, '#4f8cff')

def roof(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    oval(270, 480, 250, 300, '#d4537e')
    oval(270, 330, 200, 120, '#ffb6c6')
    rect(180, 300, 360, 350, paper, 8)
    line([(200, 325), (340, 325)], '#e0d0c0', 4)
    for i in range(6): rect(70 + i * 70, 170, 120 + i * 70, 230, paper, 10)
    oval(270, 640, 140, 70, red)
    k = pop((n - 13.7) / .25)
    if k > 0: label(270, 870, 'ROOF OF YOUR MOUTH', 56 * k + 1, paper)
    label(270, 420, 'DAMAGED', 60, red) if n > 14.3 else None

def never(n):
    kitchen(n)
    actor(270, 470, .85, n, 'sad', [(-60, 230), (60, 230)], gaze=(0, 14))
    slice_(270, 770, .9, bite=True)
    label(270, 210, 'NEVER THE SAME', 70, paper)

def hud(n):
    t = temp(n)
    hudbadge(115, 62, 'PIZZA', f'{t}°F', 1, red, 90)
    if n < 3.05:
        title(n, ['WHAT IF YOUR PIZZA', 'WAS TOO HOT?'], .05, y=178, sizes=[40, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.6, hook, (1.15, 270, 540)),
    (3.05, oven, (1, 270, 480)),
    (4.7, smell, (1, 270, 480)),
    (5.8, float_, (1, 270, 480)),
    (6.8, know, (1, 270, 480)),
    (8.05, bite, (1, 270, 480)),
    (9.4, fire, (1, 270, 480)),
    (10.5, hop, (1, 270, 480)),
    (11.5, blow, (1, 270, 480)),
    (12.4, fan, (1, 270, 480)),
    (13.4, roof, (1, 270, 480)),
    (15.0, never, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 4.8, 5.6, 6.2, 7.0, 7.8, 8.6, 9.2, 10.0, 10.8, 11.4, 12.2, 13.0, 13.6, 14.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=9.6, test='test' in sys.argv, sheet_times=times, hud=hud)
