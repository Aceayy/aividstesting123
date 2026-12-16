"""Ep114: What if your umbrella flipped inside out?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Umbrella Flipped Inside Out'
FLIP = 9.0
UMB = '#f54246'

def windspeed(n):
    if n < 7.6: return int(12 + n * 2 + 3 * sin(n * 5))
    return min(99, int(30 + (n - 7.6) * 9 + 4 * sin(n * 7)))

def dry(n):
    if n < 14.9: return 100
    return max(0, int(100 - (n - 14.9) * 45))

def street(n, raining=True, grey=1.0):
    rect(-200, -200, 740, 1160, mixc('#8fd3ff', '#7d8aa6', grey), 0, None)
    for i in range(3): oval(80 + 180 * i, 140 + 10 * sin(n + i), 110, 50, mixc(paper, '#5e6680', grey), None)
    for i, (x, h) in enumerate([(-40, 330), (140, 260), (330, 360), (520, 290)]):
        rect(x - 80, 760 - h, x + 80, 760, ['#e8c28a', '#d39a8a', '#b5c98a', '#c4b0e0'][i], 6)
        for j in range(2): rect(x - 50 + 60 * j, 800 - h, x - 20 + 60 * j, 840 - h, '#fff3c4', 4)
    rect(-200, 760, 740, 1160, '#6b6f80', 0, None)
    if raining: rain(n)

def rain(n, k=1.0):
    for i in range(40):
        x = (i * 73) % 760 - 110
        y = ((i * 131) + n * 900) % 1160 - 100
        line([(x, y), (x - 10, y + 40)], '#cfe8ff', 4)

def umbrella(x, y, s, flip=0.0, tilt=0.0):
    """flip 0 = normal dome, 1 = inside out cup."""
    tr(x, y, s)
    d = 1 - 2 * flip
    pts = [(-170 + 340 * i / 12, -150 - d * 110 * sin(3.14 * i / 12) + 30 * tilt * (i / 12 - .5)) for i in range(13)]
    poly(pts + [(170, -150 + 15 * tilt), (-170, -150 - 15 * tilt)], UMB)
    for i in (3, 6, 9): line([(0, -150), pts[i]], ink, 4)
    line([(0, -150), (0, 200)], ink, 8)
    curve((0, 200), (0, 230), (-30, 230), ink, 8)
    tr()

def held(x, y, s, us, flip=0.0, tilt=0.0):
    umbrella(x + 150 * s, y + 60 * s - 200 * us, us, flip, tilt)

def kid(x, y, s, n, m='grin', g=(0, 0), legs=0):
    actor(x, y, s, n, m, [(-140, 230), (150, 60)], gaze=g, legs=legs)

def hook(n):
    street(n)
    f = .5 + .5 * sin(n * 4)
    kid(230, 540, .75, n, 'shock', (0, -12))
    held(230, 540, .75, 1.0, f, sin(n * 3))
    speedlines(n, paper, 4, 300, 700)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'INSIDE OUT', 100 * k + 1, red)

def clouds(n):
    street(n, False, clamp((n - 1.3) / 1.2))
    kid(270, 460, .85, n, 'smile', (0, -12))

    k = pop((n - 1.6) / .25)
    if k > 0: label(270, 880, 'CLOUDY', 110 * k + 1, sky)

def starts(n):
    street(n)
    kid(270, 460, .85, n, 'worry', (0, -16))
    k = pop((n - 2.6) / .25)
    if k > 0: label(270, 220, 'RAIN', 140 * k + 1, sky)

def opens(n):
    street(n)
    u = ease((n - 3.6) / .4)
    kid(230, 480, .85, n, 'grin', (0, -12))
    held(230, 480, .85, .3 + .6 * u)
    if u >= 1: burst(320, 300, (n - 4.0) * 2, paper)
    k = pop((n - 3.8) / .25)
    if k > 0: label(270, 880, 'POP', 140 * k + 1, red)

def smart(n):
    rect(-200, -200, 740, 1160, '#7d8aa6', 0, None)
    rain(n)
    rect(80, 330, 460, 900, '#7d8aa6', 0, None)
    umbrella(270, 420, 1.1, 0)
    head(270, 560, 1.4, n, 'grin')
    for i in range(3): star(110 + 160 * i, 760 + 20 * sin(n * 6 + i), 22)
    k = pop((n - 5.0) / .25)
    if k > 0: label(270, 880, 'SO SMART', 110 * k + 1, gold)

def soaked(n):
    street(n)
    for i, (x, r) in enumerate([(130, 2), (400, 1)]):
        actor(x, 460, .7, n, 'sad', [(-130, 240), (130, 240)], role=r)
        for j in range(3): sweat(x - 60 + 60 * j, 340, n + j)
        oval(x, 760, 120, 16, '#9fd8ff', None)
    k = pop((n - 6.2) / .25)
    if k > 0: label(270, 220, 'SOAKED', 120 * k + 1, sky)

def windy(n):
    street(n)
    for i in range(5):
        u = (n * 1.5 + i * .2) % 1
        oval(-100 + 760 * u, 300 + 80 * i + 30 * sin(n * 5 + i), 22, 12, '#7bd36a')
    speedlines(n, paper, 8, 150, 800)
    kid(230, 480, .85, n, 'worry', (-16, -6))
    held(230, 480, .85, .9, 0, sin(n * 8) * .5)
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 880, 'WHOOSH', 120 * k + 1, paper)

def flipshot(n, start, word, back=False):
    street(n)
    u = ease((n - start) / .35)
    f = 1 - u if back else u
    kid(230, 480, .85, n, 'shock' if not back else 'angry', (0, -16))
    held(230, 480, .85, .9, f, sin(n * 8) * .4)
    speedlines(n, paper, 5, 150, 800)
    k = pop((n - start - .2) / .25)
    if k > 0: label(270, 880, word, 110 * k + 1, red if not back else grass)

def flip1(n): flipshot(n, FLIP, 'FLIPPED')
def flipback(n): flipshot(n, 10.5, 'FIXED', True)
def flip2(n): flipshot(n, 11.75, 'AGAIN')

def pulled(n):
    street(n)
    x = 120 + 260 * clamp((n - 12.8) / 1.8)
    umbrella(x + 120, 240, .6, 1, .6)
    actor(x, 470, .8, n, 'shock', [(-160, -60), (150, -140)], legs=40 * sin(n * 14), gaze=(16, -10))
    speedlines(n, paper, 6, 200, 800)
    k = pop((n - 13.0) / .25)
    if k > 0: label(270, 220, 'WHEEE', 120 * k + 1, sky)

def letgo(n):
    street(n)
    u = ease((n - 14.9) / .5)
    umbrella(366 + 120 * u, 260 - 160 * u, .6, 1, .6)
    actor(230, 470, .85, n, 'worry', [(-160, -100), (160, -100)], gaze=(16, -16))
    k = pop((n - 15.0) / .25)
    if k > 0: label(270, 880, 'LET GO', 110 * k + 1, red)

def flies(n):
    street(n)
    u = clamp((n - 15.8) / 1.0)
    umbrella(300 + 160 * u, 380 - 180 * u + 30 * sin(n * 6), .6 - .3 * u, 1, sin(n * 5))
    head(200, 760, .9, n, 'sad', gaze=(16, -16))
    k = pop((n - 16.0) / .25)
    if k > 0: label(270, 220, 'BYE', 140 * k + 1, red)

def onlywet(n):
    street(n)
    for x, r in ((80, 2), (420, 1)):
        actor(x, 500, .6, n, 'grin', [(-120, 240), (150, 60)], role=r)
        held(x, 500, .6, .6)
    actor(270, 480, .75, n, 'sad', [(-130, 240), (130, 240)])
    for j in range(3): sweat(210 + 60 * j, 360, n + j)
    oval(270, 760, 130, 16, '#9fd8ff', None)
    k = pop((n - 17.0) / .25)
    if k > 0: label(270, 880, 'ONLY YOU', 110 * k + 1, sky)

def endshot(n):
    rect(-200, -200, 740, 1160, '#7d8aa6', 0, None)
    rain(n)
    head(270, 480, 1.5, n, 'flat')
    for j in range(4): sweat(160 + 70 * j, 300, n + j)
    label(270, 870, 'SOAKED', 140, sky)

def hud(n):
    hudbadge(115, 62, 'WIND', '%d KM/H' % windspeed(n), 1, sea, 90)
    hudbadge(425, 62, 'DRY LEVEL', '%d%%' % dry(n), 1, red, 90)
    if n < 2.1:
        title(n, ['WHAT IF YOUR UMBRELLA', 'FLIPPED INSIDE OUT?'], .05, y=178, sizes=[34, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, clouds, (1, 270, 480)),
    (2.5, starts, (1, 270, 480)),
    (3.5, opens, (1, 270, 480)),
    (4.8, smart, (1, 270, 480)),
    (6.0, soaked, (1, 270, 480)),
    (7.6, windy, (1, 270, 480)),
    (8.9, flip1, (1, 270, 480)),
    (10.4, flipback, (1, 270, 480)),
    (11.6, flip2, (1, 270, 480)),
    (12.7, pulled, (1, 270, 480)),
    (14.8, letgo, (1, 270, 480)),
    (15.8, flies, (1, 270, 480)),
    (16.8, onlywet, (1, 270, 480)),
    (18.9, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.3, 3.4, 4.4, 5.3, 6.4, 7.3, 8.3, 9.3, 10.4, 11.4, 12.3, 13.1, 14.0, 14.6, 15.3, 16.0, 16.6, 17.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=FLIP, test='test' in sys.argv, sheet_times=times, hud=hud)
