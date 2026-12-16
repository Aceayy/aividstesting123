"""Ep101: What if your mom said clean your room in five minutes?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Mom Said Clean Your Room in Five Minutes'
FALL = 17.4
CLOTHES = [red, sea, gold, '#ff8fb1', '#7bd36a', '#9f7bff', '#ff8a3d']

def timeleft(n):
    s = max(0, int(300 - n * 17))
    return f'{s // 60}:{s % 60:02d}'

def mess(n):
    if n >= FALL: return 100
    if n < 6.6: return 100
    return max(0, int(100 - (n - 6.6) * 34))

def room(n):
    bedroom(n)

def cloth(x, y, s, i, n, spin=0.0):
    c = CLOTHES[i % len(CLOTHES)]
    tr(x, y, s)
    k = i % 3
    if k == 0:
        rect(-50, -30, 50, 40, c, 14)
        rect(-80, -30, -40, 10, c, 10); rect(40, -30, 80, 10, c, 10)
    elif k == 1:
        rect(-30, -40, -4, 50, c, 10); rect(4, -40, 30, 50, c, 10); rect(-30, -50, 30, -20, c, 8)
    else:
        rect(-20, -40, 10, 20, c, 10); rect(-20, 10, 40, 36, c, 14)
    tr()

def mess_floor(n, amt=1.0):
    for i in range(int(14 * amt)):
        cloth(40 + (i * 97) % 480, 760 + (i * 53) % 120, .8, i, n)
    if amt > .5:
        cloth(420, 330, .6, 2, n)
        cloth(120, 420, .7, 1, n)

def closet(x, y, s, n, u=0.0, bulge=0.0):
    rect(x - 120 * s, y - 330 * s, x + 120 * s, y + 330 * s, '#af633c', 10)
    rect(x - 105 * s, y - 315 * s, x + 105 * s, y + 315 * s, '#5a3a2a', 6)
    if u > 0:
        for i in range(10):
            cloth(x - 60 * s + (i % 3) * 60 * s, y + 250 * s - (i // 3) * 110 * s, .8 * s, i, n)
    w = 210 * s * (1 - clamp(u))
    b = bulge * 18 * s * (1 + .3 * sin(n * 20))
    rect(x - 105 * s - b, y - 315 * s - b, x - 105 * s + w + b, y + 315 * s + b, '#e0a76b', 10)
    if w > 30: dot(x - 105 * s + w - 24 * s, y, 12 * s, gold)

def mom(x, y, s, n, m='smile', hands=None, talk=False, g=(-14, 0)):
    actor(x, y, s, n, m, hands, role=5, gaze=g, talk=talk)

def hook(n):
    room(n)
    mess_floor(n)
    for i in range(5):
        a = n * 4 + i * 1.25
        cloth(270 + 200 * cos(a), 480 + 160 * sin(a), .7, i, n)
    actor(270, 430, .8, n, 'shock', [(-170, -60), (170, -60)], gaze=(16 * sin(n * 5), 0))

def momsays(n):
    room(n)
    mess_floor(n)
    mom(330, 430, .8, n, 'angry', [(-180, -60), (150, 220)], talk=True)
    k = pop((n - 1.5) / .25)
    if k > 0: bubble(250, 370, 'CLEAN YOUR ROOM', k, False, 32, 210)

def clockshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    clockface(270, 480, 2.2, 12, int(n * 20) % 60, n)
    k = pop((n - 2.7) / .25)
    if k > 0: label(270, 880, '5 MINUTES', 100 * k + 1, red)

def look(n):
    room(n)
    mess_floor(n)
    actor(270, 430, .8, n, 'worry', gaze=(16 * sin(n * 4), 0))

def everywhere(n):
    room(n)
    mess_floor(n, 1.3)
    for i in range(4):
        cloth(80 + i * 120, 560 + 20 * sin(n * 3 + i), .9, i + 3, n)
    k = pop((n - 5.2) / .25)
    if k > 0: label(270, 220, 'EVERYWHERE', 100 * k + 1, red)

def grab(n):
    room(n)
    u = clamp((n - 6.6) / 1.2)
    mess_floor(n, 1 - u)
    actor(270, 470, .75, n, 'angry', [(-150, 40), (150, 40)], gaze=(0, 0))
    for i in range(int(4 + 10 * u)):
        cloth(200 + (i * 37) % 150, 650 - (i // 3) * 20, .7, i, n)
    k = pop((n - 7.0) / .25)
    if k > 0: label(270, 880, 'GRAB IT ALL', 90 * k + 1, sea)

def shove(n):
    room(n)
    u = 1 - clamp((n - 8.9) / .5)
    closet(380, 480, .9, n, u)
    actor(130, 440, .7, n, 'angry', [(-150, 220), (190, 40 + 20 * sin(n * 16))], gaze=(16, 0))
    for i in range(3):
        a = (n * 2 + i * .33) % 1
        cloth(200 + 160 * a, 480 - 40 * i, .6, i, n)
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 880, 'SHOVE', 120 * k + 1, red)

def pushback(n):
    room(n)
    closet(300, 480, .95, n, 0, 1)
    actor(300, 430, .75, n, 'worry', [(-180, 120), (180, 120)], gaze=(0, 0))
    sweat(400, 350, n)
    for d in (-1, 1): label(300 + d * 200, 300 + 20 * sin(n * 20), 'THUD', 40, red)
    k = pop((n - 10.2) / .25)
    if k > 0: label(270, 880, 'HOLD IT', 110 * k + 1, sea)

def walksin(n):
    room(n)
    closet(380, 480, .8, n, 0, .6)
    actor(380, 450, .65, n, 'worry', [(-160, 120), (160, 120)], gaze=(-14, 0))
    mom(-40 + 140 * clamp((n - 11.4) / .8), 450, .7, n, 'smile', g=(14, 0))
    k = pop((n - 11.7) / .25)
    if k > 0: label(270, 220, 'MOM IS HERE', 90 * k + 1, red)

def great(n):
    room(n)
    closet(400, 480, .8, n, 0, .4)
    actor(400, 450, .65, n, 'grin', [(-160, 120), (160, 120)], gaze=(-14, 0))
    sweat(480, 390, n)
    mom(130, 450, .7, n, 'grin', [(-150, 220), (150, -40)], talk=n < 14.2, g=(14, 0))
    k = pop((n - 13.3) / .25)
    if k > 0: bubble(170, 260, 'LOOKS GREAT', k, False, 34, 180)

def reach(n):
    room(n)
    closet(380, 480, .9, n, 0, .5)
    u = clamp((n - 14.4) / .8)
    mom(160, 450, .75, n, 'smile', [(-150, 220), (100 + 120 * u, 80)], g=(14, 0))
    cloth(160 + (100 + 120 * u) * .75, 450 + 30 * .75, .7, 0, n)
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 880, 'HANG SHIRT', 100 * k + 1, sea)

def creak(n):
    rect(-200, -200, 740, 1160, '#5a3a2a', 0, None)
    u = clamp((n - 15.6) / .9) * .4
    closet(270, 480, 1.4, n, u, 1)
    for i in range(3):
        cloth(270 + 60 * i - 60, 480 + 30 * sin(n * 10 + i), .9, i + 2, n)

def avalanche(n):
    room(n)
    u = clamp((n - FALL + .6) / .6)
    closet(420, 480, .8, n, 1)
    mom(220, 460, .7, n, 'shock', [(-160, -60), (160, -60)], g=(14, -10))
    for i in range(24):
        fx = 330 - (i * 37) % 260
        fy = -100 + (i * 61) % 400 + 900 * u * (.4 + (i % 5) * .12)
        cloth(fx, min(fy, 760 - (i % 4) * 50 + 40 * (i // 6)), .9, i, n)
    head(220, 460, .7, n, 'shock', gaze=(14, -10), role=5)
    if n > FALL: burst(220, 520, (n - FALL) * 2, gold)
    k = pop((n - FALL) / .25)
    if k > 0: label(270, 220, 'AVALANCHE', 110 * k + 1, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'worry', gaze=(-16, 0))
    sweat(400, 380, n)
    label(270, 860, 'UH OH', 130, red)

def hud(n):
    hudbadge(115, 62, 'TIME LEFT', timeleft(n), 1, red, 90)
    hudbadge(425, 62, 'MESS', f'{mess(n)}%', 1, sea, 90)
    if n < 3.6:
        title(n, ['WHAT IF MOM SAID CLEAN', 'YOUR ROOM IN 5 MIN?'], .05, y=178, sizes=[36, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, momsays, (1, 270, 480)),
    (2.5, clockshot, (1, 270, 480)),
    (3.6, look, (1, 270, 480)),
    (4.9, everywhere, (1, 270, 480)),
    (6.5, grab, (1, 270, 480)),
    (8.1, shove, (1, 270, 480)),
    (9.6, pushback, (1, 270, 480)),
    (11.4, walksin, (1, 270, 480)),
    (12.5, great, (1, 270, 480)),
    (14.3, reach, (1, 270, 480)),
    (15.5, creak, (1, 270, 480)),
    (16.6, avalanche, (1, 270, 480)),
    (18.4, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.2, 3.1, 4.0, 4.9, 5.8, 6.6, 7.5, 8.4, 9.3, 10.1, 11.0, 11.9, 12.8, 13.6, 14.5, 15.3, 16.1, 16.9]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=FALL, test='test' in sys.argv, sheet_times=times, hud=hud)
