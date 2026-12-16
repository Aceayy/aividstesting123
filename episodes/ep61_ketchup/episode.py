"""Ep61: What if the ketchup wouldn't come out?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = "What If the Ketchup Wouldn't Come Out"
SKIN = ROLES[0][0]
KET = '#e2342b'
BOOM = 12.86

def diner(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    for i in range(-3, 12): rect(i * 80, -200, i * 80 + 40, 1160, '#a9dcf7', 0, None)
    rect(-200, 760, 740, 1160, '#ffcf6a', 0)

def plate(x, y, s, n):
    oval(x, y, 190 * s, 50 * s, paper)
    oval(x, y, 140 * s, 32 * s, '#f3f3f3', None)
    for i in range(7):
        fx = x - 110 * s + i * 36 * s
        rect(fx, y - 60 * s - (i % 3) * 10 * s, fx + 16 * s, y + 6 * s, '#ffd04a', 4)

def bottle(x, y, s, bulge=0, splurt=False):
    # upside down: cap at the bottom
    w = (70 + 30 * bulge) * s
    rect(x - w, y - 170 * s, x + w, y + 60 * s, KET, 40 * s)
    rect(x - 40 * s, y + 50 * s, x + 40 * s, y + 110 * s, paper, 12 * s)
    poly([(x - 16 * s, y + 108 * s), (x + 16 * s, y + 108 * s), (x, y + 140 * s)], paper)
    rect(x - 45 * s, y - 100 * s, x + 45 * s, y - 20 * s, paper, 10 * s, None)
    label(x, y - 60 * s, 'KETCHUP', int(22 * s) + 1, KET)

def shakelines(x, y, n, k=1):
    for i in (-1, 1):
        for j in range(3):
            xx = x + i * (110 + j * 22) * k
            line([(xx, y - 60 * k + j * 10), (xx, y + 60 * k - j * 10)], ink, 5)

def hook(n):
    diner(n)
    dx = 50 * sin(n * 28)
    actor(190, 450, .8, n, 'worry', [(160 + dx * .6, 0), (230 + dx * .6, 40)], gaze=(14, 0))
    bottle(400 + dx * .6, 420, .7)
    shakelines(400, 420, n, .8)
    plate(270, 840, .9, n)

def shake(n):
    diner(n)
    dx = 60 * sin(n * 30)
    actor(190, 470, .85, n, 'squint', [(160 + dx, 0), (230 + dx, 40)], gaze=(14, 0))
    bottle(400 + dx * .8, 430, .72)
    shakelines(400 + dx * .8, 430, n, .8)
    plate(270, 850, .9, n)
    k = pop((n - 2.5) / .25)
    if k > 0: label(270, 230, 'SHAKE', 80 * k + 1, gold)

def nothing(n, t0):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    head(270, 470, 1.25, n, 'flat', gaze=(0, 18))
    bottle(270, 760, .6)
    k = pop((n - t0) / .25)
    if k > 0: label(270, 880, 'NOTHING', 86 * k + 1, paper)

def nothing1(n): nothing(n, 3.6)
def nothing2(n): nothing(n, 6.0)

def tap(n):
    diner(n)
    hit = abs(sin(n * 14))
    bottle(270, 470, 1.1)
    oval(270, 470 - 190 - 40 * hit, 80, 50, SKIN)
    for i in range(3): line([(200 + i * 70, 230 - 40 * hit), (200 + i * 70, 200 - 40 * hit)], ink, 5)
    if hit > .9: burst(270, 290, .5, gold, 30, 90)
    plate(270, 850, .8, n)
    k = pop((n - 4.6) / .25)
    if k > 0: label(270, 140 + 90, 'TAP THE BOTTOM', 60 * k + 1, paper)

def squeeze(n):
    rect(-200, -200, 740, 1160, '#ffd2c8', 0, None)
    b = .5 + .5 * sin(n * 10)
    head(270, 300, .9, n, 'squint', gaze=(0, 18))
    bottle(270, 640, 1.0, bulge=-.35 * b)
    oval(270 - 105 + 30 * b, 600, 55, 70, SKIN)
    oval(270 + 105 - 30 * b, 600, 55, 70, SKIN)
    sweat(380, 230, n, 1)
    k = pop((n - 7.0) / .25)
    if k > 0: label(270, 880, 'BOTH HANDS', 76 * k + 1, paper)

def squeeze2(n):
    rect(-200, -200, 740, 1160, '#ff9e8a', 0, None)
    b = .5 + .5 * sin(n * 14)
    bottle(270, 520, 1.4, bulge=-.4 * b)
    oval(270 - 140 + 40 * b, 470, 70, 90, SKIN)
    oval(270 + 140 - 40 * b, 470, 70, 90, SKIN)
    for i in range(6): star(60 + i * 84, 250 + 30 * sin(n * 9 + i), 14)
    label(270, 880, 'SQUEEEEZE', 80, gold)

def still(n):
    diner(n)
    actor(190, 470, .85, n, 'sad', [(160, 0), (230, 40)], gaze=(14, 0))
    bottle(400, 430, .7)
    plate(270, 850, .9, n)
    k = pop((n - 9.2) / .25)
    if k > 0: label(270, 230, 'STILL NOTHING', 66 * k + 1, red)

def windup(n):
    diner(n)
    u = ease(clamp((n - 10.6) / 1.2))
    actor(200, 480, .85, n, 'angry', [(-60, -40), (lerp(140, 260, u), lerp(60, -260, u))], gaze=(14, 0))
    bottle(400, 420, .8)
    speedlines(n, '#ffffff', 10, 150, 700, 60)
    k = pop((n - 10.7) / .25)
    if k > 0: label(270, 880, 'ONE LAST SMACK', 64 * k + 1, paper)

def smack(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    bottle(270, 520, 1.3)
    oval(270, 230, 110, 70, SKIN)
    burst(270, 300, (n - 12.0) % .5 + .2, red, 50, 200)
    label(270, 880, 'SMACK!', 110, red)

def explode(n):
    u = ease(clamp((n - BOOM) / .5))
    diner(n)
    actor(190, 470, .85, n, 'shock', [(160, 0), (230, 40)], gaze=(0, 0))
    bottle(400, 430, .7)
    for i in range(14):
        a = i * .45
        r = 520 * u
        dot(270 + r * cos(a) * 1.1, 420 + r * sin(a) * .9, 40 + 10 * (i % 3), KET)
    rect(-200, 960 - 260 * u, 740, 1160, KET, 0, None)
    k = pop((n - 13.0) / .25)
    if k > 0: label(270, 230, 'ALL OF IT', 86 * k + 1, paper)

def atonce(n):
    rect(-200, -200, 740, 1160, KET, 0, None)
    head(270, 470, 1.3, n, 'shock', gaze=(0, 0))
    for i in range(9):
        dot(90 + i * 45, 240 + 30 * sin(i * 2.1), 30, '#b81e18')
    dot(80, 520, 30, '#b81e18'); dot(470, 600, 26, '#b81e18')
    k = pop((n - 14.6) / .25)
    if k > 0: label(270, 880, 'AT ONCE', 104 * k + 1, paper)

def covered(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(-200, 500, 740, 1160, KET, 0)
    actor(270, 470, .85, n, 'flat', [(-60, -40), (60, -40)], gaze=(0, 14))
    for i in range(7): dot(150 + i * 40, 400 + 30 * (i % 2), 26, KET)
    bottle(420, 820, .5)
    label(270, 230, 'FRIES?', 74, paper)

def hud(n):
    hudbadge(115, 62, 'SHAKES', f'{int(n * 6)}', 1, gold, 90)
    hudbadge(425, 62, 'KETCHUP', '0%' if n < BOOM else '100%', 1, KET, 90)
    if n < 2.3:
        title(n, ["WHAT IF THE KETCHUP", "WOULDN'T COME OUT?"], .05, y=178, sizes=[40, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 500)),
    (1.3, hook, (1.1, 270, 470)),
    (2.3, shake, (1, 270, 480)),
    (3.5, nothing1, (1, 270, 480)),
    (4.4, tap, (1, 270, 480)),
    (5.9, nothing2, (1, 270, 480)),
    (6.8, squeeze, (1, 270, 480)),
    (8.1, squeeze2, (1, 270, 480)),
    (9.1, still, (1, 270, 480)),
    (10.5, windup, (1, 270, 480)),
    (11.9, smack, (1, 270, 480)),
    (12.8, explode, (1, 270, 480)),
    (14.3, atonce, (1, 270, 480)),
    (15.5, covered, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.6, 2.3, 3.2, 3.8, 4.4, 5.2, 5.8, 6.6, 7.2, 8.0, 8.6, 9.4, 10.0, 10.6, 11.2, 11.9, 12.6, 13.3]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=12.1, test='test' in sys.argv, sheet_times=times, hud=hud)
