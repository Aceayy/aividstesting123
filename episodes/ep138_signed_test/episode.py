"""Ep138: What if you had to get a bad test signed by your mom?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Get a Bad Test Signed by Your Mom'
STOP = 11.8

def attn(n):
    if n < STOP: return int(8 + 5 * sin(n * 4))
    return min(100, int(8 + (n - STOP) * 120))

def signed(n): return 'YES' if n >= 10.6 else 'NO'

def room(n):
    rect(-200, -200, 740, 1160, '#e6dcff', 0, None)
    rect(-200, 700, 740, 1160, '#b88a64', 0, None)

def table(y=680):
    rect(-200, y, 740, y + 40, '#e8894a', 6)
    rect(-200, y + 40, 740, 1160, '#c96f38', 0, None)

def test_paper(x, y, s, sig=0.0, rot=0):
    tr(x, y, s)
    rect(-120, -150, 120, 150, paper, 8)
    for i in range(5): line([(-90, -80 + 35 * i), (60, -80 + 35 * i)], '#c8d0e0', 4)
    oval(70, -100, 40, 40, None, red, 6)
    txt(70, -100, 'D', 54, red, 'impact')
    line([(-90, 110), (90, 110)], ink, 3)
    if sig > 0:
        pts = [(-80 + 160 * i / 12, 95 + 10 * sin(i * 2.2)) for i in range(int(12 * min(1, sig)) + 1)]
        if len(pts) > 1: line(pts, '#2a4ad0', 4)
    tr()

def mom(n, x, y, s, m='smile', phone=True, talk=True, hands=None):
    if phone: hands = [(-130, 240), (115, 0)]
    actor(x, y, s, n, m, hands, role=5, talk=talk)
    if phone:
        rect(x + 120 * s, y - 60 * s, x + 150 * s, y + 40 * s, ink, 8)

def hook(n):
    room(n)
    mom(n, 170, 430, .75, 'smile', talk=True)
    table(680)
    u = ease(n / 1.4)
    test_paper(lerp(470, 320, u), 790, .7)
    actor(470, 520, .5, n, 'squint', [(-260, 300), (130, 240)])
    k = pop((n - .1) / .25)
    if k > 0: label(270, 250 if False else 900, 'SIGN IT', 120 * k + 1, red)

def nervous(n):
    room(n)
    head(270, 560, 1.3, n, 'worry')
    for i in range(3): sweat(150 + 120 * i, 400, n + i)

def dgrade(n, start, word, sig=0):
    room(n)
    test_paper(270, 520, 1.7, sig)
    k = pop((n - start) / .25)
    if k > 0: label(270, 900, word, 130 * k + 1, red)

def nervous2(n):
    room(n)
    head(270, 620, 1.3, n, 'worry', gaze=(0, 12))
    for i in range(3): sweat(150 + 120 * i, 460, n + i)

def phone2(n):
    room(n)
    mom(n, 270, 480, 1.1, 'grin', talk=True)
    label(270, 880, 'ON THE PHONE', 92, gold)

def callback2(n):
    room(n)
    mom(n, 270, 500, 1.05, 'flat', talk=n < 15.9)
    tr(270, 240, 1); rect(-230, -45, 230, 45, paper, 20); txt(0, 0, "I'LL CALL YOU BACK", 38, ink, 'impact'); tr()

def gotd(n): dgrade(n, 4.15, 'GOT A D')

def sighere(n):
    room(n)
    test_paper(270, 300, 2.0)
    line([(140, 520), (240, 590)], red, 10); poly([(230, 600), (260, 590), (240, 570)], red, None)
    k = pop((n - 5.45) / .25)
    if k > 0: label(270, 880, 'SIGN HERE', 120 * k + 1, sea)

def phonecall(n):
    room(n)
    mom(n, 270, 450, .9, 'grin', talk=True)
    for i in range(3):
        u = (n * 1.5 + i / 3) % 1
        curve((420 + 30 * u, 380), (450 + 40 * u, 430), (420 + 30 * u, 480), sea, 5)
    k = pop((n - 6.75) / .25)
    if k > 0: label(270, 880, 'ON THE PHONE', 92 * k + 1, gold)

def slide(n):
    room(n)
    table(600)
    u = ease((n - 8.8) / 1.0)
    test_paper(lerp(470, 250, u), 760, .9)
    tr(lerp(470, 250, u) + 90, 820, 1); oval(0, 0, 36, 32, '#ffb67d'); tr()
    k = pop((n - 8.8) / .25)
    if k > 0: label(270, 250, 'SLIDE', 140 * k + 1, sea)

def signs(n):
    room(n)
    mom(n, 200, 420, .7, 'smile', talk=True)
    table(600)
    sig = min(1, max(0, (n - 10.1) / .8))
    test_paper(320, 800, .9, sig)
    px = 320 + .9 * (-80 + 160 * sig)
    line([(px, 800 + .9 * 95), (px + 50, 800 + .9 * 95 - 110)], '#2a4ad0', 12)
    k = pop((n - 10.1) / .25)
    if k > 0: label(270, 200, 'NO LOOK', 100 * k + 1, gold)

def yes(n):
    room(n)
    actor(270, 470, .9, n, 'grin', [(-130, 240), (160, -220)])
    for i in range(5): star(80 + 95 * i, 260 + 30 * sin(n * 5 + i), 18, gold)
    k = pop((n - 11.32) / .2)
    if k > 0: label(270, 880, 'YES', 160 * k + 1, sea)

def stops(n):
    room(n)
    mom(n, 270, 450, .9, 'flat', talk=False)
    k = pop((n - 11.85) / .25)
    if k > 0: label(270, 880, 'WAIT', 150 * k + 1, red)

def reads(n):
    room(n)
    mom(n, 150, 450, .75, 'shock', talk=False)
    test_paper(390, 470, 1.1, 1)
    k = pop((n - 12.85) / .25)
    if k > 0: label(270, 880, 'THE D', 150 * k + 1, red)

def callback(n):
    room(n)
    mom(n, 270, 450, .9, 'flat', talk=n < 15.9)
    k = pop((n - 14.15) / .25)
    if k > 0:
        tr(270, 240, k); rect(-230, -45, 230, 45, paper, 20); txt(0, 0, "I'LL CALL YOU BACK", 38, ink, 'impact'); tr()

def endshot(n):
    room(n)
    head(270 + 10 * sin(n * 20), 480, 1.4, n, 'shock')
    label(270, 880, 'UH OH', 150, red)

def hud(n):
    hudbadge(115, 62, 'SIGNED', signed(n), 1, sea, 90)
    hudbadge(425, 62, 'MOM LOOKING', '%d%%' % attn(n), 1, red, 90)
    if n < 3.6:
        title(n, ['WHAT IF YOU HAD TO', 'GET A BAD TEST', 'SIGNED BY YOUR MOM?'], .05, y=178, sizes=[34, 38, 34], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, nervous, (1, 270, 480)),
    (3.0, nervous2, (1, 270, 480)),
    (4.0, gotd, (1, 270, 480)),
    (5.3, sighere, (1, 270, 480)),
    (6.6, phonecall, (1, 270, 480)),
    (7.7, phone2, (1, 270, 480)),
    (8.7, slide, (1, 270, 480)),
    (10.0, signs, (1, 270, 480)),
    (11.25, yes, (1, 270, 480)),
    (11.75, stops, (1, 270, 480)),
    (12.75, reads, (1, 270, 480)),
    (14.05, callback, (1, 270, 480)),
    (15.1, callback2, (1, 270, 480)),
    (16.0, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 2.8, 3.8, 4.9, 5.9, 6.9, 7.8, 8.8, 9.6, 10.0, 10.4, 10.9, 11.5, 12.1, 12.6, 13.2, 13.9, 14.3, 14.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=STOP, test='test' in sys.argv, sheet_times=times, hud=hud)
