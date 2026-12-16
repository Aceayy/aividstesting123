"""Ep110: What if you pretended to be asleep so you'd get carried inside?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = "What If You Pretended to Be Asleep to Get Carried Inside"
TRIP = 13.2
OPEN = 15.1
ROLES.append(('#e79a70', '#453448', '#485383', '#27325c'))
DAD = len(ROLES) - 1
CAR = '#4f8cff'

def acting(n):
    if n < OPEN: return min(99, int(40 + n * 4.5))
    return 0

def steps(n):
    if n < 10.2: return 20
    return max(3, int(20 - (n - 10.2) * 7))

def dadface(x, y, s):
    rect(x - 34 * s, y + 34 * s, x + 34 * s, y + 48 * s, '#453448', 6, None)

def street(n, house=False):
    rect(-200, -200, 740, 1160, sky, 0, None)
    dot(440, 160, 40, '#fff4b7')
    if house:
        poly([(-20, 420), (180, 240), (380, 420)], '#c0493b')
        rect(0, 410, 360, 700, '#ffe1a8', 6)
        rect(140, 540, 220, 700, '#8a4b2f', 6)
        rect(30, 460, 110, 530, sky, 6); rect(250, 460, 330, 530, sky, 6)
    rect(-200, 700, 740, 1160, '#8e8e9e', 0, None)
    for i in range(-2, 8):
        x = (i * 120 - n * 300 * (not house)) % 900 - 200
        rect(x, 880, x + 60, 892, paper, 3, None)

def car(x, y, s, n, kid=True, door=0.0, face='sleep'):
    b = 3 * sin(n * 20) * s
    tr(x, y + b, s)
    poly([(-200, -10), (-120, -110), (110, -110), (190, -10)], CAR)
    rect(-240, -20, 240, 80, CAR, 26)
    rect(-110, -96, -10, -16, '#cdeeff', 8)
    rect(10, -96, 100, -16, '#cdeeff', 8)
    for d in (-1, 1):
        oval(d * 140, 85, 48, 48, ink); oval(d * 140, 85, 20, 20, '#cfcfd8', None)
    tr()
    if kid:
        head(x - 60 * s, y + b - 60 * s, .32 * s, n, face, role=0)
    if door > 0:
        tr(x, y + b, s)
        rect(-120 - 140 * door, -100, -10, 60, CAR, 8)
        tr()

def hook(n):
    rect(-200, -200, 740, 1160, '#3a4a7a', 0, None)
    rect(-200, 560, 740, 1160, '#2a325a', 0, None)
    actor(270, 480, 1.1, n, 'squint' if n < .5 else 'sleep', [(-140, 240), (140, 240)], gaze=(0, 0), tilt=20 * sin(n * 2))
    line([(150, 560), (390, 760)], '#202848', 26)
    for i in range(3): txt(400 + 30 * i, 320 - 30 * i - 10 * sin(n * 3 + i), 'Z', 40 + 10 * i, paper, 'impact')
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'FAKE SLEEP', 100 * k + 1, lilac)

def driving(n):
    street(n)
    car(270, 640, 1.0, n)
    speedlines(n, paper, 4, 520, 720)
    k = pop((n - 1.6) / .25)
    if k > 0: label(270, 880, 'ALMOST HOME', 90 * k + 1, gold)

def arrive(n):
    street(n, True)
    u = ease((n - 3.9) / 1.4)
    car(lerp(700, 330, u), 720, .8, n * (u < 1))
    k = pop((n - 4.6) / .25)
    if k > 0: label(270, 880, 'DRIVEWAY', 110 * k + 1, sea)

def closeeyes(n):
    rect(-200, -200, 740, 1160, '#cdeeff', 0, None)
    rect(-200, 700, 740, 1160, '#5a6a9a', 0, None)
    u = clamp((n - 6.2) / .4)
    head(270, 480, 1.6, n, 'squint' if u < 1 else 'sleep')
    k = pop((n - 6.3) / .25)
    if k > 0: label(270, 880, 'EYES SHUT', 110 * k + 1, lilac)

def limp(n):
    rect(-200, -200, 740, 1160, '#3a4a7a', 0, None)
    rect(80, 200, 460, 900, '#2a325a', 40, None)
    actor(270, 430, .95, n, 'sleep', [(-150, 300 + 10 * sin(n * 5)), (150, 300 + 10 * sin(n * 5 + 1))], tilt=-40 * ease((n - 7.2) / .5))
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 880, 'TOTALLY LIMP', 90 * k + 1, gold)

def opendoor(n):
    street(n, True)
    u = ease((n - 8.9) / .7)
    car(300, 720, .9, 0, True, u)
    actor(80 + 60 * u, 470, .8, n, 'smile', [(150, 260), (-140, 220)], role=DAD, gaze=(16, 6))
    dadface(80 + 60 * u, 470, .8)
    k = pop((n - 9.4) / .25)
    if k > 0: label(270, 220, 'DAD', 120 * k + 1, sky)

def carry(x, n, m='sleep', tip=0.0):
    actor(x, 400, .85, n, m, [(-120, 230), (130, 260)], role=DAD, gaze=(0, 10))
    dadface(x, 400, .85)
    head(x + 120 + 30 * tip, 600 + 20 * sin(n * 3), .45, n, 'sleep', role=0)
    rect(x - 150, 610, x + 90, 680, ROLES[0][2], 28)
    for d in (0, 1): line([(x - 140 + 30 * d, 650), (x - 190 + 20 * d, 760)], '#48446a', 26)
    line([(x + 60, 660), (x + 70, 760)], ROLES[0][2], 20)

def pickup(n):
    street(n, True)
    carry(220, n, 'smile')
    k = pop((n - 10.4) / .25)
    if k > 0: label(270, 880, 'UP YOU GO', 100 * k + 1, sea)

def working(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.6, n, 'grin' if int(n * 3) % 2 else 'sleep')
    for i in range(3): star(110 + 160 * i, 280 + 20 * sin(n * 6 + i), 22)
    k = pop((n - 11.4) / .25)
    if k > 0: label(270, 870, "IT'S WORKING", 90 * k + 1, grass)

def trip(n):
    street(n, True)
    rect(120, 690, 300, 720, '#d8c3a0', 4)
    u = ease((n - TRIP) / .6)
    tr()
    carry(230 + 60 * u, n, 'shock' if u > 0 else 'smile', u)
    if u > 0: speedlines(n, paper, 3, 300, 620)
    k = pop((n - TRIP) / .25)
    if k > 0: label(270, 220, 'TRIP', 140 * k + 1, red)

def midair(n):
    rect(-200, -200, 740, 1160, '#ffd36a', 0, None)
    for i in range(12):
        a = i * .52 + n
        line([(270 + 220 * cos(a), 500 + 220 * sin(a)), (270 + 320 * cos(a), 500 + 320 * sin(a))], paper, 8)
    actor(270, 440 - 30 * sin(n * 4), .9, n, 'sleep', [(-170, -40), (170, -60)], legs=30)
    k = pop((n - 14.3) / .25)
    if k > 0: label(270, 880, 'SLOW MO', 100 * k + 1, red)

def catch(n):
    street(n, True)
    u = ease((n - 15.2) / .4)
    actor(300, 300 + 140 * u, .9, n, 'shock' if n > OPEN else 'sleep', [(-170, 100), (170, 100)], legs=20 * (1 - u))
    if u >= 1: burst(300, 780, (n - 15.6) * 2, gold)
    k = pop((n - 15.6) / .25)
    if k > 0: label(270, 220, 'EYES OPEN', 100 * k + 1, red)

def sees(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.6, n, 'squint', role=DAD)
    dadface(270, 480, 1.6)
    k = pop((n - 17.2) / .25)
    if k > 0: label(270, 870, 'BUSTED', 130 * k + 1, red)

def bag(x, y, s):
    tr(x, y, s)
    rect(-50, -70, 50, 60, '#d9a066', 8)
    oval(-20, -80, 18, 22, grass); oval(18, -84, 14, 18, red)
    tr()

def putdown(n):
    street(n, True)
    actor(350, 430, .85, n, 'flat', [(-150, 220), (150, 220)], role=DAD, gaze=(-16, 0))
    dadface(350, 430, .85)
    actor(130, 470, .75, n, 'worry', gaze=(16, 0))
    k = pop((n - 18.2) / .25)
    if k > 0: label(270, 220, 'SET DOWN', 110 * k + 1, sea)

def bags(n):
    street(n, True)
    u = ease((n - 19.0) / .5)
    actor(270, 440, .9, n, 'sad', [(-150, 250), (150, 250)], gaze=(0, 6))
    for i in range(int(1 + u * 3)):
        bag(270 + [-150, 150, -150, 150][i] * .9, 440 + 250 * .9 + 60 - 70 * (i // 2), .9)
    sweat(370, 360, n)
    k = pop((n - 19.2) / .25)
    if k > 0: label(270, 220, 'GROCERY BAGS', 90 * k + 1, gold)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.6, n, 'flat')
    label(270, 870, 'WORTH IT', 120, gold)

def hud(n):
    hudbadge(115, 62, 'FAKE SLEEP', '%d%%' % acting(n), 1, lilac, 90)
    hudbadge(425, 62, 'STEPS TO BED', str(steps(n)), 1, sea, 90)
    if n < 3.65:
        title(n, ['WHAT IF YOU FAKED', 'BEING ASLEEP TO GET', 'CARRIED INSIDE?'], .05, y=178, sizes=[36, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, driving, (1, 270, 480)),
    (2.8, arrive, (1, 270, 480)),
    (4.3, arrive, (1, 270, 560)),
    (5.6, closeeyes, (1, 270, 480)),
    (7.0, limp, (1, 270, 480)),
    (8.7, opendoor, (1, 270, 480)),
    (10.1, pickup, (1, 270, 480)),
    (11.1, working, (1, 270, 480)),
    (12.6, trip, (1, 270, 480)),
    (14.2, midair, (1, 270, 480)),
    (15.0, catch, (1, 270, 480)),
    (16.9, sees, (1, 270, 480)),
    (18.0, putdown, (1, 270, 480)),
    (19.0, bags, (1, 270, 480)),
    (20.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.3, 3.4, 4.3, 5.2, 6.2, 7.5, 8.2, 9.2, 10.3, 11.0, 11.8, 12.6, 13.5, 14.3, 15.3, 16.0, 17.0, 18.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=TRIP, test='test' in sys.argv, sheet_times=times, hud=hud)
