"""Ep46: What if you had to find the end of the tape?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Had to Find the End of the Tape'
TAPE = '#f3e3a6'; TAPE2 = '#d8c27a'
SKIN = ROLES[0][0]

def secs(n):
    if n < 10.3: return n * 40
    if n < 11.35: return lerp(412, 600, clamp((n - 10.3) / .8))
    return 600 + (n - 11.35) * 40

def desk_bg(n, c='#ffe3b0'):
    rect(-200, -200, 740, 1160, c, 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#f7d79c', 8)
    rect(-200, 760, 740, 1160, '#c07a4a', 0)

def roll(x, y, s, a=0, flap=False, scratch=0):
    oval(x, y, 150 * s, 150 * s, TAPE)
    for r in (125, 100):
        oval(x, y, r * s, r * s, None, TAPE2, 4)
    oval(x, y, 75 * s, 75 * s, '#e0c08a')
    oval(x, y, 58 * s, 58 * s, '#ffe3b0')
    for i in range(3):
        b = a + i * 2.1
        line([(x + 82 * s * cos(b), y + 82 * s * sin(b)), (x + 140 * s * cos(b), y + 140 * s * sin(b))], '#ffffff', 6)
    for i in range(int(scratch)):
        b = -.6 + i * .25
        line([(x + 135 * s * cos(b), y + 135 * s * sin(b)), (x + 160 * s * cos(b + .05), y + 160 * s * sin(b + .05))], ink, 4)
    if flap:
        poly([(x + 140 * s, y - 20 * s), (x + 175 * s, y - 40 * s), (x + 165 * s, y + 5 * s)], TAPE)

def hand(x, y, s, d=1):
    oval(x, y, 40 * s, 36 * s, SKIN)
    oval(x + d * 34 * s, y - 20 * s, 15 * s, 13 * s, SKIN, ink, 3)

def hook(n):
    desk_bg(n)
    actor(270, 470, .85, n, 'squint', [(-110, 170), (110, 170)], gaze=(0, 14))
    roll(270, 640, .7, n * 3)
    for i in range(3): txt(120 + i * 150, 820 + 10 * sin(n * 5 + i), '?', 60, red, 'impact', ink)

def spin(n):
    desk_bg(n)
    roll(270, 500, 1.6, (n - 2.75) * 9)
    hand(70, 560, 1.4, 1); hand(470, 560, 1.4, -1)
    for i in range(6):
        b = n * 4 + i
        curve((270 + 300 * cos(b), 500 + 300 * sin(b)), (270 + 310 * cos(b + .3), 500 + 310 * sin(b + .3)), (270 + 300 * cos(b + .6), 500 + 300 * sin(b + .6)), ink, 8)
    label(270, 880, 'SPIN THE ROLL', 64, paper)

def nothing(n, t0, face, word, col):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    head(270, 500, 1.3, n, face, gaze=(0, 10))
    k = pop((n - t0) / .25)
    if k > 0: label(270, 850, word, 84 * k + 1, col)

def no1(n): nothing(n, 4.1, 'flat', 'NOTHING', paper)
def no2(n): nothing(n, 6.5, 'angry', 'NOTHING.', red)
def no3(n): nothing(n, 9.15, 'sad', 'STILL NOTHING', '#4f8cff')

def scratch(n):
    desk_bg(n)
    roll(240, 500, 1.6, 0, scratch=clamp((n - 4.85) / 1.3) * 7)
    j = 14 * sin(n * 40)
    hand(470 + j * .3, 420 + j, 1.5, -1)
    label(270, 880, 'SCRATCH', 76, gold)
    label(300, 215, 'WITH YOUR NAIL', 52, paper)

def light(n):
    rect(-200, -200, 740, 1160, '#2a2450', 0, None)
    for i in range(9):
        b = -pi / 2 + (i - 4) * .22
        line([(270, 140), (270 + 900 * cos(b + pi), 140 - 900 * sin(b + pi))], '#fff1a0', 10)
    dot(270, 140, 70, '#fff6c4')
    actor(270, 620, .8, n, 'squint', [(-60, -230), (60, -230)], gaze=(0, -14))
    roll(270, 380, .65, n)
    label(270, 900, 'HOLD IT TO THE LIGHT', 52, gold)

def later(n):
    rect(-200, -200, 740, 1160, '#9a6aff', 0, None)
    u = clamp((n - 10.3) / .9)
    clockface(270, 430, 3.2, 3 + u * .2, int(u * 600) % 60, n)
    label(270, 760, '10 MINUTES LATER', 62 * pop((n - 10.35) / .25) + 1, gold)

def found(n):
    desk_bg(n)
    roll(200, 480, 1.4, 0, flap=True)
    burst(430, 440, n, gold, 30, 110)
    star(440, 360, 26 + 6 * sin(n * 10))
    k = pop((n - 11.6) / .25)
    if k > 0: label(270, 860, 'FOUND IT!', 84 * k + 1, grass)

def pull(n):
    desk_bg(n)
    u = clamp((n - 12.4) / .8)
    roll(160, 560, 1.1, 0)
    ex, ey = lerp(330, 420, u), lerp(540, 340, u)
    poly([(320, 520), (320, 580), (ex, ey + 20), (ex, ey - 20)], TAPE)
    hand(ex + 20, ey, 1.4, 1)
    label(270, 880, 'PULL...', 80, paper)

def rip(n):
    desk_bg(n)
    roll(160, 560, 1.1, 0)
    u = clamp((n - 13.4) / .3)
    ex, ey = lerp(380, 420, u), lerp(470, 340, u)
    poly([(320, 520), (330, 545), (ex + 10, ey + 8), (ex, ey - 8)], TAPE)
    hand(ex + 20, ey, 1.4, 1)
    if n > 13.6:
        for i in range(5): line([(320 + i * 6, 520 + i * 5), (300 - i * 10, 470 + i * 25)], ink, 4)
        k = pop((n - 13.6) / .2)
        label(270, 220 + 0, 'RIIIP', 100 * k + 1, red)
    label(270, 880, 'SIDEWAYS', 76, gold)

def tiny(n):
    desk_bg(n)
    actor(270, 470, .85, n, 'shock', [(-110, 230), (130, 60)], gaze=(10, 10))
    rect(368, 345, 392, 352, TAPE, 2, ink, 2)
    k = pop((n - 14.5) / .25)
    if k > 0: label(270, 850, 'ONE TINY STRIP', 66 * k + 1, red)

def close(n):
    rect(-200, -200, 740, 1160, '#ffe3b0', 0, None)
    head(270, 520, 1.3, n, 'flat', gaze=(0, -12))
    rect(225, 560, 315, 590, TAPE, 4, ink, 4)
    label(270, 230, 'WORTH IT?', 80, paper)

def hud(n):
    s = int(secs(n))
    hudbadge(115, 62, 'SEARCHING', f'{s // 60}:{s % 60:02d}', 1, red if s > 300 else gold, 100)
    if n < 2.75:
        title(n, ['WHAT IF YOU HAD TO FIND', 'THE END OF THE TAPE?'], .05, y=178, sizes=[36, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.4, hook, (1.2, 270, 560)),
    (2.75, spin, (1, 270, 480)),
    (4.05, no1, (1, 270, 480)),
    (4.85, scratch, (1, 270, 480)),
    (6.4, no2, (1, 270, 480)),
    (7.4, light, (1, 270, 480)),
    (9.05, no3, (1, 270, 480)),
    (10.3, later, (1, 270, 480)),
    (11.35, found, (1, 270, 480)),
    (12.35, pull, (1, 270, 480)),
    (13.35, rip, (1, 270, 480)),
    (14.4, tiny, (1, 270, 480)),
    (15.6, close, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.0, 4.6, 5.4, 6.2, 7.0, 7.6, 8.4, 9.2, 10.0, 10.8, 11.6, 12.4, 13.2, 14.0, 14.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=13.6, test='test' in sys.argv, sheet_times=times, hud=hud)
