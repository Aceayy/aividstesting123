"""Ep11: What if you said "I'm not even tired" at a sleepover?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Said Im Not Even Tired at a Sleepover'

KEYS = [(0, 23 * 60 + 30), (4.0, 24 * 60), (6.9, 25 * 60), (10.9, 26 * 60), (19.3, 30 * 60), (19.6, 39 * 60), (30, 39 * 60 + 20)]
def clock_min(n):
    for (a, x), (b, y) in zip(KEYS, KEYS[1:]):
        if n < b: return int(lerp(x, y, clamp((n - a) / (b - a))))
    return KEYS[-1][1]
def clockstr(n):
    m = clock_min(n) % (24 * 60); h = m // 60
    return f'{(h - 1) % 12 + 1}:{m % 60:02d} {"AM" if h < 12 else "PM"}'

def room(n, day=0):
    wall = mixc('#4a4378', '#ffcf8a', day)
    rect(-200, -200, 740, 1160, wall, 0, None)
    rect(300, 110, 490, 320, '#af633c', 10)
    rect(316, 126, 474, 304, mixc('#151c44', sky, day), 4)
    if day < .5:
        dot(430, 170, 26, '#fff4b7'); dot(418, 160, 25, '#151c44')
        for i in range(5): star(330 + i * 31 % 130, 150 + i * 47 % 130, 5, paper)
    else: dot(430, 170, 30, '#fff4b7')
    line([(395, 126), (395, 304)], '#af633c', 8); line([(316, 215), (474, 215)], '#af633c', 8)
    rect(30, 150, 220, 300, '#ff8fb1', 8); txt(125, 225, 'SLEEPOVER', 26, ink, 'impact')
    rect(-200, 700, 740, 1160, mixc('#5a4a8a', '#c9805a', day), 0, None)

def bag(x, y, n, m='smile', role=0, c=red, talk=False, gaze=(0, 0), s=.7, sit=False):
    if sit:
        actor(x, y, s, n, m, [(-120, 190), (120, 190)], role=role, talk=talk, gaze=gaze, pj=True)
        rect(x - 110 * s * 1.3, y + 200 * s, x + 110 * s * 1.3, y + 520 * s, c, 40)
    else:
        rect(x - 110 * s, y - 10 * s, x + 110 * s, y + 150 * s, paper, 40)
        head(x, y, s, n, m, gaze, role=role, talk=talk)
        rect(x - 135 * s, y + 110 * s, x + 135 * s, y + 520 * s, c, 50)

def must(x, y, s):
    tr(x, y, s)
    curve((0, 38), (-40, 20), (-62, 48), ink, 14); curve((0, 38), (40, 20), (62, 48), ink, 14)
    curve((-62, 48), (-74, 30), (-60, 22), ink, 9); curve((62, 48), (74, 30), (60, 22), ink, 9)
    tr()

def zz(x, y, n):
    k = (n * 1.5) % 1
    txt(x + 20 * k, y - 50 * k, 'z', 34 + 14 * k, paper, 'impact', ink, 3)

def hook(n):
    room(n)
    bag(270, 560, n, 'grin', 0, red, talk=n > 1.1, s=1.0, sit=True)
    bubble(270, 315, "I'm not even tired!", pop((n - 1.12) / .25), True, 30, 190)
    for i in range(4): star(60 + i * 140, 470 + 20 * sin(n * 6 + i), 10)

def lineup(n):
    room(n)
    for i, (x, r, c) in enumerate([(110, 2, '#4f8cff'), (270, 0, red), (430, 4, grass)]):
        bag(x, 560 + 10 * sin(n * 5 + i), n, 'grin', r, c, s=.6, sit=True)
    label(270, 360, 'SLEEPOVER!', 64, gold)

def midnight(n):
    room(n)
    clockface(270, 260, 1.3, 12, 0, n)
    for i, (x, r, c) in enumerate([(110, 2, '#4f8cff'), (270, 0, red), (430, 4, grass)]):
        bag(x, 580 + 18 * abs(sin(n * 9 + i)), n, 'grin', r, c, talk=True, s=.6, sit=True)
    txt(270, 420, 'HAHAHA', 56, gold, 'impact', ink, 4)

def laughing(n):
    room(n)
    for i, (x, r, c) in enumerate([(150, 2, '#4f8cff'), (390, 4, grass)]):
        bag(x, 520 + 24 * abs(sin(n * 10 + i)), n, 'squint', r, c, talk=True, s=.85, sit=True)
    label(270, 260, 'HA HA HA', 64, gold)

def one_am(n):
    room(n)
    clockface(460, 170, .8, 1, 0, n)
    sl = n > 8.45
    bag(220, 520, n, 'sleep' if sl else 'smile', 2, '#4f8cff', talk=not sl, s=.95, sit=True)
    bubble(230, 300, 'And then he said that', 1 if not sl else 0, False, 26, 170)
    if sl:
        bubble(230, 300, 'And then he sa-', 1, False, 26, 170)
        zz(330, 370, n)

def asleep(n):
    room(n)
    bag(160, 520, n, 'sleep', 2, '#4f8cff', s=.8)
    zz(250, 440, n)
    bag(400, 460, n, 'shock', 0, red, s=.85, sit=True, gaze=(-12, 0))
    label(200, 300, 'MID-SENTENCE', 52, red)

def two_am(n):
    room(n)
    rect(-200, -200, 740, 1160, '#000020', 0, None) if False else None
    for i, (x, r, c) in enumerate([(100, 2, '#4f8cff'), (440, 4, grass)]):
        bag(x, 600, n, 'sleep', r, c, s=.55); zz(x + 60, 540, n + i * .4)
    bag(270, 480, n, 'shock', 0, red, s=.9, sit=True, gaze=(-10 * sin(n * 4), 0))
    label(270, 230, 'ONLY ONE AWAKE', 54, gold)

def guys(n):
    room(n)
    poly([(330, 560), (560, 360), (560, 760)], '#fff9c4', None)
    bag(220, 470, n, 'worry', 0, red, talk=True, s=1.1, sit=True, gaze=(12, 0))
    bubble(250, 200, 'Guys?', pop((n - 13.92) / .25), True, 34, 90)

def guys2(n):
    room(n)
    for i, (x, r, c) in enumerate([(150, 2, '#4f8cff'), (390, 4, grass)]):
        bag(x, 520, n, 'sleep', r, c, s=.8); zz(x + 70, 440, n + i * .5)
    bubble(270, 250, 'Guys?', pop((n - 14.88) / .25), True, 40, 110)
    txt(270, 340, '(silence)', 28, paper, 'arialbd', ink, 3)

def stay_up(n):
    room(n, .15)
    bag(270, 470, n, 'shock', 0, red, s=1.1, sit=True, gaze=(0, 0))
    for d in (-1, 1):
        tr(270, 470, 1.1); oval(d * 45, -40, 26, 24, ROLES[0][0]); tr()
    label(270, 210, 'STAY UP ALL NIGHT', 50, gold)
    sweat(380, 400, n, .6)

def prove(n):
    room(n, .35)
    bag(270, 480, n, 'squint', 0, red, s=1.0, sit=True)
    label(270, 230, 'PROVE A POINT', 58, red)
    tr(270, 480 + 8 * sin(n * 30), 1); tr()
    if n > 18.8: zz(380, 360, n)

def wake(n):
    room(n, 1)
    k = ease((n - 19.6) / .5)
    bag(270, 560, n, 'sleep' if n < 20.1 else 'flat', 0, red, s=.95)
    clockface(450, 430, .8, 3, 0, n)
    label(170, 260, '3 PM', 80, gold)

def stache(n):
    room(n, 1)
    bag(270, 440, n, 'flat', 0, red, s=1.25, sit=True)
    k = pop((n - 21.36) / .3)
    if k > 0: must(270, 440 + 1.25 * 3 * sin(n * 4), 1.25 * k)
    label(270, 180, 'MUSTACHE', 68, red)

def reveal(n):
    room(n, 1)
    for i, (x, r, c) in enumerate([(100, 2, '#4f8cff'), (440, 4, grass)]):
        bag(x, 520 + 16 * abs(sin(n * 9 + i)), n, 'grin', r, c, talk=True, s=.55, sit=True)
    rect(470, 560, 490, 640, ink, 4); rect(470, 540, 490, 560, '#2a2a2a', 4)
    bag(270, 500, n, 'flat', 0, red, s=.85, sit=True)
    must(270, 500 + .85 * 3 * sin(n * 4), .85)
    txt(270, 270, 'HAHAHA', 60, gold, 'impact', ink, 4)

def hud(n):
    m = clock_min(n) % (24 * 60)
    hudbadge(105, 62, 'TIME', clockstr(n), 1, red if 1 * 60 <= m < 13 * 60 else '#6c5ce7', 100)
    if n < 2.3:
        title(n, ['WHAT IF YOU SAID', '"I\'M NOT EVEN TIRED"?'], .05, y=178, sizes=[46, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 500)),
    (2.3, lineup, (1, 270, 480)),
    (3.92, midnight, (1, 270, 480)),
    (5.7, laughing, (1.1, 270, 480)),
    (6.88, one_am, (1.05, 270, 480)),
    (9.0, asleep, (1, 270, 480)),
    (10.8, two_am, (1, 270, 480)),
    (12.9, guys, (1.05, 270, 480)),
    (14.85, guys2, (1, 270, 480)),
    (15.95, stay_up, (1.05, 270, 480)),
    (17.9, prove, (1, 270, 480)),
    (19.35, wake, (1, 270, 480)),
    (21.0, stache, (1.05, 270, 460)),
    (22.45, reveal, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.2, 2.2, 3.0, 4.0, 5.2, 6.2, 7.4, 8.6, 9.6, 10.6, 11.6, 12.4, 13.2, 14.2, 15.6, 16.6, 17.6, 18.8, 20.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=21.36, test='test' in sys.argv, sheet_times=times, hud=hud)
