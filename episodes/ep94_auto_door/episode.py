"""Ep94: What if the automatic door didn't open for you?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = "What If the Automatic Door Didn't Open for You"
OPEN = 14.2
PULL = 16.4

def tries(n):
    for t, v in [(16.6, 7), (9.1, 6), (7.9, 5), (6.6, 4), (5.5, 3), (3.4, 2), (0.6, 1)]:
        if n >= t: return v
    return 0

def stares(n):
    if n < 10.5: return 0
    return min(14, int((n - 10.5) * 6))

def shop(n, op=0.0, x0=270, s=1.0):
    rect(-200, -200, 740, 1160, '#f2c29a', 0, None)
    rect(-200, 720, 740, 1160, '#c9c9d9', 0)
    rect(x0 - 230 * s, 160, x0 + 230 * s, 720, '#7a5c4a', 12)
    rect(x0 - 200 * s, 200, x0 + 200 * s, 720, '#bfeaff', 6)
    for i in range(3):
        dot(x0 - 120 * s + i * 120 * s, 300 + 10 * sin(n * 2 + i), 20 * s, '#ffffff')
    w = 200 * s * ease(clamp(op))
    rect(x0 - 200 * s, 200, x0 - w, 720, '#9fdcff', 6)
    rect(x0 + w, 200, x0 + 200 * s, 720, '#9fdcff', 6)
    rect(x0 - 40 * s - w, 430, x0 - 26 * s - w, 540, '#555566', 4)
    rect(x0 - 80 * s - w, 560, x0 - 10 * s - w, 600, paper, 4)
    txt(x0 - 45 * s - w, 580, 'PULL', int(22 * s), red, 'impact')
    blink = int(n * 3) % 2
    rect(x0 - 50 * s, 120, x0 + 50 * s, 160, ink, 8)
    dot(x0, 140, 10 * s, red if blink else '#552222')

def people(n, x0=270, m='shock'):
    for i, (dx, r) in enumerate([(-120, 3), (0, 5), (120, 2)]):
        head(x0 + dx, 420 + 6 * sin(n * 3 + i), .5, n, m, role=r, gaze=(-14, 0))

def kid(x, y, s, n, m='worry', hands=None, legs=0):
    actor(x, y, s, n, m, hands or [(-150, 220), (150, 220)], gaze=(16, 0) if x < 270 else (0, 0), legs=legs)

def hook(n):
    shop(n)
    u = clamp(n / .5)
    x = 60 + 120 * u
    if n > .5: burst(240, 420, (n - .5) * 2, red)
    kid(x, 470, .7, n, 'shock' if n > .5 else 'smile', legs=20 * sin(n * 14) if n < .5 else 0)

def stare_close(n):
    rect(-200, -200, 740, 1160, '#bfeaff', 0, None)
    head(270, 520, 1.35, n, 'squint', gaze=(0, -16))
    dot(270, 200, 30, red if int(n * 4) % 2 else '#552222')

def walk(n):
    shop(n, x0=380, s=.8)
    u = clamp((n - 3.2) / .9)
    kid(40 + 160 * u, 470, .7, n, 'smile', legs=20 * sin(n * 14) if u < 1 else 0)
    k = pop((n - 3.5) / .25)
    if k > 0: label(270, 880, 'WALK UP', 100 * k + 1, sea)

def nothing(n):
    shop(n)
    kid(130, 470, .7, n, 'flat')
    k = pop((n - 4.3) / .25)
    if k > 0: label(270, 880, 'NOTHING', 110 * k + 1, red)

def back(n):
    shop(n, x0=380, s=.8)
    u = clamp((n - 5.5) / .6)
    kid(200 - 140 * u, 470, .7, n, 'worry', legs=-20 * sin(n * 14) if u < 1 else 0)
    k = pop((n - 5.7) / .25)
    if k > 0: label(270, 880, 'STEP BACK', 90 * k + 1, sea)

def forward(n):
    shop(n, x0=380, s=.8)
    u = clamp((n - 6.6) / .7)
    kid(60 + 140 * u, 470, .7, n, 'angry', legs=20 * sin(n * 14) if u < 1 else 0)
    k = pop((n - 6.9) / .25)
    if k > 0: label(270, 880, 'AGAIN', 120 * k + 1, gold)

def wavehand(n):
    shop(n)
    kid(140, 470, .7, n, 'worry', [(-150, 220), (150 + 40 * sin(n * 16), -200)])
    k = pop((n - 8.1) / .25)
    if k > 0: label(270, 880, 'WAVE', 120 * k + 1, sea)

def jump(n):
    shop(n)
    h = 90 * abs(sin(n * 7))
    kid(150, 470 - h, .7, n, 'angry', [(-150, -150), (150, -150)])
    k = pop((n - 9.3) / .25)
    if k > 0: label(270, 880, 'JUMP!', 120 * k + 1, red)

def staring(n):
    rect(-200, -200, 740, 1160, '#bfeaff', 0, None)
    rect(-200, 640, 740, 1160, '#e8d4ff', 0)
    for i, (x, r) in enumerate([(110, 3), (270, 5), (430, 2)]):
        head(x, 500 + 8 * sin(n * 3 + i), .8, n, 'shock', role=r, gaze=(-12, 0))
    k = pop((n - 10.7) / .25)
    if k > 0: label(270, 880, 'STARING', 100 * k + 1, red)

def sweaty(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 520, 1.35, n, 'worry', gaze=(-16, 0))
    sweat(390, 400, n)
    sweat(150, 420, n + .4)

def passby(n):
    op = 0 if n < 13.6 else (n - 13.6) / .6
    shop(n, op, x0=330, s=.85)
    kid(80, 480, .6, n, 'shock')
    u = clamp((n - 12.2) / 1.3)
    hx = -40 if u < 1 else -150 - 60 * clamp((n - 13.6) / .6)
    actor(560 - 270 * u, 470, .7, n, 'smile', [(-150, 220), (hx, 120)], role=2, gaze=(-16, 0), legs=20 * sin(n * 14) if u < 1 else 0)
    k = pop((n - 13.0) / .25)
    if k > 0: label(270, 880, 'WALKS PAST', 90 * k + 1, sea)

def opens(n):
    shop(n, 1)
    actor(270 + (n - OPEN) * 120, 460, .6, n, 'smile', [(-150, 220), (150, 220)], role=2, gaze=(16, 0), legs=20 * sin(n * 14))
    k = pop((n - OPEN) / .25)
    if k > 0: label(270, 880, 'OPENS!', 120 * k + 1, gold)

def pullsign(n):
    rect(-200, -200, 740, 1160, '#9fdcff', 0, None)
    rect(240, 160, 300, 520, '#555566', 10)
    rect(120, 560, 420, 720, paper, 20)
    s = 1 + .1 * pop((n - PULL) / .3)
    txt(270, 640, 'PULL', int(110 * s), red, 'impact')
    if n > PULL: burst(270, 640, (n - PULL) * 2, gold)
    k = pop((n - PULL) / .25)
    if k > 0: label(270, 850, 'PULL DOOR', 100 * k + 1, red)

def deadpan(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.35, n, 'flat', gaze=(0, 0))
    label(270, 860, 'OH.', 130, red)

def hud(n):
    hudbadge(115, 62, 'TRIES', str(tries(n)), 1, red, 90)
    hudbadge(425, 62, 'WAITING', f'{n * 1.15:.1f} S', 1, sea, 90)
    if 10.4 < n < 15.3:
        hudbadge(425, 200, 'STARES', str(stares(n)), 1, gold, 90)
    if n < 3.0:
        title(n, ["WHAT IF THE AUTOMATIC", "DOOR DIDN'T OPEN?"], .05, y=178, sizes=[36, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, stare_close, (1, 270, 480)),
    (2.3, nothing, (1.1, 270, 470)),
    (3.2, walk, (1, 270, 480)),
    (4.2, nothing, (1, 270, 480)),
    (5.4, back, (1, 270, 480)),
    (6.5, forward, (1, 270, 480)),
    (7.8, wavehand, (1, 270, 480)),
    (9.0, jump, (1, 270, 480)),
    (10.4, staring, (1, 270, 480)),
    (11.4, sweaty, (1, 270, 480)),
    (12.2, passby, (1, 270, 480)),
    (14.1, opens, (1, 270, 480)),
    (15.3, pullsign, (1, 270, 480)),
    (16.7, deadpan, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, .9, 1.6, 2.6, 3.6, 4.6, 5.8, 6.9, 8.2, 9.4, 10.0, 10.8, 11.8, 12.6, 13.4, 14.0, 14.6, 15.6, 16.6, 17.4]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=PULL, test='test' in sys.argv, sheet_times=times, hud=hud)
