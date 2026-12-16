"""Ep19: What if the waiter said "enjoy your meal" and you said "you too"?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Said You Too to the Waiter'

def cringe(n):
    if n < 3.4: return int(n * 1.5)
    return min(100, 5 + int((n - 3.4) * 9))

def diner(n):
    rect(-200, -200, 740, 1160, '#ffe0b0', 0, None)
    for i in range(-3, 12): rect(i * 80, -200, i * 80 + 40, 1160, '#ffd59a', 0, None)
    for x in (110, 430): dot(x, 140, 40, '#fff4b7'); line([(x, -200), (x, 100)], ink, 4)
    rect(-200, 700, 740, 1160, '#b0673f', 10)
    for i in range(8): rect(-200 + i * 120, 700, -140 + i * 120, 720, '#c97a4f', 0, None)

def plate(x, y, s=1):
    tr(x, y, s); oval(0, 0, 80, 26, paper, ink, 5); oval(0, -8, 46, 14, '#e8b56a', ink, 4); dot(-14, -14, 8, red); dot(14, -12, 8, grass); tr()

def waiter(x, y, s, n, m='smile', talk=False, frozen=False, hands=None):
    actor(x, y, s, n if not frozen else 0.5, m, hands or [(-130, 230), (130, 60)], role=2, talk=talk, gaze=(-10, 0))
    tr(x, y, s); poly([(0, 110), (-30, 92), (-30, 128)], ink, None); poly([(0, 110), (30, 92), (30, 128)], ink, None); dot(0, 110, 9, red); tr()

def ice(k):
    if k <= 0: return
    for i in range(10): line([(-200 + i * 90, -200), (-200 + i * 90 + 600, 1160)], mixc('#ffe0b0', '#bfe9ff', .7), 30)

def hook(n):
    diner(n)
    waiter(380, 540, .9, n, 'smile', talk=1.4 < n < 2.5, hands=[(-160, 200), (130, 60)])
    plate(380 - 160 * .9, 540 + 200 * .9 - 20 * (1 - ease(n / 1.2)))
    head(110, 820, .6, n, 'grin', gaze=(14, -10))
    bubble(330, 330, 'Enjoy your meal!', pop((n - 1.44) / .25), False, 30, 165)

def you_too(n):
    diner(n)
    plate(270, 760, 1.3)
    actor(270, 470, 1.0, n, 'grin', [(-140, 120), (140, 120)], talk=3.3 < n < 4.3, gaze=(0, -6))
    bubble(270, 250, 'You too!', pop((n - 3.36) / .2), True, 40, 120)

def freeze_me(n):
    diner(n); ice(1)
    head(270, 480, 1.4, 0.5, 'shock', gaze=(0, 0))
    rect(80, 260, 460, 720, None, 0, None) if False else None
    label(270, 200, 'FROZEN', 80, '#4fb6ff')

def freeze_waiter(n):
    diner(n); ice(1)
    waiter(270, 470, 1.0, n, 'shock', frozen=True, hands=[(-140, 120), (140, 120)])
    label(270, 200, 'WAITER: FROZEN', 60, '#4fb6ff')

def family(n):
    diner(n)
    u = ease((n - 7.2) / 1.4)
    for i, (x, r, s) in enumerate([(100, 5, .7), (270, 4, .66), (440, 1, .66)]):
        g = lerp(0, -14 if x > 200 else 14, u) if i else lerp(0, 14, u)
        head(x, 480, s, n, 'flat', gaze=(g if i else 14 * u, 0), role=r)
    rect(-200, 640, 740, 1160, '#b0673f', 10)
    for x in (110, 270, 430): plate(x, 700, .8)
    label(270, 230, 'SLOWLY TURNS...', 56, gold)

def stare(n):
    diner(n)
    for i, (x, r) in enumerate([(100, 5), (270, 4), (440, 1)]):
        head(x, 470, .72, n, 'flat', gaze=([14, 0, -14][i], 10), role=r)
    head(270, 820, .7, n, 'worry', gaze=(0, -14))
    label(270, 230, 'EVERYONE STARING', 54, red)

def think(n):
    diner(n)
    actor(270, 480, 1.0, n, 'worry', [(-140, 120), (90, 40)], gaze=(10, -14))
    sweat(380, 430, n, .8); sweat(150, 440, n + .3, .7)
    label(270, 210, 'FIX IT. FIX IT.', 64, gold)

def fix(n):
    diner(n)
    s = sin(n * 16)
    actor(270, 560, .95, n, 'grin', [(-140, -40 + 40 * s), (140, -40 - 40 * s)], talk=True, gaze=(0, 0), legs=10 * s)
    words = [('I mean,', 12.0), ('thanks,', 12.6), ('you too,', 12.96), ('BYE!', 13.52)]
    for i, (wd, t) in enumerate(words):
        k = pop((n - t) / .2)
        if k > 0: label([150, 390, 150, 390][i], 250 + (i // 2) * 90, wd, 56 * k + 1, [paper, paper, gold, red][i])

def plane(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(3): oval((500 - n * 200 + i * 250) % 800 - 130, 200 + i * 220, 80, 28, 'white', None)
    y = lerp(700, 380, clamp((n - 14.3) / 1.5))
    tr(270, y, 1)
    rect(-200, -45, 200, 45, paper, 40)
    poly([(-40, 0), (40, 0), (-20, 120)], '#c8d6f0', ink, 5)
    poly([(150, -40), (200, -120), (210, -40)], red, ink, 5)
    for i in range(4): oval(-130 + i * 60, -8, 18, 18, '#7ec8ff', ink, 3)
    tr()
    head(270 - 130, y - 8, .14, n, 'worry')
    label(270, 820, 'BYE FOREVER', 66, red)

def new_country(n):
    rect(-200, -200, 740, 1160, '#ffd27a', 0, None)
    for i in range(3): rect(-50 + i * 200, 360, 90 + i * 200, 660, ['#ff9a5a', '#c094ff', '#4fb6ff'][i], 10)
    rect(-200, 660, 740, 1160, '#e8c89a', 0, None)
    rect(330, 300, 520, 400, '#4e9a52', 8); txt(425, 335, 'WELCOME', 30, paper, 'impact', ink, 3); txt(425, 372, 'NEW COUNTRY', 22, paper, 'impact', ink, 2)
    rect(420, 400, 432, 700, '#8a8aa0', 0, None)
    actor(220, 480, .9, n, 'flat', [(-130, 230), (130, 230)], gaze=(0, 0))
    rect(320, 600, 400, 700, red, 12); rect(345, 580, 375, 600, ink, 4, None)
    label(220, 230, 'NEW LIFE', 70, gold)

def hud(n):
    c = cringe(n)
    hudbadge(105, 62, 'CRINGE', f'{c}%', 1, red if c > 40 else '#e08a2e', 80)
    if n < 2.3:
        title(n, ['WHAT IF YOU SAID', '"YOU TOO" TO THE WAITER?'], .05, y=178, sizes=[46, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (2.3, you_too, (1.05, 270, 470)),
    (4.4, freeze_me, (1, 270, 480)),
    (5.5, freeze_waiter, (1, 270, 480)),
    (6.9, family, (1, 270, 480)),
    (8.7, stare, (1.05, 270, 480)),
    (10.2, think, (1, 270, 480)),
    (11.9, fix, (1, 270, 480)),
    (14.3, plane, (1, 270, 480)),
    (15.85, new_country, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.4, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.12, test='test' in sys.argv, sheet_times=times, hud=hud)
