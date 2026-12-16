"""Ep1: What if you said you'd start the project early?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Started the Project Early'

def days(n):
    return 14 if n < 9.56 else 10 if n < 13.8 else 5 if n < 16.2 else 1 if n < 17.84 else 0

def sheet(x, y, s, grade, k, col=red, thick=0):
    tr(x, y, s)
    for i in range(thick): rect(-70 + i * 4, -90 + i * 4, 70 + i * 4, 90 + i * 4, paper if i % 2 else '#e8e2f6', 6, ink, 3)
    rect(-70, -90, 70, 90, paper, 8)
    for i in range(6): line([(-50, -50 + i * 22), (40 - (i * 17) % 30, -50 + i * 22)], '#8a86a8', 4)
    tr()
    if k > .01:
        tr(x + 30 * s, y - 45 * s, s * k)
        oval(0, 0, 52, 52, paper, col, 7)
        txt(0, 2, grade, 54, col, 'impact')
        tr()

def desk_max(n, m='smile', hands=None, talk=False, gaze=(10, -5)):
    actor(245, 493 + 5 * sin(6 * n), 1.06, n, m, hands or [(-149, 219), (155, 172)], gaze=gaze, talk=talk)
    desk()
    laptop(253, 779, 1.22)

def s_hook(n):
    bedroom(n)
    pump = abs(sin(n * 6))
    desk_max(n, 'grin', [(-149, 219), (150, 60 - 140 * pump)], talk=.3 < n < 4.3)
    burst(400, 300, (n % 1.1) / 1.1 * .55)

def s_declare(n):
    bedroom(n)
    k = pop((n - 2.3) / .35)
    desk_max(n, 'smile', [(-149, 219 - 60 * k), (155, 172 - 290 * k)], talk=True)
    box(250, 330, ["This time I'm", "starting EARLY!"], k)

def s_cal14(n):
    bedroom(n)
    u = (n - 4.4) / .7
    calendar(270, 430, 1.7, 14, rip=u)
    head(270, 790 + 6 * sin(8 * n), .75, n, 'grin')

def s_desktop(n):
    rect(-200, -200, 740, 1160, '#2a2350', 0, None)
    rect(28, 120, 512, 640, '#d9d3ee', 20)
    rect(44, 136, 496, 600, '#5aa9ff', 10, None)
    u = ease((n - 6.2) / 1.5)
    import random
    rng = random.Random(4)
    names = ['New Folder', 'New Folder (2)', 'memes', 'New Folder (7)', 'pics', 'stuff', 'stuff 2', 'old', 'final', 'FINAL2', 'misc', 'games']
    cols = [gold, '#ff8fb1', grass, lilac, '#ffb067', sea]
    for i, nm in enumerate(names):
        sx, sy = 70 + rng.random() * 360, 160 + rng.random() * 380
        gx, gy = 96 + (i % 4) * 116, 190 + (i // 4) * 130
        x, y = lerp(sx, gx, u), lerp(sy, gy, u)
        rect(x - 30, y - 24, x + 30, y + 24, cols[i % 6], 6, ink, 3)
        rect(x - 30, y - 34, x - 4, y - 20, cols[i % 6], 4, ink, 3)
        txt(x, y + 44, nm, 14, 'white', 'arialbd', ink, 2)
    rect(44, 600, 496, 640, '#3d3770', 0, None)
    label(270, 690, 'ORGANIZING...  ' + str(int(100 * u)) + '%', 34, gold)
    head(110, 830 + 6 * sin(9 * n), .62, n, 'grin', gaze=(10, -10))

def s_smug(n):
    bedroom(n)
    calendar(440, 250, .6, 14)
    desk_max(n, 'smile', [(-110, -40 + 8 * sin(3 * n)), (110, -40 + 8 * sin(3 * n + 1))])
    for i, (x, y) in enumerate([(80, 300), (450, 420), (120, 520)]):
        star(x, y, 16 + 6 * sin(9 * n + i))
    box(270, 210, ['Project folder:', 'still empty'], pop((n - 8.4) / .3), gold, 30)

def s_cal10(n):
    bedroom(n)
    u = ((n - 9.56) * 3.2) % 1 if n < 10.5 else 1
    num = min(14, 13 - int((n - 9.56) * 3.2)) if n < 10.5 else 10
    calendar(270, 400, 1.5, max(10, num), rip=u if n < 10.5 else 0)
    head(270, 790, .75, n, 'flat', gaze=(0, -14))

def s_video(n, part=1):
    bedroom(n, night=False)
    rect(-200, 600, 740, 1160, '#5b7bd6', 30)   # bed
    rect(-200, 640, 740, 700, paper, 10)
    actor(150, 520 + 4 * sin(2 * n), .85, n, 'flat', [(-120, 230), (259, 94)], gaze=(12, 4))
    phone(370, 600, 1.15)
    tr(370, 600, 1.15)
    rect(-62, -110, 62, -10, '#ff4d4d', 8, None)
    poly([(-14, -80), (-14, -40), (20, -60)], 'white', None)
    txt(0, 14, 'HOW TO STOP', 17, ink, 'impact')
    txt(0, 40, 'PROCRASTINATING', 13, ink, 'impact')
    rect(-56, 66, 56, 74, '#cccccc', 3, None)
    rect(-56, 66, -56 + 112 * ((n * .4) % 1), 74, red, 3, None)
    txt(0, 98, f'PART {part} OF 9', 14, deep, 'arialbd')
    tr()

def s_video2(n):
    s_video(n, min(9, 2 + int((n - 12.5) * 5)))

def s_cal5(n):
    bedroom(n)
    sh = 7 * sin(70 * n)
    calendar(270 + sh, 330, 1.3, 5 if n > 14.2 else 10, rip=(n - 13.85) / .35, col=red)
    actor(270, 690, .78, n, 'shock', [(-95, 60), (95, 60)], gaze=(0, -10))

def s_clean(n):
    bedroom(n)
    for i in range(5):
        u = ((n - 14.96) * 1.6 + i / 5) % 1
        x = lerp(80 + i * 90, 430, u); y = 760 - 340 * u + 380 * u * u
        oval(x, y, 22, 14, [red, gold, sea, lilac, grass][i], ink, 3)
    rect(380, 690, 490, 820, '#b98a5a', 10)
    for i in range(3):
        a = n * 9 + i * 2
        dot(160 + 60 * cos(a), 760 + 20 * sin(a), 26, '#e9e1d4')
    sw = sin(n * 14)
    hx = 160 * sw
    actor(260, 470, .9, n, 'grin', [(-40 + hx, 230), (60 + hx, 200)], gaze=(8 * sw, 6))
    line([(260 + (60 + hx) * .9, 470 + 200 * .9), (260 + (-40 + hx * 1.6) * .9, 800)], '#a0522d', 10)

def s_mom(n):
    bedroom(n, clean=True)
    for i, (x, y) in enumerate([(70, 360), (300, 300), (480, 520), (60, 640), (330, 760)]):
        star(x, y, 14 + 8 * sin(10 * n + i))
    k = pop((n - 16.3) / .3)
    actor(370, 500, .9, n, 'shock', [(-130, 60 - 40 * k), (130, 60 - 40 * k)], role=5, gaze=(-12, 0))
    if n > 16.5:
        u = clamp((n - 16.5) / .5)
        rect(330 - 30 * u, 700 + 120 * u, 450 - 30 * u, 790 + 120 * u, '#e7c48a', 12)
    actor(130, 560, .75, n, 'grin', [(-110, 100), (130, -60 + 20 * sin(12 * n))], gaze=(10, -4))
    label(370, 290, '?!', 70 * k + 1, red)

def s_type(n):
    bedroom(n, night=True)
    clockface(440, 200, .9, 11, 59)
    a = sin(n * 45); b = sin(n * 45 + 1.7)
    desk_max(n, 'shock', [(-80, 200 + 40 * a), (80, 200 + 40 * b)], gaze=(0, 12))
    sweat(245, 360, n, .9)
    for i in range(4):
        u = ((n * 2.3) + i / 4) % 1
        txt(120 + i * 100, 620 - 160 * u, ['TYPE', 'TYPE', 'CLICK', 'TYPE'][i], 22, gold, 'impact', ink, 3)

def s_submit(n):
    rect(-200, -200, 740, 1160, '#2a2350', 0, None)
    rect(28, 120, 512, 640, '#d9d3ee', 20)
    rect(44, 136, 496, 600, paper, 10, None)
    pages = min(12, 1 + int((n - 19.6) * 14))
    for i in range(min(pages, 6)):
        y = 170 + i * 50
        line([(80, y), (460 - (i * 37) % 90, y)], '#8a86a8', 8)
    txt(270, 470, f'{pages} PAGES', 34, deep, 'impact')
    k = pop((n - 20.35) / .3)
    rect(160, 520, 380, 580, grass if k > .5 else sea, 14)
    txt(270, 550, 'SUBMITTED!' if k > .5 else 'SUBMIT', 30, paper, 'impact', ink, 3)
    burst(270, 550, n - 20.4)
    label(270, 700, '11:59:59 PM', 50, red)

def s_grades(n):
    classroom(n)
    ka = pop((n - 21.25) / .3); kb = pop((n - 22.2) / .3)
    actor(140, 560, .72, n, 'grin' if ka > .5 else 'flat', [(-110, 100), (60, -170 + 10 * sin(9 * n))], gaze=(10, -14))
    actor(400, 560, .72, n, 'shock' if kb > .5 else 'smile', [(-60, -170), (110, 100)], role=2, hat=True, gaze=(-10, -14))
    sheet(183, 560 - 170 * .72 - 80, .9, 'A+', ka, red)
    sheet(357, 560 - 170 * .72 - 80, .9, 'B-', kb, deep, thick=5)

def s_jay(n):
    classroom(n)
    actor(130, 560, .62, n, 'grin', [(-100, 60), (120, -40 + 30 * sin(10 * n))], gaze=(12, 0))
    actor(350, 470, 1.0, n, 'sad', [(-150, 170), (40, 200)], role=2, hat=True, gaze=(-6, 10))
    tr(330, 720, 1)
    rect(-110, -70, 110, 70, '#4f8cff', 10)
    txt(0, -20, 'STARTED', 26, paper, 'impact')
    txt(0, 22, '30 DAYS AGO', 30, gold, 'impact', ink, 3)
    tr()

def hud(n):
    d = days(n)
    changes = [0, 9.56, 13.8, 16.2, 17.84]
    last = max(c for c in changes if c <= n)
    k = pop((n - last) / .3) if last else 1
    if n < 17.84:
        hudbadge(115, 62, 'DAYS LEFT', str(d), k, red if d <= 5 else deep, 95)
    else:
        hudbadge(115, 62, 'DEADLINE', '11:59 PM', k, red, 95)
    if n < 4.4:
        title(n, ['WHAT IF YOU STARTED', 'THE PROJECT EARLY?'], .05, y=178, sizes=[44, 48], cols=[paper, gold])

SHOTS = [
    (0, s_hook, (1.35, 270, 500)),
    (2.2, s_declare, (1.0, 270, 480)),
    (4.4, s_cal14, (1.0, 270, 480)),
    (6.0, s_desktop, (1.0, 270, 480)),
    (8.0, s_smug, (1.0, 270, 480)),
    (9.56, s_cal10, (1.0, 270, 480)),
    (10.78, s_video, (1.0, 270, 480)),
    (12.5, s_video2, (1.4, 255, 520)),
    (13.8, s_cal5, (1.0, 270, 480)),
    (14.96, s_clean, (1.05, 270, 500)),
    (16.12, s_mom, (1.0, 270, 480)),
    (17.84, s_type, (1.0, 270, 480)),
    (19.6, s_submit, (1.0, 270, 480)),
    (21.0, s_grades, (1.0, 270, 480)),
    (23.3, s_jay, (1.15, 300, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.5, 2.6, 4.4, 5.6, 7.2, 8.6, 9.6, 10.4, 11.6, 12.7, 13.9, 14.6, 15.6, 16.4, 17.3, 18.6, 19.9, 20.8, 22.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=21.0, test='test' in sys.argv, sheet_times=times, hud=hud)
