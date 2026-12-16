"""Ep71: What if you had to spell a word out loud in class?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Spell a Word Out Loud in Class'
BLANK = 10.7
WORD = 'NECESSARY'
ALPHA = 'QZXKBJWVPGHTLMFU'

def conf(n):
    if n < BLANK: return max(60, 100 - int(n * 2))
    return max(0, 100 - int(BLANK * 2) - int((n - BLANK) * 30))

def board(n, text='', u=1.0):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    rect(-30, 120, 572, 600, '#af633c', 10)
    rect(-14, 136, 556, 584, '#306967', 0)
    if text:
        m = int(len(text) * u + .999)
        label(270, 360, text[:m], 92, '#e9fff2')

def hook(n):
    classroom(n)
    actor(370, 470, .75, n, 'worry', [(-140, 200), (140, 200)], gaze=(-14, 0))
    actor(130, 480, .7, n, 'flat', [(-140, 120), (180, -60)], role=3, talk=True, gaze=(14, 0))

def kids(n):
    rect(-200, -200, 740, 1160, '#f6a665', 0, None)
    for i, (x, y, r) in enumerate([(140, 400, 1), (400, 400, 2), (140, 680, 4), (400, 680, 1)]):
        head(x, y, .7, n + i, 'flat', gaze=(0, 0), role=r)
    label(270, 880, 'EVERYONE LISTENS', 60, paper)

def says(n):
    classroom(n)
    actor(270, 480, .85, n, 'flat', [(-140, 120), (170, -80)], role=3, talk=True)
    k = pop((n - 4.4) / .25)
    if k > 0: bubble(270, 230, 'SPELL NECESSARY', k, False, 40, 230)

def word(n):
    board(n, WORD)
    k = pop((n - 4.8) / .25)
    label(270, 470, '(OUT LOUD)', 46, gold)
    if k > 0: label(270, 860, 'GOOD LUCK', 80 * k + 1, red)

def strong(n):
    classroom(n)
    actor(270, 470, .85, n, 'grin', [(-150, 120), (150, -100)], gaze=(0, 0))
    for i in range(3): star(110 + i * 160, 240 + 20 * sin(n * 6 + i), 22)
    k = pop((n - 6.6) / .25)
    if k > 0: label(270, 880, 'START STRONG', 78 * k + 1, paper)

def letter(n, ch, t0, col):
    rect(-200, -200, 740, 1160, col, 0, None)
    k = pop((n - t0) / .25)
    if k > 0: label(270, 470, ch, int(300 * k) + 1, paper)
    head(270, 820, .55, n, 'grin', gaze=(0, -12))

def let_n(n): letter(n, 'N', 8.15, '#4f8cff')
def let_e(n): letter(n, 'E', 9.0, '#2bb673')
def let_c(n): letter(n, 'C', 9.7, '#d4537e')

def blank(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    head(270, 480, 1.3, n, 'flat', gaze=(0, 0))
    for i in range(3): dot(170 + i * 100, 250, 16 if int(n * 4) % 3 == i else 10, '#8d8aa8')
    k = pop((n - BLANK) / .25)
    if k > 0: label(270, 880, 'BRAIN: BLANK', 76 * k + 1, red)

def ess(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    a = 1 if sin(n * 8) > 0 else 0
    label(140, 400, 'S?', 150 if a else 110, red)
    label(400, 560, 'SS?', 110 if a else 150, '#4f8cff')
    head(270, 790, .55, n, 'worry', gaze=(0, -12))
    sweat(360, 700, n, 1)

def every(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    head(270, 500, 1.1, n, 'shock', gaze=(0, 0))
    for i in range(10):
        a = i * .63 + n * 2.5
        label(270 + 230 * cos(a), 480 + 270 * sin(a) * .9, ALPHA[(i + int(n * 6)) % len(ALPHA)], 60, paper)
    k = pop((n - 13.3) / .25)
    if k > 0: label(270, 880, 'EVERY LETTER', 76 * k + 1, red)

def writes(n):
    board(n, WORD, clamp((n - 16.2) / 1.2))
    actor(430, 700, .65, n, 'flat', [(-180, -120), (120, 200)], role=3, gaze=(-14, -10))
    k = pop((n - 16.8) / .25)
    if k > 0: label(200, 880, 'SHE JUST WRITES IT', 52 * k + 1, red)

def sad(n):
    classroom(n)
    actor(270, 470, .85, n, 'sad', [(-130, 230), (130, 230)], gaze=(0, 14))
    label(270, 880, 'N-E-C-...', 80, paper)

def hud(n):
    hudbadge(115, 62, 'CONFIDENCE', f'{conf(n)}%', 1, red, 90)
    said = 0 if n < 8.15 else (1 if n < 9.0 else (2 if n < 9.7 else (3 if n < 13.3 else 3 + int((n - 13.3) * 6))))
    hudbadge(425, 62, 'LETTERS', f'{said}', 1, gold, 90)
    if n < 3.45:
        title(n, ['WHAT IF YOU HAD TO SPELL', 'IT OUT LOUD?'], .05, y=178, sizes=[36, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.12, 300, 540)),
    (2.5, kids, (1, 270, 480)),
    (3.5, says, (1, 270, 480)),
    (4.7, word, (1, 270, 480)),
    (5.9, strong, (1, 270, 480)),
    (7.1, strong, (1.12, 270, 520)),
    (8.1, let_n, (1, 270, 480)),
    (8.95, let_e, (1, 270, 480)),
    (9.65, let_c, (1, 270, 480)),
    (10.6, blank, (1, 270, 480)),
    (11.9, ess, (1, 270, 480)),
    (13.2, every, (1, 270, 480)),
    (14.6, every, (1.1, 270, 500)),
    (15.9, writes, (1, 270, 480)),
    (17.4, sad, (1, 270, 480)),
    (18.7, sad, (1.12, 270, 540)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.2, 7.9, 8.6, 9.4, 10.2, 11.0, 11.8, 12.6, 13.4, 14.4, 15.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=10.7, test='test' in sys.argv, sheet_times=times, hud=hud)
