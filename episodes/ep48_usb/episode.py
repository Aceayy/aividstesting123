"""Ep48: What if you had to plug in a USB?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Plug In a USB'
SKIN = ROLES[0][0]

def patience(n):
    return max(0, int(100 - n * 9)) if n < 9.9 else min(100, int(10 + (n - 9.9) * 200))

def tries(n):
    return 0 if n < 2.7 else 1 if n < 5.2 else 2 if n < 7.7 else 3

def desk_bg(n, c='#cfe8ff'):
    rect(-200, -200, 740, 1160, c, 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#bcdcf7', 8)
    rect(-200, 760, 740, 1160, '#ae5b48', 0)

def port(x, y, s, glow=False):
    rect(x, y - 140 * s, x + 400 * s, y + 140 * s, '#c8c4d8', 20 * s)
    rect(x + 10 * s, y - 40 * s, x + 70 * s, y + 40 * s, ink, 6 * s)
    rect(x + 14 * s, y - 36 * s, x + 66 * s, y - 6 * s, '#a0a0b0', 3 * s, None)
    if glow: dot(x + 200 * s, y - 90 * s, 14 * s, grass)

def usb(x, y, s, side=1.0):
    """plug tip at x. side 1 = squares on top, -1 = on bottom (flip animates through 0)."""
    h = max(.08, abs(side))
    rect(x - 260 * s, y - 50 * s * h, x - 80 * s, y + 50 * s * h, '#4f8cff', 16 * s)
    rect(x - 90 * s, y - 34 * s * h, x, y + 34 * s * h, '#d8d8e4', 4 * s)
    for i in (0, 1): rect(x - 70 * s + i * 34 * s, y - 34 * s * side * .9 - 7 * s, x - 52 * s + i * 34 * s, y - 34 * s * side * .9 + 7 * s, ink, 2 * s, None)
    hand_x = x - 300 * s
    oval(hand_x, y, 60 * s, 55 * s, SKIN)
    oval(hand_x + 50 * s, y - 30 * s, 22 * s, 18 * s, SKIN, ink, 3)

def hook(n):
    desk_bg(n)
    port(330, 500, 1)
    x = 300 - 40 * abs(sin(n * 5))
    usb(x, 500, 1, 1)
    if sin(n * 5) > .9: burst(330, 500, n, red, 20, 70)
    label(270, 860, 'TRY #1?', 64, paper)

def at_laptop(n):
    desk_bg(n)
    actor(200, 470, .85, n, 'squint', [(-110, 230), (170, 200)], gaze=(14, 10))
    laptop(400, 720, 1.0)
    rect(300, 660, 330, 680, '#4f8cff', 4)
    for i in range(3): txt(340 + 50 * i, 420 + 20 * sin(n * 5 + i), '?', 50, red, 'impact', ink)

def push(n, t0, side, word):
    desk_bg(n)
    port(330, 500, 1)
    u = clamp((n - t0) / .6)
    hit = u >= 1
    x = lerp(120, 320, u) - (25 * abs(sin((n - t0 - .6) * 12)) if hit else 0)
    usb(x, 500, 1, side)
    if hit:
        burst(330, 500, n, red, 20, 90)
        k = pop((n - t0 - .6) / .2)
        line([(150, 260), (390, 740)], red, int(26 * k) + 1); line([(390, 260), (150, 740)], red, int(26 * k) + 1)
        label(270, 880, word, 64 * k + 1, red)
    else:
        label(270, 880, 'TRY IT ONE WAY' if side > 0 else '', 60, paper) if side > 0 else None

def try1(n): push(n, 2.75, 1, "DOESN'T FIT")

def flip(n, t0, a, b, word):
    desk_bg(n)
    port(330, 500, 1)
    u = ease(clamp((n - t0) / .7))
    usb(220, 500, 1, cos(lerp(0 if a > 0 else pi, pi if a > 0 else 2 * pi, u)))
    for i in range(3): curve((120, 360), (220, 300 - 20 * i), (320, 360), gold, 8)
    label(270, 880, word, 70, gold)

def flip1(n): flip(n, 5.15, 1, -1, 'FLIP IT OVER')

def still(n):
    rect(-200, -200, 740, 1160, '#ffd0d0', 0, None)
    head(270, 480, 1.3, n, 'angry', gaze=(0, 0))
    k = pop((n - 6.25) / .25)
    if k > 0: label(270, 830, "STILL DOESN'T FIT", 60 * k + 1, red)
    usb(260, 170, .5, -1)

def flip2(n): flip(n, 7.6, -1, 1, 'FLIP IT BACK')

def first(n):
    desk_bg(n, '#e7dbff')
    usb(330, 480, 1.3, 1)
    k = pop((n - 9.1) / .25)
    if k > 0: label(270, 830, 'THE FIRST WAY', 70 * k + 1, '#9a6aff')
    label(300, 215, 'TRY #3', 70, paper)

def goes_in(n):
    desk_bg(n)
    port(330, 500, 1, glow=n > 10.4)
    u = ease(clamp((n - 9.95) / .45))
    usb(lerp(160, 400, u), 500, 1, 1)
    if u >= 1:
        burst(330, 500, n, gold, 30, 140)
        star(250, 330, 26)
        k = pop((n - 10.45) / .2)
        label(270, 880, 'IT GOES RIGHT IN', 64 * k + 1, grass)

def notmad(n):
    rect(-200, -200, 740, 1160, '#cfe8ff', 0, None)
    head(270, 480, 1.3, n, 'flat', gaze=(0, 0))
    label(270, 830, 'NOT EVEN MAD', 70 * pop((n - 11.5) / .25) + 1, paper)

def confused(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    head(270 + 10 * sin(n * 3), 480, 1.3, n, 'worry', gaze=(14 * sin(n * 2), -10))
    for i in range(4):
        a = n * 2 + i * pi / 2
        txt(270 + 230 * cos(a), 480 + 220 * sin(a), '?', 70, '#9a6aff', 'impact', ink)
    k = pop((n - 13.25) / .25)
    if k > 0: label(270, 830, 'JUST CONFUSED', 70 * k + 1, gold)

def hud(n):
    p = patience(n)
    hudbadge(115, 62, 'PATIENCE', f'{p}%', 1, grass if p > 50 else red, 100)
    hudbadge(425, 62, 'TRIES', f'{tries(n)}', 1, '#9a6aff', 80)
    if n < 2.4:
        title(n, ['WHAT IF YOU HAD TO', 'PLUG IN A USB?'], .05, y=178, sizes=[40, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.2, at_laptop, (1.0, 270, 480)),
    (2.6, try1, (1, 270, 480)),
    (3.95, try1, (1.15, 290, 500)),
    (5.1, flip1, (1, 270, 480)),
    (6.15, still, (1, 270, 480)),
    (7.55, flip2, (1, 270, 480)),
    (8.85, first, (1, 270, 480)),
    (9.9, goes_in, (1, 270, 480)),
    (11.4, notmad, (1, 270, 480)),
    (12.75, confused, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.5, 2.4, 3.0, 3.6, 4.0, 4.6, 5.2, 5.8, 6.4, 7.0, 7.6, 8.2, 8.8, 9.4, 10.0, 10.8, 11.6, 12.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=10.45, test='test' in sys.argv, sheet_times=times, hud=hud)
