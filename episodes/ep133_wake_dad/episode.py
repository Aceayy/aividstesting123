"""Ep133: What if you had to wake your dad up from his nap?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1

TITLE = 'What If You Had to Wake Your Dad Up from His Nap'
WAKE = 17.2

def tries(n): return sum(n >= t for t in (6.7, 8.45, 10.45, 15.1))
def snore(n):
    if n >= WAKE: return 0
    base = 60 if n < 9.4 else 85
    return int(base + 8 * sin(n * 5))

def room(n):
    rect(-200, -200, 740, 1160, '#d8e4ff', 0, None)
    rect(-200, 760, 740, 1160, '#b88a64', 0, None)
    rect(380, 120, 520, 260, '#ffe9b0', 8); line([(450, 120), (450, 260)], ink, 5); line([(380, 190), (520, 190)], ink, 5)

def couch(x, y, s=1):
    rect(x - 260 * s, y - 120 * s, x + 260 * s, y + 60 * s, '#c25a4a', 30)
    rect(x - 300 * s, y - 40 * s, x - 220 * s, y + 140 * s, '#a84a3c', 24)
    rect(x + 220 * s, y - 40 * s, x + 300 * s, y + 140 * s, '#a84a3c', 24)
    rect(x - 230 * s, y + 40 * s, x + 230 * s, y + 140 * s, '#d96a58', 20)

def zzz(x, y, n, s=1):
    for i in range(3):
        u = (n * .7 + i / 3) % 1
        txt(x + 40 * u * s + 20 * i * s, y - 120 * u * s, 'Z', int((30 + 30 * u) * s), '#5a6aa8', 'impact')

def dad(n, x, y, s, m='sleep', hands=None, talk=False):
    actor(x, y, s, n, m, hands, role=DAD, talk=talk)
    yy = y + s * (sin(n * 4) * 3)
    for d in (-1, 1): oval(x + d * 20 * s, yy + 36 * s, 22 * s, 8 * s, '#453448', None)

def sofa_scene(n, m='sleep', z=True, hands=None, kid=True, kidm='grin', kidhands=None, kidtalk=False):
    room(n)
    couch(250, 640, .9)
    dad(n, 230, 420, .7, m, hands)
    if z and m == 'sleep': zzz(320, 330, n)
    if kid: actor(440, 500, .55, n, kidm, kidhands, talk=kidtalk)

def hook(n):
    sofa_scene(n, kidhands=[(-200, 120), (120, 240)], kidm='squint')
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'WAKE UP', 130 * k + 1, red)

def sleepclose(n):
    room(n)
    couch(270, 760, 1.2)
    dad(n, 270, 520, .95)
    zzz(400, 420, n, 1.3)

def said(n):
    room(n)
    couch(270, 760, 1.2)
    dad(n, 270, 520, .95, 'smile', talk=n < 5.6)
    k = pop((n - 3.9) / .25)
    if k > 0:
        tr(270, 260, k); rect(-200, -45, 200, 45, paper, 20); txt(0, 0, 'WAKE ME AT 3', 40, ink, 'impact'); tr()

def three(n):
    room(n)
    clockface(270, 470, 2.4, 3, 0, n)
    k = pop((n - 5.95) / .2)
    if k > 0: label(270, 880, "IT'S 3", 140 * k + 1, gold)

def tap(n):
    room(n)
    line([(-200, 640), (600, 580)], ink, 150); line([(-200, 640), (600, 580)], '#485383', 136)
    j = 30 * abs(sin(n * 12))
    line([(420, 100), (330, 420 - j)], ink, 96); line([(420, 100), (330, 420 - j)], sea, 84)
    oval(320, 450 - j, 50, 46, '#ffb67d'); line([(300, 470 - j), (290, 520 - j)], ink, 34); line([(300, 470 - j), (290, 520 - j)], '#ffb67d', 24)
    k = pop((n - 6.7) / .25)
    if k > 0: label(270, 880, 'TAP TAP', 120 * k + 1, sea)

def nothing(n):
    sleepclose(n)
    k = pop((n - 7.95) / .2)
    if k > 0: label(270, 250, 'NOTHING', 120 * k + 1, red)

def saydad(n):
    sofa_scene(n, kidm='flat', kidtalk=True)
    k = pop((n - 8.45) / .25)
    if k > 0:
        tr(430, 300, k); rect(-100, -45, 100, 45, paper, 20); txt(0, 0, 'DAD?', 44, ink, 'impact'); tr()

def louder(n):
    room(n)
    couch(270, 760, 1.2)
    dad(n, 270, 520, .95, 'sleep', talk=True)
    for i in range(3):
        u = (n * 1.2 + i / 3) % 1
        txt(380 + 60 * u, 400 - 200 * u, 'Z', int(60 + 70 * u), red, 'impact')
    k = pop((n - 9.45) / .25)
    if k > 0: label(270, 880, 'LOUDER', 130 * k + 1, red)

def tv(x, y, s, on, n):
    rect(x - 200 * s, y - 130 * s, x + 200 * s, y + 130 * s, ink, 16)
    if on:
        cols = [red, gold, sea, lilac, pink]
        for i in range(5): rect(x - 180 * s + 72 * s * i, y - 110 * s, x - 108 * s + 72 * s * i, y + 110 * s, cols[(i + int(n * 6)) % 5], 0, None)
    else:
        rect(x - 180 * s, y - 110 * s, x + 180 * s, y + 110 * s, '#2a2540', 0, None)
    line([(x - 60 * s, y + 130 * s), (x - 90 * s, y + 200 * s)], ink, 8); line([(x + 60 * s, y + 130 * s), (x + 90 * s, y + 200 * s)], ink, 8)

def tvon(n):
    room(n)
    tv(270, 470, 1.1, n > 10.6, n)
    k = pop((n - 10.6) / .25)
    if k > 0: label(270, 880, 'TV ON', 140 * k + 1, gold)

def remote(n, start):
    room(n)
    couch(250, 760, 1.0)
    u = ease((n - 12.0) / .6)
    dad(n, 230, 530, .8, 'sleep', [(-120, 240), (lerp(120, 300, u), lerp(240, 60, u))])
    rx, ry = 230 + .8 * lerp(120, 300, u), 530 + .8 * lerp(240, 60, u)
    rect(rx - 18, ry - 60, rx + 18, ry + 10, ink, 8); dot(rx, ry - 40, 7, red)
    zzz(330, 430, n)
    k = pop((n - start) / .25)
    if k > 0: label(270, 250, 'CLICK', 130 * k + 1, red)

def remote1(n): remote(n, 13.0)

def tvoff(n):
    room(n)
    tv(270, 470, 1.1, False, n)
    k = pop((n - 13.35) / .25)
    if k > 0: label(270, 880, 'OFF', 150 * k + 1, red)

def still(n):
    sleepclose(n)
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 250, 'STILL ASLEEP', 100 * k + 1, sea)

def chips(n):
    room(n)
    actor(270, 470, .9, n, 'grin', [(-130, 240), (150, 120)], talk=n < 16.9)
    tr(270 + 135, 470 + 90, 1.0)
    poly([(-60, -90), (60, -90), (70, 90), (-70, 90)], gold)
    txt(0, 0, 'CHIPS', 26, red, 'impact')
    tr()
    k = pop((n - 15.15) / .25)
    if k > 0:
        tr(270, 250, k); rect(-230, -45, 230, 45, paper, 20); txt(0, 0, "I'M EATING YOUR CHIPS", 32, ink, 'impact'); tr()

def awake(n, z):
    room(n)
    couch(270, 760, 1.2)
    dad(n, 270, 520, .95, 'shock', [(-130, 240), (150, -220)])
    burst(270, 520, n, gold, 160, 260)
    k = pop((n - WAKE) / .2)
    if k > 0: label(270, 880, 'AWAKE', 150 * k + 1, red)

def awake1(n): awake(n, 1)

def awake2(n):
    room(n)
    couch(270, 760, 1.2)
    j = 60 * abs(sin((n - 18.2) * 4))
    dad(n, 270, 480 - j, .95, 'shock', [(-160, -200), (160, -200)])
    for i in range(6): star(80 + 76 * i, 250 + 30 * sin(n * 5 + i), 16, gold)
    label(270, 880, 'AWAKE', 150, red)

def hud(n):
    hudbadge(115, 62, 'TRIES', '%d' % tries(n), 1, sea, 90)
    hudbadge(425, 62, 'SNORE', '%d DB' % snore(n), 1, red, 90)
    if n < 3.4:
        title(n, ['WHAT IF YOU HAD TO', 'WAKE YOUR DAD UP', 'FROM HIS NAP?'], .05, y=178, sizes=[34, 36, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, sleepclose, (1, 270, 480)),
    (3.0, said, (1, 270, 480)),
    (4.6, said, (1.2, 270, 520)),
    (5.9, three, (1, 270, 480)),
    (6.6, tap, (1, 270, 480)),
    (7.9, nothing, (1, 270, 480)),
    (8.4, saydad, (1, 270, 480)),
    (9.4, louder, (1, 270, 480)),
    (10.4, tvon, (1, 270, 480)),
    (11.95, remote1, (1, 270, 480)),
    (13.3, tvoff, (1, 270, 480)),
    (14.3, still, (1, 270, 480)),
    (15.05, chips, (1, 270, 480)),
    (17.1, awake1, (1, 270, 480)),
    (18.2, awake2, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.8, 3.5, 5.0, 6.2, 7.0, 8.1, 8.8, 9.8, 11.0, 12.6, 13.6, 14.5, 15.5, 16.5, 17.4, 18.0, 18.5, 18.9, 19.1]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=WAKE, test='test' in sys.argv, sheet_times=times, hud=hud)
