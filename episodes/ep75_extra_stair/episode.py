"""Ep75: What if you thought there was one more stair?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Thought There Was One More Stair'
SKIN = ROLES[0][0]
NOSTEP = 7.0

def stairs_left(n):
    return max(0, 5 - int(n / 1.3))

def bpm(n):
    if n < NOSTEP: return 70 + int(n * 2)
    return min(190, 84 + int((n - NOSTEP) * 120)) if n < 11 else max(110, 190 - int((n - 11) * 20))

def heart(x, y, s, c=red):
    dot(x - 22 * s, y - 10 * s, 28 * s, c)
    dot(x + 22 * s, y - 10 * s, 28 * s, c)
    poly([(x - 48 * s, y - 2 * s), (x + 48 * s, y - 2 * s), (x, y + 50 * s)], c, None)

def dark(n, light=False):
    rect(-200, -200, 740, 1160, '#f3e6c8' if light else '#1e1b3a', 0, None)
    c = '#c98a5a' if light else '#3a3550'
    e = '#e0b080' if light else '#6c6890'
    for i in range(7):
        x0 = -200 + i * 110
        y0 = 160 + i * 100
        rect(x0, y0, 740, 1160, c, 0, ink, 4)
        line([(x0, y0 + 4), (740, y0 + 4)], e, 8)

def hook(n):
    dark(n)
    actor(260 + 10 * sin(n * 3), 330, .7, n, 'worry', [(-160, 120), (160, 120)], legs=25 * sin(n * 4))

def walkdown(n):
    dark(n)
    u = (n - 2.6) / 2.6
    actor(lerp(200, 330, u), lerp(300, 420, u), .7, n, 'squint', [(-160, 140), (160, 140)], legs=30 * sin(n * 6))
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 860, 'IN THE DARK', 82 * k + 1, '#8d8aa8')

def foot(x, y, s):
    rect(x - 50 * s, y - 220 * s, x + 50 * s, y - 40 * s, '#48446a', 0)
    rect(x - 70 * s, y - 50 * s, x + 90 * s, y + 10 * s, paper, 20 * s)

def reach(n):
    rect(-200, -200, 740, 1160, '#1e1b3a', 0, None)
    rect(-200, 520, 260, 1160, '#3a3550', 0, ink, 4)
    y = 430 + 40 * sin(n * 3)
    foot(380, y, 1.3)
    label(380, 760, '?', 120, '#8d8aa8')
    k = pop((n - 5.4) / .25)
    if k > 0: label(270, 220 + 20, 'ONE MORE STEP', 70 * k + 1, paper)

def nostep(n):
    rect(-200, -200, 740, 1160, '#1e1b3a', 0, None)
    rect(-200, 640, 740, 1160, '#3a3550', 0, ink, 4)
    u = ease(clamp((n - NOSTEP + .3) / .3))
    foot(300, lerp(450, 640, u), 1.3)
    if n > NOSTEP: burst(300, 650, (n - NOSTEP) % .5 + .2, gold, 60, 200)
    k = pop((n - NOSTEP) / .25)
    if k > 0: label(270, 220 + 20, 'NO STEP', 100 * k + 1, red)

def drop(n):
    rect(-200, -200, 740, 1160, '#1e1b3a', 0, None)
    for i in range(10):
        x = 40 + i * 50
        y = 160 + ((n * 900 + i * 70) % 700)
        line([(x, y), (x, y + 80)], '#55506e', 6)
    jolt = 30 * sin(n * 40)
    actor(270, 420 + jolt, .85, n, 'shock', [(-180, -100), (180, -100)])
    k = pop((n - 7.7) / .25)
    if k > 0: label(270, 880, 'BODY DROPS', 86 * k + 1, red)

def heartleaves(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    actor(220, 480, .8, n, 'shock', [(-160, 200), (160, 200)])
    u = clamp((n - 8.9) / 1.4)
    heart(lerp(330, 450, u), lerp(640, 260, u), 1.1 + .3 * sin(n * 20))
    for i in range(3): line([(lerp(330, 450, u) - 60 - i * 20, lerp(640, 260, u) + 40 + i * 20), (lerp(330, 450, u) - 90 - i * 20, lerp(640, 260, u) + 70 + i * 20)], paper, 5)
    k = pop((n - 9.5) / .25)
    if k > 0: label(270, 850, 'HEART: GONE', 76 * k + 1, red)

def grab(n):
    rect(-200, -200, 740, 1160, '#1e1b3a', 0, None)
    rect(380, -200, 740, 1160, '#55506e', 0, ink, 6)
    actor(250, 470, .85, n, 'shock', [(140, -40), (150, 100)], tilt=20 * sin(n * 20))
    sweat(130, 330, n, 1.2)
    k = pop((n - 12.3) / .25)
    if k > 0: label(220, 880, 'GRAB THE WALL', 66 * k + 1, paper)

def floor(n):
    dark(n, light=True)
    rect(-200, 700, 740, 1160, '#c98a5a', 0)
    actor(270, 460, .8, n, 'flat', [(140, -40), (150, 100)])
    rect(0, 120, 120, 200, gold, 20)
    k = pop((n - 13.7) / .25)
    if k > 0: label(270, 880, 'ON THE FLOOR', 84 * k + 1, red)

def ending(n):
    rect(-200, -200, 740, 1160, '#f3e6c8', 0, None)
    head(270, 480, 1.3, n, 'grin', gaze=(16, 0))
    sweat(400, 330, n, 1.2)
    label(270, 880, 'THE WHOLE TIME', 76, red)

def hud(n):
    hudbadge(115, 62, 'STAIRS LEFT', f'{stairs_left(n)}', 1, gold, 90)
    hudbadge(425, 62, 'HEART', f'{bpm(n)}bpm', 1, red, 90)
    if n < 2.6:
        title(n, ['WHAT IF THERE WAS', 'ONE MORE STAIR?'], .05, y=178, sizes=[44, 50], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.12, 270, 420)),
    (2.6, walkdown, (1, 270, 480)),
    (4.0, walkdown, (1.1, 300, 520)),
    (5.2, reach, (1, 270, 480)),
    (6.3, nostep, (1, 270, 480)),
    (7.5, drop, (1, 270, 480)),
    (8.6, heartleaves, (1, 270, 480)),
    (10.0, heartleaves, (1.1, 300, 540)),
    (10.9, grab, (1, 270, 480)),
    (12.2, floor, (1, 270, 480)),
    (13.4, floor, (1.12, 270, 540)),
    (14.6, ending, (1, 270, 480)),
    (15.9, ending, (1.1, 270, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.4, 7.0, 7.6, 8.2, 8.8, 9.4, 10.0, 10.6, 11.2, 11.8, 12.6, 13.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=7.05, test='test' in sys.argv, sheet_times=times, hud=hud)
