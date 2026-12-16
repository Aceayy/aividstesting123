"""Ep156: What if you had to get a shot at the doctor?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Get a Shot at the Doctor'
DONE = 10.71
ROLES.append(('#c98a6a', '#2a1e2a', '#7fd0d0', '#4fa0a0'))  # nurse
NURSE = len(ROLES) - 1

def bpm(n):
    if n < 7.2: return int(90 + n * 5)
    if n < DONE: return int(lerp(126, 180, (n - 7.2) / 3.5))
    if n < 13.27: return int(lerp(180, 95, (n - DONE) / 1.5)) if n < DONE + 1.5 else 95
    return int(lerp(95, 190, clamp((n - 13.27) / 1)))
def shots(n):
    if n < DONE: return '0'
    if n < 13.5: return '1'
    return '1 OF 2'

def room(n):
    rect(-200, -200, 740, 1160, '#e3f1f7', 0, None)
    rect(-200, 640, 740, 1160, '#bcd3de', 0, None)
    rect(380, 140, 500, 300, paper, 8)
    oval(420, 210, 20, 20, red, None); oval(452, 210, 20, 20, red, None)
    poly([(401, 216), (471, 216), (436, 260)], red, None)

def bed(y=640):
    rect(-20, y, 560, y + 60, '#7a8ca0', 10)
    rect(0, y - 10, 540, y + 10, paper, 4, ink, 3)

def needle(x, y, s=1, rot=False):
    tr(x, y, s)
    rect(-70, -16, 50, 16, '#e8f4ff', 6)
    rect(-40, -10, 30, 10, '#ff8fb1', 0, None)
    rect(-110, -6, -70, 6, '#9aa0b0', 2)
    rect(-130, -24, -110, 24, '#9aa0b0', 4)
    line([(50, 0), (130, 0)], '#9aa0b0', 5)
    tr()

def cap(x, y, s):
    rect(x - 50 * s, y - 175 * s, x + 50 * s, y - 135 * s, paper, 8, ink, 4)
    rect(x - 8 * s, y - 168 * s, x + 8 * s, y - 142 * s, red, 0, None); rect(x - 13 * s, y - 163 * s, x + 13 * s, y - 147 * s, red, 0, None)

def hook(n):
    room(n); bed()
    actor(170, 480, .8, n, 'shock', [(-130, 200), (130, 200)])
    j = 8 * sin(n * 6)
    needle(430 + j, 520, 1.5)
    if n < .6 or True: star(470 + 130 * 1.5 - 120, 520, 14 + 4 * sin(n * 9), paper)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'SHOT', 150 * k + 1, red)

def bignd(n):
    rect(-200, -200, 740, 1160, '#ffe36a', 0, None)
    needle(230, 560, 3.2 + .1 * sin(n * 5))
    star(470, 560, 26 + 6 * sin(n * 9), paper)
    k = pop((n - 1.6) / .25)
    if k > 0: label(270, 880, 'NEEDLE', 150 * k + 1, red)

def nurse(n):
    room(n)
    rect(380, 220, 540, 640, '#c99a6a', 6)
    u = ease((n - 3.55) / .9)
    nx = lerp(600, 370, u)
    actor(nx, 440, .8, n, 'grin', [(-130, 240), (160, 60)], role=NURSE, legs=16 * sin(n * 8) * (1 - u))
    cap(nx, 440, .8)
    needle(nx + 160 * .8 + 70, 440 + 60 * .8, .7)
    actor(130, 480, .7, n, 'worry', [(-130, 240), (130, 240)])
    k = pop((n - 3.6) / .25)
    if k > 0: label(270, 880, 'NURSE', 150 * k + 1, sea)

def hide(n):
    room(n)
    p = 30 * max(0, sin(n * 3))
    actor(200 + p, 470, .6, n, 'shock', [(-130, 240), (130, 240)], gaze=(10, 0))
    actor(300, 420, .9, n, 'smile', [(-130, 240), (130, 240)], role=5)
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 880, 'HIDE', 150 * k + 1, lilac)

def heart(n):
    rect(-200, -200, 740, 1160, '#ffd6dc', 0, None)
    b = 1 + .15 * abs(sin(n * 9))
    tr(270, 460, 2.2 * b)
    oval(-40, -20, 50, 50, red); oval(40, -20, 50, 50, red)
    poly([(-86, 0), (86, 0), (0, 100)], red, None)
    oval(-40, -20, 46, 46, red, None); oval(40, -20, 46, 46, red, None)
    tr()
    k = pop((n - 7.25) / .25)
    if k > 0: label(270, 880, 'BA-DUM', 150 * k + 1, red)

def count(n):
    room(n)
    actor(380, 450, .8, n, 'smile', [(-140, -40), (120, 240)], role=NURSE)
    cap(380, 450, .8)
    needle(380 + 120 * .8 + 40, 450 + 240 * .8 - 40, .7)
    actor(140, 490, .65, n, 'squint', [(-130, 240), (130, 240)])
    if n >= 9.77:
        c = '2' if n >= 10.24 else '1'
        t0 = 10.24 if c == '2' else 9.77
        txt(200, 250, c, int(200 * pop((n - t0) / .2)) + 1, gold, 'impact', ink, 10)
    else:
        k = pop((n - 8.5) / .25)
        if k > 0: label(270, 880, 'ON THREE', 130 * k + 1, gold)

def done(n):
    rect(-200, -200, 740, 1160, '#ffe36a', 0, None)
    rect(-200, 250, 740, 700, '#ffb67d', 0, ink, 8)
    tr(270, 470, 2.6); rect(-60, -22, 60, 22, '#f2c48c', 10); dot(-30, 0, 4, '#c99a6a'); dot(30, 0, 4, '#c99a6a'); tr()
    for i in range(4): star(90 + 120 * i, 180 + 20 * sin(n * 5 + i), 16, paper)
    k = pop((n - DONE) / .25)
    if k > 0: label(270, 880, 'DONE', 150 * k + 1, sea)

def feel(n):
    room(n); bed()
    actor(270, 440, .9, n, 'grin', [(-150, -80), (150, -80)])
    rect(270 - 128 * .9 - 20, 440 + 140 * .9, 270 - 128 * .9 + 20, 440 + 150 * .9 + 14, '#f2c48c', 6, ink, 3)
    k = pop((n - 11.75) / .25)
    if k > 0: label(270, 880, 'EASY', 150 * k + 1, gold)

def onemore(n):
    room(n)
    u = ease((n - 13.3) / .5)
    actor(130, 480, .7, n, 'grin' if n < 13.9 else 'shock', [(-130, 240), (130, 240)])
    actor(350, 440, .8, n, 'grin', [(-130, 240), (150, 60 - 60 * u)], role=NURSE)
    cap(350, 440, .8)
    needle(350 + 150 * .8 + 40, 440 + (60 - 60 * u) * .8, .6)
    k = pop((n - 13.9) / .25)
    if k > 0: label(270, 880, 'ONE MORE', 110 * k + 1, red)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffd6dc', 0, None)
    actor(270, 430, .95, n, 'shock', [(-150, 200), (150, 200)])
    for i in range(3): sweat(160 + 110 * i, 250, n + i)
    label(270, 880, 'NOOO', 150, red)

def hud(n):
    hudbadge(115, 62, 'HEART', str(bpm(n)), 1, red, 90)
    hudbadge(425, 62, 'SHOTS', shots(n), 1, sea, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU HAD', 'TO GET A SHOT', 'AT THE DOCTOR?'], .05, y=178, sizes=[36, 40, 38], cols=[paper, gold, paper])

SHOTS = [
    (0, hook, (1, 270, 480)),
    (1.5, bignd, (1, 270, 480)),
    (3.45, nurse, (1, 270, 480)),
    (5.55, hide, (1, 270, 480)),
    (7.1, heart, (1, 270, 480)),
    (8.4, count, (1, 270, 480)),
    (10.6, done, (1, 270, 480)),
    (11.6, feel, (1, 270, 480)),
    (13.15, onemore, (1, 270, 480)),
    (14.75, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.8, 3.4, 4.2, 5.0, 5.8, 6.6, 7.3, 8.2, 8.6, 9.2, 9.6, 10.3, 11.0, 11.7, 12.3, 12.9, 13.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=DONE, test='test' in sys.argv, sheet_times=times, hud=hud)
