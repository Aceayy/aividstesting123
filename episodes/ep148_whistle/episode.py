"""Ep148: What if you tried to learn how to whistle?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from math import sin, cos
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Learn How to Whistle'
TWEET = 9.7

def tries(n):
    if n < 8.35: return int(n * 3)
    if n < 9.6: return 25 + int((n - 8.35) * 300)
    return 400 + int(max(0, n - 12.5) * 4)
def whistles(n): return 1 if n >= TWEET else 0

def bg(n, c='#ffe9f0'):
    rect(-200, -200, 740, 1160, c, 0, None)

def pucker(x, y, s, n, m='flat', red_=0.0):
    head(x, y, s, n, m)
    if red_ > 0:
        oval(x - 55 * s, y + 25 * s, 30 * s, 18 * s, mixc('#ffb0b0', red, red_), None)
        oval(x + 55 * s, y + 25 * s, 30 * s, 18 * s, mixc('#ffb0b0', red, red_), None)
    oval(x, y + 58 * s, 16 * s, 16 * s, '#d0506a', ink, max(2, int(5 * s)))
    dot(x, y + 58 * s, 6 * s, ink)

def air(x, y, n, k=1.0):
    for i in range(3):
        u = (n * 2 + i / 3) % 1
        curve((x + 20 + 120 * u, y - 20 + 15 * i), (x + 60 + 120 * u, y - 30 + 15 * i), (x + 100 + 120 * u, y - 20 + 15 * i), '#9ab0d0', 5)

def notes(x, y, n):
    for i in range(5):
        u = (n * .9 + i / 5) % 1
        nx, ny = x + 40 + 220 * u, y - 60 * sin(u * 6 + i) - 40
        oval(nx, ny, 14, 11, ink, None); line([(nx + 12, ny), (nx + 12, ny - 45)], ink, 5)

def hook(n):
    bg(n)
    pucker(230, 470, 1.3, n, 'squint', .4)
    air(230 + 40, 470 + 75, n)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'WHISTLE?', 115 * k + 1, sea)

def close(n):
    bg(n)
    pucker(270, 620, 1.4, n, 'flat')

def puck(n):
    bg(n)
    pucker(270, 480, 1.6, n, 'flat')
    k = pop((n - 3.1) / .25)
    if k > 0: label(270, 880, 'PUCKER', 140 * k + 1, gold)

def blow(n, start, word, red_=0.0, c=sea):
    bg(n)
    pucker(220, 480, 1.4, n, 'squint', red_)
    air(220 + 40, 480 + 80, n)
    k = pop((n - start) / .25)
    if k > 0: label(270, 880, word, 140 * k + 1, c)

def b1(n): blow(n, 4.35, 'BLOW')
def b2(n): blow(n, 5.1, 'JUST AIR', 0, red)
def b3(n): blow(n, 6.38, 'HARDER', .9, red)
def b4(n): blow(n, 7.4, 'STILL AIR', .6, red)

def week(n):
    bg(n, '#ffdda1')
    day = min(7, 1 + int((n - 8.3) * 6))
    calendar(270, 470, 2.0, day, 'DAY', rip=((n - 8.3) * 6) % 1)
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 880, 'ALL WEEK', 130 * k + 1, sea)

def tweet(n):
    bg(n, '#fff3b0')
    pucker(200, 480, 1.4, n, 'shock')
    notes(260, 560, n)
    for i in range(5): star(80 + 95 * i, 270 + 20 * sin(n * 5 + i), 18, gold)
    k = pop((n - TWEET) / .2)
    if k > 0: label(270, 880, 'TWEEET', 150 * k + 1, gold)

def turn(n):
    bg(n)
    for x, r in ((110, 1), (270, 2), (430, 4)):
        head(x, 480, .7, n, 'shock', role=r)
    k = pop((n - 11.5) / .25)
    if k > 0: label(270, 880, 'WOW', 160 * k + 1, sea)

def again(n):
    bg(n)
    pucker(220, 480, 1.4, n, 'squint', .7)
    air(220 + 40, 480 + 80, n)
    for i in range(3): sweat(130 + 100 * i, 300, n + i)
    k = pop((n - 12.5) / .25)
    if k > 0: label(270, 880, 'ONE MORE', 112 * k + 1, red)

def nothing(n):
    bg(n)
    head(270, 480, 1.4, n, 'flat')
    k = pop((n - 14.3) / .2)
    if k > 0: label(270, 880, 'NOTHING', 140 * k + 1, red)

def endshot(n):
    bg(n)
    head(270, 480, 1.4, n, 'sad')
    label(270, 880, 'NEVER AGAIN', 94, red)

def hud(n):
    hudbadge(115, 62, 'TRIES', '%d' % tries(n), 1, sea, 90)
    hudbadge(425, 62, 'WHISTLES', '%d' % whistles(n), 1, gold, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOU TRIED', 'TO LEARN HOW', 'TO WHISTLE?'], .05, y=178, sizes=[36, 38, 40], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.5, close, (1, 270, 480)),
    (3.0, puck, (1, 270, 480)),
    (4.25, b1, (1, 270, 480)),
    (5.0, b2, (1, 270, 480)),
    (6.25, b3, (1, 270, 480)),
    (7.3, b4, (1, 270, 480)),
    (8.3, week, (1, 270, 480)),
    (9.55, tweet, (1, 270, 480)),
    (10.6, tweet, (1, 270, 480)),
    (11.35, turn, (1, 270, 480)),
    (12.4, again, (1, 270, 480)),
    (13.3, again, (1, 270, 480)),
    (14.2, nothing, (1, 270, 480)),
    (14.7, endshot, (1, 270, 480)),
    (15.6, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.5, 2.8, 3.9, 4.6, 5.7, 6.6, 7.4, 8.6, 9.4, 10.0, 10.5, 11.1, 11.8, 12.4, 12.8, 13.2, 13.6, 13.9, 14.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=TWEET, test='test' in sys.argv, sheet_times=times, hud=hud)
