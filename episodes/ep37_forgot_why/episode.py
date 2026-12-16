"""Ep37: What if you walked into a room and forgot why?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Forgot Why You Walked Into a Room'

def mem(n):
    if n < 4.0: return int(100 - n * 25)
    if n < 10.6: return 0
    if n < 12.6: return int((n - 10.6) * 50)
    if n < 15.1: return 100
    return max(0, int(100 - (n - 15.1) * 300))

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0e0', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#bde6d4', 8)
    rect(-200, 560, 740, 700, '#ffba66', 8)
    rect(-200, 700, 740, 1160, '#e0a070', 0)
    for i in range(4): rect(20 + i * 130, 200, 130 + i * 130, 360, '#7ec8ff', 10)
    rect(380, 380, 520, 560, paper, 10)

def doorway(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    rect(180, 160, 400, 800, '#af633c', 0)
    rect(200, 180, 380, 800, '#c9f0e0', 0, None)
    rect(-200, 800, 740, 1160, '#c48a5a', 0)

def cloud(x, y, k, draw=None):
    if k <= 0: return
    tr(x, y, k)
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(a, b, r + 6, ink)
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(a, b, r, paper)
    tr()
    if draw: draw()

def hook(n):
    doorway(n)
    u = clamp(n / 1.0)
    actor(290, 470, .8, n, 'grin' if u < 1 else 'flat', [(-120, 230), (120, 230)], gaze=(0, 0), legs=25 * sin(n * 8) * (1 - u))
    if u >= 1: label(450, 440, '?', 120, red)

def why(n):
    kitchen(n)
    head(270, 520, 1.3, n, 'worry', gaze=(14 * sin(n * 4), -10))
    for i in range(3):
        a = n * 2 + i * 2.1
        txt(270 + 220 * cos(a), 520 + 160 * sin(a), '?', 70, red, 'impact', ink)
    label(270, 840, 'WHY AM I HERE?', 70, gold)

def stop(n):
    kitchen(n)
    actor(270, 440, .9, n, 'flat', [(-120, 230), (120, 230)], gaze=(0, 0))
    k = pop((n - 4.0) / .25)
    if k > 0: label(270, 220, 'FROZEN', 80 * k + 1, '#4f8cff')

def look(n):
    kitchen(n)
    g = 14 * sin(n * 6)
    actor(270, 440, .9, n, 'worry', [(-120, 230), (120, 230)], gaze=(g, 0))
    label(270, 220, 'LOOK AROUND', 70, paper)

def scissors(x, y, s):
    tr(x, y, s)
    oval(-30, 30, 22, 22, None, red, 10); oval(30, 30, 22, 22, None, red, 10)
    line([(-20, 10), (30, -70)], '#a0a0b0', 12); line([(20, 10), (-30, -70)], '#a0a0b0', 12)
    tr()

def think(n, t0, draw, word, col):
    kitchen(n)
    head(270, 700, .8, n, 'squint', gaze=(0, -14))
    cloud(270, 360, pop((n - t0) / .25) * 1.4, draw)
    for i in range(3): dot(230 - i * 10, 560 + i * 25, 10 - i * 2, paper)
    label(270, 160, word, 70, col)

def q_scissors(n): think(n, 6.1, lambda: scissors(270, 370, 1.3), 'SCISSORS?', red)
def q_snack(n):
    def d():
        oval(270, 360, 70, 70, '#c98a4a', ink, 6)
        for a, b in [(-25, -20), (20, -10), (-5, 25), (30, 30)]: dot(270 + a, 360 + b, 10, '#5a2a1a')
    think(n, 7.35, d, 'A SNACK?', gold)
def q_phone(n): think(n, 8.25, lambda: phone(270, 360, .55), 'YOUR PHONE?', '#7ec8ff')

def walk_out(n):
    doorway(n)
    u = clamp((n - 9.2) / 1.2)
    actor(lerp(290, 120, u), 470, .8, n, 'squint', [(-120, 230), (120, 230)], gaze=(-14, 0), legs=25 * sin(n * 8))
    label(270, 900, 'WALK BACK OUT', 64, paper)

def reboot(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 440, 1.2, n, 'sleep', gaze=(0, 0))
    u = clamp((n - 10.7) / 1.1)
    rect(90, 700, 450, 760, paper, 20)
    rect(96, 706, 96 + 348 * u, 754, grass, 16, None)
    label(270, 180, 'RESET BRAIN', 70, '#9a6aff')
    txt(270, 820, 'REBOOTING...', 40, ink, 'impact')

def bulb(x, y, s, on=True):
    tr(x, y, s)
    if on:
        for i in range(8): line([(70 * cos(i * pi / 4), 70 * sin(i * pi / 4)), (100 * cos(i * pi / 4), 100 * sin(i * pi / 4))], gold, 8)
    oval(0, 0, 50, 50, gold if on else '#c8c4d8', ink, 6)
    rect(-22, 44, 22, 80, '#a0a0b0', 6)
    tr()

def works(n):
    doorway(n)
    actor(140, 470, .8, n, 'grin', [(-120, 230), (140, -120)], gaze=(0, 0))
    bulb(140, 200, 1.1 * pop((n - 12.0) / .25) + .01)
    k = pop((n - 12.8) / .25)
    if k > 0: label(370, 640, 'I REMEMBER!', 46 * k + 1, grass)

def walk_in(n):
    doorway(n)
    u = clamp((n - 13.7) / 1.2)
    actor(lerp(120, 290, u), 470, .8, n, 'grin', [(-120, 230), (120, 230)], gaze=(14, 0), legs=25 * sin(n * 8))
    bulb(lerp(120, 290, u), 200, .8)
    label(270, 900, 'WALK BACK IN...', 64, paper)

def forget(n):
    kitchen(n)
    head(270, 520, 1.3, n, 'flat', gaze=(0, 0))
    u = clamp((n - 15.2) / .5)
    bulb(270 + 200 * u, 200 - 100 * u, 1.0 - .5 * u, on=False)
    k = pop((n - 15.3) / .25)
    if k > 0: label(270, 840, 'FORGOT AGAIN', 76 * k + 1, red)

def hud(n):
    m = mem(n)
    hudbadge(115, 62, 'MEMORY', f'{m}%', 1, grass if m > 60 else red, 90)
    if n < 3.6:
        title(n, ['WHAT IF YOU FORGOT WHY', 'YOU WALKED IN?'], .05, y=178, sizes=[38, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.8, why, (1, 270, 480)),
    (3.7, stop, (1, 270, 480)),
    (5.0, look, (1, 270, 480)),
    (6.0, q_scissors, (1, 270, 480)),
    (7.3, q_snack, (1, 270, 480)),
    (8.2, q_phone, (1, 270, 480)),
    (9.2, walk_out, (1, 270, 480)),
    (10.6, reboot, (1, 270, 480)),
    (11.9, works, (1, 270, 480)),
    (13.7, walk_in, (1, 270, 480)),
    (15.0, forget, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 4.8, 5.6, 6.4, 7.0, 7.6, 8.4, 9.2, 10.0, 10.8, 11.6, 12.4, 13.2, 14.0, 14.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=15.2, test='test' in sys.argv, sheet_times=times, hud=hud)
