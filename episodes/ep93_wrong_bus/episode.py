"""Ep93: What if you had to catch a bus that was already leaving?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Catch a Bus That Was Already Leaving'
SKIN = ROLES[0][0]
STOP = 12.2
WRONG = 14.8

def dist(n):
    pts = [(0, 2), (3.4, 8), (7.0, 30), (12.0, 2), (STOP, 0), (99, 0)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if n < b: return int(va + (vb - va) * (n - a) / (b - a))

def speed(n):
    if n < 4.6 or n > STOP + .3: return 0 if n > STOP + .3 else int(n * 2)
    return 14 + int(8 * abs(sin(n * 3)))

def street(n, scroll=0.0):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    for i in range(8):
        x = (i * 160 - scroll) % 1120 - 280
        h = 200 + (i * 53) % 160
        rect(x, 560 - h, x + 140, 560, ['#c9b0e8', '#f2c29a', '#a8d8c8'][i % 3], 6)
        for j in range(2): rect(x + 25 + j * 55, 560 - h + 30, x + 65 + j * 55, 560 - h + 70, '#e8fbff', 4)
    rect(-200, 560, 740, 700, '#c9c9d9', 0)
    rect(-200, 700, 740, 1160, '#555566', 0)
    for i in range(6):
        x = (i * 200 - scroll * 1.5) % 1200 - 300
        rect(x, 900, x + 100, 916, paper, 4, None)

def bus(x, y, s, n, route='24', doors=1.0):
    rect(x - 260 * s, y - 200 * s, x + 260 * s, y + 80 * s, '#4f8cff', 30)
    for i in range(4): rect(x - 230 * s + i * 110 * s, y - 160 * s, x - 150 * s + i * 110 * s, y - 70 * s, '#e8fbff', 10)
    rect(x + 180 * s, y - 160 * s, x + 245 * s, y + 60 * s, '#2f5fb0', 8)
    if doors < 1:
        rect(x + 180 * s, y - 160 * s, x + 245 * s - 65 * s * (1 - doors), y + 60 * s, '#1e1b3a', 0, None)
    rect(x - 120 * s, y - 250 * s, x + 120 * s, y - 200 * s, ink, 8)
    txt(x, y - 225 * s, route, int(40 * s), gold, 'impact')
    for d in (-1, 1): dot(x + d * 170 * s, y + 90 * s, 44 * s, ink)

def runner(x, y, s, n, m='angry', arms_up=False, pack=True):
    if pack:
        b = 20 * abs(sin(n * 12))
        rect(x - 120 * s, y + 90 * s - b * s, x - 40 * s, y + 230 * s - b * s, red, 18)
    hands = [(-150, -80 + 40 * sin(n * 18)), (150, -80 - 40 * sin(n * 18))] if arms_up else [(-150 * sin(n * 14), 220), (150 * sin(n * 14), 220)]
    actor(x, y, s, n, m, hands, gaze=(16, 0), legs=30 * sin(n * 14))

def hook(n):
    street(n, n * 300)
    bus(560 + n * 30, 560, .7, n)
    runner(150, 470, .6, n, 'shock', True)

def pant(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 540, 1.35, n, 'shock', gaze=(16, 0))
    sweat(390, 420, n)

def rear(n):
    street(n, n * 100)
    bus(270 + (n - 2.4) * 80, 560, 1.0, n)
    for i in range(4):
        u = (n * 2 + i * .25) % 1
        oval(-20 - 80 * u + (n - 2.4) * 80, 640 - 20 * u, 30 + 40 * u, 24 + 30 * u, '#c9c9d9', None)

def doors(n):
    rect(-200, -200, 740, 1160, '#4f8cff', 0, None)
    u = ease(clamp((n - 3.6) / .5))
    rect(70, 200, 470, 800, '#1e1b3a', 10)
    rect(70, 200, 70 + 200 * u, 800, '#2f5fb0', 8)
    rect(470 - 200 * u, 200, 470, 800, '#2f5fb0', 8)
    k = pop((n - 4.0) / .25)
    if k > 0: label(270, 880, 'DOORS CLOSE', 90 * k + 1, red)

def run(n):
    street(n, n * 500)
    speedlines(n, paper, 6, 300, 700)
    runner(270, 430, .8, n, 'angry')
    k = pop((n - 4.8) / .25)
    if k > 0: label(270, 840, 'RUN!', 110 * k + 1, red)

def wave(n):
    street(n, n * 300)
    runner(270, 440, .8, n, 'shock', True)
    k = pop((n - 5.8) / .25)
    if k > 0: label(270, 840, 'WAVE!', 100 * k + 1, sea)

def driver(n):
    rect(-200, -200, 740, 1160, '#2f5fb0', 0, None)
    rect(40, 160, 500, 760, '#8fd3ff', 30)
    head(270, 480, 1.2, n, 'smile', role=2, hat=True, gaze=(-16, 0))
    for i in range(3):
        u = (n * 1.2 + i * .33) % 1
        dot(420 + 30 * i, 360 - 100 * u, 10, ink)
    k = pop((n - 7.0) / .25)
    if k > 0: label(270, 880, "DOESN'T SEE YOU", 70 * k + 1, red)

def bounce(n):
    street(n, n * 500)
    runner(270, 430, .8, n, 'worry')
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 880, 'BOUNCE', 120 * k + 1, gold)

def shoeflies(n):
    rect(-200, -200, 740, 1160, '#c9c9d9', 0, None)
    j = 30 * sin(n * 14)
    rect(110, 300, 250, 640, '#48446a', 30)
    oval(200 + j, 680, 110, 60, SKIN)
    u = (sin(n * 14) + 1) / 2
    rect(150 + 120 * u, 640 - 60 * u, 380 + 120 * u, 720 - 60 * u, paper, 30)
    k = pop((n - 9.7) / .25)
    if k > 0: label(270, 880, 'SHOE!', 120 * k + 1, red)

def close(n):
    street(n, n * 200)
    bus(560, 560, .8, n)
    runner(170, 450, .7, n, 'angry', True)
    k = pop((n - 11.2) / .25)
    if k > 0: label(270, 220, 'SO CLOSE', 100 * k + 1, sea)

def stops(n):
    street(n)
    bus(330, 560, .85, n, doors=1 - ease(clamp((n - STOP - .4) / .4)))
    if n > STOP: burst(110, 640, (n - STOP) * 2, red)
    k = pop((n - STOP) / .25)
    if k > 0: label(270, 220, 'SCREECH', 100 * k + 1, red)

def made(n):
    street(n)
    bus(400, 560, .85, n, doors=0)
    actor(130, 460, .65, n, 'grin', [(-150, -60), (150, -60)], gaze=(16, 0))
    k = pop((n - 13.6) / .25)
    if k > 0: label(270, 880, 'MADE IT!', 110 * k + 1, sea)

def wrong(n):
    rect(-200, -200, 740, 1160, '#4f8cff', 0, None)
    rect(70, 260, 470, 500, ink, 20)
    txt(270, 380, '24', 180, gold, 'impact')
    rect(160, 600, 380, 760, paper, 10)
    txt(270, 640, 'MY BUS', 30, ink, 'impact')
    txt(270, 710, '42', 70, red, 'impact')
    k = pop((n - WRONG) / .25)
    if k > 0: label(270, 870, 'WRONG BUS', 100 * k + 1, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    label(270, 860, 'OH NO', 120, red)

def hud(n):
    hudbadge(115, 62, 'BUS AWAY', f'{dist(n)} M', 1, red, 90)
    hudbadge(425, 62, 'SPEED', f'{speed(n)} KM/H', 1, sea, 90)
    if n < 3.4:
        title(n, ['WHAT IF YOU HAD TO CATCH', 'A BUS THAT WAS LEAVING?'], .05, y=178, sizes=[34, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, pant, (1, 270, 480)),
    (2.4, rear, (1, 270, 480)),
    (3.4, doors, (1, 270, 480)),
    (4.55, run, (1, 270, 480)),
    (5.6, wave, (1.1, 270, 470)),
    (6.75, driver, (1, 270, 480)),
    (8.2, bounce, (1, 270, 480)),
    (9.5, shoeflies, (1, 270, 480)),
    (10.3, run, (1.15, 270, 470)),
    (11.1, close, (1, 270, 480)),
    (12.05, stops, (1, 270, 480)),
    (13.1, made, (1, 270, 480)),
    (14.6, wrong, (1, 270, 480)),
    (15.9, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.3, 3.1, 3.8, 4.6, 5.3, 6.1, 6.9, 7.7, 8.5, 9.2, 9.9, 10.6, 11.3, 12.0, 12.8, 13.5, 14.3, 15.3]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=WRONG, test='test' in sys.argv, sheet_times=times, hud=hud)
