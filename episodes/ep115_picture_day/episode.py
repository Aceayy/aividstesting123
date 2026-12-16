"""Ep115: What if you spilled juice on your shirt on picture day?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Spilled Juice on Your Shirt on Picture Day'
SPLASH = 9.05
FLASH = 17.7
GRAPE = '#8a4fc8'
ROLES.append(ROLES[0])
ME = len(ROLES) - 1

def stain(n):
    if n < SPLASH: return 0
    if n < 10.0: return int((n - SPLASH) * 60)
    if n < 13.4: return 57
    return min(100, int(57 + (n - 13.4) * 50))

def photo_in(n): return max(0, int(300 - n * 20.8))

def dress(n, white=True):
    p, h, s_, l = ROLES[0]
    c = mixc('#f4f4f4', GRAPE, stain(n) / 100) if white else s_
    ROLES[ME] = (p, h, c, l)

def me(x, y, s, n, m='grin', hands=None, g=(0, 0), legs=0):
    dress(n)
    actor(x, y, s, n, m, hands, gaze=g, role=ME, legs=legs)
    if stain(n) > 0:
        k = stain(n) / 100
        for i, (dx, dy, r) in enumerate([(0, 180, 60), (-50, 140, 30), (55, 215, 34)]):
            oval(x + dx * s, y + dy * s, r * s * (.6 + k), r * s * (.5 + k), '#6a2fa8', None)

def juicebox(x, y, s, squeeze=0.0):
    tr(x, y, s)
    w = 50 * (1 - .3 * squeeze)
    rect(-w, -70, w, 70, '#b07ae8', 8)
    oval(0, 0, w * .7, 30, paper, None); txt(0, 2, 'GRAPE', 16, GRAPE, 'impact')
    line([(20, -70), (30, -130)], paper, 8)
    tr()

def cafeteria(n):
    rect(-200, -200, 740, 1160, '#bfe8d6', 0, None)
    for i in range(-2, 10): line([(i * 90, -200), (i * 90, 1160)], '#ade0c9', 6)
    rect(-200, 660, 740, 1160, '#d9a066', 0, None)
    rect(-200, 640, 740, 690, '#f4e3c0', 8)

def hook(n):
    cafeteria(n)
    me(270, 430, .9, n, 'shock', [(-150, 220), (60, 80)], (0, 10))
    for i in range(8):
        u = (n * 2 + i * .125) % 1
        oval(400 - 160 * u, 560 - 160 * u + 400 * u * u, 16, 20, GRAPE, None)
    juicebox(400, 640, .9, 1)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'PICTURE DAY', 100 * k + 1, gold)

def mirror(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    rect(60, 150, 480, 860, '#cfe8ff', 30, '#c9a06a', 14)
    me(270, 420, .85, n, 'grin', [(-150, 220), (150, -40)])
    for i in range(3): star(120 + 150 * i, 300 + 20 * sin(n * 6 + i), 18, paper)

def hallway(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    rect(-200, 760, 740, 1160, '#c98a5a', 0, None)
    rect(40, 220, 500, 320, red, 14)
    txt(270, 272, 'PICTURE DAY', 54, paper, 'impact')
    x = 120 + 200 * clamp((n - 2.9) / 1.3)
    me(x, 470, .8, n, 'grin', [(-140, 200), (150, 200)], (16, 0), 15 * sin(n * 10))

def spotless(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    me(270, 340, 1.25, n, 'grin')
    for i in range(4): star(140 + 90 * i, 620 + 30 * sin(n * 7 + i), 22, paper)
    k = pop((n - 4.4) / .25)
    if k > 0: label(270, 880, 'SPOTLESS', 120 * k + 1, sea)

def lunch(n):
    cafeteria(n)
    me(200, 420, .85, n, 'smile', [(-150, 230), (150, 230)], (16, 10))
    juicebox(400, 590, 1.0)
    k = pop((n - 5.6) / .25)
    if k > 0: label(270, 880, 'JUICE BOX', 110 * k + 1, GRAPE)

def squeeze(n):
    rect(-200, -200, 740, 1160, '#bfe8d6', 0, None)
    u = clamp((n - 7.5) / 1.3)
    juicebox(270, 500, 2.4, u)
    for d in (-1, 1): oval(270 + d * (130 - 40 * u), 520, 60, 70, ROLES[0][0])
    sweat(400, 260, n)
    k = pop((n - 7.7) / .25)
    if k > 0: label(270, 880, 'TOO HARD', 110 * k + 1, red)

def splash(n):
    rect(-200, -200, 740, 1160, '#ffd1f0', 0, None)
    burst(270, 480, (n - SPLASH) * 3, GRAPE, 60, 380)
    for i in range(12):
        a = i * .52
        r = 80 + (n - SPLASH) * 500
        oval(270 + r * cos(a), 480 + r * sin(a), 22, 18, GRAPE, None)
    juicebox(270, 480, 1.4, 1)
    k = pop((n - SPLASH) / .2)
    if k > 0: label(270, 220, 'SPLOOSH', 120 * k + 1, GRAPE)

def purple(n):
    cafeteria(n)
    me(270, 400, .95, n, 'shock', [(-160, 100), (160, 100)], (0, 16))
    k = pop((n - 10.2) / .25)
    if k > 0: label(270, 880, 'PURPLE', 140 * k + 1, GRAPE)

def wipe(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    a = 60 * sin(n * 10)
    me(270, 300, 1.2, n, 'worry', [(-140, 260), (30 + a, 200)], (0, 16))
    rect(270 + (30 + a) * 1.2 - 40, 300 + 200 * 1.2 - 30, 270 + (30 + a) * 1.2 + 40, 300 + 200 * 1.2 + 30, paper, 6)
    k = pop((n - 11.8) / .25)
    if k > 0: label(270, 880, 'WIPE WIPE', 100 * k + 1, sea)

def spreads(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    me(270, 300, 1.2, n, 'sad', [(-140, 260), (140, 260)], (0, 16))
    k = pop((n - 13.5) / .25)
    if k > 0: label(270, 880, 'WORSE', 140 * k + 1, red)

def camera_(x, y, s):
    tr(x, y, s)
    rect(-90, -60, 90, 60, ink, 12)
    oval(0, 0, 42, 42, '#5a6a9a', paper, 6)
    rect(40, -80, 80, -60, ink, 4)
    tr()

def photographer(n):
    rect(-200, -200, 740, 1160, '#9fc8ff', 0, None)
    actor(270, 420, .9, n, 'grin', [(-110, 200), (110, 200)], role=3, talk=True)
    camera_(270, 600, .9)
    k = pop((n - 14.6) / .25)
    if k > 0: bubble(270, 220, 'SAY CHEESE', k, False, 34, 220)

def backpack(x, y, s):
    tr(x, y, s)
    rect(-130, -20, 130, 300, '#2f7fd0', 40)
    rect(-90, 120, 90, 240, '#2566a8', 24)
    line([(-60, -20), (-40, -45), (40, -45), (60, -20)], ink, 10)
    tr()

def holdbag(n, start=15.8):
    rect(-200, -200, 740, 1160, '#9fc8ff', 0, None)
    u = ease((n - start) / .5)
    me(270, 360, 1.0, n, 'grin', [(-120, 160), (120, 160)])
    backpack(270, 360 + 400 * (1 - u) + 140, 1.0)

def hold(n):
    holdbag(n)
    k = pop((n - 16.2) / .25)
    if k > 0: label(270, 880, 'BACKPACK', 120 * k + 1, sea)

def flash(n):
    holdbag(n, 0)
    if n < FLASH + .3: rect(-200, -200, 740, 1160, paper, 0, None)
    k = pop((n - FLASH) / .2)
    if k > 0: label(270, 220, 'FLASH', 130 * k + 1, gold)

def photo(n):
    rect(-200, -200, 740, 1160, '#c9a06a', 0, None)
    rect(60, 170, 480, 820, paper, 10)
    rect(90, 200, 450, 740, '#9fc8ff', 0)
    head(270, 330, .9, n, 'grin')
    backpack(270, 460, .95)
    txt(270, 785, 'CLASS PHOTO', 34, ink, 'impact')
    k = pop((n - 18.5) / .25)
    if k > 0: label(270, 900, 'FRAMED', 90 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    rect(100, 200, 440, 760, '#9fc8ff', 10, '#c9a06a', 16)
    head(270, 330, .75, n, 'flat')
    backpack(270, 430, .8)
    label(270, 870, 'MOM BOUGHT TEN', 80, gold)

def hud(n):
    hudbadge(115, 62, 'PHOTO IN', '%d MIN' % photo_in(n), 1, sea, 90)
    hudbadge(425, 62, 'STAIN', '%d%%' % stain(n), 1, GRAPE, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU SPILLED', 'JUICE ON YOUR SHIRT', 'ON PICTURE DAY?'], .05, y=178, sizes=[36, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, mirror, (1, 270, 480)),
    (2.9, hallway, (1, 270, 480)),
    (4.2, spotless, (1, 270, 480)),
    (5.3, lunch, (1, 270, 480)),
    (7.4, squeeze, (1, 270, 480)),
    (9.0, splash, (1, 270, 480)),
    (10.0, purple, (1, 270, 480)),
    (11.5, wipe, (1, 270, 480)),
    (13.3, spreads, (1, 270, 480)),
    (14.3, photographer, (1, 270, 480)),
    (15.6, hold, (1, 270, 480)),
    (17.6, flash, (1, 270, 480)),
    (18.3, photo, (1, 270, 480)),
    (20.2, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.8, 4.7, 5.6, 6.6, 7.6, 8.3, 9.2, 10.2, 11.0, 11.8, 12.6, 13.6, 14.6, 15.4, 16.2, 17.2, 18.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=SPLASH, test='test' in sys.argv, sheet_times=times, hud=hud)
