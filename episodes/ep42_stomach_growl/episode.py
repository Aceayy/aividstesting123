"""Ep42: What if your stomach growled during a silent test?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Stomach Growled During a Silent Test'
JAY = 2

def db(n):
    if n < 9.1: return int(10 + n * 8)
    if n < 10.4: return 120
    if n < 14.5: return max(60, int(120 - (n - 10.4) * 12))
    if n < 17.2: return 60
    return 240

def paper_sheet(x, y, s=1):
    tr(x, y, s)
    rect(-70, -90, 70, 90, paper, 6)
    txt(0, -64, 'TEST', 26, red, 'impact')
    for i in range(5): line([(-50, -30 + i * 24), (50, -30 + i * 24)], '#a0a0b0', 3)
    tr()

def waves(x, y, n, k=1, c=gold):
    for i in range(3):
        r = (40 + i * 30 + (n * 120) % 30) * k
        curve((x - r, y - r * .5), (x - r * 1.2, y), (x - r, y + r * .5), c, 6)
        curve((x + r, y - r * .5), (x + r * 1.2, y), (x + r, y + r * .5), c, 6)

def hook(n):
    classroom(n)
    desk(700)
    sh = 3 * sin(n * 40)
    actor(270 + sh, 520, .95, n, 'shock', [(-60, 150), (60, 150)], gaze=(0, 14))
    waves(270, 520 + 160 * .95, n, .8)
    paper_sheet(270, 800, 1)

def belly(n, k=1, word='grrr', col=gold):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    sh = 6 * k * sin(n * 50)
    oval(270 + sh, 620, 200, 200, ROLES[0][2], ink, 8)
    poly([(170 + sh, 720), (200 + sh, 660), (340 + sh, 660), (370 + sh, 720)], '#0e8a82', ink, 5)
    for d in (-1, 1): line([(270 + sh + d * 40, 440), (270 + sh + d * 46, 540)], paper, 6)
    head(270 + sh, 380, .6, n, 'shock', gaze=(0, 14))
    waves(270 + sh, 640, n, 1.4 * k, col)
    label(270, 890, word, 70 * k + 10, col)

def close_belly(n): belly(n, .8, 'RUMBLE...', gold)

def small(n):
    classroom(n)
    desk(700)
    actor(270, 520, .95, n, 'worry', [(-60, 150), (60, 150)], gaze=(0, 14))
    paper_sheet(270, 800, 1)
    label(270, 300, 'IT STARTS SMALL', 60, paper)

def tiny(n): belly(n, .6, 'tiny rumble', paper)

def cough(n):
    classroom(n)
    head(270, 520, 1.3, n, 'squint', gaze=(0, 0))
    tr(270, 520, 1.3); oval(0, 70, 40, 30, ROLES[0][0], ink, 4); tr()
    k = pop((n - 6.4) / .25)
    if k > 0: label(270, 830, '*COUGH*', 90 * k + 1, paper)

def louder(n): belly(n, 1.2, 'GRRRRR!', red)

def bear(n):
    rect(-200, -200, 740, 1160, '#3a5a3a', 0, None)
    sh = 6 * sin(n * 40)
    tr(270 + sh, 480, 1.5)
    for d in (-1, 1): oval(d * 110, -110, 50, 50, '#8a5a3a', ink, 6); oval(d * 110, -110, 25, 25, '#c99a6a', None)
    oval(0, 0, 160, 150, '#8a5a3a', ink, 6)
    oval(0, 60, 80, 60, '#c99a6a', ink, 5)
    dot(-55, -30, 14, ink); dot(55, -30, 14, ink)
    oval(0, 30, 20, 14, ink)
    oval(0, 90, 40, 30 + 10 * abs(sin(n * 12)), '#5a1a1a', ink, 4)
    for d in (-1, 1): poly([(d * 20, 62), (d * 10, 82), (d * 30, 80)], paper)
    tr()
    label(270, 840, 'LIKE A BEAR', 80, gold)

def pray(n):
    classroom(n)
    desk(700)
    sh = 4 * sin(n * 40)
    actor(270 + sh, 520, .95, n, 'squint', [(-50, 170), (50, 170)], gaze=(0, 0))
    paper_sheet(270, 800, 1)
    for i in range(3): star(110 + i * 160, 330 + 20 * sin(n * 5 + i), 14)
    label(270, 250, 'PLEASE STOP', 70, paper)

def staring(n):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    for r in range(3):
        for c in range(4):
            x, y = 90 + c * 120 + (r % 2) * 30, 330 + r * 190
            head(x, y, .42, n, 'shock' if (r + c) % 3 == 0 else 'flat', gaze=(0, 0), role=[1, 2, 4, 3][(r + c) % 4])
        rect(-200, 410 + r * 190, 740, 450 + r * 190, '#c48a5a', 6)
    label(270, 180, 'EVERYONE STARES', 64, red)

def lean(n):
    classroom(n)
    desk(700)
    actor(150, 560, .75, n, 'worry', [(-40, 140), (40, 140)], gaze=(14, 0))
    actor(380, 560, .75, n, 'flat', [(-150, 60), (40, 140)], role=JAY, gaze=(-14, 0), tilt=-14)
    paper_sheet(150, 800, .7); paper_sheet(400, 800, .7)
    label(270, 330, 'HE WHISPERS...', 60, paper)

def same(n):
    classroom(n)
    head(270, 540, 1.3, n, 'flat', gaze=(-14, 0), role=JAY, talk=n < 17.1)
    bubble(270, 300, 'Same.', pop((n - 16.35) / .25), False, 50, 110)

def answer(n):
    classroom(n)
    desk(700)
    actor(150, 560, .75, n, 'shock', [(-40, 140), (40, 140)], gaze=(14, 0))
    sh = 5 * sin(n * 50)
    actor(400 + sh, 560, .75, n, 'shock', [(-40, 140), (40, 140)], role=JAY, gaze=(-14, 0))
    waves(150, 560 + 160 * .75, n, .6); waves(400, 560 + 160 * .75, n + .3, .8, red)
    label(270, 300, 'GRRRR x2', 80, red)

def ending(n):
    classroom(n)
    head(150, 560, .95, n, 'flat', gaze=(14, 0))
    head(400, 560, .95, n, 'flat', gaze=(-14, 0), role=JAY)
    waves(270, 760, n, .7)
    label(270, 880, 'STOMACH DUET', 70, gold)

def hud(n):
    d = db(n)
    hudbadge(105, 62, 'GROWL', f'{d} dB', 1, red if d > 80 else '#e08a2e', 80)
    if n < 3.2:
        title(n, ['WHAT IF YOUR STOMACH', 'GROWLED IN A TEST?'], .05, y=178, sizes=[42, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.6, close_belly, (1, 270, 480)),
    (3.3, small, (1, 270, 480)),
    (4.6, tiny, (1, 270, 480)),
    (6.0, cough, (1, 270, 480)),
    (7.7, louder, (1, 270, 480)),
    (9.1, bear, (1, 270, 480)),
    (10.4, pray, (1, 270, 480)),
    (12.6, staring, (1, 270, 480)),
    (14.5, lean, (1, 270, 480)),
    (16.2, same, (1, 270, 480)),
    (17.2, answer, (1, 270, 480)),
    (18.4, ending, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 14.0, 15.2, 16.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.0, test='test' in sys.argv, sheet_times=times, hud=hud)
