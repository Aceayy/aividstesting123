"""Ep4: What if your teacher said "pop quiz"?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Teacher Said Pop Quiz'
STAGES = [(4.8, 'DENIAL'), (9.44, 'BARGAINING'), (13.44, 'PANIC'), (18.64, 'PRAYER'), (20.88, 'ACCEPTANCE')]

def stage(n):
    s = 0
    for i, (t, _) in enumerate(STAGES):
        if n >= t: s = i + 1
    return s

def student(n, m='smile', hands=None, s=1.06, y=493, gaze=(0, 6), talk=False, x=270):
    actor(x, y + 5 * sin(6 * n), s, n, m, hands or [(-149, 219), (149, 219)], gaze=gaze, talk=talk)
    desk()

def card(n, t0, name, num):
    k = pop((n - t0) / .3)
    if k < .01: return
    tr(270, 250, k)
    rect(-215, -75, 215, 85, ink, 24)
    rect(-215, -85, 215, 75, gold, 24)
    txt(0, -40, f'STAGE {num}', 34, ink, 'impact')
    txt(0, 22, name, 62, red, 'impact', ink, 4)
    tr()

def teacher(n, m='flat', talk=False, hands=None, papers=False):
    classroom(n)
    actor(270, 485, 1.1, n, m, hands or [(-123, 200), (126, 60 + 20 * sin(5 * n))], role=3, talk=talk)
    if papers:
        for i in range(6): rect(160 - i * 2, 640 - i * 10, 380 - i * 2, 700 - i * 10, paper, 6, ink, 3)
    desk(700, '#8a4a3a')
    rect(140, 720, 400, 800, gold, 13); txt(270, 760, 'MS. PARK', 40, ink, 'impact')

def hook(n):
    classroom(n)
    a = n * 10
    student(n, 'smile', [(-149, 219), (130 + 20 * cos(a), 150 + 20 * sin(a))], gaze=(8, -6))
    line([(270 + (130 + 20 * cos(a)) * 1.06, 493 + (150 + 20 * sin(a)) * 1.06 - 60), (270 + (130 + 20 * cos(a + 2)) * 1.06, 493 + (150 + 20 * sin(a + 2)) * 1.06 + 60)], gold, 12)

def says(n):
    teacher(n, 'flat', talk=True, hands=[(-123, 200), (126, -20 + 30 * sin(4 * n))])

def popquiz(n):
    classroom(n)
    sh = 10 * sin(80 * n) * clamp(1 - (n - 3.4) / 1.2)
    for x, r, h in [(95, 1, False), (445, 2, True)]:
        actor(x + sh, 470, .62, n + r, 'shock', [(-120, 60), (120, 60)], role=r, hat=h, gaze=(0, -10))
    actor(270 + sh, 500, .9, n, 'shock', [(-110, 40), (110, 40)], gaze=(0, -10))
    desk()
    k = pop((n - 3.4) / .25)
    burst(270, 280, n - 3.4, red, 60, 200)
    if k > .01:
        tr(270 + sh, 270, k)
        label(0, -10, 'POP QUIZ!', 110, red)
        tr()

def denial(n):
    classroom(n)
    wave = sin(n * 12)
    student(n, 'grin', [(-149, 219), (150 + 40 * wave, 20)], gaze=(0, 0))
    card(n, 4.8, 'DENIAL', 1)

def joking(n):
    classroom(n)
    student(n, 'grin', [(-149, 219), (150, 60 + 30 * sin(14 * n))], talk=True, s=1.2, y=520)
    box(270, 250, ["She's joking."], pop((n - 6.8) / .3), paper, 34, 160)
    sweat(270, 400, n, 1.1)

def teacher_papers(n):
    teacher(n, 'flat', papers=True, hands=[(-120, 170 - 20 * abs(sin(6 * n))), (120, 170 - 20 * abs(sin(6 * n)))])
    box(270, 210, ['Not joking.'], pop((n - 8.4) / .3), gold, 34, 150)

def bargain(n):
    classroom(n)
    student(n, 'worry', [(-40, 120 + 10 * sin(10 * n)), (40, 120 + 10 * sin(10 * n))], gaze=(0, -14))
    card(n, 9.44, 'BARGAINING', 2)

def counts(n):
    classroom(n)
    student(n, 'worry', [(-149, 219), (150, -170 + 10 * sin(9 * n))], talk=n < 13.0, gaze=(0, -14), s=.95, y=520)
    box(270, 220, ['Does it even count', 'for a grade?'], pop((n - 11.4) / .3), paper, 30)

def panic(n):
    rect(-200, -200, 740, 1160, red if int(n * 8) % 2 else '#ff7a5c', 0, None)
    for i in range(10):
        a = i * pi / 5 + n * 3
        poly([(270, 480), (270 + 800 * cos(a), 480 + 800 * sin(a)), (270 + 800 * cos(a + .25), 480 + 800 * sin(a + .25))], '#ffb199', None)
    f = sin(n * 22)
    actor(270, 470, 1.0, n, 'shock', [(-170 + 40 * f, -60 - 80 * f), (170 - 40 * f, -60 + 80 * f)], gaze=(0, 0), legs=30 * f)
    sweat(270, 330, n, 1.2)
    card(n, 13.44, 'PANIC', 3)

def book(n, x, y, s):
    tr(x, y, s)
    rect(-200, -130, 200, 130, '#3d6fd6', 16)
    rect(-185, -118, -5, 118, paper, 8, ink, 4); rect(5, -118, 185, 118, paper, 8, ink, 4)
    for i in range(6):
        line([(-165, -80 + i * 30), (-25, -80 + i * 30)], '#8a86a8', 5); line([(25, -80 + i * 30), (165, -80 + i * 30)], '#8a86a8', 5)
    u = (n * 6) % 1
    poly([(0, -118), (180 * cos(pi * u), -118 - 30 * sin(pi * u)), (180 * cos(pi * u), 118 - 30 * sin(pi * u)), (0, 118)], '#fffdf3', ink, 4)
    tr()

def speedread(n):
    classroom(n)
    book(n, 270, 560, 1.1)
    head(270, 300, .75, n, 'shock', gaze=(int(12 * sin(n * 30)), 12))
    pages = min(500, int((n - 15.52) * 330))
    label(270, 790, f'PAGES: {pages}', 54, gold)
    for i in range(5):
        u = ((n * 3) + i / 5) % 1
        line([(40 + i * 110, 700 - 80 * u), (40 + i * 110, 640 - 80 * u)], paper, 6)

def smoke(n):
    classroom(n)
    student(n, 'squint', [(-110, 150), (110, 150)], gaze=(0, 10))
    for i in range(4):
        u = ((n * .9) + i / 4) % 1
        dot(270 + 30 * sin(i * 3 + n * 3), 300 - 200 * u, 28 + 30 * u, '#d9d6e6')
    label(270, 180, '9 SECONDS', 60, gold)

def pray(n):
    classroom(n)
    rect(170, -200, 370, 1160, '#fff6c2', 0, None)
    student(n, 'sleep', [(-28, 165), (28, 160)], gaze=(0, 0), s=.9, y=430)
    for i in range(5): star(120 + i * 75, 200 + 40 * sin(n * 4 + i), 12 + 4 * sin(9 * n + i))
    card(n, 18.64, 'PRAYER', 4)

def accept(n):
    rect(-200, -200, 740, 1160, '#bfe9d8', 0, None)
    for i in range(6): oval(270, 480, 120 + i * 90 + 20 * sin(n * 2), 120 + i * 90 + 20 * sin(n * 2), None, '#d5f3e6', 10)
    student(n, 'smile', [(-110, -40 + 6 * sin(2 * n)), (110, -40 + 6 * sin(2 * n))], gaze=(0, 0))
    card(n, 20.88, 'ACCEPTANCE', 5)

def name_paper(n, done_k=0):
    rect(-200, -200, 740, 1160, '#f6a665', 0, None)
    tr(270, 470, 1)
    rect(-200, -270, 200, 270, paper, 14)
    txt(-130, -220, 'Name:', 30, ink, 'arialbd')
    line([(-60, -205), (170, -205)], '#8a86a8', 4)
    for i in range(7): line([(-170, -120 + i * 50), (170, -120 + i * 50)], '#d0cde0', 4)
    tr()
    letters = 'Max'
    shown = letters[:max(0, min(3, int((n - 23.0) * 3.5)))]
    if shown: txt(320, 262, shown, 70, deep, 'comicz')
    for i in range(3):
        a = n * 4 + i * 2
        curve((220 + i * 60, 300), (250 + i * 60 + 30 * sin(a), 330), (280 + i * 60, 300), gold, 6)
    u = (n * 3.5) % 1
    line([(360 + 40 * sin(n * 20), 230), (440 + 40 * sin(n * 20), 120)], '#ffca44', 14)

def name1(n): name_paper(n)

def admire(n):
    classroom(n)
    student(n, 'smile', [(-120, 120), (120, 120)], gaze=(0, 10), s=.9, y=430)
    tr(270, 730, 1); rect(-160, -90, 160, 90, gold, 14); rect(-140, -72, 140, 72, paper, 10); txt(0, 0, 'Max', 70, deep, 'comicz'); tr()
    for i, (x, y) in enumerate([(80, 640), (460, 650), (120, 820), (430, 830)]): star(x, y, 16 + 8 * sin(10 * n + i))

def handout(n):
    classroom(n)
    u = ease((n - 25.7) / 1.2)
    actor(lerp(480, 340, u), 470, .85, n, 'flat', [(-150, 60 - 20 * u), (120, 200)], role=3, gaze=(-12, 6))
    for i in range(3):
        v = clamp((n - 26.0 - i * .25) / .5)
        tr(lerp(330, 150 + i * 60, v), lerp(520, 700, v) - 120 * sin(pi * v), 1)
        rect(-50, -35, 50, 35, paper, 6, ink, 3)
        tr()
    actor(150, 560, .7, n, 'worry', [(-110, 150), (110, 150)], gaze=(12, -6))
    desk(720)

def survey(n):
    rect(-200, -200, 740, 1160, '#f6a665', 0, None)
    tr(270, 450, 1)
    rect(-210, -300, 210, 300, paper, 14)
    txt(0, -250, 'SURVEY', 50, deep, 'impact')
    txt(0, -190, 'What is your', 30, ink, 'arialbd')
    txt(0, -150, 'favorite color?', 30, ink, 'arialbd')
    for i, c in enumerate([red, gold, grass, sea, lilac, pink]):
        dot(-125 + (i % 3) * 125, -40 + (i // 3) * 120, 44 + 4 * sin(n * 6 + i), c)
        oval(-125 + (i % 3) * 125, -40 + (i // 3) * 120, 44, 44, None, ink, 5)
    txt(0, 220, 'Name: Max', 34, deep, 'comicz')
    tr()
    head(110, 820, .6, n, 'flat', gaze=(10, -10))

def hud(n):
    s = stage(n)
    changes = [0] + [t for t, _ in STAGES]
    last = max(c for c in changes if c <= n)
    k = pop((n - last) / .3) if last else 1
    hudbadge(105, 62, 'STAGE', f'{s}/5', k, red if s else deep, 88)
    rect(205, 40, 330, 80, ink, 12); rect(209, 44, 209 + 117 * min(1, s / 5 + .05 * sin(n * 8) * (s > 2)), 76, red, 10, None)
    txt(268, 98, 'PANIC', 18, paper, 'impact', ink, 3)
    if n < 3.3:
        title(n, ['WHAT IF YOUR TEACHER', 'SAID "POP QUIZ"?'], .05, y=178, sizes=[42, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.15, 270, 520)),
    (2.0, says, (1.05, 270, 480)),
    (3.39, popquiz, (1, 270, 480)),
    (4.8, denial, (1, 270, 480)),
    (6.72, joking, (1, 270, 480)),
    (8.0, teacher_papers, (1, 270, 480)),
    (9.44, bargain, (1, 270, 480)),
    (11.28, counts, (1, 270, 480)),
    (13.44, panic, (1, 270, 480)),
    (15.52, speedread, (1, 270, 480)),
    (17.0, smoke, (1.1, 270, 460)),
    (18.64, pray, (1, 270, 480)),
    (20.88, accept, (1, 270, 480)),
    (22.92, name1, (1, 270, 480)),
    (24.3, admire, (1, 270, 480)),
    (25.68, handout, (1, 270, 480)),
    (27.5, survey, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 2.0, 3.2, 4.4, 5.5, 6.7, 7.6, 8.6, 9.8, 11.2, 12.4, 13.8, 15.0, 16.4, 17.9, 19.6, 20.6, 22.4, 23.6, 24.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=25.68, tail=.75, test='test' in sys.argv, sheet_times=times, hud=hud)
