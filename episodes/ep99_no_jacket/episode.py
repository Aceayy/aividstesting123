"""Ep99: What if your mom told you to wear a jacket and you said no?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Said No to Wearing a Jacket'
JACKET = 18.0
ROLES.append(ROLES[0])
COLD = '#8fc4ff'

def setblue(u):
    p, h, s_, l = ROLES[0]
    ROLES[6] = (mixc(p, COLD, clamp(u)), h, '#f4f4f4', '#d8d8e8')

def temp(n):
    return int(52 - n * 2.4)

def heat(n):
    return max(3, int(100 - n * 5))

def street(n, snow=0.0, scroll=0.0):
    rect(-200, -200, 740, 1160, mixc('#8fd3ff', '#b8c4d8', snow), 0, None)
    for i in range(5):
        x = (i * 190 - scroll) % 950 - 200
        h = 200 + (i * 61) % 140
        rect(x, 600 - h, x + 150, 600, ['#c9b0e8', '#f2c29a', '#a8d8c8'][i % 3], 6)
    rect(-200, 600, 740, 1160, mixc('#c9c9d9', '#f4f8ff', snow), 0)
    if snow > 0:
        for i in range(int(30 * snow)):
            u = (n * .35 + i * .037) % 1
            dot((i * 97 + 40 * sin(n + i)) % 600 - 30, -40 + 1000 * u, 6 + (i % 3) * 3, paper)

def kid(x, y, s, n, m='smile', blue=0.0, shiver=0.0, hands=None, walk=False, g=(14, 0)):
    setblue(blue)
    j = shiver * 8 * sin(n * 60)
    actor(x + j, y, s, n, m, hands, gaze=g, role=6, legs=20 * sin(n * 12) if walk else 0)

def jacket(x, y, s):
    rect(x - 90 * s, y - 80 * s, x + 90 * s, y + 120 * s, '#ff8a3d', 30)
    rect(x - 150 * s, y - 70 * s, x - 90 * s, y + 90 * s, '#ff8a3d', 24)
    rect(x + 90 * s, y - 70 * s, x + 150 * s, y + 90 * s, '#ff8a3d', 24)
    line([(x, y - 70 * s), (x, y + 110 * s)], '#b85a1e', 6)
    rect(x - 50 * s, y - 110 * s, x + 50 * s, y - 70 * s, '#ffd7a8', 16)

def car(x, y, s, n, win=0.0, mom=True, holding=False):
    rect(x - 260 * s, y - 120 * s, x + 260 * s, y + 60 * s, '#3f7fff', 30)
    rect(x - 170 * s, y - 230 * s, x + 150 * s, y - 110 * s, '#3f7fff', 30)
    rect(x - 150 * s, y - 210 * s, x + 130 * s, y - 120 * s, '#bfeaff', 12)
    if mom:
        oval(x - 50 * s, y - 225 * s + 6 * win * s, 20 * s, 18 * s, ROLES[5][1])
        head(x - 20 * s, y - 175 * s + 6 * win * s, .55 * s, n, 'flat', gaze=(-14, 0), role=5)
    if win < 1: rect(x - 150 * s, y - 210 * s + 90 * s * win, x + 130 * s, y - 120 * s, '#9fd0ee', 12)
    for d in (-1, 1): dot(x + d * 160 * s, y + 70 * s, 50 * s, ink)
    if holding: jacket(x - 20 * s, y - 320 * s, .5 * s)

def hook(n):
    street(n, .6)
    speedlines(n, paper, 8, 200, 800)
    kid(270, 450, .8, n, 'worry', .1, 1, [(-60, 160), (60, 160)])

def momsays(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    actor(150, 460, .7, n, 'smile', [(-150, 220), (170, 60)], role=5, gaze=(14, 0), talk=True)
    jacket(330, 520, .6)
    kid(440, 480, .62, n, 'squint', 0, 0, g=(-14, 0))
    k = pop((n - 1.5) / .25)
    if k > 0: bubble(300, 330, 'WEAR A JACKET', k, False, 30, 210)

def nope(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270 + 40 * sin(n * 14), 520, 1.35, n, 'grin', gaze=(0, 0))
    k = pop((n - 2.9) / .25)
    if k > 0: label(270, 880, 'NO', 150 * k + 1, red)

def outdoor(n):
    street(n, 0, (n - 3.6) * 150)
    kid(130 + 100 * (n - 3.6), 450, .72, n, 'grin', 0, 0, walk=True)
    k = pop((n - 4.6) / .25)
    if k > 0: label(270, 880, 'T-SHIRT', 110 * k + 1, sea)

def wind(n):
    street(n, .1, (n - 5.6) * 40)
    speedlines(n, paper, 10, 200, 800)
    for i in range(5):
        u = (n * 1.5 + i * .2) % 1
        oval(600 - 700 * u, 300 + i * 90 + 30 * sin(n * 6 + i), 22, 12, '#e0a050')
    kid(270, 450, .8, n, 'shock', 0, .5, [(-170, 60), (170, 60)])
    k = pop((n - 5.9) / .25)
    if k > 0: label(270, 220, 'WHOOSH', 110 * k + 1, sea)

def fine(n):
    street(n, .2)
    kid(200, 450, .75, n, 'grin', 0, .3, [(-150, 220), (170, -60)])
    star(200 + 170 * .75, 450 - 60 * .75 - 40, 22)
    k = pop((n - 7.0) / .25)
    if k > 0: bubble(360, 260, "IT'S FINE", k, True, 34, 160)

def chatter(n):
    rect(-200, -200, 740, 1160, '#cfe6ff', 0, None)
    setblue(.05)
    head(270 + 10 * sin(n * 60), 520, 1.35, n, 'grin', gaze=(0, 0), role=6)
    for d in (-1, 1): label(270 + d * 190, 440 + 20 * sin(n * 30), 'CLACK', 50, paper)
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 880, 'CHATTER', 110 * k + 1, sea)

def snowing(n):
    street(n, clamp((n - 9.5) / 1.0) + .2)
    kid(270, 450, .78, n, 'worry', .15, 1, [(-60, 160), (60, 160)])
    k = pop((n - 9.9) / .25)
    if k > 0: label(270, 220, 'SNOW', 120 * k + 1, paper)

def blue(n):
    rect(-200, -200, 740, 1160, '#dfeeff', 0, None)
    kid(270, 400, .95, n, 'shock', .2 + clamp((n - 11.1) / .8) * .8, .6, [(-170, 120), (170, 120)])
    k = pop((n - 11.9) / .25)
    if k > 0: label(270, 880, 'BLUE', 120 * k + 1, '#3f7fff')

def still(n):
    street(n, 1)
    kid(270, 460, .75, n, 'flat', 1, 0, [(-126, 248), (126, 248)], g=(0, 0))
    oval(270, 300, 90, 30, paper)
    actor(560 - 200 * (n - 12.4), 480, .55, n, 'shock', role=3, gaze=(-14, 0), legs=20 * sin(n * 12))
    k = pop((n - 12.8) / .25)
    if k > 0: label(270, 880, 'ACT NORMAL', 90 * k + 1, sea)

def icicle(n):
    rect(-200, -200, 740, 1160, '#dfeeff', 0, None)
    setblue(1)
    head(270, 500, 1.35, n, 'flat', gaze=(0, 0), role=6)
    oval(270, 300, 170, 50, paper)
    for i in range(4): poly([(180 + i * 60, 640), (200 + i * 60, 640), (190 + i * 60, 700 + 20 * (i % 2))], '#bfeaff')

def carup(n):
    street(n, 1)
    kid(110, 470, .6, n, 'flat', 1, 0, g=(14, 0))
    u = ease(clamp((n - 14.7) / 1.2))
    car(780 - 430 * u, 720, .8, n)
    if n > 15.9: label(270, 220, 'SCREECH', 100, red)

def window(n):
    street(n, 1)
    car(300, 760, 1.3, n, clamp((n - 16.6) / .8))
    k = pop((n - 16.8) / .25)
    if k > 0: label(270, 220, 'BZZZT', 110 * k + 1, gold)

def holdup(n):
    street(n, 1)
    car(300, 760, 1.3, n, 1, holding=n > 17.7)
    if n > JACKET: burst(270, 450, (n - JACKET) * 2, gold)
    k = pop((n - JACKET) / .25)
    if k > 0: label(270, 880, 'YOUR JACKET', 100 * k + 1, '#ff8a3d')

def deadpan(n):
    rect(-200, -200, 740, 1160, '#dfeeff', 0, None)
    setblue(1)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0), role=6)
    label(270, 860, 'THANKS MOM', 85, red)

def hud(n):
    hudbadge(115, 62, 'OUTSIDE', f'{temp(n)} F', 1, sea, 90)
    hudbadge(425, 62, 'BODY HEAT', f'{heat(n)}%', 1, red, 90)
    if n < 3.6:
        title(n, ['WHAT IF YOU SAID NO', 'TO A JACKET?'], .05, y=178, sizes=[38, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, momsays, (1, 270, 480)),
    (2.5, nope, (1, 270, 480)),
    (3.6, outdoor, (1, 270, 480)),
    (4.8, outdoor, (1.15, 270, 470)),
    (5.6, wind, (1, 270, 480)),
    (6.8, fine, (1, 270, 480)),
    (7.9, chatter, (1, 270, 480)),
    (9.5, snowing, (1, 270, 480)),
    (11.0, blue, (1, 270, 480)),
    (12.4, still, (1, 270, 480)),
    (13.6, icicle, (1, 270, 480)),
    (14.7, carup, (1, 270, 480)),
    (16.5, window, (1, 270, 480)),
    (17.6, holdup, (1, 270, 480)),
    (18.9, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.2, 3.2, 4.1, 5.0, 5.8, 6.6, 7.4, 8.3, 9.2, 10.0, 10.8, 11.6, 12.5, 13.3, 14.2, 15.2, 16.1, 17.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=JACKET, test='test' in sys.argv, sheet_times=times, hud=hud)
