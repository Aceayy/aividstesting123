"""Ep144: What if you fell asleep on the bus ride home?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *
ROLES.append(('#c98a5a', '#2a2020', '#4a5a7a', '#2a3550'))
DRV = len(ROLES) - 1

TITLE = 'What If You Fell Asleep on the Bus Ride Home'
WAKE = 5.9

def stops(n): return int(n * 1.6) if n < 11.3 else 18
def awake(n):
    if n < WAKE: return max(2, int(60 - n * 10))
    return 100

def bus(n, scroll=1.0, outside='town'):
    rect(-200, -200, 740, 1160, '#ffe9a8', 0, None)
    rect(-200, 160, 740, 560, '#8a8a96', 0, None)
    rect(-200, 180, 740, 540, '#bfe3ff', 0, None)
    off = (n * 400 * scroll) % 300
    for i in range(-1, 5):
        x = i * 300 - off
        if outside == 'town':
            rect(x, 330, x + 180, 540, '#ffcf8a', 6); poly([(x - 10, 330), (x + 90, 260), (x + 190, 330)], red)
        elif outside == 'weird':
            oval(x + 90, 480, 90, 40, '#7bd36a', None); line([(x + 140, 300), (x + 140, 540)], '#6a4a2a', 14); oval(x + 140, 290, 70, 50, '#4caf50')
        elif outside == 'school':
            pass
    if outside == 'school':
        rect(-200, 260, 740, 540, '#d8a070', 0, None)
        rect(60, 300, 480, 380, red, 10); txt(270, 340, 'SCHOOL', 44, paper, 'impact')
        for i in range(4): rect(80 + 105 * i, 420, 150 + 105 * i, 500, '#cfe9f7', 6)
    for i in range(-2, 6): line([(i * 180 - 20, 160), (i * 180 - 20, 560)], '#8a8a96', 14)
    rect(-200, 560, 740, 1160, '#f2b84b', 0, None)

def seat(x, y, s=1):
    rect(x - 120 * s, y - 160 * s, x + 120 * s, y + 40 * s, '#3a6ab0', 26)
    rect(x - 130 * s, y + 20 * s, x + 130 * s, y + 90 * s, '#2a5aa0', 20)

def sleeper(n, m='sleep', tilt=0, y=560, s=.85):
    bus(n)
    seat(270, y + 160, 1.4)
    actor(270, y, s, n, m, [(-130, 240), (130, 240)], tilt=tilt)

def zzz(x, y, n):
    for i in range(3):
        u = (n * .7 + i / 3) % 1
        txt(x + 40 * u + 20 * i, y - 120 * u, 'Z', int(30 + 30 * u), '#5a6aa8', 'impact')

def hook(n):
    sleeper(n, 'sleep', -40)
    zzz(330, 360, n)
    speedlines(n, paper, 5, 200, 520, 120)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'MISSED IT', 112 * k + 1, red)

def heavy(n, start=None):
    bus(n)
    head(270 + 12 * sin(n * 2), 680 + 20 * max(0, sin(n * 3)), 1.3, n, 'squint')
    if start:
        k = pop((n - start) / .25)
        if k > 0: label(270, 880, 'HEAVY', 140 * k + 1, sea)

def heavy1(n): heavy(n)
def heavy2(n): heavy(n, 3.35)

def onesec(n):
    sleeper(n, 'sleep', -50)
    zzz(330, 360, n)
    k = pop((n - 4.65) / .25)
    if k > 0: label(270, 880, 'ONE SECOND', 98 * k + 1, gold)

def wake(n):
    bus(n)
    head(270, 680, 1.4, n, 'shock')
    burst(270, 680, n, gold, 200, 280)
    k = pop((n - WAKE) / .2)
    if k > 0: label(270, 880, 'AWAKE', 150 * k + 1, red)

def empty(n):
    bus(n, .5)
    for i, x in enumerate((140, 400)):
        seat(x, 760, .9)
        seat(x, 900, 1.1)
    k = pop((n - 7.2) / .25)
    if k > 0: label(270, 880, 'EMPTY', 150 * k + 1, sea)

def weird(n):
    bus(n, 1.0, 'weird')
    head(270, 760, 1.1, n, 'worry', (0, -16))
    for i in range(3): txt(120 + 150 * i, 620, '?', 60, gold, 'impact')
    k = pop((n - 8.45) / .25)
    if k > 0: label(270, 880, 'WHERE?', 140 * k + 1, gold)

def run(n):
    bus(n, .3)
    u = (n - 9.6) / 1.5
    actor(270 + 20 * sin(n * 10), 560 - 0, .7 + .3 * u, n, 'shock', [(-160, 160 + 60 * sin(n * 10)), (160, 160 - 60 * sin(n * 10))], legs=30 * sin(n * 10))
    for x in (40, 500): seat(x, 820, 1.0)
    k = pop((n - 9.75) / .25)
    if k > 0: label(270, 230, 'RUN', 150 * k + 1, red)

def driver(n):
    bus(n, 0)
    actor(270, 520, .9, n, 'flat', [(-150, 200), (150, 200)], role=DRV, hat=True, talk=n < 12.5)
    oval(270, 800, 150, 150, None, ink, 18)
    k = pop((n - 11.3) / .25)
    if k > 0:
        tr(270, 230, k); rect(-160, -45, 160, 45, paper, 20); txt(0, 0, 'LAST STOP', 46, ink, 'impact'); tr()

def look(n):
    bus(n, 0, 'school')
    head(270, 760, 1.1, n, 'worry', (0, -16))
    k = pop((n - 12.85) / .25)
    if k > 0: label(270, 960, 'LOOK', 0 * k + 1, gold) if False else None

def school(n):
    bus(n, 0, 'school')
    head(270, 700, 1.0, n, 'shock', (0, -16))
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 885, 'SCHOOL?!', 130 * k + 1, red)

def endshot(n):
    bus(n, 0, 'school')
    head(270, 700, 1.0, n, 'flat')
    label(270, 885, 'SCHOOL?!', 130, red)

def hud(n):
    hudbadge(115, 62, 'STOPS PASSED', '%d' % stops(n), 1, sea, 90)
    hudbadge(425, 62, 'AWAKE', '%d%%' % awake(n), 1, red, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU FELL', 'ASLEEP ON THE', 'BUS RIDE HOME?'], .05, y=178, sizes=[36, 38, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, heavy1, (1, 270, 480)),
    (3.2, heavy2, (1, 270, 480)),
    (4.45, onesec, (1, 270, 480)),
    (5.75, wake, (1, 270, 480)),
    (7.0, empty, (1, 270, 480)),
    (8.3, weird, (1, 270, 480)),
    (9.6, run, (1, 270, 480)),
    (11.1, driver, (1, 270, 480)),
    (12.7, look, (1, 270, 480)),
    (14.2, school, (1, 270, 480)),
    (15.5, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.9, 3.6, 4.3, 5.2, 5.9, 6.5, 7.4, 8.0, 8.6, 9.2, 9.8, 10.4, 11.0, 11.6, 12.1, 12.6, 13.1, 13.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=WAKE, test='test' in sys.argv, sheet_times=times, hud=hud)
