"""Ep97: What if you opened the fridge looking for a snack?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Opened the Fridge Looking for a Snack'
CAKE = 18.0

def opens(n):
    for t, v in [(15.7, 5), (9.8, 4), (8.6, 3), (6.3, 2), (0.2, 1)]:
        if n >= t: return v
    return 0

def hunger(n):
    return min(99, int(40 + n * 3.5)) if n < CAKE else 100

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    for i in range(-3, 12):
        for j in range(0, 14): rect(i * 70 + (j % 2) * 35, j * 70, i * 70 + (j % 2) * 35 + 66, j * 70 + 66, '#d8f6e2', 6, None)
    rect(-200, 760, 740, 1160, '#e0a76b', 0, None)
    rect(-200, 740, 740, 780, '#f4e3c0', 6)

def cake(x, y, s, n):
    rect(x - 70 * s, y - 50 * s, x + 70 * s, y + 30 * s, '#8a5a3a', 12)
    rect(x - 70 * s, y - 60 * s, x + 70 * s, y - 30 * s, '#ff9ad0', 12)
    for i in range(3):
        rect(x - 40 * s + i * 40 * s - 4 * s, y - 100 * s, x - 40 * s + i * 40 * s + 4 * s, y - 60 * s, gold, 3)
        dot(x - 40 * s + i * 40 * s, y - 108 * s + 3 * sin(n * 12 + i), 7 * s, red)

def items(x, y, s, n, has_cake=False):
    for i in range(4): rect(x - 150 * s, y - 230 * s + i * 150 * s, x + 150 * s, y - 220 * s + i * 150 * s, '#c8d6f0', 3)
    rect(x - 100 * s, y - 120 * s, x - 70 * s, y - 230 * s + 150 * s - 10 * s, gold, 8)
    oval(x + 40 * s, y - 100 * s, 22 * s, 28 * s, paper)
    rect(x - 40 * s, y + 0 * s, x + 20 * s, y + 70 * s, '#bfeaff', 10)
    oval(x + 80 * s, y + 200 * s, 40 * s, 30 * s, grass)
    if has_cake: cake(x, y - 250 * s, s * .9, n)

def fridge(x, y, s, n, u=0.0, has_cake=False):
    rect(x - 170 * s, y - 400 * s, x + 170 * s, y + 300 * s, '#e6f2ff', 20)
    if u > .05:
        rect(x - 160 * s, y - 390 * s, x + 160 * s, y + 290 * s, '#fffbe0', 14)
        items(x, y, s, n, has_cake)
    w = 340 * s * (1 - .85 * ease(clamp(u)))
    rect(x - 170 * s, y - 400 * s, x - 170 * s + w, y + 300 * s, '#c8d6f0', 20)
    rect(x - 170 * s + w - 40 * s, y - 250 * s, x - 170 * s + w - 26 * s, y - 120 * s, '#7a8aa8', 4)

def kid(x, y, s, n, m='worry', hands=None, walk=False, role=0, g=(14, 0)):
    actor(x, y, s, n, m, hands, gaze=g, role=role, legs=20 * sin(n * 12) if walk else 0)

def glow(x, y, n, u=1.0):
    for i in range(8):
        a = i * .785 + n * .3
        poly([(x, y), (x + 600 * cos(a), y + 600 * sin(a)), (x + 600 * cos(a + .2), y + 600 * sin(a + .2))], mixc('#c9f0d6', '#fff9c4', u * .8), None)

def hook(n):
    kitchen(n)
    u = clamp(n / .6)
    glow(350, 420, n, u)
    fridge(365, 490, .85, n, u)
    kid(115, 460, .68, n, 'grin', [(-150, 220), (170, 120)])

def pov(n, t0=1.3, word=None, wt=0):
    rect(-200, -200, 740, 1160, '#fffbe0', 0, None)
    items(270, 520, 1.5, n)
    for i in range(3):
        u = (n * .7 + i * .33) % 1
        dot(80 + 180 * i, 900 - 600 * u, 8, '#e6f2ff')
    if word:
        k = pop((n - wt) / .25)
        if k > 0: label(270, 880, word, 90 * k + 1, red)

def pov1(n): pov(n)
def pov2(n): pov(n, word='STILL NOTHING', wt=7.6)

def meh(n):
    rect(-200, -200, 740, 1160, '#fff9c4', 0, None)
    head(270, 500, 1.35, n, 'flat', gaze=(0, -10))
    k = pop((n - 3.1) / .25)
    if k > 0: label(270, 880, 'NOTHING GOOD', 80 * k + 1, red)

def shut(n):
    kitchen(n)
    u = 1 - clamp((n - 4.1) / .3)
    fridge(365, 490, .85, n, u)
    if n > 4.4: burst(330, 400, (n - 4.4) * 2, paper)
    kid(115, 460, .68, n, 'sad', [(-150, 220), (170, 120)])
    k = pop((n - 4.4) / .25)
    if k > 0: label(270, 880, 'CLOSE', 120 * k + 1, sea)

def later(n):
    kitchen(n)
    fridge(420, 470, .8, n)
    x = 60 + 120 * sin((n - 5.0) * 2)
    kid(180 + x * .3, 450, .7, n, 'worry', walk=True)
    clockface(110, 240, .8, 3, int((n - 5) * 8) % 60, n)
    k = pop((n - 5.3) / .25)
    if k > 0: label(270, 880, '10 SEC LATER', 80 * k + 1, gold)

def again(n, t0=6.3, word='AGAIN', m='squint'):
    kitchen(n)
    u = clamp((n - t0) / .5)
    glow(350, 420, n, u)
    fridge(365, 490, .85, n, u)
    kid(115, 460, .68, n, m, [(-150, 220), (170, 120)])
    k = pop((n - t0 - .2) / .25)
    if k > 0: label(270, 880, word, 110 * k + 1, sea)

def again1(n): again(n)
def again3(n): again(n, 9.8, 'ONE MORE', 'worry')

def freezer(n):
    rect(-200, -200, 740, 1160, '#cfeeff', 0, None)
    rect(60, 200, 480, 760, '#e6f2ff', 20)
    for i in range(2):
        rect(100 + i * 200, 280, 240 + i * 200, 360, '#bfeaff', 10)
        for j in range(3): rect(110 + i * 200 + j * 44, 290, 145 + i * 200 + j * 44, 350, paper, 6)
    rect(130, 450, 410, 640, grass, 20)
    txt(270, 545, 'PEAS', 60, paper, 'impact')
    for i in range(6):
        u = (n * .8 + i * .17) % 1
        oval(80 + 70 * i, 760 - 200 * u, 30, 14, '#ffffff', None)
    k = pop((n - 8.7) / .25)
    if k > 0: label(270, 880, 'FREEZER', 110 * k + 1, sea)

def momyell(n):
    kitchen(n)
    actor(330, 430, .85, n, 'angry', [(-180, -40), (150, 220)], role=5, gaze=(-16, 0), talk=True)
    k = pop((n - 12.0) / .25)
    if k > 0: bubble(270, 250, 'CLOSE THE FRIDGE!', k, False, 34, 230)
    for i in range(3):
        line([(120 - i * 10, 420 + i * 40), (60 - i * 20, 400 + i * 50)], red, 6)

def jumpclose(n):
    kitchen(n)
    u = 1 - clamp((n - 13.1) / .25)
    fridge(365, 490, .85, n, u)
    h = 60 * max(0, sin((n - 13.0) * 6))
    kid(115, 460 - h, .68, n, 'shock', [(-160, -60), (170, 120)])
    if n > 13.35: burst(330, 400, (n - 13.35) * 2, paper)

def walkaway(n):
    kitchen(n)
    fridge(460, 470, .8, n)
    kid(300 - 140 * (n - 13.8), 450, .7, n, 'sad', walk=True, g=(-14, 0))
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 880, 'GIVE UP', 110 * k + 1, sea)

def bro(n):
    kitchen(n)
    u = clamp((n - 15.6) / .5)
    glow(350, 420, n, u)
    fridge(365, 490, .85, n, u, True)
    actor(115, 490, .66, n, 'smile', [(-150, 220), (170, 100)], role=4, gaze=(14, -8))

def reach(n):
    kitchen(n)
    glow(330, 400, n)
    fridge(330, 520, 1.15, n, 1, True)
    if n > CAKE: burst(330, 230, (n - CAKE) * 2, gold)
    k = pop((n - CAKE) / .25)
    if k > 0: label(270, 880, 'A WHOLE CAKE', 90 * k + 1, red)

def cakeclose(n):
    rect(-200, -200, 740, 1160, '#fffbe0', 0, None)
    actor(170, 470, .85, n, 'grin', [(-150, 220), (160, 160)], role=4, gaze=(14, 0))
    cake(370, 640, 1.4, n)
    star(470, 360, 30 + 6 * sin(n * 8))

def shock(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'shock', gaze=(0, 0))
    label(270, 860, 'WHAT?!', 130, red)

def hud(n):
    hudbadge(115, 62, 'FRIDGE OPENS', str(opens(n)), 1, red, 90)
    hudbadge(425, 62, 'HUNGER', f'{hunger(n)}%', 1, sea, 90)
    if n < 2.7:
        title(n, ['WHAT IF YOU OPENED THE', 'FRIDGE FOR A SNACK?'], .05, y=178, sizes=[34, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, pov1, (1, 270, 480)),
    (2.7, meh, (1, 270, 480)),
    (3.9, shut, (1, 270, 480)),
    (5.0, later, (1, 270, 480)),
    (6.2, again1, (1, 270, 480)),
    (7.4, pov2, (1, 270, 480)),
    (8.5, freezer, (1, 270, 480)),
    (9.7, again3, (1, 270, 480)),
    (11.5, momyell, (1, 270, 480)),
    (13.0, jumpclose, (1, 270, 480)),
    (13.8, walkaway, (1, 270, 480)),
    (15.5, bro, (1, 270, 480)),
    (16.8, reach, (1, 270, 480)),
    (18.3, cakeclose, (1, 270, 480)),
    (19.3, shock, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.1, 2.0, 3.4, 4.6, 5.6, 6.6, 7.6, 8.6, 9.6, 10.8, 11.6, 12.6, 13.8, 14.8, 15.6, 16.6, 17.6, 18.6, 19.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=CAKE, test='test' in sys.argv, sheet_times=times, hud=hud)
