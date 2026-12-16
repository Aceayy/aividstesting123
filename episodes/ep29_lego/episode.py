"""Ep29: What if you stepped on a LEGO in the middle of the night?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Stepped on a LEGO at Night'
BRO, MOM = 4, 5
HIT = 6.88

def pain(n):
    if n < HIT: return None
    if n < 13.3: return 9000 + int((n - HIT) * 40)
    return 99999

def brick(x, y, s=1, c=red, a=0):
    tr(x, y, s)
    rect(-40, -20, 40, 20, c, 6)
    for i in (-20, 0, 20): rect(i - 8, -32, i + 8, -20, c, 3)
    tr()

def hall(n):
    rect(-200, -200, 740, 1160, '#2e2a52', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#36315e', 10)
    rect(-200, 720, 740, 1160, '#4a3a5a', 0, None)
    for i in range(6): dot(60 + i * 90, 120 + 15 * sin(i * 3), 3, '#ffffffaa' if False else '#c8c8ff')

def glass(x, y, s=1):
    tr(x, y, s); poly([(-24, -40), (24, -40), (18, 40), (-18, 40)], '#bfe6ff'); rect(-20, 0, 20, 36, '#6fb8ff', 0, None); tr()

def hook(n):
    hall(n)
    x = 150 + 30 * sin(n * 4)
    actor(x, 520, .8, n, 'flat', [(-110, 200), (120, 100)], gaze=(14, 10), legs=25 * sin(n * 8), pj=True)
    glass(x + 120 * .8, 520 + 50 * .8, .9)
    for i, (bx, c) in enumerate([(330, red), (420, '#3f7fff'), (370, gold)]):
        brick(bx, 860 + 8 * sin(n * 6 + i), .9, c)
    label(390, 790, 'DANGER', 44, red) if (n * 3) % 1 < .6 else None

def feet(n):
    hall(n)
    u = clamp((n - 1.4) / 1.6)
    for i, (bx, c) in enumerate([(300, red), (420, '#3f7fff')]): brick(bx, 820, 1.2, c)
    fx = lerp(-40, 200, u); fy = 760 + 40 * abs(sin(n * 6))
    oval(fx, fy, 90, 40, '#7aa0ff', ink, 6)
    label(270, 420, 'TIPTOE...', 70, paper)

def walk(n):
    hall(n)
    s = sin(n * 8)
    actor(270 + 20 * s, 480, 1.0, n, 'squint', [(-130, 220), (130, 80)], gaze=(0, 0), legs=25 * s, pj=True)
    glass(270 + 20 * s + 130, 480 + 20, 1)
    label(270, 230, 'GETTING WATER', 60, '#bfe6ff')

def quiet(n):
    hall(n)
    head(270, 480, 1.3, n, 'squint', gaze=(-14 * sin(n * 3), 0))
    tr(270, 480, 1.3); rect(-6, 40, 6, 110, ROLES[0][0], 6); tr()
    label(270, 820, 'TOTALLY QUIET', 64, paper)

def step(n):
    hall(n)
    brick(270, 760, 2.2, red)
    u = ease((n - 6.1) / .7)
    oval(270, lerp(300, 700, u), 150, 70, '#7aa0ff', ink, 6)
    if n > HIT:
        burst(270, 720, (n - HIT) * 1.5, gold, 150, 300)
        label(270, 280, 'CRUNCH', 100 * pop((n - HIT) / .2) + 1, red)

def soul(n):
    rect(-200, -200, 740, 1160, '#ff8a8a', 0, None)
    sh = 8 * sin(n * 50)
    head(270 + sh, 600, 1.2, n, 'shock', gaze=(0, 0))
    u = clamp((n - 7.3) / 1.4)
    tr(270, lerp(420, 220, u), .9)
    oval(0, 0, 70, 80, '#ffffffcc', ink, 4); poly([(-70, 0), (70, 0), (50, 110), (0, 80), (-50, 110)], '#ffffffcc', None)
    dot(-22, -10, 8, ink); dot(22, -10, 8, ink); oval(0, 25, 12, 16, ink)
    tr()
    label(270, 880, 'SOUL: LEAVING', 60, gold)

def no_scream(n):
    rect(-200, -200, 740, 1160, '#2e2a52', 0, None)
    sh = 10 * sin(n * 50)
    head(270 + sh, 500, 1.4, n, 'angry', gaze=(0, 0))
    tr(270 + sh, 500, 1.4); oval(-28, 72, 34, 26, ROLES[0][0], ink, 4); oval(28, 72, 34, 26, ROLES[0][0], ink, 4); tr()
    for i in range(3): curve((80, 380 + i * 50), (110, 400 + i * 50), (80, 420 + i * 50), red, 6)
    label(270, 830, "CAN'T SCREAM", 70, red)

def asleep(n):
    rect(-200, -200, 740, 1160, '#2e2a52', 0, None)
    rect(80, 300, 460, 760, '#6a5a8a', 20)
    rect(80, 560, 460, 760, '#e6e2f2', 20)
    head(200, 520, .7, n, 'sleep', role=MOM)
    head(350, 520, .7, n, 'sleep', role=2)
    for i in range(3):
        u = (n * .8 + i / 3) % 1
        txt(420 + 40 * u, 300 - 100 * u, 'z', 30 + 20 * u, paper, 'impact', ink)
    label(270, 850, 'EVERYONE ASLEEP', 60, gold)

def hop(n):
    hall(n)
    y = 480 - 90 * abs(sin(n * 7))
    actor(lerp(150, 380, clamp((n - 11.2) / 1.5)), y, .9, n, 'worry', [(-130, -20), (130, -20)], gaze=(0, 10), legs=40, pj=True)
    sweat(400, 400, n, .8)
    label(270, 220, 'HOP HOP HOP', 64, paper)

def two_more(n):
    hall(n)
    brick(170, 780, 1.6, '#3f7fff'); brick(380, 780, 1.6, gold)
    for i, x in enumerate((170, 380)):
        t0 = 13.2 + i * .15
        oval(x, lerp(400, 700, ease((n - t0 + .4) / .4)), 110, 50, '#7aa0ff', ink, 6)
        if n > t0: burst(x, 740, (n - t0) * 1.5, gold, 90, 200)
    k = pop((n - 13.2) / .25)
    if k > 0: label(270, 300, 'TWO MORE', 90 * k + 1, red)

def morning(n):
    bedroom(n)
    actor(270, 480, .95, n, 'flat', [(-130, 220), (130, 220)], gaze=(0, 0), pj=True)
    for i in range(3): dot(200 + i * 60, 560, 6, '#7a4a3a')
    oval(150, 760, 70, 30, '#ffb0b0', ink, 4); oval(390, 760, 70, 30, '#ffb0b0', ink, 4)
    label(270, 220, 'THE NEXT MORNING', 60, gold)

def ship(x, y, s=1, broken=0):
    if broken:
        for i, (a, b, c) in enumerate([(-120, 0, red), (90, -20, '#3f7fff'), (-10, 30, gold), (150, 40, red), (-170, 50, '#3f7fff')]): brick(x + a * s, y + b * s, .8 * s, c)
        return
    tr(x, y, s)
    if True:
        poly([(0, -120), (50, -20), (50, 80), (-50, 80), (-50, -20)], '#d0d6e8')
        poly([(-50, 30), (-100, 90), (-50, 80)], red); poly([(50, 30), (100, 90), (50, 80)], red)
        oval(0, -20, 20, 20, '#6fb8ff', ink, 4)
    tr()

def asks(n):
    bedroom(n)
    actor(330, 560, .75, n, 'smile', [(-110, 40), (110, 40)], role=BRO, gaze=(-14, 0), talk=True)
    ship(150, 560, .9 + .05 * sin(n * 4))
    bubble(300, 400, 'Seen my spaceship?', pop((n - 15.2) / .25), False, 32, 210)

def stare(n):
    bedroom(n)
    actor(270, 440, .8, n, 'flat', [(-110, 190), (110, 190)], gaze=(0, 0), pj=True)
    ship(260, 860, 1.1, broken=1)
    for i in range(3): curve((370 + i * 22, 360), (385 + i * 22, 400), (370 + i * 22, 440), ink, 5)
    label(270, 780, 'THE SPACESHIP', 60, red)

def hud(n):
    p = pain(n)
    if p is None: hudbadge(105, 62, 'STEPS', str(int(n * 3)), 1, '#e08a2e', 80)
    else: hudbadge(115, 62, 'PAIN', str(p), 1, red, 90)
    if n < 2.8:
        title(n, ['WHAT IF YOU STEPPED', 'ON A LEGO AT NIGHT?'], .05, y=178, sizes=[42, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.4, feet, (1, 270, 480)),
    (3.0, walk, (1, 270, 480)),
    (4.4, quiet, (1, 270, 480)),
    (5.6, step, (1, 270, 480)),
    (7.2, soul, (1, 270, 480)),
    (9.0, no_scream, (1, 270, 480)),
    (10.0, asleep, (1, 270, 480)),
    (11.2, hop, (1, 270, 480)),
    (12.7, two_more, (1, 270, 480)),
    (14.1, morning, (1, 270, 480)),
    (15.1, asks, (1, 270, 480)),
    (16.7, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.5, 4.8, 5.9, 6.4, 7.0, 8.0, 9.4, 10.5, 11.6, 12.9, 13.4, 14.5, 15.5, 16.3, 17.0, 17.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=16.6, test='test' in sys.argv, sheet_times=times, hud=hud)
