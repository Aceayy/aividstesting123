"""Ep92: What if your hoodie string got pulled out?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Hoodie String Got Pulled Out'
SKIN = ROLES[0][0]
SHIRT = ROLES[0][2]
GONE = 7.9
BACK = 15.4
STEAL = 17.3

def lens(n):
    if n < 2.4: u = n / 2.4; return 20 - 8 * u, 20 + 8 * u
    if n < 3.9: return 6, 34
    if n < 5.0: u = ease(clamp((n - 3.9) / .5)); return 6 + 28 * u, 34 - 28 * u
    if n < 6.6: return 34, 6
    if n < GONE: u = ease(clamp((n - 6.6) / .5)); return 34 - 34 * u, 6 + 34 * u
    if n < 11.7: return 0, 0
    if n < BACK: u = clamp((n - 11.7) / 2.6); return 20 * u, 0
    if n < STEAL: return 20, 20
    return 0, 0

def kid(x, y, s, n, m, gaze=(0, 0), hands=None, strings=True):
    oval(x, y - 10 * s, 150 * s, 140 * s, SHIRT)
    actor(x, y, s, n, m, hands or [(-130, 250), (130, 250)], gaze=gaze)
    if strings:
        L, R = lens(n)
        for d, ln in ((-1, L), (1, R)):
            if ln <= 0: continue
            sx, sy = x + d * 45 * s, y + 150 * s
            ey = sy + ln * 7 * s
            line([(sx, sy), (sx + 4 * s * sin(n * 3 + d), ey)], paper, int(8 * s) + 1)
            rect(sx - 6 * s, ey, sx + 6 * s, ey + 20 * s, ink, 3)
    for d in (-1, 1): dot(x + d * 45 * s, y + 150 * s, 7 * s, ink)

def hook(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    kid(270, 440, 1.0, n, 'worry', (0, 14), [(-130, 250), (60, 150 + 60 * lens(n)[1] / 30)])

def chest(n, lab=None, t0=0, col=red, hand=None):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    kid(270, 230, 1.3, n, 'worry', (0, 14), [(-130, 300), hand or (130, 300)])
    if lab:
        k = pop((n - t0) / .25)
        if k > 0: label(270, 880, lab, 80 * k + 1, col)

def short1(n): chest(n, 'ONE SIDE SHORT', 2.6)
def pull1(n): chest(n, 'PULL THE OTHER', 3.95, sea, (-45, 160 + 7 * lens(n)[0]))
def short2(n): chest(n, 'NOW THIS SIDE', 5.2)
def pull2(n): chest(n, 'PULL AGAIN', 6.65, sea, (45, 160 + 7 * lens(n)[1]))

def gone(n):
    chest(n)
    k = pop((n - GONE) / .25)
    if k > 0: label(270, 880, 'GONE', 130 * k + 1, red)

def channel(n, pin_u=None, lab=None, t0=0, col=red):
    rect(-200, -200, 740, 1160, SHIRT, 0, None)
    curve((40, 820), (270, -60), (500, 820), '#0e8a84', 60)
    curve((40, 820), (270, -60), (500, 820), '#0a6a66', 30)
    for i in range(12):
        u = i / 12
        x = (1 - u) ** 2 * 40 + 2 * (1 - u) * u * 270 + u * u * 500
        y = (1 - u) ** 2 * 820 + 2 * (1 - u) * u * (-60) + u * u * 820
        dot(x, y, 6, paper)
    if pin_u is not None:
        u = pin_u
        x = (1 - u) ** 2 * 40 + 2 * (1 - u) * u * 270 + u * u * 500
        y = (1 - u) ** 2 * 820 + 2 * (1 - u) * u * (-60) + u * u * 820
        oval(x, y, 40, 30, '#0e8a84')
        dot(x, y, 14, '#c9c9d9')
    if lab:
        k = pop((n - t0) / .25)
        if k > 0: label(270, 880, lab, 80 * k + 1, col)

def inside(n): channel(n, None, 'INSIDE THE HOOD', 9.0, gold)

def pin(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    a = .2 * sin(n * 3)
    line([(120, 560), (420, 400)], '#9aa0b4', 14)
    line([(120, 560), (400, 470)], '#9aa0b4', 14)
    oval(110, 565, 30, 30, None, '#9aa0b4', 12)
    rect(380, 380, 450, 490, '#c9c9d9', 14)
    k = pop((n - 10.6) / .25)
    if k > 0: label(270, 860, 'SAFETY PIN', 100 * k + 1, sea)

def push(n): channel(n, clamp((n - 11.7) / 2.6), 'PUSH IT THROUGH', 11.8, gold)
def inch(n):
    channel(n, clamp((n - 11.7) / 2.6))
    i = int((n - 12.85) * 4) + 1
    label(270, 850, f'INCH {i}', 110, gold)

def later(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    clockface(270, 470, 3.0, 0, int((n - 14.3) * 25) % 60, n)
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 860, '20 MIN LATER', 86 * k + 1, gold)

def back(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    kid(270, 420, .9, n, 'grin', (0, 0))
    if n > BACK: burst(270, 600, (n - BACK) * 2, gold)
    k = pop((n - BACK) / .25)
    if k > 0: label(270, 210, "IT'S BACK", 100 * k + 1, sea)

def sneak(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    kid(330, 420, .8, n, 'grin', (0, 0))
    actor(80 + (n - 16.35) * 60, 520, .55, n, 'grin', [(-110, 240), (200, 0)], role=4, gaze=(16, 0))

def steal(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    kid(360, 420, .8, n, 'shock', (-16, 0))
    u = clamp((n - STEAL) / .6)
    bx = 150 - 300 * u
    actor(bx, 520, .55, n, 'grin', [(-110, 240), (-180, 60)], role=4, gaze=(-16, 0))
    line([(bx - 100, 550), (bx + 200 - 100 * u, 560)], paper, 7)
    k = pop((n - STEAL) / .25)
    if k > 0: label(270, 880, 'AGAIN?!', 110 * k + 1, red)

def nooo(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(-16, 0))
    label(270, 860, 'NOOO', 130, red)

def hud(n):
    L, R = lens(n)
    hudbadge(115, 62, 'LEFT', f'{int(L)} CM', 1, sea, 90)
    hudbadge(425, 62, 'RIGHT', f'{int(R)} CM', 1, red, 90)
    if n < 2.45:
        title(n, ['WHAT IF YOUR HOODIE', 'STRING GOT PULLED OUT?'], .05, y=178, sizes=[42, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.2, 270, 520)),
    (2.45, short1, (1, 270, 480)),
    (3.8, pull1, (1, 270, 480)),
    (5.1, short2, (1, 270, 480)),
    (6.5, pull2, (1, 270, 480)),
    (7.8, gone, (1, 270, 480)),
    (8.85, inside, (1, 270, 480)),
    (10.35, pin, (1, 270, 480)),
    (11.65, push, (1, 270, 480)),
    (12.85, inch, (1.1, 270, 500)),
    (14.3, later, (1, 270, 480)),
    (15.3, back, (1, 270, 480)),
    (16.35, sneak, (1, 270, 480)),
    (17.0, steal, (1, 270, 480)),
    (18.3, nooo, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.3, 3.1, 3.8, 4.6, 5.3, 6.1, 6.9, 7.7, 8.5, 9.3, 10.1, 10.9, 11.7, 12.5, 13.3, 14.2, 15.0, 16.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=STEAL, test='test' in sys.argv, sheet_times=times, hud=hud)
