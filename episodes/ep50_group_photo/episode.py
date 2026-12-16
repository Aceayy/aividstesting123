"""Ep50: What if your family tried to take one good group photo?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Family Tried to Take One Good Photo'
DOG = '#b9774a'

def take(n):
    return 1 if n < 6.0 else 2 if n < 8.7 else 3 if n < 11.3 else 4

def park(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for x, r in [(60, 120), (480, 140)]:
        rect(x - 18, 300, x + 18, 520, '#8a5a3a', 4)
        dot(x, 280, r, grass); oval(x, 280, r, r, None, ink, 5)
    rect(-200, 520, 740, 1160, '#9ee07a', 0)

def dog(x, y, s, n, run=0):
    tr(x, y, s)
    oval(0, 0, 90, 50, DOG)
    for d in (-60, -25, 25, 60):
        line([(d, 30), (d + run * 20 * sin(n * 20 + d), 80)], ink, 22); line([(d, 30), (d + run * 20 * sin(n * 20 + d), 80)], DOG, 14)
    curve((-90, -10), (-130, -60 - 20 * sin(n * 12)), (-110, -80), DOG, 14)
    oval(90, -40, 50, 45, DOG)
    oval(120, -20, 22, 16, '#e7b08a')
    dot(132, -28, 8, ink)
    oval(70, -75, 18, 30, '#7a4a2a')
    dot(100, -50, 7, ink)
    tr()

def family(n, faces=('grin', 'grin', 'grin', 'grin'), dog_x=None, dog_run=0, shake=0, bro_hands=None):
    park(n)
    j = shake * sin(n * 30)
    actor(95 + j, 560, .5, n, faces[0], [(-120, 230), (120, 230)], role=2, hat=True)
    for d in (-1, 1): oval(95 + j + d * 12, 560 + 23, 13, 6, '#4a2a1a', None)
    actor(215 - j, 570, .48, n, faces[1], [(-120, 230), (120, 230)], role=5)
    actor(330 + j, 580, .46, n, faces[2], [(-120, 230), (120, 230)], role=0)
    actor(440 - j, 650, .38, n, faces[3], bro_hands or [(-120, 230), (120, 230)], role=4)
    dog(270 if dog_x is None else dog_x, 870, .7, n, dog_run)

def viewfinder(n):
    for x, y, dx, dy in [(40, 140, 1, 1), (500, 140, -1, 1), (40, 940, 1, -1), (500, 940, -1, -1)]:
        line([(x, y + dy * 60), (x, y), (x + dx * 60, y)], paper, 10)

def hook(n):
    family(n)
    viewfinder(n)
    c = 3 - int(n * 2) % 4
    txt(270, 440, str(c), 120, paper, 'impact', ink, 8) if c > 0 else None

def timer(n):
    rect(-200, -200, 740, 1160, '#9ee07a', 0, None)
    line([(270, 560), (170, 960)], ink, 10); line([(270, 560), (370, 960)], ink, 10); line([(270, 560), (270, 960)], ink, 10)
    phone(270, 420, 1.0)
    c = 3 - int((n - 3.5) * 2.5) % 4
    txt(270, 420, str(max(c, 1)), 150, red, 'impact', paper, 6)
    dot(330, 290, 14 if int(n * 6) % 2 else 6, red)
    label(270, 160 + 60, 'TIMER STARTS', 66, gold)

def blink(n):
    family(n, ('sleep' if n > 5.0 else 'grin', 'grin', 'grin', 'grin'))
    viewfinder(n)
    if 5.25 < n < 5.4: rect(-200, -200, 740, 1160, '#ffffff', 0, None)
    if n > 5.3:
        label(140, 380, 'BLINK', 60 * pop((n - 5.3) / .2) + 1, red)

def again(n, t0, role, face, hat=False):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 480, 1.3, n, face, role=role, hat=hat)
    if role == 2:
        for d in (-1, 1): oval(270 + d * 32, 480 + 60, 34, 13, '#4a2a1a', None)
    k = pop((n - t0) / .25)
    if k > 0: label(270, 830, 'AGAIN.', 90 * k + 1, red)

def again1(n): again(n, 6.0, 0, 'flat')
def again2(n): again(n, 8.65, 2, 'angry', True)
def again3(n): again(n, 11.25, 5, 'flat')

def dogmove(n):
    u = clamp((n - 7.4) / .8)
    family(n, ('worry', 'shock', 'shock', 'grin'), dog_x=lerp(270, 700, u), dog_run=1)
    viewfinder(n)
    if u > 0: speedlines(n, paper, 5, 800, 940, 100)
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 380, 'THE DOG MOVED', 60 * k + 1, gold)

def sneeze(n):
    s = n > 10.1
    family(n, ('shock', 'shock', 'shock', 'squint' if not s else 'shock'), bro_hands=[(-40, 60), (40, 60)] if not s else None, shake=6 if s else 0)
    viewfinder(n)
    if s:
        burst(440, 650, n, paper, 30, 130)
        k = pop((n - 10.1) / .2)
        label(300, 400, 'ACHOO!', 90 * k + 1, red)

def perfect(n):
    family(n)
    viewfinder(n)
    if 13.3 < n < 13.45: rect(-200, -200, 740, 1160, '#ffffff', 0, None)
    if n > 13.4:
        for i in range(5): star(60 + i * 105, 330 + 30 * sin(n * 6 + i), 24)
        k = pop((n - 13.45) / .25)
        label(270, 220 + 0, 'PERFECT!', 90 * k + 1, grass)

def video(n):
    rect(-200, -200, 740, 1160, '#2f2a5a', 0, None)
    phone(270, 480, 2.3)
    tr(270, 480, 2.3)
    rect(-70, -128, 70, 128, '#9ee07a', 14, None)
    tr()
    for i, (x, r) in enumerate([(200, 2), (250, 5), (300, 0), (345, 4)]):
        dot(x, 500, 26, ROLES[r][1]); dot(x, 530, 22, ROLES[r][0]); rect(x - 22, 555, x + 22, 620, ROLES[r][2], 10, None)
    dot(200, 250, 16 if int(n * 4) % 2 else 10, red)
    txt(260, 252, 'REC 0:47', 34, paper, 'impact', ink)
    k = pop((n - 15.2) / .25)
    if k > 0: label(270, 890, 'VIDEO MODE', 84 * k + 1, red)

def shocked(n):
    family(n, ('shock', 'shock', 'shock', 'shock'))
    for i in range(4): txt(95 + i * 115, 400 + 10 * sin(n * 8 + i), '!', 70, red, 'impact', ink)
    label(270, 300, 'VIDEO MODE', 84, red)

def hud(n):
    hudbadge(115, 62, 'TAKE', f'#{take(n)}', 1, red if take(n) > 2 else gold, 80)
    if n < 3.45:
        title(n, ['WHAT IF YOUR FAMILY TOOK', 'ONE GOOD PHOTO?'], .05, y=178, sizes=[34, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 520)),
    (1.7, hook, (1.1, 270, 560)),
    (3.45, timer, (1, 270, 480)),
    (4.85, blink, (1.1, 270, 560)),
    (5.9, again1, (1, 270, 480)),
    (6.85, dogmove, (1, 270, 520)),
    (8.6, again2, (1, 270, 480)),
    (9.3, sneeze, (1.1, 270, 580)),
    (11.2, again3, (1, 270, 480)),
    (12.3, perfect, (1, 270, 520)),
    (14.3, video, (1, 270, 480)),
    (16.2, shocked, (1.1, 270, 560)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 4.8, 5.4, 6.2, 7.0, 7.8, 8.6, 9.4, 10.2, 11.0, 11.8, 12.6, 13.4, 14.2, 14.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=14.4, test='test' in sys.argv, sheet_times=times, hud=hud)
