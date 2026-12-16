"""Ep38: What if you got hiccups during a class presentation?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Got Hiccups During a Presentation'
JAY, PARK = 2, 3
HICS = [0.3, 1.5, 2.6, 4.6, 8.8]

def count(n): return sum(1 for h in HICS if n >= h)
def jump(n):
    for h in HICS:
        if 0 <= n - h < .3: return -40 * sin((n - h) / .3 * pi)
    return 0
def hic_k(n):
    for h in HICS:
        if 0 <= n - h < .5: return pop((n - h) / .2)
    return 0

def poster(x=400, y=420):
    rect(x - 100, y - 130, x + 100, y + 130, paper, 8)
    txt(x, y - 90, 'MY TOPIC', 26, red, 'impact')
    oval(x, y, 50, 50, '#7ec8ff', ink, 4); oval(x - 15, y - 10, 20, 15, grass, None)
    for i in range(3): line([(x - 70, y + 70 + i * 20), (x + 70, y + 70 + i * 20)], '#a0a0b0', 3)

def hook(n):
    classroom(n)
    poster(410, 470)
    actor(180, 500 + jump(n), .8, n, 'shock' if hic_k(n) else 'smile', [(-120, 230), (140, 0)], gaze=(14, 0), talk=True)
    k = hic_k(n)
    if k: label(180, 880, 'HIC!', 80 * k + 1, red)

def close(n):
    classroom(n)
    head(270, 560 + jump(n), 1.3, n, 'shock' if hic_k(n) else 'worry', gaze=(0, 0))
    k = hic_k(n)
    if k: label(270, 820, 'HIC!', 100 * k + 1, red)
    else: label(270, 820, 'UH OH', 70, paper)

def sentence(n):
    classroom(n)
    poster(410, 470)
    actor(180, 500, .8, n, 'smile', [(-120, 230), (140, 0)], gaze=(14, 0), talk=True)
    bubble(220, 300, 'Today I will...', pop((n - 3.3) / .25), True, 30, 160)

def hic(n):
    classroom(n)
    j = jump(n)
    actor(270, 470 + j, 1.0, n, 'shock', [(-160, -60), (160, -60)], gaze=(0, 0))
    if n > 4.6:
        burst(270, 400, (n - 4.6) * 1.4, gold, 160, 280)
        label(270, 200, 'HIC!', 110 * hic_k(n) + 1, red)

def breath(n):
    classroom(n)
    c = mixc('#ffc49c', '#ff7a6a', clamp((n - 5.4) / 1))
    head(270, 520, 1.4, n, 'squint', gaze=(0, 0))
    tr(270, 520, 1.4); oval(-80, 40, 34, 30, c, ink, 4); oval(80, 40, 34, 30, c, ink, 4); tr()
    label(270, 840, 'HOLD BREATH', 74, paper)

def cloud(x, y, k):
    if k <= 0: return
    tr(x, y, k)
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(a, b, r + 6, ink)
    for a, b, r in [(-90, 0, 60), (0, -30, 80), (90, 0, 60), (0, 30, 70)]: dot(a, b, r, paper)
    tr()

def upside(n):
    rect(-200, -200, 740, 1160, '#e9d9ff', 0, None)
    cloud(270, 360, 1.6 * pop((n - 6.6) / .3))
    if n > 6.8:
        a = n * 2
        tr(270, 360, 1.2)
        poly([(-30, -50), (30, -50), (24, 50), (-24, 50)], '#bfe6ff'); rect(-24, -50, 24, -10, '#6fb8ff', 0, None)
        tr()
        for i in range(3): dot(270 + 50 * cos(a + i * 2), 420 + 20 * sin(a + i * 2), 8, '#6fb8ff')
        txt(270, 250, 'UPSIDE DOWN', 30, ink, 'impact')
    head(270, 760, .8, n, 'squint', gaze=(0, -14))
    for i in range(3): dot(230 - i * 10, 580 + i * 25, 10 - i * 2, paper)
    label(270, 140, 'IN YOUR HEAD', 64, '#9a6aff')

def hic2(n):
    classroom(n)
    j = jump(n)
    actor(270, 470 + j, 1.0, n, 'angry' if n > 9.2 else 'shock', [(-160, -60), (160, -60)], gaze=(0, 0))
    if n > 8.8:
        burst(270, 400, (n - 8.8) * 1.4, gold, 160, 280)
        label(270, 200, 'HIC!!', 110 * max(.01, hic_k(n)) + 1 if hic_k(n) else 110, red)

def scare(n):
    classroom(n)
    actor(170, 520, .75, n, 'flat', [(-120, 230), (120, 230)], gaze=(14, 0))
    u = ease((n - 9.6) / .4)
    actor(lerp(560, 390, u), 500, .8, n, 'angry', [(-150, -150), (150, -150)], role=JAY, gaze=(-14, 0), talk=True)
    if u > .5: label(400, 260, 'BOO!', 90 * pop((n - 9.9) / .25) + 1, gold)

def nothing(n):
    classroom(n)
    head(170, 520, 1.0, n, 'flat', gaze=(14, 0))
    head(400, 520, 1.0, n, 'sad', gaze=(-14, 0), role=JAY)
    label(270, 830, 'NOTHING.', 90, paper)

def teacher(n):
    classroom(n)
    actor(270, 470, 1.0, n, 'grin', [(-130, 230), (150, -60)], role=PARK, gaze=(0, 0), talk=True)
    bubble(270, 230, "Great job, that's an A!", pop((n - 13.45) / .25), False, 30, 210)

def grade(n):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    tr(270, 470, 1.4 + .04 * sin(n * 6))
    rect(-150, -190, 150, 190, paper, 10)
    for i in range(5): line([(-110, 40 + i * 28), (110, 40 + i * 28)], '#a0a0b0', 3)
    tr()
    k = pop((n - 14.1) / .25)
    txt(270, 330, 'A+', 140 * max(k, .01) + 1, red, 'impact', ink)
    label(270, 820, 'GRADE: A', 80, gold)

def cured(n):
    classroom(n)
    head(270, 520, 1.4, n, 'shock', gaze=(0, 0))
    k = pop((n - 15.9) / .25)
    if k > 0: label(270, 830, 'HICCUPS: GONE', 70 * k + 1, grass)
    for i in range(5): star(70 + i * 100, 300 + 20 * sin(n * 6 + i), 16)

def ending(n):
    classroom(n)
    actor(170, 500, .8, n, 'grin', [(-130, 100), (140, -120)], gaze=(14, 0))
    actor(410, 520, .7, n, 'shock', [(-120, 230), (120, 230)], role=JAY, gaze=(-14, 0))
    label(270, 880, 'WORKS EVERY TIME', 58, gold)

def hud(n):
    c = count(n)
    hudbadge(110, 62, 'HICCUPS', str(c) if n < 15.3 else 'STOPPED', 1, red if n < 15.3 else grass, 90)
    if n < 2.9:
        title(n, ['WHAT IF YOU GOT HICCUPS', 'DURING A PRESENTATION?'], .05, y=178, sizes=[38, 38], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.6, close, (1, 270, 480)),
    (3.1, sentence, (1, 270, 480)),
    (4.5, hic, (1, 270, 480)),
    (5.3, breath, (1, 270, 480)),
    (6.5, upside, (1, 270, 480)),
    (8.7, hic2, (1, 270, 480)),
    (9.5, scare, (1, 270, 480)),
    (11.3, nothing, (1, 270, 480)),
    (12.2, teacher, (1, 270, 480)),
    (14.0, grade, (1, 270, 480)),
    (15.0, cured, (1, 270, 480)),
    (16.4, ending, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.4, 1.0, 1.8, 2.6, 3.4, 4.2, 4.6, 5.4, 6.2, 7.0, 7.8, 8.4, 9.2, 10.0, 10.8, 11.6, 12.4, 13.2, 14.0, 14.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=13.6, test='test' in sys.argv, sheet_times=times, hud=hud)
