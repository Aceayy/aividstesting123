"""Ep14: What if the teacher said "find a partner" and your best friend was absent?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Best Friend Was Absent for Find a Partner'

def alone(n):
    if n < 4.9: return 24
    return max(1, 24 - int((n - 4.9) * 12))

def hook(n):
    classroom(n)
    actor(300, 560, 1.0, n, 'smile', [(-120, 230), (160, -20 + 10 * sin(n * 8))], role=3, talk=n < 2.6, gaze=(-8, 0))
    bubble(250, 330, 'Find a partner!', pop((n - 1.44) / .25), False, 32, 160)

def absent(n):
    classroom(n)
    desk(700)
    actor(150, 560, .8, n, 'worry', [(-110, 200), (110, 200)], gaze=(14, 0))
    rect(300, 600, 500, 700, '#c48a5a', 10)
    label(400, 520, 'EMPTY', 52, red)
    label(270, 300, 'BEST FRIEND: ABSENT', 46, gold)

def shock(n):
    classroom(n)
    head(270, 520, 1.5, n, 'shock', gaze=(0, 0))
    label(270, 200, 'ABSENT?!', 80, red)

def pairing(n):
    classroom(n)
    u = ease((n - 4.9) / 1.4)
    cols = [2, 4, 1, 2, 4, 1]
    for i in range(6):
        row, side = i // 2, i % 2
        y = 330 + row * 200
        x = lerp(70 if side == 0 else 470, 220 if side == 0 else 320, u)
        head(x, y, .45, n, 'grin', gaze=((1 if side == 0 else -1) * 10, 0), role=cols[i])
        if u > .95: star(270, y - 40, 14)
    speedlines(n, paper, 6, 250, 800, 80)
    label(270, 170, '2 SECONDS', 60, gold)

def look(n, side):
    classroom(n)
    desk(720)
    other = 2 if side < 0 else 4
    ox = 120 if side < 0 else 420
    actor(ox, 520, .7, n, 'flat', [(-110, 200), (110, 200)], role=other, gaze=(-side * -14, -10), tilt=side * 30)
    actor(270 - side * 120, 600, .85, n, 'grin', [(-110, 200), (110, 200)], gaze=(side * 16, 0))
    label(270, 280, 'EYE CONTACT?', 54, gold)

def look_l(n): look(n, -1)
def look_r(n): look(n, 1)

def nobody(n):
    classroom(n)
    for i, (x, r) in enumerate([(100, 2), (270, 1), (440, 4)]):
        head(x, 380, .5, n, 'flat', gaze=(-14 if i < 2 else 14, -12), role=r)
        line([(x - 30, 300), (x + 30, 290)], ink, 5)
    actor(270, 650, .75, n, 'sad', [(-110, 200), (110, 200)], gaze=(0, -10))
    label(270, 200, 'NOBODY', 74, red)

def teacher_walk(n):
    classroom(n)
    x = lerp(560, 340, ease((n - 11.2) / 1.0))
    actor(x, 520, .95, n, 'grin', [(-130, 230), (130, 230)], role=3, gaze=(-12, 0), legs=20 * sin(n * 10))
    actor(130, 600, .8, n, 'worry', [(-110, 200), (110, 200)], gaze=(14, -6))

def with_me(n):
    classroom(n)
    actor(330, 520, 1.0, n, 'grin', [(-160, 80), (130, 230)], role=3, talk=n < 13.5, gaze=(-12, 0))
    head(110, 700, .7, n, 'shock', gaze=(14, -10))
    box(270, 250, ['You can work', 'with me!'], pop((n - 12.44) / .3), paper, 36)

def watching(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    for r in range(3):
        for c in range(4):
            x, y = 90 + c * 120, 340 + r * 190
            head(x + (r % 2) * 30, y, .42, n, 'flat', gaze=(0, -14), role=[0, 1, 2, 4][(r + c) % 4] if (r, c) != (0, 0) else 2)
        rect(-200, 410 + r * 190, 740, 450 + r * 190, '#c48a5a', 6)
    label(270, 180, 'WHOLE CLASS WATCHING', 46, gold)

def present(n):
    classroom(n)
    txt(270, 260, 'OUR PROJECT', 50, '#96d1b8', 'comicbd')
    actor(150, 560, .85, n, 'flat', [(-120, 230), (150, 0)], talk=True, gaze=(10, 0))
    actor(410, 560, .85, n, 'grin', [(-120, -60 + 30 * sin(n * 9)), (120, 230)], role=3, gaze=(-10, 0))
    for i in range(5): head(60 + i * 105, 900, .35, n, 'flat', gaze=(0, -14), role=[2, 1, 4, 2, 1][i])

def stare(n):
    classroom(n)
    actor(170, 520, 1.0, n, 'flat', [(-120, 230), (120, 230)], gaze=(0, 0))
    actor(420, 540, .85, n, 'grin', [(-130, 60), (120, -80 + 30 * sin(n * 10))], role=3, gaze=(-10, 0))
    label(270, 180, 'TEAMWORK!', 66, gold)

def hud(n):
    a = alone(n)
    hudbadge(105, 62, 'NO PARTNER', str(a), 1, red if a < 3 else '#e08a2e', 92)
    if n < 2.4:
        title(n, ['WHAT IF YOUR BEST FRIEND', 'WAS ABSENT?'], .05, y=178, sizes=[40, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (2.4, absent, (1, 270, 480)),
    (4.0, shock, (1, 270, 480)),
    (4.9, pairing, (1, 270, 480)),
    (7.0, look_l, (1, 270, 480)),
    (8.4, look_r, (1, 270, 480)),
    (9.4, nobody, (1, 270, 480)),
    (11.2, teacher_walk, (1, 270, 480)),
    (12.4, with_me, (1.05, 270, 460)),
    (13.6, watching, (1, 270, 480)),
    (15.2, present, (1, 270, 480)),
    (16.55, stare, (1.08, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=16.59, test='test' in sys.argv, sheet_times=times, hud=hud)
