"""Ep16: What if you tried to take a cool group photo?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Took a Group Photo with Friends'

def tries(n):
    if n < 3.36: return 1
    if n < 5.08: return 2
    if n < 6.72: return 3
    if n < 9.2: return 4
    return min(47, 4 + int((n - 9.2) * 36))

def park(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(3): oval(80 + i * 200 + 20 * sin(n + i), 160 + 30 * i, 60, 22, 'white', None)
    rect(-200, 640, 740, 1160, grass, 0, None)
    for x in (40, 500): rect(x - 20, 400, x + 20, 660, '#8a5a3a', 6); dot(x, 380, 90, '#4e9a52')

def trio(n, faces=('grin', 'grin', 'grin'), y=530, s=.72, arms=True):
    for i, (x, r) in enumerate([(100, 2), (270, 0), (440, 4)]):
        h = [(-100, 230), (130, -80 + 20 * sin(n * 6 + i))] if arms else [(-110, 230), (110, 230)]
        actor(x, y + 6 * sin(n * 5 + i), s, n, faces[i], h, role=r, gaze=(0, 0))

def finder(n):
    for (x, y, dx, dy) in [(40, 140, 1, 1), (500, 140, -1, 1), (40, 860, 1, -1), (500, 860, -1, -1)]:
        line([(x, y + dy * 60), (x, y), (x + dx * 60, y)], paper, 10)
    if int(n * 3) % 2: dot(80, 180, 14, red)
    txt(150, 182, 'PHOTO', 26, paper, 'impact', ink, 3)

def hook(n):
    park(n)
    trio(n)
    phone(270 + 130 * .62, 540 - 80 * .62 - 30, .35)
    for i in range(4): star(70 + i * 135, 300 + 20 * sin(n * 7 + i), 12)

def cheese(n):
    park(n)
    actor(270, 560, 1.0, n, 'grin', [(-120, 230), (150, -120)], talk=True, gaze=(10, -10))
    phone(420, 330, .55)
    label(270, 230, 'SAY CHEESE!', 64, gold)

def blink(n):
    park(n)
    trio(n, ('sleep' if n > 3.9 else 'grin', 'grin', 'grin'))
    finder(n)
    if n > 3.9: label(110, 330, 'BLINK', 54, red)

def sneeze(n):
    park(n)
    s = n > 5.65
    trio(n, ('grin', 'grin', 'squint' if s else 'worry'))
    finder(n)
    if s:
        burst(430, 470, n, paper, 30, 120)
        label(400, 300, 'ACHOO!', 64, red)

def bird(n, landed):
    park(n)
    trio(n, ('grin', 'shock' if landed else 'grin', 'grin'))
    finder(n)
    bx, by = (270, 450) if landed else (lerp(560, 300, ease((n - 6.7) / 1.1)), lerp(150, 430, ease((n - 6.7) / 1.1)))
    tr(bx, by, 1)
    oval(0, 0, 32, 24, '#5b7bd6'); dot(-26, -14, 16, '#5b7bd6'); dot(-30, -18, 4, ink)
    poly([(-42, -14), (-56, -10), (-42, -6)], gold, ink, 3)
    f = 20 * sin(n * 30) if not landed else 0
    poly([(0, -6), (30, -40 - f), (36, -4)], '#7e9be6', ink, 3)
    tr()
    if landed: label(270, 300, 'BIRD ON HEAD', 54, gold)

def bird_in(n): bird(n, False)
def bird_on(n): bird(n, True)

def tries47(n):
    park(n)
    trio(n, ('squint', 'worry', 'squint'))
    sweat(380, 460, n, .5); sweat(150, 460, n + .3, .5)
    label(270, 280, f'TRY #{tries(n)}', 80, red)

def perfect(n):
    park(n)
    trio(n, ('grin', 'grin', 'grin'))
    finder(n)
    for i in range(6): star(60 + i * 85, 330 + 25 * sin(n * 8 + i), 14)
    label(270, 240, 'PERFECT!', 80, gold)

def button(n):
    rect(-200, -200, 740, 1160, ink, 0, None)
    rect(30, 60, 510, 900, '#2a2a40', 30)
    tr(270, 420, 1); tr()
    rect(60, 110, 480, 720, sky, 10, None); rect(60, 560, 480, 720, grass, 0, None)
    for i, (x, r) in enumerate([(150, 2), (270, 0), (390, 4)]): head(x, 520, .4, n, 'grin', role=r)
    oval(270, 800, 60, 60, paper, ink, 8)
    k = pop((n - 12.9) / .3)
    if k > 0:
        line([(420, 860), (340, 810)], red, 12); poly([(330, 800), (360, 790), (350, 825)], red, None)
        label(270, 640, 'NOT PRESSED', 60 * k + 1, red)

def forgot(n):
    park(n)
    head(270, 480, 1.5, n, 'shock', gaze=(0, 0))
    label(270, 200, 'FORGOT TO PRESS', 52, gold)

def battery(n):
    park(n)
    phone(270, 500, 1.7, battery=None)
    batt(270, 470, 2.2, 1)
    label(270, 650, '1%', 100, red)

def dead(n):
    park(n)
    trio(n, ('flat', 'flat', 'flat'), arms=False)
    off = n > 17.0
    phone(270 + 110 * .62, 540 + 100 * .62, .3)
    if off: rect(270 + 110 * .62 - 20, 540 + 100 * .62 - 36, 270 + 110 * .62 + 20, 540 + 100 * .62 + 36, ink, 4, None)
    label(270, 260, 'PHONE DIED', 66, red) if off else None

def hud(n):
    hudbadge(105, 62, 'TRY', f'#{tries(n)}', 1, red if tries(n) > 10 else '#e08a2e', 80)
    if n < 2.3:
        title(n, ['WHAT IF YOU TOOK', 'A GROUP PHOTO?'], .05, y=178, sizes=[46, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (2.3, cheese, (1, 270, 480)),
    (3.35, blink, (1, 270, 480)),
    (5.05, sneeze, (1, 270, 480)),
    (6.7, bird_in, (1, 270, 480)),
    (7.9, bird_on, (1.1, 270, 460)),
    (9.15, tries47, (1, 270, 480)),
    (10.45, perfect, (1, 270, 480)),
    (12.0, button, (1, 270, 480)),
    (13.5, forgot, (1, 270, 480)),
    (15.1, battery, (1, 270, 480)),
    (16.6, dead, (1.05, 270, 500)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=16.24, test='test' in sys.argv, sheet_times=times, hud=hud)
