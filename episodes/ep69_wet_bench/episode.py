"""Ep69: What if you sat on a wet bench?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Sat on a Wet Bench'
SIT = 4.1
WETC = '#2a3a8a'

def wet(n):
    return clamp((n - SIT) / 4.0)

def park(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(-200, 600, 740, 1160, '#8fd06a', 0, None)
    for i in range(3): oval(90 + i * 180, 150 + 30 * (i % 2), 70, 26, paper, None)
    dot(470, 240, 40, gold)

def bench(x, y, s, n, shine=True):
    for d in (-1, 1): rect(x + d * 160 * s - 12 * s, y, x + d * 160 * s + 12 * s, y + 140 * s, '#55506e', 4)
    for i in range(2): rect(x - 220 * s, y - 120 * s + i * 50 * s, x + 220 * s, y - 85 * s + i * 50 * s, '#b86e2a', 10 * s)
    rect(x - 230 * s, y - 10 * s, x + 230 * s, y + 30 * s, '#b86e2a', 10 * s)
    if shine:
        for i in range(5):
            dot(x - 180 * s + i * 90 * s, y + 6 * s + 4 * sin(n * 5 + i), 9 * s, '#7fd0ff')

def wetspot(x, y, s, n, k):
    if k > 0: oval(x, y + 255 * s, 75 * s * k + 1, 34 * s * k + 1, WETC, None)

def hook(n):
    park(n)
    bench(270, 700, .9, n)
    u = clamp(n / 2.5)
    actor(lerp(80, 200, u), 450, .7, n, 'smile', legs=25 * sin(n * 7))
    for i in range(4): star(120 + i * 100, 680 + 10 * sin(n * 6 + i), 10, '#ffffff')

def looks(n):
    park(n)
    bench(270, 560, 1.3, n)
    for i in range(5): star(110 + i * 80, 560 + 14 * sin(n * 6 + i), 14, '#ffffff')
    k = pop((n - 2.8) / .25)
    if k > 0: label(270, 860, 'LOOKS DRY', 90 * k + 1, paper)

def sits(n):
    park(n)
    u = ease(clamp((n - 3.9) / .5))
    y = lerp(400, 470, u)
    actor(270, y, .8, n, 'smile' if n < 4.8 else 'shock', [(-150, 220), (150, 220)])
    bench(270, 720, .9, n, shine=False)
    k = pop((n - 4.0) / .25)
    if k > 0: label(270, 900 - 20, 'SIT DOWN', 80 * k + 1, paper)

def notdry(n):
    rect(-200, -200, 740, 1160, '#7fd0ff', 0, None)
    head(270, 480, 1.3, n, 'shock', gaze=(0, 0))
    for i in range(6): dot(80 + i * 76, 240 + 30 * sin(n * 5 + i), 14, paper)
    k = pop((n - 5.4) / .25)
    if k > 0: label(270, 880, 'NOT DRY', 104 * k + 1, red)

def soak(n):
    rect(-200, -200, 740, 1160, '#48446a', 0, None)
    rect(40, 300, 500, 760, '#48446a', 30, ink, 8)
    line([(270, 300), (270, 760)], ink, 6)
    k = wet(n)
    oval(270, 520, 220 * k + 2, 160 * k + 2, WETC, None)
    for i in range(5): dot(110 + i * 80, 800 + ((n * 2 + i * .3) % 1) * 80, 12, '#7fd0ff')
    q = pop((n - 7.3) / .25)
    if q > 0: label(270, 220 + 20, 'RIGHT THROUGH', 68 * q + 1, '#7fd0ff')

def standup(n):
    park(n)
    u = ease(clamp((n - 8.2) / 1.4))
    y = lerp(470, 420, u)
    actor(270, y, .8, n, 'squint', [(-150, 200), (150, 200)])
    wetspot(270, y, .8, n, wet(n))
    bench(270, 760, .9, n, shine=False)
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 900 - 20, 'STAND UP SLOWLY', 62 * k + 1, paper)

def uhoh(n):
    park(n)
    actor(270, 400, .9, n, 'shock', [(-150, 100), (150, 100)])
    wetspot(270, 400, .9, n, 1)
    k = pop((n - 10.0) / .25)
    if k > 0: label(270, 880, 'LOOKS LIKE AN ACCIDENT', 46 * k + 1, red)

def cover(n):
    park(n)
    actor(270, 400, .9, n, 'worry', [(-40, 260), (40, 260)], tilt=10 * sin(n * 8))
    sweat(390, 260, n, 1.2)
    label(270, 880, 'IT WAS THE BENCH', 64, paper)

def car(x, y, s, n):
    rect(x - 260 * s, y - 60 * s, x + 260 * s, y + 90 * s, red, 40 * s)
    rect(x - 170 * s, y - 180 * s, x + 150 * s, y - 50 * s, red, 40 * s)
    rect(x - 140 * s, y - 160 * s, x + 120 * s, y - 60 * s, '#bfe8ff', 20 * s)
    for d in (-1, 1): dot(x + d * 160 * s, y + 90 * s, 50 * s, ink)

def mom(n):
    park(n)
    car(270, 560, 1.0, n)
    head(255, 460, .38, n, 'grin', role=5, talk=True)
    k = pop((n - 12.6) / .25)
    if k > 0: label(270, 880, 'MOM IS HERE', 84 * k + 1, gold)

def horror(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 480, 1.3, n, 'shock', gaze=(16, 0))
    sweat(400, 330, n, 1.4)
    k = pop((n - 13.6) / .25)
    if k > 0: bubble(270, 240, 'READY TO GO?', k, False, 44, 200)

def ending(n):
    park(n)
    car(390, 620, .6, n)
    head(375, 545, .35, n, 'shock', role=5)
    actor(150, 450, .7, n, 'flat', [(-30, 230), (30, 230)])
    wetspot(150, 450, .7, n, 1)

def hud(n):
    hudbadge(115, 62, 'PANTS WET', f'{int(wet(n) * 100)}%', 1, WETC, 90)
    hudbadge(425, 62, 'DRIPS', f'{int(n * 5)}', 1, '#4f8cff', 90)
    if n < 2.65:
        title(n, ['WHAT IF YOU SAT', 'ON A WET BENCH?'], .05, y=178, sizes=[46, 50], cols=[paper, '#7fd0ff'])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.1, 230, 440)),
    (2.65, looks, (1, 270, 480)),
    (3.8, sits, (1, 270, 480)),
    (5.3, notdry, (1, 270, 480)),
    (6.3, soak, (1, 270, 480)),
    (7.9, standup, (1, 270, 480)),
    (9.6, uhoh, (1, 270, 480)),
    (11.0, cover, (1, 270, 480)),
    (12.3, mom, (1, 270, 480)),
    (13.4, horror, (1, 270, 480)),
    (14.8, ending, (1, 270, 480)),
    (15.9, ending, (1.1, 270, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.1, 3.8, 4.5, 5.2, 5.9, 6.6, 7.3, 8.0, 8.7, 9.4, 10.1, 10.8, 11.5, 12.2, 12.9, 13.9]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=5.4, test='test' in sys.argv, sheet_times=times, hud=hud)
