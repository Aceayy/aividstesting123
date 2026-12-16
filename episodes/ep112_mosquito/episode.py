"""Ep112: What if a mosquito got in your room at night?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If a Mosquito Got in Your Room at Night'
SMACK = 15.6
FLIPS = [3.3, 6.94, 8.96, 12.53]

def flips(n): return sum(1 for f in FLIPS if n >= f)
def dark(n): return flips(n) % 2 == 1 and n < 12.53

def bites(n):
    return 1 + int(n / 4.5) + (2 if n > 16.5 else 0)

def bug(x, y, s, n, full=False):
    tr(x, y, s)
    for d in (-1, 1):
        oval(d * 30, -40 + 6 * sin(n * 60), 34, 16, '#e8f4ff', ink, 3)
    line([(-50, 0), (40, 0)], '#59586e', 10)
    oval(-40, 0, 30 if full else 16, 22 if full else 10, red if full else '#7a7990', ink, 3)
    oval(48, -2, 14, 12, '#59586e', ink, 3)
    line([(60, 2), (100, 18)], ink, 3)
    for i in range(3): line([(-10 + 15 * i, 4), (-24 + 15 * i, 40)], ink, 3)
    dot(52, -6, 4, red)
    tr()

def room(n, d=None):
    d = dark(n) if d is None else d
    bedroom(n, night=True)
    rect(-200, 640, 740, 1160, '#7f6ad0', 10)
    rect(-200, 620, 740, 680, paper, 14)
    if d: rect(-200, -200, 740, 1160, '#0b0d22', 0, None)

def bedkid(n, m='sleep', x=270, y=560, s=.8):
    head(x, y, s, n, m)
    rect(x - 200 * s, y + 80 * s, x + 260 * s, y + 160 * s, '#7f6ad0', 20)

def darkeyes(x, y, s, n, look=0):
    for d in (-1, 1):
        oval(x + d * 40 * s, y, 22 * s, 26 * s, paper, None)
        dot(x + d * 40 * s + look * 8 * s, y, 9 * s, ink)

def hook(n):
    room(n, False)
    bedkid(n, 'squint', 270, 640, .9)
    bug(270 + 80 * sin(n * 3), 380 + 40 * cos(n * 5), 2.0, n)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'BZZZZZ', 110 * k + 1, red)

def lookaround(n):
    room(n, False)
    bedkid(n, 'worry', 270, 560, .95)
    bug(440 + 30 * sin(n * 9), 300 + 20 * cos(n * 7), .6, n)
    k = pop((n - 1.6) / .25)
    if k > 0: label(270, 880, 'BEDTIME', 110 * k + 1, lilac)

def lightoff(n):
    room(n)
    if dark(n): darkeyes(270, 560, 1.4, n, sin(n * 4))
    else: bedkid(n, 'smile', 270, 560, .95)
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 880, 'LIGHTS OFF', 100 * k + 1, sky)

def ear(n):
    rect(-200, -200, 740, 1160, '#0b0d22', 0, None)
    rect(-200, 640, 740, 1160, '#7f6ad0', 10)
    head(300, 520, 1.5, n, 'shock', gaze=(-16, 0))
    bug(110 + 20 * sin(n * 20), 380 + 15 * cos(n * 17), 1.1, n)
    for i in range(3):
        r = 30 + i * 30 + (n * 80) % 30
        curve((110 - r, 300), (80 - r, 380), (110 - r, 460), gold, 5)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 880, 'BZZZ', 140 * k + 1, gold)

def lighton(n):
    room(n)
    actor(270, 440, .85, n, 'angry', [(-150, 220), (170, -60)])
    burst(270, 300, (n - 6.94) * 2, gold)
    k = pop((n - 7.1) / .25)
    if k > 0: label(270, 220, 'LIGHTS ON', 100 * k + 1, gold)

def nothing(n):
    room(n)
    actor(200, 440, .85, n, 'squint', [(-150, 220), (170, 220)], gaze=(16 * sin(n * 6), 0))
    k = pop((n - 8.5) / .25)
    if k > 0: label(270, 220, 'NOTHING', 120 * k + 1, sea)

def offagain(n):
    room(n)
    if dark(n): darkeyes(270, 520, 1.4, n, -1)
    else: actor(200, 440, .85, n, 'squint')
    if n > 9.6:
        bug(420 + 30 * sin(n * 9), 380, .7, n)
    k = pop((n - 9.7) / .25)
    if k > 0: label(270, 880, 'BUZZ', 140 * k + 1, red)

def shoe(x, y, s, tilt=0):
    tr(x, y, s)
    poly([(-90, 0), (70, 0 + tilt), (90, -40 + tilt), (-30, -60), (-90, -50)], '#d8463f')
    rect(-90, -6, 90, 12 + tilt, paper, 6)
    tr()

def waiting(n):
    room(n)
    darkeyes(230, 500, 1.2, n, sin(n * 3))
    shoe(380, 380 + 10 * sin(n * 4), 1.0)
    k = pop((n - 10.3) / .25)
    if k > 0: label(270, 880, 'READY', 120 * k + 1, red)

def flash(n):
    room(n, False)
    burst(270, 480, (n - 12.53) * 3, paper, 80, 400)
    actor(270, 440, .9, n, 'shock', [(-150, 220), (170, -80)])
    shoe(270 + 170 * .9, 440 - 120, .8)
    k = pop((n - 12.6) / .25)
    if k > 0: label(270, 880, 'LIGHTS ON', 100 * k + 1, gold)

def forehead(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 520, 1.6, n, 'worry', gaze=(0, -16))
    bug(260, 300, .9, n)
    k = pop((n - 13.4) / .25)
    if k > 0: label(270, 880, 'ON YOUR HEAD', 90 * k + 1, red)

def swing(n):
    room(n, False)
    u = ease((n - 14.8) / .5)
    actor(270, 440, .9, n, 'angry', [(-150, 220), (lerp(170, 40, u), lerp(-160, -100, u))])
    shoe(270 + lerp(170, 40, u) * .9, 440 + lerp(-200, -130, u) * .9, .8)
    speedlines(n, paper, 4, 200, 500)
    k = pop((n - 14.9) / .25)
    if k > 0: label(270, 880, 'SWING', 120 * k + 1, red)

def smack(n):
    rect(-200, -200, 740, 1160, '#ff9b9b', 0, None)
    head(270, 500, 1.5, n, 'sleep')
    poly([(200, 300), (340, 300), (330, 360), (210, 360)], '#d8463f', None)
    for i in range(4):
        a = n * 5 + i * 1.57
        star(270 + 160 * cos(a), 280 + 40 * sin(a), 20)
    k = pop((n - SMACK) / .2)
    if k > 0: label(270, 880, 'SMACK', 140 * k + 1, red)

def away(n):
    room(n, False)
    u = clamp((n - 16.5) / 1.5)
    actor(150, 460, .8, n, 'sad', gaze=(16, -10))
    oval(150, 340, 30, 18, '#ff8a8a', None)
    bug(lerp(250, 470, u), lerp(420, 200, u) + 20 * sin(n * 6), 1.0, n, True)
    k = pop((n - 16.8) / .25)
    if k > 0: label(270, 880, 'FULL', 150 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.5, n, 'flat')
    for bx, by in ((-60, -100), (70, 60), (-90, 80)): oval(270 + bx, 480 + by, 22, 18, '#ff8a8a', None)
    label(270, 870, 'ROUND TWO', 110, red)

def hud(n):
    hudbadge(115, 62, 'BITES', str(bites(n)), 1, red, 90)
    hudbadge(425, 62, 'LIGHT FLIPS', str(flips(n)), 1, gold, 90)
    if n < 2.85:
        title(n, ['WHAT IF A MOSQUITO GOT', 'IN YOUR ROOM AT NIGHT?'], .05, y=178, sizes=[34, 36], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, lookaround, (1, 270, 480)),
    (3.0, lightoff, (1, 270, 480)),
    (4.7, ear, (1, 270, 480)),
    (6.8, lighton, (1, 270, 480)),
    (8.4, nothing, (1, 270, 480)),
    (8.9, offagain, (1, 270, 480)),
    (10.1, waiting, (1, 270, 480)),
    (12.4, flash, (1, 270, 480)),
    (13.2, forehead, (1, 270, 480)),
    (14.7, swing, (1, 270, 480)),
    (15.5, smack, (1, 270, 480)),
    (16.5, away, (1, 270, 480)),
    (18.1, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.0, 3.2, 4.3, 5.2, 6.4, 7.5, 8.3, 9.2, 10.0, 10.9, 11.6, 12.3, 13.2, 13.8, 14.4, 15.0, 15.8, 16.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=SMACK, test='test' in sys.argv, sheet_times=times, hud=hud)
