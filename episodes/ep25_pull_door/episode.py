"""Ep25: What if you tried to make a cool entrance on the first day of school?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Made a Cool Entrance on the First Day'

def cool(n):
    if n < 4.6: return min(100, 80 + int(n * 4.5))
    if n < 11.3: return max(20, 100 - int((n - 4.6) * 9))
    return 0

def shades(x, y, s, b=0):
    tr(x, y + b, s)
    rect(-82, -22, -12, 26, ink, 10); rect(12, -22, 82, 26, ink, 10)
    line([(-12, 0), (12, 0)], ink, 8)
    line([(-70, -10), (-40, -10)], '#8a86a0', 4); line([(24, -10), (54, -10)], '#8a86a0', 4)
    tr()

def hall(n):
    rect(-200, -200, 740, 1160, '#bfe3c9', 0, None)
    for i in range(-2, 8): rect(i * 120 - 60, 280, i * 120 + 20, 620, '#7e9be6', 6)
    rect(-200, 620, 740, 1160, '#d6d0e0', 0, None)

def door(x=400, open_=0, sign=False):
    rect(x - 110, 150, x + 110, 760, '#7a3f2a', 8)
    rect(x - 98, 162, x + 98, 760, '#3a3050', 0, None)
    rect(x - 98, 162, lerp(x + 98, x - 80, open_), 760, '#b0673f', 6)
    rect(x - 60, 230, x + 40, 330, '#bfe9ff', 6)
    if sign: rect(x - 70, 420, x + 50, 480, paper, 6, ink, 4); txt(x - 10, 450, 'PULL', 34, red, 'impact')
    rect(x + 50, 420, x + 70, 520, '#a0a0b0', 6)

def strut(x, y, s, n, m='grin', glass=True):
    sw = sin(n * 5)
    actor(x, y, s, n, m, [(-130, 230 - 30 * sw), (130, 230 + 30 * sw)], gaze=(10, 0), legs=15 * sw)
    if glass: shades(x, y + s * sin(n * 4) * 3, s)

def hook(n):
    hall(n)
    door(430)
    strut(lerp(180, 230, n / 2), 480, .95, n)
    for i in range(3): star(60 + i * 60, 360 + 30 * sin(n * 6 + i), 12)

def slowmo(n):
    hall(n)
    strut(270, 470, 1.1, n * .4)
    speedlines(n * .3, paper, 6, 300, 800, 90)
    label(270, 200, 'FIRST DAY', 70, gold)

def windup(n):
    hall(n)
    door(430)
    u = ease((n - 3.6) / .7)
    actor(170, 480, .9, n, 'grin', [(-140, 100), (120, 120)], gaze=(12, 0), legs=lerp(0, 60, u))
    shades(170, 480, .9)
    label(240, 200, 'KICK!', 90, red)

def bonk(n):
    hall(n)
    door(430)
    burst(340, 560, n, gold, 40, 160)
    actor(220, 480, .9, n, 'shock', [(-150, 0), (150, 0)], gaze=(0, 0), tilt=-10)
    shades(220, 470, .9)
    label(240, 200, 'BONK', 100, red)

def pull_sign(n):
    hall(n)
    tr(); door(270, 0, True)
    k = pop((n - 5.4) / .3)
    if k > 0: label(270, 640, "IT'S A PULL DOOR", 52 * k + 1, gold)

def pulling(n):
    hall(n)
    u = ease((n - 6.95) / .7)
    door(400, u, True)
    actor(220, 480, .9, n, 'squint', [(-130, 230), (lerp(260, 160, u), 120)], gaze=(12, 0))
    shades(220, 480, .9)
    sweat(320, 420, n, .6)

def walk_in(n):
    classroom(n)
    x = lerp(80, 270, clamp((n - 7.8) / 1.7))
    strut(x, 480, 1.0, n * .5)
    label(270, 200, 'SUPER SLOW', 66, gold)
    for i in range(3): star(80 + i * 190, 360 + 20 * sin(n * 4 + i), 12)

def whats_up(n):
    classroom(n)
    actor(270, 480, 1.05, n, 'grin', [(-150, 60), (160, 40)], gaze=(0, 0), talk=10.1 < n < 11.2)
    shades(270, 480, 1.05)
    for d in (-1, 1): rect(270 + d * 160 - 8, 480 + 40 - 50, 270 + d * 160 + 8, 480 + 40, ROLES[0][0], 6, ink, 3)
    bubble(270, 260, "What's up.", pop((n - 10.2) / .25), True, 40, 130)

def wrong(n):
    classroom(n)
    rect(60, 120, 480, 200, paper, 12); txt(270, 160, 'BABY YOGA', 50, red, 'impact')
    for i in range(5): head(70 + i * 100, 820 + 10 * sin(n * 3 + i), .38, n, 'shock', gaze=(0, -14), role=[1, 2, 4, 1, 2][i])
    actor(270, 470, .9, n, 'flat', [(-130, 230), (130, 230)], gaze=(0, 10))
    shades(270, 470, .9)
    k = pop((n - 11.68) / .25)
    if k > 0: label(270, 300, 'WRONG CLASSROOM', 52 * k + 1, red)

def back_out(n):
    hall(n)
    door(400, 1)
    x = lerp(400, 200, clamp((n - 12.5) / 1.1))
    actor(x, 480, .9, n, 'flat', [(-130, 230), (130, 230)], gaze=(0, 0), legs=10 * sin(n * 6))
    tr(x, 480, .9); rect(-90, -30, 90, -10, ink, 4); tr()
    label(270, 200, 'BACKING OUT', 66, paper)

def hud(n):
    c = cool(n)
    hudbadge(105, 62, 'COOL LEVEL', f'{c}%', 1, '#6c5ce7' if c > 60 else red, 92)
    if n < 1.9:
        title(n, ['WHAT IF YOU MADE', 'A COOL ENTRANCE?'], .05, y=178, sizes=[46, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 500)),
    (1.9, slowmo, (1, 270, 480)),
    (3.6, windup, (1, 270, 480)),
    (4.45, bonk, (1.1, 280, 480)),
    (5.0, pull_sign, (1.1, 270, 460)),
    (6.6, pulling, (1, 270, 480)),
    (7.8, walk_in, (1, 270, 480)),
    (9.5, whats_up, (1.05, 270, 480)),
    (11.2, wrong, (1, 270, 480)),
    (12.45, back_out, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, .8, 1.6, 2.4, 3.2, 3.9, 4.2, 4.6, 5.3, 6.0, 6.7, 7.4, 8.1, 8.8, 9.5, 10.2, 10.8, 11.4, 12.0, 12.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=11.68, test='test' in sys.argv, sheet_times=times, hud=hud)
