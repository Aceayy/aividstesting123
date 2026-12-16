"""Ep65: What if the wifi went out during your game?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If the Wifi Went Out During Your Game'
SKIN = ROLES[0][0]
OUT = 5.2
BACK = 12.9

def room(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    rect(-200, 760, 740, 1160, '#4a4566', 0)

def spinner(x, y, r, n):
    for i in range(10):
        a = i * pi / 5
        on = (int(n * 12) % 10) == i
        dot(x + r * cos(a), y + r * sin(a), r * (.2 if on else .13), paper if on else '#8d8aa8')

def screen(x0, y0, x1, y1, n, mode):
    rect(x0 - 16, y0 - 16, x1 + 16, y1 + 16, ink, 18)
    if mode == 'game':
        rect(x0, y0, x1, y1, '#2bb673', 6, None)
        cx = (x0 + x1) / 2
        for i in range(4):
            xx = x0 + 30 + ((n * 120 + i * 90) % (x1 - x0 - 60))
            rect(xx, y1 - 70, xx + 30, y1 - 30, red, 6)
        oval(cx + 60 * sin(n * 3), y1 - 100, 26, 26, gold)
    elif mode == 'load':
        rect(x0, y0, x1, y1, '#15142a', 6, None)
        spinner((x0 + x1) / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) * .25, n)
    elif mode == 'lost':
        rect(x0, y0, x1, y1, '#5a1830', 6, None)
        label((x0 + x1) / 2, (y0 + y1) / 2, 'YOU LOST', int((x1 - x0) * .16), red)

def router(x, y, s, n, on=True):
    rect(x - 120 * s, y - 40 * s, x + 120 * s, y + 40 * s, '#3a3550', 14 * s)
    for d in (-1, 1): line([(x + d * 90 * s, y - 40 * s), (x + d * 100 * s, y - 140 * s)], ink, int(12 * s) + 1)
    for i in range(4):
        blink = on and (int(n * 8 + i) % 2 == 0)
        dot(x - 60 * s + i * 40 * s, y, 10 * s, '#45e08a' if blink else '#55506e')

def gamer(x, y, s, n, m='grin', g=(0, -10)):
    mash = 15 * sin(n * 30)
    actor(x, y, s, n, m, [(-90, 190 + mash), (90, 190 - mash)], gaze=g)
    rect(x - 90 * s, y + 175 * s, x + 90 * s, y + 215 * s, '#3a3550', 16 * s)

def hook(n):
    room(n)
    screen(70, 250, 470, 500, n, 'game')
    gamer(270, 660, .7, n)
    for i in range(3): star(80 + i * 190, 560 + 20 * sin(n * 6 + i), 16)

def winning(n):
    rect(-200, -200, 740, 1160, '#15142a', 0, None)
    screen(40, 240, 500, 620, n, 'game')
    w = clamp((n - 2.7) / 1.2)
    rect(60, 660, 480, 710, '#4a4566', 12)
    rect(60, 660, 60 + 420 * (.6 + .35 * w), 710, '#45e08a', 12)
    k = pop((n - 2.9) / .25)
    if k > 0: label(270, 880, "YOU'RE WINNING", 66 * k + 1, '#45e08a')

def round_(n):
    room(n)
    k = pop((n - 3.95) / .3)
    rect(90, 330, 450, 610, gold, 30)
    label(270, 420, 'ROUND', 70, red)
    label(270, 530, '5 / 5', 90 * max(k, .3), red)
    gamer(270, 700, .55, n, 'grin')

def loading(n):
    room(n)
    screen(70, 250, 470, 500, n, 'load')
    gamer(270, 660, .7, n, 'shock', (0, -14))
    k = pop((n - OUT) / .25)
    if k > 0: label(270, 900 - 20, 'LOADING...', 80 * k + 1, paper)

def stare(n):
    rect(-200, -200, 740, 1160, '#15142a', 0, None)
    head(270, 540, 1.2, n, 'flat', gaze=(0, -10))
    spinner(270, 240, 55, n)
    k = pop((n - 6.6) / .25)
    if k > 0: label(270, 880, 'IT SPINS', 90 * k + 1, paper)

def bigspin(n):
    rect(-200, -200, 740, 1160, '#15142a', 0, None)
    spinner(270, 470, 200 + 20 * sin(n * 2), n)
    k = pop((n - 7.7) / .25)
    if k > 0: label(270, 860, 'AND SPINS', 90 * k + 1, red)

def sweaty(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    head(270, 530, 1.2, n, 'worry', gaze=(0, -12))
    sweat(400, 390, n, 1.4)
    spinner(270, 240, 50, n)
    label(270, 860, '0 BARS', 84, red)

def unplug(n):
    rect(-200, -200, 740, 1160, '#cfe9d8', 0, None)
    u = ease(clamp((n - 10.2) / .6))
    router(270, 420, 1.4, n, on=u < .5)
    px = lerp(270, 470, u)
    line([(270, 476), (270, 560), (px, 600)], ink, 12)
    oval(px + 20, 600, 50, 40, SKIN)
    k = pop((n - 10.3) / .25)
    if k > 0: label(270, 860, 'UNPLUG THE ROUTER', 56 * k + 1, red)

def plugin(n):
    rect(-200, -200, 740, 1160, '#cfe9d8', 0, None)
    u = ease(clamp((n - 11.6) / .6))
    router(270, 420, 1.4, n, on=u > .9)
    px = lerp(470, 270, u)
    line([(270, 476), (270, 560), (px, 600)], ink, 12)
    oval(px + 20, 600, 50, 40, SKIN)
    k = pop((n - 11.7) / .25)
    if k > 0: label(270, 860, 'PLUG IT BACK IN', 62 * k + 1, '#2bb673')

def back(n):
    room(n)
    screen(70, 250, 470, 500, n, 'load' if n < BACK + .3 else 'lost')
    gamer(270, 660, .7, n, 'grin' if n < BACK + .4 else 'shock', (0, -14))
    k = pop((n - BACK) / .25)
    if k > 0: label(270, 880, 'IT COMES BACK', 66 * k + 1, '#45e08a')

def lost(n):
    rect(-200, -200, 740, 1160, '#5a1830', 0, None)
    screen(70, 230, 470, 470, n, 'lost')
    actor(270, 640, .65, n, 'sad', [(-80, 230), (80, 230)], gaze=(0, -14))
    k = pop((n - 14.6) / .25)
    if k > 0: label(270, 900 - 20, '3 MINUTES AGO', 70 * k + 1, paper)

def hud(n):
    ping = 20 + int(n * 7) if n < OUT else (999 if n < BACK else 24)
    hudbadge(115, 62, 'PING', f'{ping}ms', 1, '#2bb673' if n < OUT or n > BACK else red, 90)
    hudbadge(425, 62, 'SCORE', f'{int(n * 150)}' if n < OUT else f'{int(OUT * 150)}', 1, gold, 90)
    if n < 2.75:
        title(n, ['WHAT IF THE WIFI WENT', 'OUT DURING YOUR GAME?'], .05, y=178, sizes=[38, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.1, 270, 420)),
    (2.75, winning, (1, 270, 480)),
    (3.9, round_, (1, 270, 480)),
    (5.2, loading, (1, 270, 480)),
    (6.4, stare, (1, 270, 480)),
    (7.6, bigspin, (1, 270, 480)),
    (8.7, sweaty, (1, 270, 480)),
    (10.1, unplug, (1, 270, 480)),
    (11.5, plugin, (1, 270, 480)),
    (12.9, back, (1, 270, 480)),
    (14.3, lost, (1, 270, 480)),
    (15.6, lost, (1.12, 270, 540)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.5, 3.2, 3.9, 4.6, 5.3, 6.0, 6.7, 7.4, 8.1, 8.8, 9.5, 10.2, 10.9, 11.6, 12.3, 13.0, 14.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=12.9, test='test' in sys.argv, sheet_times=times, hud=hud)
