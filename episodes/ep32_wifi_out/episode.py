"""Ep32: What if the Wi-Fi went out for five whole minutes?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If the Wi-Fi Went Out for Five Minutes'
MOM, BRO = 5, 4
BACK = 15.3

def wifi(x, y, s=1, bars=3, c=grass, cross=False):
    tr(x, y, s)
    for i, r in enumerate((30, 60, 90)):
        col = c if i < bars else '#c8c4d8'
        curve((-r, -r * .45), (0, -r * 1.15), (r, -r * .45), ink, 22)
        curve((-r, -r * .45), (0, -r * 1.15), (r, -r * .45), col, 12)
    dot(0, 0, 14, c if bars else '#c8c4d8')
    tr()
    if cross:
        for d in (-1, 1): line([(x - 80 * s, y - 100 * s + d * 0), (x + 80 * s, y + 20 * s)] if d < 0 else [(x + 80 * s, y - 100 * s), (x - 80 * s, y + 20 * s)], red, 16 * s)

def hook(n):
    bedroom(n)
    sh = 4 * sin(n * 40)
    actor(220 + sh, 480, .9, n, 'shock', [(-60, 120), (120, 40)], gaze=(14, 10))
    phone(220 + sh + 120 * .9, 480 - 10, .45)
    wifi(440, 600, .6, 0, cross=True)

def screen(n, scr):
    rect(-200, -200, 740, 1160, '#3a3a50', 0, None)
    rect(60, 70, 480, 940, ink, 40)
    rect(76, 100, 464, 910, '#f4f1ff', 26, None)
    scr()

def nointernet(n):
    def s():
        wifi(270, 460, 1.6, 0, cross=True)
        txt(270, 620, 'NO INTERNET', 44, ink, 'impact')
    screen(n, s)

def refresh(n, fast=1):
    def s():
        a = n * 6 * fast
        tr(270, 460, 1.4)
        for i in range(10):
            b = a + i * .55
            dot(70 * cos(b), 70 * sin(b), 6 + i * 1.2, '#4f8cff')
        tr()
        txt(270, 640, 'Loading...', 36, '#8a86a0', 'arialbd')
        tap = (n * 4 * fast) % 1 < .3
        oval(320, 760 - (20 if tap else 0), 50, 70, ROLES[0][0], ink, 5)
    screen(n, s)

def refresh1(n):
    refresh(n)
    label(270, 180, 'REFRESH', 70, gold)

def refresh2(n):
    refresh(n, 3)
    label(270, 180, 'REFRESH AGAIN', 60, red)

def router(x, y, s=1, blink=True, n=0):
    tr(x, y, s)
    rect(-150, -40, 150, 60, '#2a2a40', 16)
    for d in (-1, 1): rect(d * 100 - 8, -150, d * 100 + 8, -40, '#2a2a40', 6)
    for i in range(4): dot(-90 + i * 40, 10, 10, grass if (not blink or (n * 4 + i) % 2 < 1) else '#555')
    tr()

def unplug(n):
    rect(-200, -200, 740, 1160, '#e9d9ff', 0, None)
    router(270, 420, 1.3, n < 7.0, n)
    u = clamp((n - 6.8) / .4)
    line([(270 + 150 * 1.3, 470), (420 + 60 * u, 700 + 60 * u)], ink, 14)
    rect(400 + 60 * u, 690 + 60 * u, 450 + 60 * u, 740 + 60 * u, paper, 8)
    if 6.95 < n < 7.4:
        for i in range(5): star(400 + 40 * cos(i * 1.3), 690 + 40 * sin(i * 1.3), 14)
    label(270, 200, 'UNPLUG', 80, paper)

def scientist(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    actor(270, 440, 1.0, n, 'squint', [(-130, 200), (130, 60)], gaze=(10, 10))
    tr(270, 440, 1.0)
    for d in (-1, 1): oval(d * 45, 0, 34, 30, '#bfe6ffcc' if False else '#bfe6ff', ink, 6)
    line([(-12, 0), (12, 0)], ink, 6)
    tr()
    router(420, 820, .45, False)
    for i in range(3): line([(120, 820 - i * 30), (60, 800 - i * 50)], '#a0a0b0', 4)
    label(270, 160, 'LIKE A SCIENTIST', 58, gold)

def wander(n):
    bedroom(n)
    s = sin(n * 8)
    x = lerp(120, 420, clamp((n - 9.0) / 1.5))
    actor(x, 500, .8, n, 'worry', [(-110, 220), (60, -220)], gaze=(0, -14), legs=25 * s)
    phone(x + 60 * .8, 500 - 260 * .8, .3)
    wifi(x + 60 * .8, 170, .4, 0, c=gold)
    label(270, 880, 'SEARCHING...', 64, paper)

def sky(n):
    rect(-200, -200, 740, 1160, '#9fd8ff', 0, None)
    oval(440, 140, 60, 60, gold, ink, 5)
    rect(-200, 760, 740, 1160, '#7ad06a', 0)
    actor(270, 470, .9, n, 'squint', [(-120, 220), (20, -260)], gaze=(0, -14), legs=6 * sin(n * 9))
    phone(270 + 20 * .9, 470 - 270 * .9 + 10 * sin(n * 8), .35)
    label(270, 880, '1 BAR PLEASE', 66, red)

def table(n, mx='smile', face_mom='grin', face_bro='grin', mxphone=False):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    actor(85, 520, .6, n, face_mom, [(-100, 150), (100, 150)], role=MOM, gaze=(14, 0), talk=not mxphone)
    actor(455, 520, .6, n, face_bro, [(-100, 150), (100, 150)], role=BRO, gaze=(-14, 0), talk=not mxphone)
    actor(270, 470, .7, n, mx, [(-60, 150), (60, 150)] if mxphone else [(-120, 100), (120, 40 + 30 * sin(n * 9))],
          gaze=(0, 14) if mxphone else (14 * sin(n * 2), 0), talk=not mxphone)
    if mxphone: phone(270, 470 + 150 * .7 - 40, .4)
    rect(-200, 700, 740, 1160, '#ae5b48', 10)
    rect(-200, 700, 740, 760, '#ffba66', 10)

def family(n):
    table(n, 'smile')
    label(270, 200, 'TALKING TO FAMILY', 56, gold)

def nice(n):
    table(n, 'grin')
    for i in range(5): star(80 + i * 95, 300 + 20 * sin(n * 5 + i), 16)
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 200, "THEY'RE NICE", 70 * k + 1, grass)

def back(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    k = pop((n - BACK) / .3)
    burst(270, 460, (n - BACK) * 1.2, gold, 180, 320)
    wifi(270, 520, 2.4 * max(k, .1), 3)
    label(270, 820, 'WI-FI IS BACK', 74, gold)

def ignore(n):
    table(n, 'flat', 'sad', 'sad', mxphone=True)
    label(270, 200, 'NEVER SPEAKS AGAIN', 52, red)

def stare(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    actor(150, 420, .8, n, 'flat', [(-110, 220), (110, 220)], role=MOM, gaze=(14, 0))
    actor(400, 440, .8, n, 'flat', [(-110, 220), (110, 220)], role=BRO, gaze=(-14, 0))
    for i in range(3): curve((250 + i * 20, 330), (262 + i * 20, 360), (250 + i * 20, 390), ink, 5)
    label(270, 860, '...HELLO?', 80, paper)

def hud(n):
    if n < BACK:
        s = int(n * 16.5)
        hudbadge(115, 62, 'NO WI-FI', f'{s // 60}:{s % 60:02d}', 1, red, 90)
    else: hudbadge(115, 62, 'WI-FI', 'BACK', 1, grass, 90)
    if n < 3.4:
        title(n, ['WHAT IF THE WI-FI', 'WENT OUT FOR 5 MIN?'], .05, y=178, sizes=[44, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.6, nointernet, (1, 270, 480)),
    (3.5, refresh1, (1, 270, 480)),
    (4.9, refresh2, (1, 270, 480)),
    (6.4, unplug, (1, 270, 480)),
    (7.8, scientist, (1, 270, 480)),
    (9.0, wander, (1, 270, 480)),
    (10.5, sky, (1, 270, 480)),
    (12.0, family, (1, 270, 480)),
    (13.6, nice, (1, 270, 480)),
    (15.0, back, (1, 270, 480)),
    (16.6, ignore, (1, 270, 480)),
    (17.9, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.4, 5.6, 6.2, 7.0, 8.0, 9.0, 9.8, 10.6, 11.4, 12.4, 13.6, 14.4, 15.2, 16.0, 16.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.4, test='test' in sys.argv, sheet_times=times, hud=hud)
