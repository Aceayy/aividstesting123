"""Ep12: What if your mom said "just one more thing" as you were leaving?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Mom Said Just One More Thing'

def late(n): return int(lerp(0, 180, clamp(n / 14.0)) ** 1) if n < 14 else 180 + int((n - 14) * 4)
def chores(n): return sum(n >= t for t in (5.48, 7.28, 9.36, 10.4, 11.56))

def hall(n):
    rect(-200, -200, 740, 1160, '#bfe3c9', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#b0d8bc', 10)
    rect(-200, 820, 740, 1160, '#c48a5a', 0, None)

def door(x=400, open_=0, sky_c=sky):
    rect(x - 100, 200, x + 100, 820, '#7a3f2a', 8)
    rect(x - 88, 212, x + 88, 820, sky_c, 4)
    rect(x - 88, 640, x + 88, 820, grass, 0, None)
    rect(x - 88, 212, lerp(x + 88, x - 70, open_), 820, '#b0673f', 6)
    if open_ < .5: dot(x + 60, 520, 12, gold)

def dog(x, y, s, n, eat=False):
    tr(x, y, s)
    oval(0, 0, 90, 55, '#d9a066')
    line([(80, -20), (120 + 10 * sin(n * 20), -70)], '#d9a066', 18)
    for dx in (-55, -20, 30, 60): rect(dx - 10, 30, dx + 10, 90, '#d9a066', 6)
    hy = 20 if eat else -50
    oval(-95, hy, 52, 45, '#d9a066')
    oval(-130, hy - 30, 18, 34, '#8a5a3a'); oval(-62, hy - 30, 18, 34, '#8a5a3a')
    dot(-110, hy - 6, 7, ink); dot(-80, hy - 6, 7, ink); dot(-95, hy + 14, 10, ink)
    tr()

def hook(n):
    hall(n)
    door(400, 0)
    actor(220, 470, .95, n, 'grin', [(140, 50 + 10 * sin(n * 12)), (-120, 220)], gaze=(14, 0), legs=10 * sin(n * 8))
    rect(90, 560, 150, 700, red, 16)

def mom_says(n):
    hall(n)
    actor(270, 520, 1.0, n, 'smile', [(-120, 120), (130, -10)], role=5, talk=n < 5.3, gaze=(0, 0))
    box(270, 220, ['Before you go...'], pop((n - 2.72) / .3), paper, 34)
    if n > 3.76: label(270, 320, 'JUST ONE MORE THING', 44, red)

def shocked(n):
    hall(n)
    head(270, 480, 1.4, n, 'shock', gaze=(0, 0))
    label(270, 210, 'ONE MORE THING?', 56, gold)

def trash(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    rect(-200, 700, 740, 1160, '#8a8aa0', 0, None)
    x = lerp(160, 300, clamp((n - 5.45) / 1.8))
    s = sin(n * 12)
    actor(x, 450, .85, n, 'squint', [(120, 260), (-120, 220)], gaze=(12, 0), legs=25 * s)
    oval(x + 170, 700, 70, 80, ink); oval(x + 170, 700, 62, 72, '#3a3a50', None)
    rect(430, 520, 530, 780, '#4e9a52', 10)
    label(270, 230, 'TAKE OUT TRASH', 54, gold)

def feed(n):
    hall(n)
    oval(330, 760, 70, 26, red); oval(330, 752, 56, 14, '#8a5a3a', None)
    dog(400, 650, .9, n, eat=n > 7.9)
    actor(170, 470, .8, n, 'flat', [(140, 200), (-120, 220)], gaze=(12, 6))
    for i in range(4):
        k = (n * 2 + i * .25) % 1
        dot(330 + 10 * sin(i * 3), lerp(560, 740, k), 8, '#8a5a3a')
    label(270, 230, 'FEED THE DOG', 60, gold)

def laundry(n):
    hall(n)
    for i in range(7):
        c = [red, sea, gold, lilac, pink, grass, '#4f8cff'][i]
        rect(80 + i * 10, 760 - i * 44, 460 - i * 10, 800 - i * 44, c, 14)
    actor(270, 330, .7, n, 'worry', [(-140, 200 + 30 * sin(n * 10)), (140, 200 - 30 * sin(n * 10))], gaze=(0, 10))
    label(270, 150, 'FOLD LAUNDRY', 60, gold)

def grandma(n):
    hall(n)
    actor(270, 480, 1.0, n, 'smile', [(-120, 230), (110, 0)], talk=True, gaze=(-10, 0))
    phone(380, 470, .5)
    bubble(270, 230, 'Hi Grandma!', 1, True, 32, 130)
    label(270, 820, 'CALL GRANDMA', 56, gold)

def wifi(n):
    hall(n)
    shake = 12 * sin(n * 40)
    rect(160 + shake, 560, 380 + shake, 640, ink, 16)
    for i in range(3): line([(200 + i * 70 + shake, 560), (190 + i * 80 + shake, 480)], ink, 8)
    for i in range(4): dot(200 + i * 45 + shake, 600, 10, red if (int(n * 6) + i) % 2 else '#4a4a66')
    actor(270, 330, .7, n, 'angry', [(-150, 300), (150, 300)], gaze=(0, 12))
    label(270, 760, 'FIX THE WI-FI', 60, red)

def three_hours(n):
    hall(n)
    door(400, 0, '#ff9a5a')
    clockface(150, 200, 1.0, int(n * 6) % 12, int(n * 360) % 60, n)
    x = lerp(120, 280, clamp((n - 13.05) / 2.2))
    actor(x, 520, .8, n, 'squint', [(-110, 250), (110, 250)], gaze=(12, 0), legs=15 * sin(n * 6))
    sweat(x + 100, 470, n, .6)
    label(270, 330, '3 HOURS LATER', 54, gold)

def door_open(n):
    hall(n)
    door(300, ease((n - 15.3) / .5), '#ff9a5a')
    actor(300, 480, 1.0, n, 'grin', [(-130, 60), (130, 60)], gaze=(0, 0))
    star(160, 320, 20); star(440, 300, 16)
    label(270, 180, 'FINALLY!', 70, gold)

def back_home(n):
    rect(-200, -200, 740, 1160, '#ff9a5a', 0, None)
    dot(270, 520, 120, '#ffd27a')
    rect(-200, 560, 740, 1160, '#4e9a52', 0, None)
    for i, (x, r) in enumerate([(130, 2), (410, 4)]):
        rect(x - 110, 280, x + 110, 560, ['#c094ff', '#ff8fb1'][i], 8)
        poly([(x - 130, 290), (x, 190), (x + 130, 290)], '#7a3f2a')
        actor(x, 440, .5, n, 'smile', [(-110, 230), (120, -60 + 30 * sin(n * 10))], role=r, gaze=(0, 0))
    actor(270, 620, .75, n, 'flat', [(-110, 220), (110, 220)], gaze=(0, -6))
    label(270, 175, 'ALREADY HOME', 60, paper)

def stare(n):
    hall(n)
    door(400, 1, '#ff9a5a')
    actor(240, 470, 1.15, n, 'flat', [(-120, 240), (120, 240)], gaze=(0, 0))
    label(270, 160, '...', 90, paper)

def hud(n):
    hudbadge(105, 62, 'MINUTES LATE', str(late(n)), 1, red if late(n) > 60 else '#e08a2e', 92)
    hudbadge(435, 62, 'CHORES', str(chores(n)), 1, '#6c5ce7', 88)
    if n < 2.2:
        title(n, ['WHAT IF MOM SAID', '"JUST ONE MORE THING"?'], .05, y=178, sizes=[46, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 480)),
    (2.2, mom_says, (1, 270, 480)),
    (4.55, shocked, (1, 270, 480)),
    (5.45, trash, (1, 270, 480)),
    (7.25, feed, (1, 270, 480)),
    (8.7, laundry, (1, 270, 480)),
    (10.35, grandma, (1.05, 270, 480)),
    (11.5, wifi, (1, 270, 480)),
    (13.05, three_hours, (1, 270, 480)),
    (15.25, door_open, (1.05, 270, 460)),
    (16.3, back_home, (1, 270, 480)),
    (17.6, stare, (1.1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.6, 10.4, 11.2, 12.0, 13.0, 14.0, 15.0, 16.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=16.32, test='test' in sys.argv, sheet_times=times, hud=hud)
