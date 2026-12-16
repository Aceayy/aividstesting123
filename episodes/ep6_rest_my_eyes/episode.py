"""Ep6: What if you said "I'll just rest my eyes for five minutes"?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Rested Your Eyes for 5 Minutes'

def mins(n):
    if n < 4.4: return 15 * 60 + 55 + n
    if n < 6.76: return 16 * 60 + (n - 4.4) / 2.36 * 5 * 60
    if n < 14.96: return 21 * 60 + 5 + (n - 6.76) * 2
    return 27 * 60 + (n - 14.96) * .5

def clockstr(n):
    m = mins(n); h = int(m // 60) % 24; mm = int(m % 60)
    return f'{(h - 1) % 12 + 1}:{mm:02d} {"AM" if h < 12 else "PM"}'

def dark(alpha):
    if alpha <= 0: return
    from PIL import Image as _I
    img = kit.D._image
    img.paste(_I.blend(img, _I.new('RGB', img.size, (12, 10, 34)), alpha))

def bed(n, m='sleep', sit=0, hands=None, eyes_y=600, gaze=(0, 0)):
    rect(-200, 640, 740, 1160, '#5b7bd6', 30)
    rect(40, 560, 220, 640, paper, 30)
    if sit:
        actor(270, 470, .95, n, m, hands or [(-130, 200), (130, 200)], gaze=gaze, pj=True)
        rect(-200, 700, 740, 1160, '#5b7bd6', 30)
    else:
        head(150, eyes_y, .8, n, m, gaze)
        rect(200, 600, 740, 760, '#5b7bd6', 30)
        rect(-200, 700, 740, 1160, '#5b7bd6', 30)

def hook(n):
    bedroom(n)
    u = ease(n / .9)
    actor(270, lerp(380, 520, u), 1.0, n, 'grin' if n < 1.0 else 'sleep', [(-170, -80 + 200 * u), (170, -80 + 200 * u)], pj=True, legs=20 * (1 - u))
    rect(-200, 760, 740, 1160, '#5b7bd6', 30)
    if n > .9: label(380, 420, 'FLOP', 50, paper)

def five(n):
    bedroom(n)
    k = pop((n - 2.2) / .3)
    bed(n, 'smile' if n < 3.7 else 'sleep', sit=0)
    tr(330, 420, k); rect(-130, -80, 130, 80, ink, 20); rect(-122, -72, 122, 72, '#bfe6ff', 16, None)
    txt(0, -28, 'TIMER', 26, deep, 'impact'); txt(0, 24, '5:00', 56, ink, 'impact'); tr()

def lapse(n):
    u = clamp((n - 4.4) / 2.36)
    bedroom(n, night=u > .7)
    rect(56, 126, 214, 304, mixc(sky, '#ff9a5c', u * 2) if u < .5 else mixc('#ff9a5c', '#151c44', (u - .5) * 2), 4)
    bed(n, 'sleep')
    clockface(410, 230, .9, 4 + 5 * u, (u * 300) % 60)
    for j in range(3):
        v = (n * .9 + j / 3) % 1
        label(230 + 60 * v, 540 - 120 * v, 'z', int(24 + 24 * v), paper)
    label(270, 820, 'TIME-LAPSE', 40, gold)
    dark(.55 * u)

def wake(n):
    bedroom(n, night=True)
    bed(n, 'shock', eyes_y=590, gaze=(0, -8))
    dark(.45)
    burst(150, 590, n - 6.9, gold, 90, 140)

def confused(n):
    bedroom(n, night=True)
    bed(n, 'shock', sit=1, hands=[(-130, 60), (150, -60 + 20 * sin(8 * n))], gaze=(int(14 * sin(n * 3)), 0))
    dark(.4)
    for i in range(3): label(120 + 150 * i, 260 + 20 * sin(5 * n + i), '?', 70, gold)

def missed(n):
    rect(-200, -200, 740, 1160, '#1b1838', 0, None)
    rect(80, 110, 460, 850, '#14112b', 46); rect(98, 128, 442, 832, '#ffffff', 32, None)
    k = min(12, 1 + int((n - 9.9) * 8))
    txt(270, 200, f'{k} MISSED CALLS', 34, red, 'impact')
    for i, (nm, c) in enumerate([('Mom', 8), ('Jay', 3), ('Unknown', 1)]):
        y = 300 + i * 120
        rect(120, y - 45, 420, y + 45, '#ffe9ea', 16, ink, 3)
        head(170, y, .25, n, 'flat', role=[5, 2, 4][i], hat=i == 1)
        txt(290, y, f'{nm} ({min(c, k)})', 30, ink, 'arialbd')
    tr(270, 760, 1 + .08 * sin(n * 30)); txt(0, 0, 'BZZT', 40, '#555', 'impact'); tr()

def dinner(n):
    rect(-200, -200, 740, 1160, '#5f6f9f', 0, None)
    rect(-200, 600, 740, 1160, '#6e4a3a', 0, None)
    oval(270, 600, 200, 60, paper, ink, 6)
    for i in range(9): curve((180 + i * 20, 590), (200 + i * 20, 560 + 10 * sin(i)), (220 + i * 20, 590), '#e8c070', 8)
    rect(300, 540, 350, 590, '#cdeeff', 8, ink, 4)
    for i in range(5): star(130 + i * 70, 470 + 15 * sin(n * 3 + i), 10, '#cdeeff')
    tr(300, 330, 1); rect(-120, -60, 120, 60, gold, 6); txt(0, -18, 'DINNER', 34, ink, 'comicbd'); txt(0, 22, '(it was hot)', 22, ink, 'comicbd'); tr()
    label(270, 760, 'COLD', 70, '#cdeeff')

def whatday(n):
    bedroom(n, night=True)
    calendar(370, 260, .9, '?', sub='WHAT DAY?')
    bed(n, 'worry', sit=1, hands=[(-150, -60 + 30 * sin(9 * n)), (150, -60 + 30 * sin(9 * n + 2))], gaze=(int(14 * sin(n * 6)), -6))
    dark(.35)

def three(n):
    rect(-200, -200, 740, 1160, '#151c44', 0, None)
    for i in range(16): star(40 + i * 93 % 480, 80 + i * 121 % 760, 4 + i % 5, paper)
    tr(270, 450, 1); rect(-190, -110, 190, 110, ink, 24); rect(-176, -96, 176, 96, '#2b0d0d', 16, None)
    txt(0, 0, '3:00', 130, red, 'impact'); tr()
    label(270, 640, 'AM', 70, red)

def school(n):
    rect(-200, -200, 740, 1160, '#151c44', 0, None)
    secs = 4 * 3600 - int((n - 16.24) * 47)
    tr(270, 420, 1); rect(-210, -90, 210, 90, ink, 20); rect(-196, -76, 196, 76, '#111', 14, None)
    txt(0, 0, f'{secs // 3600}:{(secs // 60) % 60:02d}:{secs % 60:02d}', 80, grass, 'impact'); tr()
    label(270, 250, 'SCHOOL IN', 56, paper)
    tr(270, 700, 1); rect(-120, -40, 120, 40, '#ffca44', 12); txt(0, 0, 'BACKPACK', 30, ink, 'impact'); tr()

def awake(n):
    bedroom(n, night=True)
    rect(-200, 640, 740, 1160, '#5b7bd6', 30)
    tw = int(n * 6) % 5 == 0
    head(270, 520, 1.25, n, 'shock' if not tw else 'flat', gaze=(0, -4))
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)
    dark(.25)
    label(270, 230, 'WIDE AWAKE', 72, gold)

def hud(n):
    hudbadge(105, 62, 'TIME', clockstr(n), 1, red if n >= 14.96 else deep, 88)
    if n < 4.2:
        title(n, ['WHAT IF YOU "RESTED', 'YOUR EYES" 5 MINUTES?'], .05, y=178, sizes=[42, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.1, 270, 520)),
    (2.0, five, (1, 270, 480)),
    (4.4, lapse, (1, 270, 480)),
    (6.76, wake, (1.3, 180, 560)),
    (8.3, confused, (1, 270, 480)),
    (9.84, missed, (1, 270, 480)),
    (11.49, dinner, (1, 270, 480)),
    (12.96, whatday, (1, 270, 480)),
    (14.96, three, (1, 270, 480)),
    (16.24, school, (1, 270, 480)),
    (18.0, awake, (1, 270, 480)),
    (19.3, awake, (1.35, 270, 500)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, .9, 1.9, 2.9, 4.0, 5.0, 5.8, 6.4, 7.3, 8.0, 8.9, 9.6, 10.4, 11.4, 12.3, 13.2, 14.0, 14.9, 15.8, 16.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=16.24, test='test' in sys.argv, sheet_times=times, hud=hud)
