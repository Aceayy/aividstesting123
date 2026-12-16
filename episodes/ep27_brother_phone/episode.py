"""Ep27: What if your little brother borrowed your phone?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Little Brother Borrowed Your Phone'
BRO = 4
FACES = ['grin', 'shock', 'squint', 'angry', 'smile', 'worry']

def selfies(n): return min(400, int(n * 75)) if n < 10.4 else 400

def big_phone(n, bg='#f4f1ff'):
    rect(-200, -200, 740, 1160, '#3a3a50', 0, None)
    rect(60, 70, 480, 940, ink, 40)
    rect(76, 100, 464, 910, bg, 26, None)

def hook(n):
    bedroom(n)
    u = sin(n * 10)
    actor(140, 480, .85, n, 'worry', [(-120, 230), (170 + 10 * u, 60)], gaze=(14, 0))
    actor(400, 560, .65, n, 'grin', [(-170 - 10 * u, 0), (110, 230)], role=BRO, gaze=(-14, 0))
    phone(285 + 8 * u, 525, .4)

def run_off(n):
    bedroom(n)
    s = sin(n * 18)
    x = lerp(200, 460, clamp((n - 1.8) / 1.6))
    actor(x, 560, .65, n, 'grin', [(-120 * s, 200), (150, -40)], role=BRO, gaze=(14, 0), legs=30 * s, talk=True)
    phone(x + 150 * .65, 560 - 60 * .65, .3)
    speedlines(n, paper, 6, 400, 900, 100)
    label(270, 230, 'JUST 5 MINUTES', 60, gold)

def selfie(n):
    big_phone(n, '#ffd9f0')
    f = FACES[int(n * 4) % len(FACES)]
    head(270, 480, 1.3, n, f, gaze=(0, 0), role=BRO)
    if (n * 4) % 1 < .15: rect(76, 100, 464, 910, paper, 26, None)
    oval(270, 840, 40, 40, paper, ink, 6)
    label(270, 180, '400 SELFIES', 60, red)

def wallpaper(n):
    big_phone(n, '#7ec8ff')
    head(270, 560, 1.4, n, 'grin', gaze=(0, 0), role=BRO)
    txt(270, 200, '7:41', 90, paper, 'impact', ink, 4)
    k = pop((n - 6.2) / .3)
    if k > 0: label(270, 820, 'NEW WALLPAPER', 54 * k + 1, gold)

def calling(n):
    big_phone(n, '#2a2a40')
    head(270, 380, .8, n, 'smile', role=5)
    txt(270, 560, 'GRANDMA', 50, paper, 'impact')
    txt(270, 620, 'calling' + '.' * (int(n * 4) % 4), 30, '#a0a0b0', 'arialbd')
    oval(270, 800, 50, 50, grass, None)

def video(n):
    big_phone(n, '#7ec8ff')
    rect(76, 100, 464, 500, '#ffe0b0', 26, None)
    head(270, 320, .95, n, 'shock', gaze=(0, 0), role=5, talk=True)
    rect(76, 510, 464, 910, '#c9f0d6', 26, None)
    head(270, 720, .95, n, 'grin', gaze=(0, 0), role=BRO, talk=True)
    label(270, 505, 'ON VIDEO', 64, red)

def back(n):
    bedroom(n)
    actor(270, 480, 1.0, n, 'grin', [(-130, 230), (110, 80)], gaze=(10, 10))
    phone(270 + 110, 480 + 80 - 60, .5)
    for i in range(4): star(80 + i * 120, 300 + 20 * sin(n * 6 + i), 12)
    label(270, 200, 'PHONE BACK!', 70, gold)

def glyphs(x, y, n, w_=300):
    for i in range(int(w_ / 34)):
        cx = x - w_ / 2 + i * 34
        k = (i * 7 + int(y)) % 5
        line([(cx, y - 12), (cx + 20, y - 12)], ink, 4)
        if k % 2: line([(cx + 10, y - 16), (cx + 10, y + 14)], ink, 4)
        if k > 1: line([(cx, y + 4), (cx + 20, y + 12)], ink, 4)
        if k == 3: oval(cx + 10, y, 8, 8, None, ink, 3)

def japanese(n):
    big_phone(n)
    for i in range(6):
        rect(100, 160 + i * 100, 440, 240 + i * 100, '#e6e2f2', 14, None)
        glyphs(280, 200 + i * 100, n, 260)
    head(270, 840, .5, n, 'shock', gaze=(0, -14))
    label(270, 140, "IT'S IN JAPANESE", 50, red)

def ringtone(n):
    big_phone(n, '#ff8a8a')
    sh = 10 * sin(n * 50)
    head(270 + sh, 480, 1.3, n, 'shock', gaze=(0, 0), role=BRO)
    tr(270 + sh, 480, 1.3); oval(0, 64, 34, 40, ink); tr()
    label(270, 820, 'AAAAAAH!', 80, gold)

def stare(n):
    bedroom(n)
    actor(200, 480, 1.0, n, 'flat', [(-130, 230), (130, 60)], gaze=(0, 0))
    sh = 6 * sin(n * 50)
    phone(200 + 130 + sh, 480 + 60 - 60, .5)
    for d in (1,):
        for i in range(3): curve((370 + i * 22, 380), (385 + i * 22, 420), (370 + i * 22, 460), ink, 5)
    actor(450, 640, .5, n, 'grin', [(-110, 230), (110, 230)], role=BRO, gaze=(-14, 0), talk=True)
    label(270, 200, 'NEW RINGTONE', 64, red)

def hud(n):
    hudbadge(105, 62, 'SELFIES', str(selfies(n)), 1, red if selfies(n) > 100 else '#e08a2e', 80)
    if n < 1.8:
        title(n, ['WHAT IF YOUR BROTHER', 'BORROWED YOUR PHONE?'], .05, y=178, sizes=[42, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.8, run_off, (1, 270, 480)),
    (3.4, selfie, (1, 270, 480)),
    (5.45, wallpaper, (1, 270, 480)),
    (7.4, calling, (1, 270, 480)),
    (8.4, video, (1, 270, 480)),
    (10.4, back, (1, 270, 480)),
    (12.0, japanese, (1, 270, 480)),
    (13.9, ringtone, (1, 270, 480)),
    (15.5, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=15.6, test='test' in sys.argv, sheet_times=times, hud=hud)
