"""Ep129: What if you tried to swing all the way around?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos, radians
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Swing All the Way Around'
TOP = 9.3

def amp(n):
    if n < 3.3: return 60
    if n < 9.3: return 15 + (n - 3.3) * 13
    if n < 11.3: return 95
    if n < 14.2: return 95 - (n - 11.3) * 18
    return max(5, 43 - (n - 14.2) * 12)

def ang(n): return amp(n) * sin(n * 3.2)

def height(n): return 10 if TOP <= n < 11.3 else int(10 * (1 - cos(radians(abs(ang(n))))) + 1)

def pumps(n): return 3 + int(max(0, min(n, 9.3) - 3.3) * 2.5) if n > 0 else 3

def park(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(3): oval(80 + 200 * i - (n * 8) % 200, 120 + 30 * (i % 2), 70, 26, paper, None)
    rect(-200, 820, 740, 1160, grass, 0, None)
    oval(270, 860, 180, 26, '#e0c48a', None)

def frame(px, py):
    line([(px - 230, 840), (px - 170, py)], '#d0504a', 18); line([(px + 230, 840), (px + 170, py)], '#d0504a', 18)
    line([(px - 190, py), (px + 190, py)], '#d0504a', 20)

def swinger(n, a, m='grin', slack=False, kick=0):
    L, py = 300, 400
    r = radians(a)
    px = 270 - .6 * L * sin(r)
    frame(px, py)
    sx, sy = px + L * sin(r), py + L * cos(r)
    s = .55
    for d in (-1, 1):
        top = (px + d * 70, py); bot = (sx + d * 70, sy - 10)
        if slack:
            mid = ((top[0] + bot[0]) / 2 + d * 50, (top[1] + bot[1]) / 2 + 50)
            curve(top, mid, bot, '#7a7a8a', 6)
        else:
            line([top, bot], '#7a7a8a', 6)
    actor(sx, sy - 250 * s, s, n, m, [(-125, 140), (125, 140)], legs=kick)
    rect(sx - 80, sy - 14, sx + 80, sy + 6, '#5a4a3a', 4)

def hook(n):
    park(n)
    swinger(n, ang(n), 'grin')
    speedlines(n, paper, 6)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'ALL THE WAY?', 90 * k + 1, gold)

def friends(n, words=None, start=0):
    park(n)
    actor(150, 470, .8, n, 'shock', role=1, talk=True)
    actor(400, 470, .8, n, 'grin', role=2, talk=True)
    if words:
        for i, (t, w) in enumerate(words):
            k = pop((n - t) / .25)
            if k > 0: label(270, 250 + 0 * i, w, 140 * k + 1, red if i else gold)

def friendswatch(n):
    park(n)
    actor(150, 470, .8, n, 'shock', role=1, gaze=(0, -14))
    actor(400, 470, .8, n, 'shock', role=2, gaze=(0, -14))

def geton(n):
    park(n)
    swinger(n, ang(n) if n > 3.6 else 0, 'smile')
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 880, 'SWING', 130 * k + 1, sea)

def pump(n):
    park(n)
    kick = 40 * sin(n * 9)
    tr(270, 0, 1)
    tr()
    actor(270, 330, 1.0, n, 'grin', [(-130, 150), (130, 150)], legs=kick)
    rect(150, 570, 390, 600, '#5a4a3a', 6)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 880, 'PUMP', 140 * k + 1, sea)

def higher(n, start, z):
    park(n)
    swinger(n, ang(n), 'grin', kick=30 * sin(n * 9))
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, 'HIGHER', 130 * k + 1, red)

def higher1(n): higher(n, 6.15, 1)
def higher2(n): higher(n, 6.62, 1)

def counting(n): friends(n, [(8.35, 'TEN'), (8.82, 'TWENTY')])

def counting0(n):
    friends(n)
    k = pop((n - 7.1) / .25)
    if k > 0: label(270, 250, 'COUNTING', 110 * k + 1, gold)

def loose(n):
    park(n)
    swinger(n, 80, 'shock', slack=n > 10.0)
    k = pop((n - 9.4) / .25)
    if k > 0: label(270, 880, 'AT THE TOP', 110 * k + 1, gold)
    k = pop((n - 10.2) / .25)
    if k > 0: label(270, 765, 'LOOSE', 110 * k + 1, red)

def stomach(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    speedlines(n, paper, 10)
    head(270, 450, 1.5, n, 'shock')
    for i in range(3): sweat(150 + 120 * i, 290, n + i)
    k = pop((n - 11.4) / .25)
    if k > 0: label(270, 880, 'STOMACH DROP', 85 * k + 1, red)

def nope(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    head(270 + 20 * sin(n * 14), 450, 1.5, n, 'worry')
    k = pop((n - 12.45) / .25)
    if k > 0: label(270, 880, 'NEVER MIND', 110 * k + 1, sea)

def slowdown(n):
    park(n)
    swinger(n, ang(n), 'worry')

def drag(n):
    park(n)
    rect(-200, 650, 740, 1160, '#e0c48a', 0, None)
    x = 270 + 140 * sin(n * 3)
    for d in (-1, 1):
        fx = x + d * 70
        line([(fx, 300), (fx, 640)], '#48446a', 50)
        rect(fx - 55, 620, fx + 55, 680, paper, 20)
    for i in range(6):
        u = ((n * 2 + i / 6) % 1)
        oval(x - 160 * (1 if sin(n * 3) > 0 else -1) * u, 680 - 80 * u, 30 + 40 * u, 20 + 25 * u, '#d9b77a', None)
    k = pop((n - 14.3) / .25)
    if k > 0: label(270, 880, 'BRAKES', 130 * k + 1, red)

def shoe(x, y, s, rot=1):
    tr(x, y, s)
    poly([(-100, -30), (-60, -70), (20, -70), (40, -30), (110, -10), (110, 30), (-100, 30)], paper)
    rect(-105, 20, 115, 45, '#d0504a', 12)
    for i in range(3): line([(-40 + 22 * i, -66), (-28 + 22 * i, -40)], ink, 4)
    tr()

def sand(n, t0):
    rect(-200, -200, 740, 1160, grass, 0, None)
    shoe(300, 420, 1.6)
    u = (n - t0)
    for i in range(14):
        v = (u * 1.5 + i / 14) % 1
        dot(170 + 25 * sin(i * 7), 470 + 380 * v, 10, '#d9b77a')
    oval(170, 880, 150 * min(1, u / 2 + .3), 40, '#d9b77a', None)
    k = pop((n - 16.35) / .25)
    if k > 0: label(270, 250, 'FULL OF SAND', 100 * k + 1, gold)

def sand1(n): sand(n, 16.2)

def endshot(n):
    park(n)
    actor(270, 470, .9, n, 'flat', [(-120, 250), (170, -60)])
    shoe(270 + .9 * 190, 470 - .9 * 110, .7)
    for i in range(8):
        v = (n * 1.3 + i / 8) % 1
        dot(270 + .9 * 120 + 10 * sin(i * 5), 420 + 400 * v, 8, '#d9b77a')
    label(270, 250, 'SAND', 150, gold)

def hud(n):
    hudbadge(115, 62, 'HEIGHT', '%d FT' % height(n), 1, red, 90)
    hudbadge(425, 62, 'PUMPS', '%d' % pumps(n), 1, sea, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOU TRIED', 'TO SWING ALL', 'THE WAY AROUND?'], .05, y=178, sizes=[36, 38, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, friendswatch, (1, 270, 480)),
    (3.0, geton, (1, 270, 480)),
    (4.8, pump, (1, 270, 480)),
    (6.1, higher1, (1, 270, 480)),
    (6.55, higher2, (1.2, 270, 560)),
    (7.0, counting0, (1, 270, 480)),
    (8.3, counting, (1.1, 270, 470)),
    (9.25, loose, (1, 270, 480)),
    (11.3, stomach, (1, 270, 480)),
    (12.35, nope, (1, 270, 480)),
    (13.4, slowdown, (1, 270, 480)),
    (14.2, drag, (1, 270, 480)),
    (16.2, sand1, (1, 270, 480)),
    (17.7, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.6, 3.5, 5.0, 6.3, 6.8, 7.4, 8.9, 9.6, 10.5, 11.6, 12.6, 13.6, 14.6, 15.6, 16.5, 17.2, 18.0, 18.8, 19.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=TOP, test='test' in sys.argv, sheet_times=times, hud=hud)
