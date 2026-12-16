"""Ep7: What if you tried to open a bag of chips quietly in class?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Opened Chips Quietly in Class'

def noise(n):
    if n < 9.44: return 3 + int(2 * abs(sin(n * 5)))
    if n < 12.0: return 120 + int(10 * sin(n * 20))
    if n < 13.39: return 95 + int(8 * sin(n * 20))
    if n < 16.0: return 0
    return 0

def chips(x, y, s, open_=0, shake=0):
    tr(x + shake, y, s)
    poly([(-70, -90), (70, -90), (80, 90), (-80, 90)], '#ff5a4e', ink, 6)
    rect(-74, -100, 74, -80, '#ffd24a', 6, ink, 4)
    oval(0, 0, 44, 36, gold, ink, 4)
    txt(0, 0, 'CHIPS', 22, ink, 'impact')
    if open_ > 0:
        poly([(-60, -100), (60, -100), (60, -100 - 30 * open_), (-60, -100 - 30 * open_)], '#ffd24a', ink, 4)
    tr()

def student_desk(n, m='flat', hands=None, gaze=(0, 0), s=1.06, y=493, x=270):
    actor(x, y + 4 * sin(5 * n), s, n, m, hands or [(-110, 219), (110, 219)], gaze=gaze)
    desk()

def hook(n):
    classroom(n)
    student_desk(n, 'squint', [(-60, 200), (60, 200)], gaze=(12, 0), y=480)
    chips(270, 660, .7, 0, 3 * sin(n * 20))
    for i in range(2): label(130 + 280 * i, 420 + 10 * sin(6 * n + i), '!', 54, gold)

def wide(n):
    classroom(n)
    actor(420, 300, .55, n, 'flat', [(-120, 100), (130, -60 + 20 * sin(4 * n))], role=3, talk=True)
    for x, r, h in [(90, 1, False), (450, 2, True)]:
        actor(x, 560, .55, n + r, 'flat', [(-100, 120), (100, 120)], role=r, hat=h, gaze=(0, -10))
    actor(270, 600, .7, n, 'squint', [(-50, 150), (50, 150)], gaze=(10, -6))
    desk(700)
    chips(270, 760, .5)

def teacher_talk(n):
    classroom(n)
    actor(330, 470, .9, n, 'smile', [(-130, 160), (140, -30 + 30 * sin(5 * n))], role=3, talk=True, gaze=(-8, 0))
    head(110, 820, .6, n, 'flat', gaze=(14, -10))
    box(300, 220, ['...and that is why', 'mitochondria...'], pop((n - 4.5) / .3), paper, 28)

def bag_close(n):
    rect(-200, -200, 740, 1160, '#ae5b48', 0, None)
    u = clamp((n - 6.2) / 3.0)
    chips(270, 500, 2.0, u)
    for d in (-1, 1): oval(270 + d * 120, 330, 52, 50, ROLES[0][0], ink, 5)
    tr(270, 760, 1); rect(-170, -40, 170, 40, paper, 10); txt(0, 0, f'{u * 3:.1f} mm OPEN', 36, ink, 'impact'); tr()

def sweat_face(n):
    classroom(n)
    student_desk(n, 'squint', [(-60, 200), (60, 200)], s=1.3, y=520, gaze=(0, 12))
    sweat(270, 360, n, 1.2)
    label(270, 200, 'S L O W L Y . . .', 50, paper)

def thunder(n):
    rect(-200, -200, 740, 1160, '#2b2856', 0, None)
    for i in range(4): oval(80 + i * 130, 150 + 20 * sin(n + i), 110, 60, '#4a4778', None)
    if int(n * 10) % 3 == 0: rect(-200, -200, 740, 1160, '#fff6c2', 0, None)
    sh = 12 * sin(n * 80)
    poly([(320 + sh, 150), (250 + sh, 330), (300 + sh, 330), (230 + sh, 520), (370 + sh, 290), (310 + sh, 290), (370 + sh, 150)], gold, ink, 6)
    tr(270 + sh, 650, 1); txt(0, 0, 'CRINKLE', 110, paper, 'impact', ink, 6); tr()
    chips(270 + sh, 820, .6, .3, sh)

def jolt(n):
    def f(r, h): return lambda n: (classroom(n), actor(270, 500 - 20 * abs(sin(n * 12)), 1.0, n + r, 'shock', [(-130, 30), (130, 30)], role=r, hat=h, gaze=(0, -10)))
    grid4(n, [f(1, False), f(2, True), f(4, False), f(3, False)])

def cough(n):
    classroom(n)
    k = abs(sin(n * 7))
    student_desk(n, 'squint', [(-110, 219), (40, 95 - 10 * k)], s=1.1, y=500)
    label(380, 300 - 30 * k, '*COUGH*', 54, paper)
    label(140, 640, 'crinkle', 34, red)

def stare(n):
    classroom(n)
    for i, (x, r, h) in enumerate([(90, 1, False), (270, 4, False), (450, 2, True)]):
        actor(x, 430, .62, n + i, 'flat', [(-110, 150), (110, 150)], role=r, hat=h, gaze=(0, 16))
    desk(600)
    label(270, 250, 'STARE', 70, red)
    head(270, 830, .6, n, 'shock', gaze=(0, -10))

def frozen(n):
    classroom(n)
    student_desk(n, 'shock', [(-60, 200), (60, 200)], s=1.2, y=500, gaze=(int(10 * sin(n * 9)), 0))
    chips(270, 690, .7, .5)
    sweat(270, 340, n, 1.2)

def walkover(n):
    classroom(n)
    u = ease((n - 16.0) / 1.4)
    actor(lerp(520, 380, u), 470, lerp(.7, 1.0, u), n, 'flat', [(-140, 150), (140, 150)], role=3, legs=15 * sin(n * 10), gaze=(-14, 6))
    head(120, 760, .7, n, 'shock', gaze=(14, -10))
    label(120, 600, '...', 60, ink)

def ask(n):
    classroom(n)
    k = pop((n - 17.7) / .3)
    actor(360, 470, 1.0, n, 'smile', [(-150 - 30 * k, 150 - 40 * k), (140, 150)], role=3, talk=18.0 < n < 19.3, gaze=(-14, 6))
    head(120, 760, .75, n, 'shock' if n < 19.4 else 'flat', gaze=(14, -10))
    chips(160, 900, .5, 1)
    box(300, 210, ['Can I have one?'], k, gold, 34, 190)

def hud(n):
    v = noise(n)
    hudbadge(105, 62, 'NOISE', f'{v} dB', 1 + .2 * (v > 50) * sin(n * 40), red if v > 50 else grass, 88)
    if n < 2.35:
        title(n, ['WHAT IF YOU OPENED CHIPS', 'QUIETLY IN CLASS?'], .05, y=178, sizes=[38, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.15, 270, 520)),
    (2.35, wide, (1, 270, 480)),
    (4.08, teacher_talk, (1, 270, 480)),
    (6.08, bag_close, (1, 270, 480)),
    (7.7, sweat_face, (1, 270, 480)),
    (9.44, thunder, (1, 270, 480)),
    (11.0, jolt, (1, 270, 480)),
    (12.0, cough, (1, 270, 480)),
    (13.39, stare, (1, 270, 480)),
    (14.6, frozen, (1, 270, 480)),
    (16.0, walkover, (1, 270, 480)),
    (17.6, ask, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.2, 2.0, 3.0, 4.0, 5.3, 6.3, 7.3, 8.3, 9.2, 10.2, 11.0, 12.1, 13.0, 14.0, 14.6, 15.4, 16.3, 17.0, 17.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=16.0, test='test' in sys.argv, sheet_times=times, hud=hud)
