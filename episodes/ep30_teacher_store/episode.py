"""Ep30: What if you saw your teacher at the grocery store?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Saw Your Teacher at the Grocery Store'
PARK = 3
BOXC = [red, '#3f7fff', gold, grass, '#ff8ad0', '#9a6aff']

def awk(n): return min(100, int(n * 6))

def store(n):
    rect(-200, -200, 740, 1160, '#e8f4ff', 0, None)
    for r in range(4):
        y = 140 + r * 150
        rect(-200, y + 100, 740, y + 120, '#a0a8b8', 0)
        for i in range(12):
            x = -40 + i * 52
            rect(x, y + 10, x + 44, y + 100, BOXC[(i + r * 2) % 6], 4)
            oval(x + 22, y + 50, 12, 12, paper, None)
    rect(-200, 760, 740, 1160, '#d6dce8', 0, None)
    for i in range(-200, 760, 90): line([(i, 760), (i + 40, 1160)], '#c6ccd8', 4)

def cart(x, y, s=1):
    tr(x, y, s)
    rect(-80, -60, 80, 30, '#c0c8d8', 6)
    for i in range(4): line([(-60 + i * 40, -50), (-60 + i * 40, 20)], '#8a94a8', 4)
    oval(-55, 60, 16, 16, ink); oval(55, 60, 16, 16, ink)
    tr()

def hook(n):
    store(n)
    actor(400, 560, .55, n, 'smile', [(-110, 120), (110, 60)], role=PARK, gaze=(-10, 0))
    sh = 3 * sin(n * 50)
    actor(160 + sh, 600, .85, n, 'shock', [(-130, 60), (130, 60)], gaze=(14, 0))
    cart(250, 820, 1)
    label(400, 430, 'MS. PARK?!', 50, red)

def spot(n):
    store(n)
    head(270, 500, 1.4, n, 'shock', gaze=(14, 0))
    k = pop((n - 1.6) / .2)
    for i in (-1, 1): label(270 + 210 * i, 430, '!', 100 * k + 1, red)
    label(270, 830, 'OUT OF SCHOOL', 64, gold)

def frozen(n):
    store(n)
    actor(270, 480, 1.0, n, 'shock', [(-130, 40), (130, 40)], gaze=(0, 0))
    k = clamp((n - 3.6) / .4)
    if k > 0:
        rect(80, 220, 460, 880, '#bfe6ffaa' if False else '#cfeeff', 30, '#6fb8ff', 8) if False else None
        for i in range(6):
            x, y = 100 + (i % 2) * 340, 300 + (i // 2) * 200
            rect(x - 30 * k, y - 30 * k, x + 30 * k, y + 30 * k, '#cfeeff', 8, '#6fb8ff', 4)
    label(270, 200, 'FROZEN', 80 * pop((n - 3.64) / .25) + 1, '#9fe0ff')

def eats(n):
    store(n)
    actor(270, 500, 1.0, n, 'smile', [(-140, 40), (140, 0)], role=PARK, gaze=(14, 0))
    tr(270 + 140, 500, 1)
    poly([(-10, -60), (40, -40), (30, 30), (-20, 10)], gold); tr()
    k = pop((n - 6.4) / .25)
    if k > 0: label(270, 200, 'TEACHERS EAT??', 64 * k + 1, red)

def lives(n):
    classroom(n)
    rect(-200, -200, 740, 1160, '#0a0a3080', 0, None) if False else None
    desk(640)
    head(270, 560, .9, n, 'sleep', role=PARK)
    rect(140, 610, 400, 680, '#ff8ad0', 20)
    for i in range(3):
        u = (n * .8 + i / 3) % 1
        txt(400 + 40 * u, 470 - 100 * u, 'z', 30 + 20 * u, paper, 'impact', ink)
    label(270, 840, 'THEY LIVE AT SCHOOL', 54, gold)

def crackers(x, y, s=1):
    tr(x, y, s)
    rect(-45, -60, 45, 60, '#ff9a3a', 6)
    txt(0, -20, 'CRACK', 18, paper, 'impact', ink, 2); txt(0, 6, 'ERS', 18, paper, 'impact', ink, 2)
    for i in range(3): dot(-20 + i * 20, 36, 7, gold)
    tr()

def hide(n):
    store(n)
    sh = 4 * sin(n * 30)
    actor(270, 560, .9, n, 'worry', [(-60, 70), (60, 70)], gaze=(14, 0))
    crackers(270 + sh, 640, .7)
    sweat(400, 500, n, .8)
    label(270, 220, 'HIDING', 80, paper)

def tiny(n):
    store(n)
    head(270, 480, 1.4, n, 'squint', gaze=(14, 0))
    crackers(270, 620, 1.0)
    label(270, 850, 'TOTALLY INVISIBLE', 56, gold)

def sees(n):
    store(n)
    u = ease((n - 11.7) / .4)
    head(270, 500, 1.3, n, 'squint' if u < .5 else 'shock', gaze=(lerp(14, 0, u), 0), role=PARK)
    if u > .5: label(270, 830, 'SPOTTED', 80 * pop((n - 11.9) / .25) + 1, red)

def waves(n):
    store(n)
    w = 40 * sin(n * 12)
    actor(270, 480, 1.0, n, 'smile', [(-120, 220), (150 + w, -140)], role=PARK, gaze=(0, 0), talk=True)
    bubble(270, 220, 'Hi Max!', pop((n - 12.9) / .25), False, 40, 120)

def panic(n):
    store(n)
    sh = 10 * sin(n * 50)
    head(270 + sh, 500, 1.4, n, 'worry', gaze=(14 * sin(n * 9), 0))
    sweat(450, 420, n, 1); sweat(90, 430, n + .4, 1)
    label(270, 830, 'SAY SOMETHING', 70, red)

def morning(n):
    store(n)
    actor(270, 480, 1.0, n, 'grin', [(-120, 220), (150, -140)], gaze=(0, 0), talk=n < 16.1)
    bubble(270, 220, 'Good morning, class!', pop((n - 14.9) / .25), True, 34, 210)

def night(n):
    store(n)
    rect(-200, 60, 740, 170, '#151c44', 0)
    oval(440, 115, 34, 34, '#ffe9a0', None)
    for i in range(5): dot(40 + i * 80, 90 + 20 * (i % 2), 4, paper)
    clockface(100, 330, 1.1, 7, 0, n)
    actor(170, 620, .75, n, 'flat', [(-110, 180), (110, 180)], gaze=(14, 0))
    actor(400, 620, .75, n, 'flat', [(-110, 180), (110, 180)], role=PARK, gaze=(-14, 0))
    k = pop((n - 16.5) / .25)
    if k > 0: label(370, 330, '7 PM', 90 * k + 1, gold)

def hud(n):
    hudbadge(115, 62, 'AWKWARD', f'{awk(n)}%', 1, red if awk(n) > 60 else '#e08a2e', 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU SAW YOUR', 'TEACHER AT THE STORE?'], .05, y=178, sizes=[42, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.5, spot, (1, 270, 480)),
    (3.0, frozen, (1, 270, 480)),
    (5.2, eats, (1, 270, 480)),
    (7.3, lives, (1, 270, 480)),
    (8.6, hide, (1, 270, 480)),
    (10.4, tiny, (1, 270, 480)),
    (11.4, sees, (1, 270, 480)),
    (12.5, waves, (1, 270, 480)),
    (13.6, panic, (1, 270, 480)),
    (14.8, morning, (1, 270, 480)),
    (16.1, night, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.4, 5.6, 6.6, 7.6, 8.9, 9.8, 10.8, 11.6, 12.1, 12.9, 13.9, 14.6, 15.4, 16.6, 17.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.0, test='test' in sys.argv, sheet_times=times, hud=hud)
