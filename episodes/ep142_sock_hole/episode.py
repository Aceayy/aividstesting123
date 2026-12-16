"""Ep142: What if your sock had a hole at a friend's house?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *
ROLES.append(('#ffd2b0', '#a65a2a', '#5aa070', '#3a6a4a'))
FMOM = len(ROLES) - 1

TITLE = "What If Your Sock Had a Hole at a Friend's House"
LICK = 15.3

def toe_out(n): return 1 if n >= 6.7 else 0
def stealth(n):
    if n < LICK: return max(30, int(100 - n * 4.5))
    return 0

def house(n):
    rect(-200, -200, 740, 1160, '#e8f4e0', 0, None)
    for i in range(-3, 12): rect(i * 80, -200, i * 80 + 40, 1160, '#dcecd2', 0, None)
    rect(-200, 760, 740, 1160, '#c9a07a', 0, None)

def sockfoot(x, y, s, n, toe=True, curl=0.0, wig=True):
    tr(x, y, s)
    rect(-150, -60, 90, 60, paper, 55)
    rect(-150, -160, -60, 0, paper, 30)
    line([(-150, -150), (-60, -150)], '#c8d0e0', 6)
    if toe:
        w = 8 * sin(n * 10) if wig else 0
        tx, ty = 90 - 40 * curl, -10 + 30 * curl + w
        oval(tx, ty, 34 - 16 * curl, 28 - 10 * curl, '#ffb67d')
        oval(tx + 12, ty - 10, 10, 8, '#ffe0c8', None)
        oval(70, -10, 30, 34, None, '#c8d0e0', 5)
    tr()

def dog(x, y, s, n, tongue=False, run=False):
    tr(x, y, s)
    b = 10 * abs(sin(n * 12)) if run else 0
    oval(0, -b, 90, 75, '#c98a4a')
    oval(-80, -30 - b, 30, 55, '#8a5a2a'); oval(80, -30 - b, 30, 55, '#8a5a2a')
    dot(-30, -20 - b, 10, ink); dot(30, -20 - b, 10, ink)
    oval(0, 25 - b, 30, 22, ink)
    if tongue: rect(-16, 40 - b, 16, 95 - b + 10 * sin(n * 20), '#ff7a9a', 14)
    tr()

def hook(n):
    house(n)
    sockfoot(300, 700, 1.6, n)
    dog(440, 420, 1.0, n, True)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'HOLE', 150 * k + 1, red)

def doorstep(n):
    house(n)
    rect(320, 300, 500, 760, '#ae5b48', 10); dot(350, 540, 10, gold)
    actor(200, 500, .75, n, 'worry')

def shoesoff(n):
    house(n)
    actor(270, 480, .9, n, 'smile', [(-130, 240), (170, 120)], role=FMOM, talk=n < 5.1)
    k = pop((n - 3.6) / .25)
    if k > 0:
        tr(270, 240, k); rect(-210, -45, 210, 45, paper, 20); txt(0, 0, 'SHOES OFF PLEASE', 36, ink, 'impact'); tr()

def remember(n):
    house(n)
    head(270, 480, 1.4, n, 'shock')
    for i in range(3): sweat(150 + 120 * i, 330, n + i)
    k = pop((n - 5.45) / .25)
    if k > 0: label(270, 880, 'THE HOLE', 130 * k + 1, red)

def bigtoe(n):
    house(n)
    sockfoot(300, 560, 1.9, n)
    k = pop((n - 6.75) / .25)
    if k > 0: label(270, 880, 'BIG TOE', 140 * k + 1, gold)

def bigtoe2(n):
    house(n)
    sockfoot(300, 600, 2.0, n)
    for i in range(3): curve((440 + 20 * i, 500), (465 + 20 * i, 540), (440 + 20 * i, 580), red, 5)
    label(270, 880, 'WIGGLE', 140, gold)

def curl(n):
    house(n)
    c = ease((n - 8.55) / .5)
    sockfoot(300, 560, 1.9, n, curl=c, wig=False)
    k = pop((n - 8.55) / .25)
    if k > 0: label(270, 880, 'CURL', 150 * k + 1, sea)

def heels(n):
    house(n)
    for d in (-1, 1):
        x = 270 + d * 90
        lift = 20 * max(0, sin(n * 6 + (d + 1)))
        line([(x, 120), (x, 560 - lift)], '#48446a', 60)
        tr(x + 30, 620 - lift, 1); poly([(-60, -50), (70, -110), (90, -70), (-40, 30)], paper); oval(-40, 10, 32, 24, paper); tr()
    k = pop((n - 9.85) / .25)
    if k > 0: label(270, 880, 'HEELS ONLY', 115 * k + 1, sea)

def hide(n):
    house(n)
    line([(220, 120), (250, 560)], '#48446a', 60)
    line([(330, 120), (290, 560)], '#48446a', 60)
    sockfoot(240, 640, 1.1, n, toe=False)
    sockfoot(330, 610, 1.1, n, toe=True, curl=.6, wig=False)
    sockfoot(250, 650, 1.1, n, toe=False)
    k = pop((n - 11.4) / .25)
    if k > 0: label(270, 880, 'HIDE IT', 140 * k + 1, gold)

def awkward(n):
    house(n)
    actor(270, 470, .9, n, 'grin', [(-130, 240), (130, 240)], legs=-30)
    for i in range(3): sweat(150 + 120 * i, 320, n + i)
    k = pop((n - 12.45) / .25)
    if k > 0: label(270, 880, 'ACT NORMAL', 100 * k + 1, sea)

def dogrun(n):
    house(n)
    u = ease((n - 13.7) / 1.2)
    dog(lerp(-60, 300, u), 560, 1.3, n, True, True)
    speedlines(n, paper, 6, 450, 700, 80)
    k = pop((n - 13.75) / .25)
    if k > 0: label(270, 250, 'DOG', 150 * k + 1, red)

def lick(n):
    house(n)
    sockfoot(250, 640, 1.5, n, wig=False)
    dog(450, 560, 1.0, n, True)
    if n > LICK:
        for i in range(3): curve((330 + 20 * i, 470), (350 + 20 * i, 510), (330 + 20 * i, 550), sea, 5)
    k = pop((n - LICK) / .2)
    if k > 0: label(270, 250, 'SLURP', 150 * k + 1, red)

def endshot(n):
    house(n)
    head(270 + 8 * sin(n * 30), 480, 1.4, n, 'shock')
    label(270, 880, 'NOOO', 160, red)

def hud(n):
    hudbadge(115, 62, 'TOES OUT', '%d' % toe_out(n), 1, gold, 90)
    hudbadge(425, 62, 'STEALTH', '%d%%' % stealth(n), 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOUR SOCK', 'HAD A HOLE AT A', "FRIEND'S HOUSE?"], .05, y=178, sizes=[36, 36, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, doorstep, (1, 270, 480)),
    (3.1, shoesoff, (1, 270, 480)),
    (4.2, shoesoff, (1.15, 270, 480)),
    (5.3, remember, (1, 270, 480)),
    (6.6, bigtoe, (1, 270, 480)),
    (7.6, bigtoe2, (1, 270, 480)),
    (8.4, curl, (1, 270, 480)),
    (9.7, heels, (1, 270, 480)),
    (11.25, hide, (1, 270, 480)),
    (12.4, awkward, (1, 270, 480)),
    (13.6, dogrun, (1, 270, 480)),
    (15.15, lick, (1, 270, 480)),
    (16.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.9, 3.8, 4.8, 5.9, 6.8, 7.6, 8.6, 9.9, 10.9, 11.6, 12.1, 12.6, 13.0, 13.4, 13.9, 14.4, 14.8, 15.1]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=LICK, test='test' in sys.argv, sheet_times=times, hud=hud)
