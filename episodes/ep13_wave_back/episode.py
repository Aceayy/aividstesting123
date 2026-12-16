"""Ep13: What if you waved back at someone who wasn't waving at you?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Waved Back at Someone'

def awk(n):
    if n < 6.9: return int(n * 2)
    if n < 10.2: return int(lerp(14, 80, (n - 6.9) / 3.3))
    return min(100, int(80 + (n - 10.2) * 5)) if n < 14.88 else 999

def street(n, far=False):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(5):
        x = -120 + i * 170
        h = [300, 380, 260, 340, 300][i]
        rect(x, 560 - h, x + 150, 560, ['#ff8fb1', '#ffca44', '#c094ff', '#7bd36a', '#ff9a5a'][i], 8)
        for r in range(2): rect(x + 30, 600 - h + r * 100, x + 120, 650 - h + r * 100, '#e6f2ff', 6)
    rect(-200, 560, 740, 640, '#c9c4d6', 0, None)
    rect(-200, 640, 740, 820, '#6a6a80', 0, None)
    for i in range(6): rect(i * 120 - 60, 725, i * 120, 735, paper, 2, None)
    rect(-200, 820, 740, 1160, '#c9c4d6', 0, None)

def wave_hand(t, sp=10, big=1):
    return (150 * big, -60 + 40 * sin(t * sp))

def hook(n):
    street(n)
    actor(150, 460, .4, n, 'grin', [(-110, 230), (130, -90 + 40 * sin(n * 12))], role=2, gaze=(0, 6))
    actor(330, 620, 1.05, n, 'grin', [(-120, 230), (140 + 20 * sin(n * 10), -80)], gaze=(-12, -10))

def back(n):
    street(n)
    actor(270, 440, .6, n, 'grin', [(-110, 230), (130, -90 + 40 * sin(n * 12))], role=2, gaze=(0, 6), talk=True)
    actor(170, 700, .9, n, 'grin', [(-120, 230), (140, -60 + 40 * sin(n * 11))], gaze=(10, -10))

def smile(n):
    street(n)
    head(270, 470, 1.5, n, 'grin', gaze=(0, 0))
    for i in range(3): star(100 + i * 170, 240 + 20 * sin(n * 8 + i), 16)

def big_wave(n):
    street(n)
    s = sin(n * 14)
    actor(270, 470, 1.0, n, 'grin', [(-150 - 30 * s, -100), (150 + 30 * s, -100)], gaze=(0, -6), legs=10)
    speedlines(n, paper, 6, 200, 500, 60)
    label(270, 200, 'BIG HAPPY WAVE', 56, gold)

def behind(n):
    street(n)
    actor(150, 460, .4, n, 'grin', [(-110, 230), (130, -90 + 40 * sin(n * 12))], role=2, gaze=(0, 6))
    actor(200, 660, .8, n, 'grin', [(-120, -60 + 30 * sin(n * 12)), (140, -60)], gaze=(-10, -10))
    k = pop((n - 7.4) / .3)
    actor(440, 560, .6 * k + .01, n, 'grin', [(-120, 230), (140, -90 + 40 * sin(n * 12))], role=4, gaze=(-10, -6))
    if n > 8.2: label(400, 300, 'BEHIND YOU', 48, red)

def not_you(n):
    street(n)
    u = ease((n - 8.45) / 1.0)
    actor(lerp(120, 220, u), 470, .6, n, 'grin', [(-110, 200), (150, 60)], role=2, gaze=(10, 0), talk=True)
    actor(lerp(440, 340, u), 470, .6, n, 'grin', [(-150, 60), (110, 200)], role=4, gaze=(-10, 0), talk=True)
    if u > .95: burst(280, 520, n, gold, 20, 70)
    actor(270, 790, .7, n, 'shock', [(-110, 220), (150, -100)], gaze=(0, -14))
    label(270, 230, 'NOT AT YOU', 66, red)

def frozen(n):
    street(n)
    head(270, 480, 1.4, n, 'shock', gaze=(-10, 0))
    oval(170, 540, 40, 20, '#ff6a6a', None); oval(370, 540, 40, 20, '#ff6a6a', None)
    tr(270, 480, 1.4); oval(-100, 0, 1, 1, None, None); tr()
    label(270, 200, 'FROZEN', 70, paper)

def hair(n):
    street(n)
    s = sin(n * 10)
    actor(270, 480, 1.05, n, 'squint', [(-130, 230), (40 + 50 * s, -150)], gaze=(0, 0))
    label(270, 190, 'JUST FIXING MY HAIR', 46, gold)
    sweat(390, 430, n, .7)

def walk(n):
    street(n)
    rect(420, 180, 450, 900, '#8a8aa0', 8)
    rect(380, 180, 500, 210, '#6a6a80', 8)
    x = lerp(120, 330, clamp((n - 13.55) / 1.33))
    s = sin(n * 14)
    actor(x, 520, .85, n, 'squint', [(-30 + 40 * s, -120), (-120, 230)], gaze=(0, 0), legs=25 * s)

def bonk(n):
    street(n)
    sh = 10 * sin(n * 50) * clamp(1 - (n - 14.88) / .6)
    rect(380 + sh, -200, 420 + sh, 1160, '#8a8aa0', 8)
    burst(380, 420, n, gold, 30, 110)
    actor(250, 470, 1.0, n, 'sleep', [(-130, 230), (130, 230)], gaze=(0, 0), tilt=-10)
    for i in range(4):
        a = n * 5 + i * pi / 2
        star(250 + 110 * cos(a), 270 + 30 * sin(a), 14)
    label(270, 760, 'BONK', 90, red)

def hud(n):
    a = awk(n)
    hudbadge(105, 62, 'AWKWARD', f'{a}%', 1, red if a > 50 else '#e08a2e', 88)
    if n < 2.3:
        title(n, ['WHAT IF YOU WAVED', 'BACK AT SOMEONE?'], .05, y=178, sizes=[46, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (2.3, back, (1.05, 270, 520)),
    (3.92, smile, (1, 270, 480)),
    (4.85, big_wave, (1.05, 270, 480)),
    (6.9, behind, (1, 270, 480)),
    (8.45, not_you, (1, 270, 480)),
    (10.2, frozen, (1, 270, 480)),
    (11.15, hair, (1, 270, 480)),
    (13.55, walk, (1, 270, 480)),
    (14.88, bonk, (1.05, 300, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.5, 3.2, 3.9, 4.6, 5.3, 6.0, 6.8, 7.6, 8.4, 9.0, 9.6, 10.3, 11.0, 11.7, 12.4, 13.2, 14.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=14.88, test='test' in sys.argv, sheet_times=times, hud=hud)
