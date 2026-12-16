"""Ep153: What if you tried to stay up until midnight on New Year's Eve?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = "What If You Tried to Stay Up Until Midnight on New Year's Eve"
SLEEP = 13.4

def clock(n):
    """minutes after 9 PM"""
    if n < 4.1: return 50 + n * 2.4
    if n < 6.1: return lerp(60, 120, (n - 4.1) / 2.0)
    if n < 8.15: return lerp(120, 170, (n - 6.1) / 2.05)
    if n < 10.2: return lerp(170, 179, (n - 8.15) / 2.05)
    if n < SLEEP + .5: return 179
    return 180
def tstr(n):
    m = int(clock(n)); h = 9 + m // 60
    return '12:00' if h >= 12 else '%d:%02d' % (h, m % 60)
def energy(n):
    if n < 6.1: return 100 - int(n * 2)
    if n < 8.9: return int(lerp(88, 20, (n - 6.1) / 2.8))
    if n < 10.2: return 60
    if n < SLEEP: return int(lerp(60, 3, (n - 10.2) / 3.2))
    return 0
def count(n):
    for t, v in ((12.39, 8), (11.92, 9), (11.45, 10)):
        if n >= t: return v
    return None

def room(n, fw=False):
    rect(-200, -200, 740, 1160, '#4a4378', 0, None)
    rect(330, 120, 500, 330, '#af633c', 10); rect(346, 136, 484, 314, '#151c44', 4)
    if fw:
        for i, (x, y) in enumerate(((390, 190), (450, 250), (370, 280))):
            burst(x, y, (n * 1.3 + i * .37) % 1, (gold, pink, sea)[i], 6, 40)
    for i in range(6): dot(40 + i * 85, 110, 9, (gold, pink, sea, red, lilac, grass)[i])
    line([(0, 104), (540, 104)], paper, 3)
    rect(-200, 820, 740, 1160, '#6a4a5a', 0, None)

def couch(y=650):
    rect(-20, y, 560, y + 160, '#d4537e', 30)
    rect(-40, y - 120, 560, y + 20, '#b84068', 30)

def hat(x, y, s, tilt=0):
    poly([(x - 40 * s + tilt, y - 120 * s), (x + 40 * s + tilt, y - 120 * s), (x + tilt * 2, y - 230 * s)], gold)
    dot(x + tilt * 2, y - 232 * s, 14 * s, pink)

def zzz(x, y, n):
    for i in range(3):
        u = (n * .8 + i / 3) % 1
        txt(x + 40 * u + i * 10, y - 120 * u, 'Z', 30 + 20 * i, paper, 'impact', ink)

def hook(n):
    room(n, True)
    j = 8 * sin(n * 9)
    actor(270, 470, .9, n, 'grin', [(-150, -80 + j), (150, -80 - j)])
    hat(270, 470, .9)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'STAY UP', 150 * k + 1, gold)

def ten(n):
    room(n)
    clockface(150, 290, 1.1, 10, 0)
    actor(370, 480, .7, n, 'grin', [(-150, -80 + 30 * sin(n * 10)), (150, -80)], legs=20 * sin(n * 8))
    hat(370, 480, .7)
    k = pop((n - 4.15) / .25)
    if k > 0: label(270, 880, '10 PM', 150 * k + 1, sea)

def great(n):
    room(n)
    j = 30 * abs(sin(n * 7))
    if n < 3.7: j -= 70
    actor(270, 420 - j, .9, n, 'grin', [(-150, -100), (150, -100)], legs=20 * sin(n * 14))
    hat(270, 420 - j, .9)
    k = pop((n - 5.15) / .25)
    if k > 0: label(270, 880, 'WIDE AWAKE', 100 * k + 1, gold)

def eleven(n):
    room(n)
    clockface(150, 290, 1.1, 11, 0)
    couch(660)
    actor(370, 500, .7, n, 'flat', [(-130, 240), (130, 240)])
    hat(370, 500, .7, 10)
    k = pop((n - 6.15) / .25)
    if k > 0: label(270, 880, '11 PM', 150 * k + 1, sea)

def heavy(n):
    room(n)
    b = ((n * 1.4) % 1) < .55
    actor(270, 430 + 10 * sin(n * 3), .95, n, 'sleep' if b else 'squint', [(-130, 240), (130, 240)])
    hat(270, 430, .95, 15)
    k = pop((n - 6.9) / .25)
    if k > 0: label(270, 880, 'HEAVY', 150 * k + 1, lilac)

def fifty(n):
    room(n)
    clockface(270, 400, 2.2, 11, 50)
    k = pop((n - 8.15) / .25)
    if k > 0: label(270, 880, '11:50', 150 * k + 1, red)

def slap(n):
    room(n)
    u = abs(sin(n * 16))
    actor(270, 430, .95, n, 'shock', [(-90 - 40 * u, 60), (90 + 40 * u, 60)])
    hat(270, 430, .95)
    if u > .7: burst(270, 470, .5, gold, 140, 200)
    k = pop((n - 8.9) / .25)
    if k > 0: label(270, 880, 'SLAP', 150 * k + 1, red)

def family(n):
    room(n, True)
    for x, r, s in ((90, 5, .6), (450, 3, .6)):
        actor(x, 430 + 10 * sin(n * 6 + x), s, n, 'talk' and 'grin', [(-150, -100), (150, -100)], role=r)
        hat(x, 430, s)
    actor(270, 470, .6, n, 'squint', [(-130, 240), (130, 240)])
    hat(270, 470, .6, 15)
    k = pop((n - 10.2) / .25)
    if k > 0: label(270, 880, 'COUNTDOWN', 110 * k + 1, gold)

def bignum(n):
    room(n, True)
    c = count(n) or 10
    t0 = {10: 11.45, 9: 11.92, 8: 12.39}[c]
    k = pop((n - t0) / .2)
    txt(270, 440, str(c), int(320 * k) + 1, gold, 'impact', ink, 10)
    b = ((n * 2) % 1) < .5
    actor(400, 720, .4, n, 'sleep' if b else 'squint', [(-130, 240), (130, 240)])
    hat(400, 720, .4, 10)

def nod(n):
    room(n, True)
    couch(660)
    d = min(1, max(0, (n - 12.9) / .5))
    actor(270, 480 + 30 * d, .85, n, 'sleep', [(-130, 240), (130, 240)], tilt=-12 * d)
    hat(270, 480 + 30 * d, .85, 20)
    k = pop((n - 12.95) / .25)
    if k > 0: label(270, 880, 'THREE...', 130 * k + 1, red)

def asleep(n):
    room(n, True)
    couch(660)
    actor(270, 520, .85, n, 'sleep', [(-130, 240), (130, 240)], tilt=-15)
    hat(270, 520, .85, 25)
    zzz(400, 400, n)
    if n > SLEEP + .5:
        for i, (x, y) in enumerate(((90, 260), (200, 200), (300, 300))):
            burst(x, y, (n * 1.2 + i * .33) % 1, (gold, pink, sea)[i], 10, 70)
        k2 = pop((n - SLEEP - .5) / .25)
        txt(200, 400, 'HAPPY NEW YEAR!', int(40 * k2) + 1, gold, 'impact', ink, 5)
    k = pop((n - SLEEP) / .2)
    if k > 0: label(270, 880, 'ZZZ', 150 * k + 1, lilac)

def hud(n):
    hudbadge(115, 62, 'TIME', tstr(n), 1, red, 90)
    hudbadge(425, 62, 'ENERGY', '%d%%' % energy(n), 1, sea, 90)
    if n < 3.65:
        title(n, ['WHAT IF YOU STAYED', 'UP UNTIL MIDNIGHT', "ON NEW YEAR'S?"], .05, y=178, sizes=[34, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.8, great, (1, 270, 480)),
    (3.95, ten, (1, 270, 480)),
    (5.0, great, (1, 270, 480)),
    (6.0, eleven, (1, 270, 480)),
    (6.8, heavy, (1, 270, 480)),
    (8.05, fifty, (1, 270, 480)),
    (8.8, slap, (1, 270, 480)),
    (10.1, family, (1, 270, 480)),
    (11.35, bignum, (1, 270, 480)),
    (12.8, nod, (1, 270, 480)),
    (13.35, asleep, (1, 270, 480)),
    (14.4, asleep, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.4, 3.5, 4.4, 5.4, 6.3, 7.2, 8.4, 9.3, 10.4, 11.0, 11.6, 12.1, 12.5, 13.1, 13.6, 14.1, 14.6, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=SLEEP, test='test' in sys.argv, sheet_times=times, hud=hud)
