"""Ep74: What if you called your teacher Mom?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Called Your Teacher Mom'
MOM = 6.4
QUIET = 7.5

def embar(n):
    if n < MOM: return int(n * 2)
    return min(100, int(MOM * 2) + int((n - MOM) * 14))

def noise(n):
    if n < QUIET: return 60 + int(8 * sin(n * 5))
    return max(0, 60 - int((n - QUIET) * 120))

def hook(n):
    classroom(n)
    actor(380, 470, .7, n, 'smile', [(-140, 200), (140, -170 + 10 * sin(n * 6))], gaze=(-14, 0))
    actor(140, 480, .7, n, 'smile', [(-140, 200), (140, 200)], role=3, gaze=(14, 0))

def hand(n):
    classroom(n)
    actor(270, 470, .85, n, 'grin', [(-140, 230), (150, -190 + 14 * sin(n * 8))], gaze=(0, -6))
    k = pop((n - 2.9) / .25)
    if k > 0: label(270, 880, 'RAISE YOUR HAND', 66 * k + 1, paper)

def question(n):
    classroom(n)
    actor(270, 470, .85, n, 'smile', [(-140, 230), (150, -190)], talk=True)
    k = pop((n - 4.0) / .25)
    if k > 0: bubble(270, 230, 'CAN I ASK SOMETHING', k, True, 38, 240)

def slips(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 480, 1.3, n, 'shock', gaze=(0, 0), talk=True)
    k = pop((n - 5.4) / .25)
    if k > 0: label(270, 880, 'IT SLIPS OUT', 78 * k + 1, red)

def mom(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    k = pop((n - MOM) / .2)
    if k > 0: label(270, 420, 'MOM', int(220 * k) + 1, red)
    head(270, 760, .7, n, 'shock', gaze=(0, -14), talk=True)

def stare(n):
    rect(-200, -200, 740, 1160, '#f6a665', 0, None)
    for i, (x, y, r) in enumerate([(140, 380, 1), (400, 380, 2), (140, 680, 4), (400, 680, 3)]):
        head(x, y, .7, n + i, 'flat', gaze=(0, 0), role=r)
    k = pop((n - 8.0) / .25)
    if k > 0: label(270, 880, 'TOTAL SILENCE', 74 * k + 1, paper)

def crickets(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    head(270, 480, 1.2, n, 'flat', gaze=(16, 0))
    for i in range(3): dot(170 + i * 100, 260, 18 if int(n * 4) % 3 == i else 11, '#8d8aa8')

def teacher(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    head(270, 480, 1.3, n, 'shock', gaze=(0, 0), role=3)
    label(270, 880, 'SHE HEARD IT', 76, '#824cbd')

def fix(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 480, 1.25, n, 'worry', gaze=(0, 0), talk=True)
    sweat(400, 330, n, 1.4); sweat(140, 330, n, 1.2)
    k = pop((n - 10.6) / .25)
    if k > 0: label(270, 880, 'FIX IT', 104 * k + 1, red)

def imean(n):
    classroom(n)
    actor(270, 470, .85, n, 'grin', [(-160, -40), (160, -40)], talk=True)
    k = pop((n - 12.0) / .25)
    if k > 0: bubble(270, 230, 'I MEAN...', k, True, 48, 180)

def dad(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    k = pop((n - 13.5) / .2)
    if k > 0: label(270, 420, 'DAD', int(220 * k) + 1, '#4f8cff')
    head(270, 760, .7, n, 'grin', gaze=(0, -14), talk=True)

def facepalm(n):
    classroom(n)
    actor(270, 470, .85, n, 'flat', [(-140, 230), (60, 20)], role=3, gaze=(-10, 0))
    label(270, 880, 'MOM? DAD? NOPE', 64, paper)

def hud(n):
    hudbadge(115, 62, 'EMBARRASSED', f'{embar(n)}%', 1, red, 90)
    hudbadge(425, 62, 'CLASS NOISE', f'{noise(n)}dB', 1, gold, 90)
    if n < 2.7:
        title(n, ['WHAT IF YOU CALLED', 'YOUR TEACHER MOM?'], .05, y=178, sizes=[44, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.12, 330, 450)),
    (2.6, hand, (1, 270, 480)),
    (3.7, question, (1, 270, 480)),
    (5.0, slips, (1, 270, 480)),
    (6.2, mom, (1, 270, 480)),
    (7.3, stare, (1, 270, 480)),
    (8.5, crickets, (1, 270, 480)),
    (9.4, teacher, (1, 270, 480)),
    (10.4, fix, (1, 270, 480)),
    (11.6, imean, (1, 270, 480)),
    (13.3, dad, (1, 270, 480)),
    (14.2, facepalm, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.6, 2.3, 3.0, 3.7, 4.4, 5.0, 5.6, 6.2, 6.8, 7.4, 8.0, 8.6, 9.2, 9.8, 10.4, 11.0, 11.6, 12.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=6.45, test='test' in sys.argv, sheet_times=times, hud=hud)
