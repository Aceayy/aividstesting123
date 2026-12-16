"""Ep28: What if you got the giggles during a silent test?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Got the Giggles During a Silent Test'
JAY, PARK = 2, 3

def meter(n):
    if n < 3.1: return int(n * 4)
    if n < 15.2: return min(95, int(12 + (n - 3.1) * 6.8))
    return 100

def paper_sheet(x, y, s=1):
    tr(x, y, s)
    rect(-70, -90, 70, 90, paper, 6)
    txt(0, -64, 'TEST', 26, red, 'impact')
    for i in range(5): line([(-50, -30 + i * 24), (50, -30 + i * 24)], '#a0a0b0', 3)
    tr()

def hook(n):
    classroom(n)
    desk(700)
    sh = 4 * sin(n * 40)
    actor(270 + sh, 540, .95, n, 'squint', [(-30, 70), (30, 70)], gaze=(0, 10))
    paper_sheet(270, 790, 1)

def hold(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    sh = 6 * sin(n * 45)
    head(270 + sh, 540, 1.4, n, 'squint', gaze=(0, 0))
    tr(270 + sh, 540, 1.4); oval(-30, 72, 34, 26, ROLES[0][0], ink, 4); oval(30, 72, 34, 26, ROLES[0][0], ink, 4); tr()
    sweat(430, 440, n, .9)
    label(270, 830, 'DONT LAUGH', 64, red)

def snort(n):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    k = pop((n - 4.8) / .25)
    head(270, 480, 1.4, n, 'shock' if n > 4.8 else 'squint', gaze=(0, 0))
    if k > 0:
        burst(270, 560, (n - 4.8) * 1.5, gold, 160, 260)
        label(270, 820, '*SNORT*', 90 * k + 1, gold)
    else: label(270, 820, 'ONE TINY...', 60, paper)

def two_desks(n, mx='worry', jy='flat', shake=0, jgaze=(-14, 0), mgaze=(14, 0)):
    classroom(n)
    desk(700)
    s1, s2 = shake * sin(n * 40), shake * sin(n * 43 + 1)
    actor(150 + s1, 560, .75, n, mx, [(-40, 140), (40, 140)], gaze=mgaze)
    actor(400 + s2, 560, .75, n, jy, [(-40, 140), (40, 140)], role=JAY, gaze=jgaze)
    paper_sheet(150, 800, .7); paper_sheet(400, 800, .7)

def friend(n):
    two_desks(n, 'worry', 'flat' if n < 6.3 else 'squint')
    label(400, 330, 'BRO...', 60, gold)

def shaking(n):
    two_desks(n, 'squint', 'squint', 7, (0, 10), (0, 10))
    sweat(240, 500, n, .7); sweat(490, 500, n + .4, .7)
    label(270, 330, 'NOW HES SHAKING', 52, red)

def teacher(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    desk(650, '#7a3f2a')
    u = ease((n - 9.0) / .4)
    head(270, 520 - 60 * u, 1.3, n, 'squint' if u > .5 else 'flat', gaze=(0, -14 + 26 * u), role=PARK)
    if u > .5:
        for i in (-1, 1): label(270 + 190 * i, 300, '!', 90, red)
    label(270, 800, 'TEACHER LOOKS UP', 52, paper)

def think_cloud(x, y, k):
    if k <= 0: return
    tr(x, y, k)
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(a, b, r + 6, ink)
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(a, b, r, paper)
    tr()

def sad(n):
    rect(-200, -200, 740, 1160, '#c9d6f0', 0, None)
    head(270, 640, 1.1, n, 'sad', gaze=(0, -14))
    think_cloud(270, 300, pop((n - 10.2) / .3))
    if n > 10.3: txt(270, 300, 'SAD THINGS', 38, '#4a5ad0', 'impact')
    for i in range(3): dot(150 + i * 30, 470 - i * 40 - 10 * sin(n * 3 + i), 8 + i * 3, paper)

def taxes(n):
    rect(-200, -200, 740, 1160, '#d6e8c9', 0, None)
    tr(270, 440, 1.3 + .05 * sin(n * 6))
    rect(-120, -150, 120, 150, paper, 8)
    txt(0, -110, 'TAX FORM', 30, ink, 'impact')
    for i in range(6): line([(-90, -60 + i * 30), (90, -60 + i * 30)], '#a0a0b0', 3)
    tr()
    for i in range(5): txt(70 + i * 100, 170 + 20 * sin(n * 5 + i), '$', 50, grass, 'impact', ink)
    head(270, 790, .55, n, 'sad', gaze=(0, -14))
    label(270, 880, 'TAXES', 70, gold)

def broccoli(n):
    rect(-200, -200, 740, 1160, '#fff2c9', 0, None)
    tr(270, 450, 1.4 + .05 * sin(n * 7))
    rect(-25, 20, 25, 160, '#8fd06a', 10)
    for a, b in [(-70, 0), (0, -40), (70, 0), (-35, -70), (35, -70), (0, 10)]: dot(a, b, 56, ink)
    for a, b in [(-70, 0), (0, -40), (70, 0), (-35, -70), (35, -70), (0, 10)]: dot(a, b, 50, '#3f9a3a')
    tr()
    head(270, 790, .55, n, 'worry', gaze=(0, -14))
    label(270, 880, 'BROCCOLI', 70, grass)

def homework(n):
    rect(-200, -200, 740, 1160, '#e9d9ff', 0, None)
    for i in range(7):
        y = 640 - i * 55; o = 12 * sin(i * 2 + n * 2)
        rect(150 + o, y - 40, 390 + o, y + 10, paper, 6)
    label(270, 230, 'HOMEWORK', 70, red)
    head(270, 790, .55, n, 'sad', gaze=(0, -14))

def friend_snort(n):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    k = pop((n - 15.76) / .25)
    head(270, 480, 1.4, n, 'shock' if n > 15.76 else 'squint', gaze=(0, 0), role=JAY)
    if k > 0:
        burst(270, 560, (n - 15.76) * 1.5, gold, 160, 260)
        label(270, 820, '*SNORT*', 90 * k + 1, gold)
    else: label(270, 820, 'THEN HE...', 60, paper)

def class_laughs(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    for r in range(3):
        for c in range(4):
            sh = 6 * sin(n * 30 + r + c * 2)
            x, y = 90 + c * 120 + (r % 2) * 30, 330 + r * 190
            head(x + sh, y, .42, n, 'grin', gaze=(0, 0), role=[0, 2, 4, 1][(r + c) % 4], talk=True)
        rect(-200, 410 + r * 190, 740, 450 + r * 190, '#c48a5a', 6)
    label(270, 180, 'HAHAHAHA', 80, gold)

def ending(n):
    classroom(n)
    desk(700)
    actor(270, 330, .55, n, 'angry', [(-110, 60), (110, 60)], role=PARK, gaze=(0, 10))
    for i, (x, r) in enumerate([(130, 0), (410, JAY)]):
        sh = 8 * sin(n * 35 + i)
        actor(x + sh, 580, .75, n, 'grin', [(-130, -30 + 20 * sin(n * 20)), (130, -30)], role=r, gaze=(0, 0), talk=True, tilt=10 * sin(n * 9 + i))
    k = pop((n - 18.2) / .3)
    if k > 0: label(270, 870, 'CLASS LOST IT', 60 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'GIGGLES', f'{meter(n)}%', 1, red if meter(n) > 60 else '#e08a2e', 90)
    if n < 2.6:
        title(n, ['WHAT IF YOU GOT THE GIGGLES', 'IN A SILENT TEST?'], .05, y=178, sizes=[36, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.5, hold, (1, 270, 480)),
    (3.1, snort, (1, 270, 480)),
    (5.6, friend, (1, 270, 480)),
    (7.3, shaking, (1, 270, 480)),
    (8.8, teacher, (1, 270, 480)),
    (10.1, sad, (1, 270, 480)),
    (12.0, taxes, (1, 270, 480)),
    (13.1, broccoli, (1, 270, 480)),
    (14.1, homework, (1, 270, 480)),
    (15.2, friend_snort, (1, 270, 480)),
    (16.6, class_laughs, (1, 270, 480)),
    (18.0, ending, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.6, 5.0, 6.0, 6.8, 7.8, 9.4, 10.6, 11.6, 12.4, 13.5, 14.5, 15.5, 16.0, 17.0, 18.1, 18.9]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.8, test='test' in sys.argv, sheet_times=times, hud=hud)
