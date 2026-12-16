"""Ep5: What if you faked being sick to skip school?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Faked Being Sick'
LEVELS = [3.12, 6.96, 8.32, 9.2, 12.2]

def lv(n): return sum(1 for t in LEVELS if n >= t)

def kitchen(n):
    rect(-200, -200, 740, 1160, '#c9f0d6', 0, None)
    for i in range(-3, 12):
        for j in range(0, 14): rect(i * 70 + (j % 2) * 35, j * 70, i * 70 + (j % 2) * 35 + 66, j * 70 + 66, '#d8f6e2', 6, None)
    rect(330, 120, 500, 300, '#af633c', 10); rect(344, 134, 486, 286, sky, 4)
    rect(-200, 820, 740, 1160, '#e0a76b', 0, None)

def table(y=660):
    rect(-200, y, 740, y + 40, '#b0673f', 10)
    rect(-200, y + 40, 740, 1160, '#8a4a30', 0, None)

def mom(n, x=380, y=470, s=.95, m='flat', talk=False, hands=None, paper_=True, gaze=(-4, 14)):
    actor(x, y + 4 * sin(2 * n), s, n, m, hands or [(-120, 190), (60 + 20 * sin(3 * n), 120)], role=5, talk=talk, gaze=gaze)
    if paper_:
        tr(x, y, s); rect(-150, 150, 130, 300, paper, 8); txt(-10, 190, 'NEWS', 30, ink, 'impact')
        for i in range(3): line([(-120, 230 + i * 22), (100, 230 + i * 22)], '#8a86a8', 5)
        tr()

def mug(x, y, s=1):
    tr(x, y, s); rect(-30, -40, 30, 40, red, 10); oval(40, 0, 18, 20, None, ink, 7)
    for i in range(2): curve((-12 + i * 20, -50), (-2 + i * 20, -70), (-12 + i * 20, -90), '#ffffff', 5)
    tr()

def maxpj(n, m='sad', hands=None, x=270, y=470, s=1.0, legs=0, blanket=0, gaze=(0, 0), talk=False):
    actor(x, y, s, n, m, hands, gaze=gaze, pj=True, legs=legs, talk=talk)
    if blanket > .01:
        tr(x, y - 400 * (1 - blanket) * s, s)
        poly([(-150, -170), (150, -170), (175, 260), (-175, 260)], '#6c82d6', ink, 6)
        oval(0, 10, 112, 115, ROLES[0][0], ink, 5)
        tr()
        head(x, y + s * (sin(n * 4) * 3), s, n, m, gaze)

def hook(n):
    kitchen(n)
    c = abs(sin(n * 7))
    maxpj(n, 'squint', [(-120, 200), (40, 90 - 20 * c)], y=500 - 10 * c, s=1.05)
    k = (n * 1.75) % 1
    label(400 - 20 * k, 640 - 60 * k, '*COUGH*', 44 + 14 * k, paper)

def wide(n):
    kitchen(n)
    mom(n, 400, 520, .8)
    table(720)
    mug(470, 690, .8)
    u = ease((n - 1.9) / 1.0)
    maxpj(n, 'sad', [(-110, 200), (110, 200)], x=lerp(-40, 130, u), y=470, s=.75, legs=20 * sin(n * 10))

def cough(n):
    kitchen(n)
    c = abs(sin(n * 5))
    maxpj(n, 'squint', [(-120, 200), (40, 95 - 10 * c)], s=1.1, y=520)
    k = pop((n - 3.8) / .2)
    if k: txt(400, 380, 'cough', 26 * k + 1, ink, 'comicbd')

def mom_read(n):
    kitchen(n)
    mom(n, 270, 470, 1.15, 'flat', hands=[(-140, 170), (150, 100 + 20 * abs(sin(2 * n)))])
    table(760)
    mug(420, 730)
    label(270, 210, '...', 70, ink)

def sneeze(n):
    kitchen(n)
    k = pop((n - 7.4) / .2)
    m = 'squint' if n < 7.4 else 'shock'
    maxpj(n, m, [(-160, -40 + 140 * (1 - k)), (160, -40 + 140 * (1 - k))], s=1.0, y=500 - 30 * k)
    burst(270, 520, n - 7.4, '#9fe4ff', 80, 260)
    if k > .01: label(270, 240, 'ACHOO!', 90 * k + 1, gold)

def shiver(n):
    kitchen(n)
    sh = 9 * sin(n * 70)
    b = ease((n - 9.2) / .5)
    maxpj(n, 'worry', [(-70, 130), (70, 130)], x=270 + sh, y=480, s=1.0, blanket=b, gaze=(0, -6))
    if n < 9.4: label(270, 220, 'BRRRR', 64, sky)
    else: label(270, 220, '*SHIVER*', 52, paper)

def lamp_scene(n):
    rect(-200, -200, 740, 1160, '#3a3566', 0, None)
    poly([(270, 300), (80, 760), (460, 760)], '#fff3a8', None)
    rect(-200, 760, 740, 1160, '#8a4a30', 0, None)
    poly([(190, 200), (350, 200), (400, 310), (140, 310)], gold, ink, 6)
    line([(270, 310), (270, 760)], ink, 12)
    dot(270, 320, 26, '#fff6c2')
    tr(300, 470, 1); rect(-14, -110, 14, 110, paper, 14, ink, 5); rect(-6, 10, 6, 100, red, 4, None); dot(0, 100, 16, red); tr()
    head(110, 640, .7, n, 'grin', gaze=(12, -8))
    for i in range(3):
        u = ((n * 1.5) + i / 3) % 1
        curve((240 + i * 30, 420 - 80 * u), (255 + i * 30, 400 - 80 * u), (240 + i * 30, 380 - 80 * u), '#ffffff', 4)

def therm(n):
    rect(-200, -200, 740, 1160, '#ffe2a8', 0, None)
    u = ease((n - 12.3) / 1.0)
    temp = round(lerp(98.6, 112, u), 1)
    for i in range(10):
        a = i * pi / 5 + n * 2
        poly([(270, 450), (270 + 800 * cos(a), 450 + 800 * sin(a)), (270 + 800 * cos(a + .2), 450 + 800 * sin(a + .2))], '#ffd27a', None)
    tr(270, 540, 1.8); rect(-24, -170, 24, 150, paper, 24, ink, 4); rect(-10, 150 - 300 * u - 20, 10, 150, red, 6, None); dot(0, 160, 30, red); tr()
    label(270, 160, f'{temp:.0f}°F' if u >= 1 else f'{temp:.1f}°F', 90, red if u > .5 else ink)
    if u >= 1: burst(270, 540, n - 13.3, red, 80, 260)

def okay(n):
    kitchen(n)
    mom(n, 380, 470, .95, 'flat', talk=n < 16.9, hands=[(-130, 120), (130, 120)], paper_=False, gaze=(-12, 0))
    table(720)
    k = pop((n - 15.6) / .3)
    maxpj(n, 'grin' if n > 15.6 else 'worry', [(-120, 200), (120, 60 - 160 * k)], x=140, y=520, s=.75, blanket=1, gaze=(12, -6))
    box(300, 230, ['Okay, you can', 'stay home.'], pop((n - 14.9) / .3), paper, 32)

def no_fun(n):
    kitchen(n)
    for i, (x, t0, nm) in enumerate([(160, 17.3, 'PHONE'), (380, 18.0, 'GAMES')]):
        u = ease((n - t0 - .4) / .5)
        tr(x, 380 - 300 * u, 1)
        if i == 0: rect(-60, -110, 60, 110, ink, 20); rect(-48, -92, 48, 92, '#bfe6ff', 12, None)
        else:
            rect(-100, -50, 100, 50, '#55506e', 40); dot(-50, 0, 16, paper); dot(50, -10, 10, red); dot(70, 10, 10, gold)
        tr()
        k = pop((n - t0) / .25)
        if k and u < .5:
            tr(x, 380, k); line([(-90, -90), (90, 90)], red, 18); line([(-90, 90), (90, -90)], red, 18); tr()
        label(x, 560, 'NO ' + nm, 44, red)
    head(270, 790, .7, n, 'sad', gaze=(0, -12))

def soup(n):
    kitchen(n)
    table(700)
    k = pop((n - 19.0) / .3)
    tr(270, 690 + 260 * (1 - k), 1)
    poly([(-140, -30), (140, -30), (100, 60), (-100, 60)], paper, ink, 6)
    oval(0, -30, 140, 26, '#e8c070', ink, 5)
    for i in range(3): curve((-40 + i * 40, -70), (-25 + i * 40, -100), (-40 + i * 40, -130), '#ffffff', 5)
    tr()
    head(270, 380, .95, n, 'sad', gaze=(0, 14))
    label(270, 160, 'JUST SOUP', 60, gold)

def healed(n):
    kitchen(n)
    k = pop((n - 20.15) / .3)
    j = abs(sin(n * 7)) * k
    tr(270 + 260 * k, 300 - 300 * k, 1); poly([(-150, -170), (150, -170), (175, 260), (-175, 260)], '#6c82d6', ink, 6); tr()
    maxpj(n, 'grin', [(-160, -120 * k + 200 * (1 - k)), (160, -120 * k + 200 * (1 - k))], y=470 - 50 * j, legs=40 * j)
    for i, (x, y) in enumerate([(80, 300), (460, 320), (90, 700), (450, 720)]): star(x, y, 18 + 8 * sin(10 * n + i))
    if k > .5: label(270, 210, 'I FEEL GREAT!', 64, gold)

def run_off(n):
    kitchen(n)
    mom(n, 400, 500, .8, 'flat', hands=[(-120, 190), (60, 100)], paper_=False, gaze=(-12, 0))
    table(720)
    mug(450, 690, .8)
    u = ease((n - 21.7) / 1.0)
    step = sin(n * 14)
    maxpj(n, 'grin', [(-130 + 40 * step, 160), (130 - 40 * step, 160)], x=lerp(160, -160, u), y=480 - 10 * abs(step), s=.85, legs=30 * step, gaze=(-12, 0))
    speedlines(n, '#ffffff', 6, 300, 800, 90)

def hud(n):
    l = lv(n)
    last = max([0] + [t for t in LEVELS if t <= n])
    k = pop((n - last) / .3) if last else 1
    if n < 20.07:
        hudbadge(105, 62, 'SICK ACT', f'LV {l}', k, red if l >= 4 else deep, 88)
    else:
        hudbadge(105, 62, 'SICK ACT', 'CURED', pop((n - 20.07) / .3), grass, 88)
    if n < 3.0:
        title(n, ['WHAT IF YOU FAKED', 'BEING SICK?'], .05, y=178, sizes=[46, 60], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.15, 270, 530)),
    (1.9, wide, (1, 270, 480)),
    (3.12, cough, (1, 270, 480)),
    (5.44, mom_read, (1, 270, 480)),
    (6.96, sneeze, (1, 270, 480)),
    (8.32, shiver, (1, 270, 480)),
    (10.48, lamp_scene, (1, 270, 480)),
    (12.2, therm, (1, 270, 480)),
    (14.64, okay, (1, 270, 480)),
    (17.12, no_fun, (1, 270, 480)),
    (18.6, soup, (1, 270, 480)),
    (20.07, healed, (1, 270, 480)),
    (21.6, run_off, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.4, 2.4, 3.5, 4.4, 5.2, 6.1, 7.0, 7.8, 8.6, 9.4, 10.3, 11.2, 12.0, 13.0, 14.3, 15.4, 16.6, 17.8, 19.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=20.07, test='test' in sys.argv, sheet_times=times, hud=hud)
