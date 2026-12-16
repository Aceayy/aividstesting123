"""Ep17: What if you said "I know a shortcut"?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Said I Know a Shortcut'

def lost(n): return int(n * 1.9) if n < 12.8 else 24

def street(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(4):
        x = -100 + i * 180
        rect(x, 260, x + 160, 600, ['#ff8fb1', '#ffca44', '#c094ff', '#7bd36a'][i], 8)
        rect(x + 40, 320, x + 120, 400, '#e6f2ff', 6)
    rect(-200, 600, 740, 1160, '#c9c4d6', 0, None)
    rect(455, 380, 475, 700, '#8a8aa0', 4); rect(395, 380, 535, 440, grass, 8); txt(465, 410, 'START', 30, paper, 'impact', ink, 3)

def yard(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    rect(-200, 560, 740, 1160, grass, 0, None)
    for i in range(-2, 10): rect(i * 70, 420, i * 70 + 50, 600, '#f4e3c0', 6)
    rect(-200, 470, 740, 500, '#f4e3c0', 4)

def dog(x, y, s, n, run=True):
    tr(x, y, s)
    b = 10 * sin(n * 25) if run else 0
    oval(0, b, 90, 55, '#d9a066')
    line([(80, -20 + b), (120 + 10 * sin(n * 30), -60 + b)], '#d9a066', 18)
    for i, dx in enumerate((-55, -20, 30, 60)): rect(dx - 10 + 20 * sin(n * 25 + i * 2), 30 + b, dx + 10 + 20 * sin(n * 25 + i * 2), 90 + b, '#d9a066', 6)
    oval(-95, -50 + b, 52, 45, '#d9a066')
    oval(-130, -80 + b, 18, 34, '#8a5a3a'); oval(-62, -80 + b, 18, 34, '#8a5a3a')
    dot(-110, -56 + b, 7, ink); dot(-80, -56 + b, 7, ink)
    D = kit.D; oval(-110, -20 + b, 26, 16, ink); oval(-110, -14 + b, 16, 8, red, None)
    tr()

def hook(n):
    street(n)
    actor(140, 760, .5, n, 'smile', role=2, gaze=(10, -6))
    actor(270, 500, 1.0, n, 'grin', [(-120, 230), (170, -40)], gaze=(14, -8))
    poly([(450, 250), (520, 300), (450, 350)], gold, ink, 6)

def says(n):
    street(n)
    actor(270, 580, 1.0, n, 'grin', [(-130, 230), (130, -100)], talk=n < 2.7, gaze=(0, -6))
    bubble(270, 300, 'I know a shortcut!', pop((n - 1.28) / .25), True, 32, 180)

def fence(n):
    yard(n)
    rect(-200, 300, 740, 330, '#a0a0b0', 4)
    for i in range(10): line([(i * 60 - 20, 300), (i * 60 - 20, 820)], '#a0a0b0', 6)
    for i in range(12): line([(i * 60 - 80, 300), (i * 60 + 40, 820)], '#a0a0b0', 3); line([(i * 60 + 40, 300), (i * 60 - 80, 820)], '#a0a0b0', 3)
    y = lerp(560, 420, clamp((n - 2.8) / 2.0))
    s = sin(n * 10)
    actor(270, y, .9, n, 'squint', [(-110, -60 - 40 * s), (110, -60 + 40 * s)], gaze=(0, -10), legs=20 * s)
    label(270, 180, '+5 MIN', 70, red)

def backyard(n):
    yard(n)
    rect(320, 520, 520, 620, '#4fb6ff', 20)
    tr(110, 600, 1); poly([(0, 0), (-30, 60), (30, 60)], red, ink, 4); oval(0, 80, 26, 26, '#ffe1ad'); tr()
    x = lerp(80, 300, clamp((n - 5.1) / 2.8))
    s = sin(n * 8)
    actor(x, 470, .75, n, 'worry', [(-110, 230 - 30 * s), (110, 230 + 30 * s)], gaze=(12, 0), legs=20 * s)
    label(270, 200, '+10 MIN', 70, red)

def yard2(n):
    yard(n)
    for i in range(3): rect(60 + i * 150, 640, 150 + i * 150, 680, '#8a5a3a', 6); dot(105 + i * 150, 620, 30, [red, gold, pink][i])
    actor(270, 470, .95, n, 'squint', [(-30, 40), (40, 40)], gaze=(-14 * sin(n * 3), 0), legs=10 * sin(n * 8))
    label(270, 200, "SOMEBODY'S YARD", 52, gold)

def chase(n, speed=1):
    yard(n)
    speedlines(n, paper, 10, 200, 800, 140)
    s = sin(n * 18)
    actor(160, 460, .8, n, 'shock', [(-130 * s, 200), (130 * s, 200)], gaze=(14, 0), legs=40 * s)
    dog(lerp(560, 400, clamp((n - 7.95) / 1.0)), 700, 1.0, n)
    if n > 8.3: label(270, 220, 'WOOF WOOF', 64, red)

def run(n):
    yard(n)
    speedlines(n, paper, 14, 150, 850, 200)
    s = sin(n * 22)
    actor(270, 440, 1.0, n, 'shock', [(-140 * s, 180), (140 * s, 180)], gaze=(-14, 0), legs=45 * s)
    label(270, 180, 'RUN!', 90, gold)

def jump(n):
    yard(n)
    u = clamp((n - 10.7) / .8)
    y = 500 - 200 * sin(pi * u)
    actor(lerp(100, 440, u), y, .75, n, 'grin', [(-130, -80), (130, -80)], gaze=(10, -10), legs=50)
    label(270, 180, 'JUMP!', 90, gold)

def made_it(n):
    rect(-200, -200, 740, 1160, '#bfe9ff', 0, None)
    for i in range(8):
        a = i * pi / 4 + n
        poly([(270, 500), (270 + 700 * cos(a), 500 + 700 * sin(a)), (270 + 700 * cos(a + .2), 500 + 700 * sin(a + .2))], '#e6f7ff', None)
    actor(270, 470, 1.0, n, 'grin', [(-150, -80), (150, -80)], gaze=(0, -6))
    label(270, 190, 'MADE IT OUT!', 70, gold)

def start(n):
    street(n)
    actor(110, 540, .75, n, 'flat', [(-110, 230), (110, 230)], role=2, gaze=(14, 0))
    actor(270, 520, .9, n, 'flat', [(-110, 230), (110, 230)], gaze=(0, 0))
    sweat(370, 470, n, .6)
    k = pop((n - 13.0) / .3)
    if k > 0: label(270, 200, 'RIGHT WHERE YOU STARTED', 40 * k + 1, red)

def hud(n):
    hudbadge(105, 62, 'MINUTES LOST', str(lost(n)), 1, red if lost(n) > 10 else '#e08a2e', 92)
    if n < 2.5:
        title(n, ['WHAT IF YOU SAID', '"I KNOW A SHORTCUT"?'], .05, y=178, sizes=[46, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.25, says, (1.05, 270, 480)),
    (2.8, fence, (1, 270, 480)),
    (5.1, backyard, (1, 270, 480)),
    (6.5, yard2, (1, 270, 480)),
    (7.95, chase, (1, 270, 480)),
    (9.8, run, (1.05, 270, 460)),
    (10.7, jump, (1, 270, 480)),
    (11.5, made_it, (1, 270, 480)),
    (12.75, start, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, .8, 1.5, 2.2, 2.9, 3.6, 4.3, 5.0, 5.7, 6.4, 7.1, 7.8, 8.5, 9.2, 9.9, 10.6, 11.3, 12.0, 12.6, 13.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=12.8, test='test' in sys.argv, sheet_times=times, hud=hud)
