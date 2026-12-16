"""Ep34: What if you said goodbye and then walked the same way?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Said Goodbye Then Walked the Same Way'
JAY = 2

def cringe(n): return min(100, int(n * 6.2))

def street(n, scroll=0):
    rect(-200, -200, 740, 1160, '#9fd8ff', 0, None)
    for i in range(8):
        x = (i * 150 - scroll * 60) % 1200 - 300
        rect(x, 260 + (i % 3) * 40, x + 120, 700, ['#ffb08a', '#c9a0ff', '#8ad0ff'][i % 3], 6)
        for r in range(3):
            for c in range(2): rect(x + 20 + c * 50, 300 + (i % 3) * 40 + r * 90, x + 50 + c * 50, 350 + (i % 3) * 40 + r * 90, '#fff6c9', 4)
    rect(-200, 700, 740, 1160, '#c8c8d4', 0)
    for i in range(10):
        x = (i * 120 - scroll * 120) % 1200 - 300
        line([(x, 700), (x - 40, 1160)], '#b0b0c0', 4)

def walkers(n, x1, x2, f1='flat', f2='flat', g1=(14, 0), g2=(-14, 0), y=520, s=.75, walk=True):
    w = sin(n * 8) if walk else 0
    actor(x1, y, s, n, f1, None, gaze=g1, legs=25 * w)
    actor(x2, y, s, n, f2, None, role=JAY, gaze=g2, legs=-25 * w)

def hook(n):
    street(n)
    wv = 40 * sin(n * 12)
    actor(150, 520, .75, n, 'grin', [(-120, 230), (140 + wv, -120)], gaze=(14, 0), talk=True)
    actor(400, 520, .75, n, 'grin', [(-140 - wv, -120), (120, 230)], role=JAY, gaze=(-14, 0), talk=True)
    label(270, 900, 'BYE!', 80, gold)

def same(n):
    street(n, n)
    head(170, 530, .95, n, 'shock', gaze=(14, 0))
    head(380, 530, .95, n, 'shock', gaze=(-14, 0), role=JAY)
    label(270, 760, 'SAME WAY?!', 80, red)

def walking1(n):
    street(n, n)
    walkers(n, 170, 380, 'worry', 'worry', (14, 0), (-14, 0))
    for i in range(3): line([(40, 540 + i * 50), (90, 540 + i * 50)], ink, 5)
    label(270, 300, 'SAME DIRECTION', 64, paper)

def waved(n):
    street(n)
    wv = 40 * sin(n * 12)
    actor(270, 470, 1.0, n, 'grin', [(-120, 230), (140 + wv, -120)], gaze=(0, 0), talk=True)
    label(270, 220, 'ALREADY WAVED', 64, gold)

def see_you(n):
    street(n)
    actor(270, 470, 1.0, n, 'grin', [(-120, 230), (130, 60)], role=JAY, gaze=(0, 0), talk=True)
    bubble(270, 230, 'See you!', pop((n - 6.4) / .25), False, 44, 150)

def side(n):
    street(n, n * 2)
    walkers(n, 160, 390, 'flat', 'flat', (0, 0), (0, 0), y=480, s=.85)
    label(270, 230, 'SIDE BY SIDE', 70, paper)

def eyes(n):
    street(n, n * 2)
    g = 14 * sin(n * 5)
    head(160, 480, 1.0, n, 'flat', gaze=(abs(g), 0))
    head(390, 480, 1.0, n, 'flat', gaze=(-abs(g), 0), role=JAY)
    sweat(250, 400, n, .7); sweat(480, 400, n + .4, .7)
    label(270, 780, 'TOTAL SILENCE', 74, paper)

def cricket(n):
    rect(-200, -200, 740, 1160, '#2a3a2a', 0, None)
    tr(270, 480, 2.0)
    oval(0, 0, 70, 30, '#6ac04a', ink, 5); oval(70, -6, 26, 22, '#6ac04a', ink, 5)
    dot(80, -12, 5, ink)
    for d in (-1, 1): line([(-20 + d * 30, 20), (-40 + d * 30, 55 + 6 * sin(n * 20))], ink, 5)
    line([(85, -26), (130, -70 + 10 * sin(n * 9))], ink, 3)
    tr()
    label(270, 760, '*CRICKET*', 80 * (1 + .05 * sin(n * 20)), '#9fe08a')

def fake_phone(n):
    street(n, n * 2)
    actor(270, 430, 1.0, n, 'squint', [(-40, 200), (40, 200)], gaze=(0, 14))
    phone(270, 430 + 170, .45)
    label(270, 860, 'FAKE PHONE CHECK', 60, gold)

def shoe(n):
    street(n)
    bob = 6 * sin(n * 20)
    actor(270, 560 + bob, .9, n, 'squint', [(-60, 330), (60, 330)], role=JAY, gaze=(0, 14))
    for i in range(3): curve((220 + i * 30, 880), (240 + i * 30, 840), (260 + i * 30, 880), paper, 5)
    label(270, 230, 'FAKE SHOE TIE', 70, gold)

def stop_sign(x, y):
    rect(x - 8, y, x + 8, y + 420, '#7a7a8a', 4)
    rect(x - 70, y - 70, x + 70, y + 40, '#3f7fff', 14)
    txt(x, y - 15, 'BUS', 40, paper, 'impact')

def bus_stop(n):
    street(n)
    stop_sign(270, 280)
    u = ease((n - 14.8) / .8)
    walkers(n, lerp(40, 140, u), lerp(500, 400, u), 'flat', 'flat', (14, 0), (-14, 0), y=560, s=.7, walk=u < 1)
    k = pop((n - 16.0) / .25)
    if k > 0: label(270, 900, 'SAME BUS STOP', 64 * k + 1, red)

def stare(n):
    street(n)
    stop_sign(270, 220)
    head(150, 560, 1.0, n, 'flat', gaze=(14, 0))
    head(400, 560, 1.0, n, 'flat', gaze=(-14, 0), role=JAY)
    label(270, 830, '...HEY AGAIN', 74, paper)

def hud(n):
    hudbadge(105, 62, 'CRINGE', f'{cringe(n)}%', 1, red if cringe(n) > 60 else '#e08a2e', 80)
    if n < 2.8:
        title(n, ['WHAT IF YOU SAID BYE', 'THEN WALKED THE SAME WAY?'], .05, y=178, sizes=[42, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.6, same, (1, 270, 480)),
    (3.2, walking1, (1, 270, 480)),
    (4.7, waved, (1, 270, 480)),
    (5.9, see_you, (1, 270, 480)),
    (7.3, side, (1, 270, 480)),
    (8.8, eyes, (1, 270, 480)),
    (10.2, cricket, (1, 270, 480)),
    (11.4, fake_phone, (1, 270, 480)),
    (12.9, shoe, (1, 270, 480)),
    (14.6, bus_stop, (1, 270, 480)),
    (16.4, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.6, 6.4, 7.2, 8.0, 8.8, 9.6, 10.4, 11.2, 12.0, 12.8, 13.6, 14.4, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=14.4, test='test' in sys.argv, sheet_times=times, hud=hud)
