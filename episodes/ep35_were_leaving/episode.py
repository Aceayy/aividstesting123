"""Ep35: What if your family said "we're leaving" at a family party?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Family Said Were Leaving at a Party'
MOM, AUNT, DAD = 5, 3, 2

def mins(n):
    if n < 7.4: return int(n * 1.35)
    if n < 8.6: return int(10 + (n - 7.4) * 8.3)
    if n < 15.5: return int(20 + (n - 8.6) * 2.9)
    return int(40 + (n - 15.5) * 2)

def party(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    for i in range(9):
        x = 20 + i * 62
        line([(x, 90), (x + 31, 130 + 10 * sin(n * 3 + i)), (x + 62, 90)], ink, 4)
        poly([(x + 6, 95), (x + 31, 150 + 10 * sin(n * 3 + i)), (x + 56, 95)], [red, gold, '#3f7fff', grass][i % 4], ink, 3)
    rect(-200, 780, 740, 1160, '#c48a5a', 0)

def door(x=470):
    rect(x - 80, 230, x + 80, 780, '#7a3f2a', 8); dot(x - 50, 520, 10, gold)

def hook(n):
    party(n); door()
    actor(130, 560, .55, n, 'grin', [(-100, 60), (100, 60 + 30 * sin(n * 9))], role=MOM, gaze=(14, 0), talk=True)
    actor(290, 560, .55, n, 'smile', [(-100, 150), (100, 150)], role=AUNT, gaze=(-14, 0), talk=True)
    actor(450, 600, .5, n, 'grin', [(-100, 230), (100, 230)], gaze=(-14, 0), legs=10 * sin(n * 10))
    bubble(150, 360, "We're leaving!", pop((n - .3) / .25), False, 28, 130)

def excited(n):
    party(n)
    head(270, 530, 1.4, n, 'grin', gaze=(0, 0))
    for i in range(6): star(70 + i * 80, 330 + 30 * sin(n * 6 + i), 16)
    label(270, 820, 'FINALLY!', 90, gold)

def shoes(n):
    rect(-200, -200, 740, 1160, '#ffcf9a', 0, None)
    for d, x in ((-1, 170), (1, 370)):
        rect(x - 90, 500 + (20 if d > 0 else 0) * sin(n * 10), x + 90, 600 + (20 if d > 0 else 0) * sin(n * 10), red, 30)
        rect(x - 90, 580, x + 90, 620, paper, 10)
    for i in range(3): line([(140 + i * 30, 520), (160 + i * 30, 560)], paper, 6)
    label(270, 300, 'SHOES ON', 80, paper)
    label(270, 760, 'READY TO GO', 60, grass)

def chatting(n):
    party(n)
    wv = 30 * sin(n * 9)
    actor(150, 480, .8, n, 'grin', [(-120, 100), (130, -40 + wv)], role=MOM, gaze=(14, 0), talk=True)
    actor(390, 480, .8, n, 'grin', [(-130, -40 - wv), (120, 100)], role=AUNT, gaze=(-14, 0), talk=True)
    k = pop((n - 6.5) / .25)
    if k > 0: label(270, 230, 'MOM + AUNTIE', 64 * k + 1, red)

def clock_shot(n, t0, m, txt_):
    rect(-200, -200, 740, 1160, '#c9d6f0', 0, None)
    h = 6 + (n - t0) * 3
    clockface(270, 450, 2.8, h, (n - t0) * 600 % 60, n)
    k = pop((n - t0 - .1) / .25)
    label(270, 830, txt_, 90 * k + 1, red)

def ten(n): clock_shot(n, 7.3, 10, '10 MINUTES')
def twenty(n): clock_shot(n, 8.5, 20, '20 MINUTES')

def at_door(n):
    party(n); door(420)
    actor(250, 470, .9, n, 'worry', [(-130, 230), (120, 230)], gaze=(-14, 0), hat=True)
    sweat(370, 420, n, .9)
    label(270, 230, 'BY THE DOOR', 64, paper)

def sweating(n):
    party(n)
    head(270, 460, 1.4, n, 'worry', gaze=(-14, 0), hat=True)
    sweat(430, 380, n, 1.2); sweat(110, 400, n + .3, 1.2); sweat(400, 520, n + .6, 1)
    oval(270, 760, 160, 30, '#9fd8ff', ink, 4)
    label(270, 860, 'JACKET ON. SWEATING.', 50, red)

def dad(n):
    party(n)
    actor(270, 470, 1.0, n, 'grin', [(-130, 230), (150, -60)], role=DAD, gaze=(0, 0), hat=True, talk=True)
    for d in (-1, 1): oval(270 + d * 24, 470 + 46 + 3 * sin(n * 4), 26, 10, '#4a2a1a', None)
    label(450, 720, 'DAD', 56, paper)
    bubble(270, 230, 'Okay, for real now.', pop((n - 13.6) / .25), False, 34, 200)

def hope(n):
    party(n)
    head(270, 480, 1.4, n, 'shock', gaze=(0, 0), hat=True)
    label(270, 820, 'FOR REAL?!', 90, gold)

def forty(n):
    rect(-200, -200, 740, 1160, '#151c44', 0, None)
    for i in range(10): dot(40 + i * 52, 120 + 60 * ((i * 7) % 3), 4, paper)
    h = 9 + (n - 15.4) * 3
    clockface(270, 450, 2.8, h, (n - 15.4) * 600 % 60, n)
    label(270, 830, '40 MIN LATER', 80 * pop((n - 15.5) / .25) + 1, gold)

def car(x, y):
    rect(x - 220, y - 120, x + 220, y + 60, '#3f7fff', 30)
    rect(x - 180, y - 210, x + 140, y - 110, '#bfe6ff', 20)
    oval(x - 130, y + 70, 45, 45, ink); oval(x + 130, y + 70, 45, 45, ink)

def driveway(n):
    rect(-200, -200, 740, 1160, '#1c2550', 0, None)
    for i in range(10): dot(40 + i * 52, 80 + 40 * ((i * 7) % 3), 4, paper)
    rect(-200, 720, 740, 1160, '#5a5a6a', 0)
    car(150, 650)
    head(110, 510, .45, n, 'flat', gaze=(14, 0), hat=True)
    wv = 25 * sin(n * 9)
    actor(340, 560, .5, n, 'grin', [(-100, 60), (110, -30 + wv)], role=MOM, gaze=(14, 0), talk=True)
    actor(470, 560, .5, n, 'grin', [(-110, -30 - wv), (100, 60)], role=AUNT, gaze=(-14, 0), talk=True)
    label(270, 880, 'NEW CONVERSATION', 60, gold)

def window(n):
    rect(-200, -200, 740, 1160, '#1c2550', 0, None)
    rect(40, 260, 500, 760, '#3f7fff', 40)
    rect(80, 300, 460, 640, '#bfe6ff', 24)
    head(270, 500, 1.1, n, 'flat', gaze=(0, 0), hat=True)
    for i in range(3): curve((400 + i * 20, 360), (412 + i * 20, 390), (400 + i * 20, 420), ink, 5)
    label(270, 860, 'STILL WAITING', 74, paper)

def hud(n):
    hudbadge(115, 62, 'WAITING', f'{mins(n)} MIN', 1, red if mins(n) > 15 else '#e08a2e', 90)
    if n < 3.8:
        title(n, ['WHAT IF YOUR FAMILY SAID', '"WE\'RE LEAVING"?'], .05, y=178, sizes=[36, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.8, excited, (1, 270, 480)),
    (3.9, shoes, (1, 270, 480)),
    (5.2, chatting, (1, 270, 480)),
    (7.3, ten, (1, 270, 480)),
    (8.5, twenty, (1, 270, 480)),
    (9.7, at_door, (1, 270, 480)),
    (11.4, sweating, (1, 270, 480)),
    (12.8, dad, (1, 270, 480)),
    (14.6, hope, (1, 270, 480)),
    (15.4, forty, (1, 270, 480)),
    (16.4, driveway, (1, 270, 480)),
    (18.0, window, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.6, 4.4, 5.2, 6.0, 6.8, 7.6, 8.4, 9.2, 10.0, 10.8, 11.6, 12.4, 13.2, 14.0, 14.8, 15.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=16.6, test='test' in sys.argv, sheet_times=times, hud=hud)
