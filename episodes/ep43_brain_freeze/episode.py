"""Ep43: What if you ate ice cream way too fast?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Ate Ice Cream Way Too Fast'
ICE = '#9fdcff'

def temp(n):
    if n < 8.3: return 37 - int(n * .5)
    if n < 11.8: return int(33 - (n - 8.3) * 15)
    if n < 15.5: return -20
    if n < 18.4: return min(37, int(-20 + (n - 15.5) * 40))
    return -20

def cone(x, y, s, n, bites=0):
    tr(x, y, s)
    poly([(-60, 0), (60, 0), (0, 200)], '#e0a050', ink, 6)
    for i in range(4): line([(-50 + i * 30, 10), (-10 + i * 30, 120)], '#b07a30', 4)
    cols = ['#ff9ad0', '#fff0c0', '#8a5a3a']
    for i in range(3 - min(bites, 2)):
        oval(0, -40 - i * 70, 75, 55, cols[i], ink, 6)
        for j in range(5): rect(-40 + j * 20, -60 - i * 70 + (j % 2) * 18, -32 + j * 20, -48 - i * 70 + (j % 2) * 18, [red, gold, '#3f7fff', grass][j % 4], 3, None)
    if bites:
        oval(60, -60 - (2 - min(bites, 2)) * 70, 30, 30, '#ffe3b0', None)
    tr()

def bg(n, c='#ffe3b0'):
    rect(-200, -200, 740, 1160, c, 0, None)
    for i in range(8): dot((i * 83) % 540, (i * 137) % 900 + 50, 18, '#fff2d8')

def hook(n):
    bg(n)
    bite = (n * 3) % 1 < .3
    actor(200, 500, .9, n, 'shock' if bite else 'grin', [(-120, 230), (160, 60)], gaze=(14, 0), talk=True)
    cone(200 + 160 * .9, 500 + 60 * .9 - 80, .7, n, int(n * 2) % 3)
    label(270, 880, 'CHOMP CHOMP', 64, '#ff9ad0')

def scoops(n):
    bg(n, '#ffd9f0')
    cone(270, 560, 1.4 + .03 * sin(n * 6), n)
    speedlines(n, paper, 6, 400, 900, 100)
    label(270, 860, 'WAY TOO FAST', 70, red)

def bite(n, t0, word):
    bg(n)
    k = clamp((n - t0) / .3)
    cone(330, 560, 1.1, n, 1 if k >= 1 else 0)
    head(150, 420, .9, n, 'shock' if k < 1 else 'grin', gaze=(14, 0), talk=k < 1)
    if k >= 1: burst(380, 380, (n - t0 - .3) * 1.5, gold, 60, 140)
    label(270, 860, word, 80, gold)

def bite1(n): bite(n, 3.2, 'BITE ONE')
def bite2(n): bite(n, 5.2, 'BITE TWO')

def happy(n, word, t0):
    bg(n)
    head(270, 480, 1.4, n, 'grin', gaze=(0, 0))
    for i in range(6): star(70 + i * 80, 260 + 25 * sin(n * 6 + i), 16)
    k = pop((n - t0) / .25)
    if k > 0: label(270, 830, word, 80 * k + 1, '#ff9ad0')

def delicious(n): happy(n, 'DELICIOUS', 4.1)
def better(n): happy(n, 'EVEN BETTER', 6.1)

def hits(n):
    bg(n, '#c9e8ff')
    head(270, 520, 1.3, n, 'shock', gaze=(0, -14))
    k = pop((n - 7.6) / .2)
    if k > 0:
        tr(270, 220, k)
        poly([(-20, -80), (30, -80), (5, -10), (40, -10), (-30, 90), (-5, 10), (-40, 10)], gold, ink, 5)
        tr()
    label(270, 850, 'THEN IT HITS', 70, '#3f7fff')

def frost(x, y, s, n):
    for i in range(8):
        a = i * pi / 4 + n * .5
        cx, cy = x + 170 * s * cos(a), y + 150 * s * sin(a)
        for j in range(3):
            b = j * pi / 3
            line([(cx - 16 * cos(b), cy - 16 * sin(b)), (cx + 16 * cos(b), cy + 16 * sin(b))], paper, 5)
    for i in range(6):
        x0 = x - 100 * s + i * 40 * s
        poly([(x0, y - 140 * s), (x0 + 30 * s, y - 140 * s), (x0 + 15 * s, y - (90 - 15 * (i % 2)) * s)], ICE, ink, 3)

def freeze(n):
    bg(n, '#c9e8ff')
    sh = 6 * sin(n * 40)
    head(270 + sh, 500, 1.4, n, 'angry', gaze=(0, 0))
    frost(270 + sh, 500, 1.4, n)
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 850, 'BRAIN FREEZE', 80 * k + 1, ICE)

def cube(n):
    bg(n, '#a8d8f8')
    head(270, 480, 1.2, n, 'shock', gaze=(0, 0))
    rect(70, 260, 470, 700, None, 30, ICE, 16)
    rect(90, 280, 450, 680, None, 24, paper, 4)
    for i in range(3): line([(110 + i * 30, 300), (150 + i * 30, 300 - 0)], paper, 6) if False else line([(100 + i * 25, 330 - i * 0), (130 + i * 25, 290)], paper, 6)
    frost(270, 480, 1.3, n)
    label(270, 850, 'HUMAN ICE CUBE', 70, paper)

def tongue(n):
    bg(n, '#c9e8ff')
    sh = 4 * sin(n * 30)
    head(270 + sh, 480, 1.4, n, 'squint', gaze=(0, 0))
    tr(270 + sh, 480, 1.4)
    oval(0, 64, 28, 26, ink); oval(0, 58 - 6 * abs(sin(n * 6)), 18, 14, '#ff7a9a', None)
    tr()
    tr(400, 560, 1); poly([(0, 0), (40, -60), (20, -60), (20, -110), (-20, -110), (-20, -60), (-40, -60)], gold, ink, 4); tr()
    label(270, 850, 'TONGUE TRICK', 74, '#ff7a9a')

def faces(n):
    bg(n, '#ffd9f0')
    f = ['shock', 'angry', 'squint', 'worry', 'grin', 'sad'][int(n * 6) % 6]
    sh = 10 * sin(n * 25)
    head(270 + sh, 480, 1.4, n, f, gaze=(14 * sin(n * 9), 0), talk=f == 'grin')
    label(270, 850, 'WEIRD FACES', 80, red)

def gone(n):
    bg(n)
    head(270, 480, 1.4, n, 'smile', gaze=(0, 0))
    for i in range(5):
        u = (n * 1.5 + i / 5) % 1
        oval(130 + i * 70, 300 + 300 * u, 10, 14, ICE, ink, 3)
    k = pop((n - 16.3) / .25)
    if k > 0: label(270, 850, "IT'S GONE", 80 * k + 1, grass)

def giant(n):
    bg(n, '#ffd9f0')
    k = clamp((n - 17.6) / .3)
    cone(330, 600, 1.5, n, 2 if k >= 1 else 0)
    head(140, 380, .9, n, 'grin' if k < 1 else 'shock', gaze=(14, 0), talk=True)
    if k >= 1: burst(360, 400, (n - 17.9) * 1.4, gold, 80, 200)
    label(270, 180, 'ANOTHER GIANT BITE', 54, gold)

def again(n):
    bg(n, '#a8d8f8')
    sh = 8 * sin(n * 40)
    head(270 + sh, 480, 1.4, n, 'angry', gaze=(0, 0))
    frost(270 + sh, 480, 1.4, n)
    label(270, 850, 'AGAIN.', 110, ICE)

def hud(n):
    t = temp(n)
    hudbadge(115, 62, 'BRAIN TEMP', f'{t}°', 1, grass if t > 30 else '#3f7fff', 90)
    if n < 3.0:
        title(n, ['WHAT IF YOU ATE', 'ICE CREAM TOO FAST?'], .05, y=178, sizes=[44, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.6, scoops, (1, 270, 480)),
    (3.1, bite1, (1, 270, 480)),
    (4.0, delicious, (1, 270, 480)),
    (5.1, bite2, (1, 270, 480)),
    (6.0, better, (1, 270, 480)),
    (7.2, hits, (1, 270, 480)),
    (8.3, freeze, (1, 270, 480)),
    (9.5, cube, (1, 270, 480)),
    (11.8, tongue, (1, 270, 480)),
    (13.9, faces, (1, 270, 480)),
    (15.5, gone, (1, 270, 480)),
    (16.9, giant, (1, 270, 480)),
    (18.4, again, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 14.0, 15.2, 16.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=16.0, test='test' in sys.argv, sheet_times=times, hud=hud)
