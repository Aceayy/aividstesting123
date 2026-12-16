"""Ep121: What if your bubble gum bubble got way too big?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Bubble Gum Bubble Got Way Too Big'
POP = 11.85
GUM = '#ff7fbf'

def size(n):
    if n < 1.3: return 30 + n * 40
    if n < 3.3: return 5
    if n < POP: return 5 + (n - 3.3) * 9
    return 0

def sticky(n):
    if n < POP: return int(n * 2)
    return min(100, int(25 + (n - POP) * 30))

def bubble_(x, y, s, r):
    rr = r * s
    oval(x, y + rr * .95, rr, rr, GUM, '#d94f97', 5)
    oval(x - rr * .4, y + rr * .6, rr * .18, rr * .12, '#ffd1ea', None)

def kid(x, y, s, n, m='squint', r=0.0, g=(0, 0)):
    head(x, y, s, n, m, gaze=g)
    if r > 0: bubble_(x, y + 58 * s, 1, r * 4 * s)

def goo(x, y, s, n, parts=3):
    spots = [(-60, 60, 40, 30), (70, 50, 40, 32), (0, 85, 60, 30), (-50, -120, 60, 40), (50, -130, 60, 40),
             (-45, -50, 40, 14), (45, -50, 40, 14)]
    for dx, dy, rx, ry in spots[:parts]:
        oval(x + dx * s, y + dy * s, rx * s, ry * s, GUM, None)

def room(n):
    rect(-200, -200, 740, 1160, '#bfe8d6', 0, None)
    rect(-200, 760, 740, 1160, '#8fcfb0', 0, None)

def hook(n):
    room(n)
    kid(270, 380, 1.2, n, 'squint', size(n) / 30 * 18)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'TOO BIG', 130 * k + 1, GUM)

def friendshock(n):
    room(n)
    head(270, 480, 1.5, n, 'shock', role=2)
    k = pop((n - 1.5) / .25)
    if k > 0: label(270, 870, 'NO WAY', 120 * k + 1, red)

def start(n):
    room(n)
    kid(270, 400, 1.3, n, 'squint', size(n))
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 880, 'BLOW', 140 * k + 1, GUM)

def bigger(n):
    room(n)
    kid(270, 380, 1.2, n, 'squint', size(n))
    k = pop((n - 4.4) / .25)
    if k > 0: label(270, 900, 'BIGGER', 130 * k + 1, GUM)

def headsize(n):
    room(n)
    kid(270, 330, 1.0, n, 'squint', size(n))
    k = pop((n - 5.8) / .25)
    if k > 0: label(270, 900, 'BIGGER THAN YOUR HEAD', 60 * k + 1, red)

def cheer(n):
    room(n)
    for i, (x, r) in enumerate([(110, 2), (430, 1)]):
        actor(x, 430 + 20 * abs(sin(n * 10 + i)), .65, n, 'grin', [(-130, -100), (130, -100)], role=r)
    k = pop((n - 7.5) / .25)
    if k > 0: label(270, 220, 'GO GO GO', 120 * k + 1, gold)

def keepgoing(n):
    room(n)
    kid(270, 280, .85, n, 'angry', size(n))
    sweat(400, 200, n)
    k = pop((n - 8.8) / .25)
    if k > 0: label(270, 900, 'KEEP GOING', 100 * k + 1, sea)

def beach(x, y, r, n):
    oval(x, y, r, r, paper)
    for i, c in enumerate([red, sky, gold]):
        a = i * 2.09 + n
        poly([(x, y), (x + r * cos(a), y + r * sin(a)), (x + r * cos(a + .9), y + r * sin(a + .9))], c, None)
    oval(x, y, r, r, None if False else (0, 0, 0, 0), ink, 5) if False else None

def beachball(n):
    room(n)
    kid(200, 260, .75, n, 'squint', size(n))
    beach(440, 640, 110, n)
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 900, 'BEACH BALL SIZE', 80 * k + 1, gold)

def popshot(n):
    rect(-200, -200, 740, 1160, GUM, 0, None)
    burst(270, 480, (n - POP) * 3, paper, 60, 420)
    for i in range(12):
        a = i * .52
        r = 60 + (n - POP) * 600
        oval(270 + r * cos(a), 480 + r * sin(a), 26, 18, '#d94f97', None)
    k = pop((n - POP) / .2)
    if k > 0: label(270, 480, 'POP', 200 * k + 1, paper)

def covered(n):
    room(n)
    head(270, 480, 1.5, n, 'shock')
    goo(270, 480, 1.5, n, 3)
    k = pop((n - 12.9) / .25)
    if k > 0: label(270, 880, 'WHOLE FACE', 110 * k + 1, GUM)

def hairshot(n):
    room(n)
    head(270, 560, 1.6, n, 'worry', gaze=(0, -16))
    goo(270, 560, 1.6, n, 5)
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 220, 'YOUR HAIR', 110 * k + 1, GUM)

def brows(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 520, 2.0, n, 'sad', gaze=(0, -16))
    goo(270, 520, 2.0, n, 7)
    k = pop((n - 15.2) / .25)
    if k > 0: label(270, 880, 'EYEBROWS', 120 * k + 1, red)

def snap(n):
    room(n)
    actor(270, 440, .95, n, 'grin', [(-150, 220), (150, -60)], role=2)
    phone(270 + 150 * .95, 440 - 60 * .95 - 40, 1.0)
    if n < 16.2: rect(-200, -200, 740, 1160, paper, 0, None)
    k = pop((n - 16.0) / .25)
    if k > 0: label(270, 880, 'SNAP', 150 * k + 1, gold)

def photo(n):
    rect(-200, -200, 740, 1160, '#bfe8d6', 0, None)
    rect(90, 160, 450, 820, ink, 40)
    rect(110, 200, 430, 780, '#bfe8d6', 20)
    head(270, 470, 1.0, n, 'flat')
    goo(270, 470, 1.0, n, 7)
    txt(270, 720, 'NEW PROFILE PIC', 28, ink, 'impact')
    label(270, 900, 'SAVED FOREVER', 90, red)

def hud(n):
    hudbadge(115, 62, 'BUBBLE', '%d CM' % size(n), 1, GUM, 90)
    hudbadge(425, 62, 'STICKY', '%d%%' % sticky(n), 1, sea, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOUR BUBBLE GUM', 'BUBBLE GOT WAY TOO BIG?'], .05, y=178, sizes=[34, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, friendshock, (1, 270, 480)),
    (2.8, start, (1, 270, 480)),
    (4.2, bigger, (1, 270, 480)),
    (5.5, headsize, (1, 270, 480)),
    (7.3, cheer, (1, 270, 480)),
    (8.6, keepgoing, (1, 270, 480)),
    (9.6, beachball, (1, 270, 480)),
    (11.7, popshot, (1, 270, 480)),
    (12.7, covered, (1, 270, 480)),
    (14.3, hairshot, (1, 270, 480)),
    (15.0, brows, (1, 270, 480)),
    (15.8, snap, (1, 270, 480)),
    (17.0, photo, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.5, 3.4, 4.2, 5.0, 5.9, 6.6, 7.4, 8.2, 9.0, 9.8, 10.4, 11.0, 11.6, 12.4, 13.1, 13.8, 14.6, 15.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=POP, test='test' in sys.argv, sheet_times=times, hud=hud)
