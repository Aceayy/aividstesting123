"""Ep36: What if you tried to take a picture of the moon?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Tried to Take a Picture of the Moon'
CLICK = 7.7

def zoom(n): return min(30, 1 + int(n * 4)) if n < CLICK else 30

def moon(x, y, r, n=0):
    for i in range(3): oval(x, y, r + 30 - i * 10 + 4 * sin(n * 2), r + 30 - i * 10 + 4 * sin(n * 2), ['#2a3470', '#3a4490', '#5a64b0'][i], None)
    oval(x, y, r, r, '#fff6d0', ink, 6)
    for a, b, c in [(-.4, -.3, .18), (.3, .1, .14), (-.1, .45, .1), (.45, -.4, .08)]: oval(x + a * r, y + b * r, c * r, c * r, '#e6dcb0', None)

def sky(n):
    rect(-200, -200, 740, 1160, '#151c44', 0, None)
    for i in range(14): dot((i * 97) % 540, (i * 151) % 900 + 40, 3 + (i % 3), paper if (n * 3 + i) % 2 < 1.5 else '#8890c0')

def window_room(n):
    rect(-200, -200, 740, 1160, '#3a3560', 0, None)
    rect(60, 120, 480, 620, '#af633c', 14)
    rect(80, 140, 460, 600, '#151c44', 4)

def hook(n):
    window_room(n)
    moon(300, 340, 150, n)
    line([(270, 140), (270, 600)], '#af633c', 12); line([(80, 370), (460, 370)], '#af633c', 12)
    actor(200, 640, .75, n, 'shock', [(-60, 120), (150, -120)], gaze=(14, -14))
    phone(200 + 150 * .75, 640 - 140 * .75, .35)

def big_moon(n):
    sky(n)
    moon(270, 480, 230 + 10 * sin(n * 2), n)
    label(270, 830, 'THE MOON', 80, gold)

def huge(n):
    sky(n)
    moon(270, 300, 180, n)
    head(270, 640, 1.1, n, 'shock', gaze=(0, -14))
    label(270, 880, 'LOOKS HUGE', 70, paper)

def amazing(n):
    sky(n)
    moon(270, 440, 200, n)
    for i in range(8):
        a = i * pi / 4 + n
        star(270 + 280 * cos(a), 440 + 280 * sin(a), 18 + 6 * sin(n * 6 + i))
    k = pop((n - 4.1) / .25)
    if k > 0: label(270, 830, 'AMAZING', 90 * k + 1, gold)

def screen(n, scr, bg='#0a0a1a'):
    rect(-200, -200, 740, 1160, '#3a3a50', 0, None)
    rect(60, 70, 480, 940, ink, 40)
    rect(76, 100, 464, 910, bg, 26, None)
    scr()

def zoom_in(n):
    def s():
        r = 40 + 80 * clamp((n - 5.3) / .9)
        moon(270, 440, r, n)
        rect(110, 780, 430, 790, '#55506e', 4, None)
        dot(lerp(120, 420, clamp((n - 5.3) / .9)), 785, 16, gold)
        txt(270, 830, f'{zoom(n)}x', 40, gold, 'impact')
    screen(n, s)
    label(270, 160, 'ZOOM IN', 70, paper)

def breath(n):
    sky(n)
    c = mixc('#ffc49c', '#ff7a6a', clamp((n - 6.4) / 1))
    tr(270, 480, 1.4); oval(-78, 30, 30, 26, c, ink, 4); oval(78, 30, 30, 26, c, ink, 4); tr()
    head(270, 480, 1.4, n, 'squint', gaze=(0, 0))
    tr(270, 480, 1.4); oval(-80, 40, 34, 30, c, ink, 4); oval(80, 40, 34, 30, c, ink, 4); tr()
    label(270, 830, 'HOLD YOUR BREATH', 58, paper)

def click(n):
    sky(n)
    k = clamp((n - CLICK) / .4)
    rect(-200, -200, 740, 1160, mixc('#ffffff', '#151c44', k), 0, None)
    label(270, 480, 'CLICK!', 120 * pop((n - CLICK) / .2) + 1, gold)

def dot_photo(n):
    def s():
        dot(270, 440, 4, paper)
        if n > 8.9:
            oval(270, 440, 40, 40, None, red, 6)
    screen(n, s)
    label(270, 160, 'THE PHOTO', 64, paper)
    k = pop((n - 9.7) / .25)
    if k > 0: label(270, 830, 'A TINY DOT', 74 * k + 1, red)

def dot_face(n):
    sky(n)
    head(270, 480, 1.4, n, 'flat', gaze=(0, 14))
    label(270, 830, 'BETTER TRY AGAIN', 60, paper)

def flash(n):
    k = clamp((n - 11.7) / .5)
    def s():
        moon(270, 440, 40, n)
        tr(390, 160, 1); poly([(-10, -26), (10, -26), (0, -4), (14, -4), (-12, 28), (-4, 2), (-16, 2)], gold); tr()
    screen(n, s)
    if n > 11.7: rect(-200, -200, 740, 1160, mixc('#ffffff', '#ffffff', 0), 0, None) if k < .3 else None
    label(270, 160, 'FLASH ON', 70, gold)

def reflection(n):
    def s():
        rect(76, 100, 464, 910, '#20284a', 26, None)
        head(270, 480, 1.1, n, 'flat', gaze=(0, 0))
        for i in range(3): line([(110 + i * 40, 200), (200 + i * 40, 120)], '#ffffff55' if False else '#9aa4d0', 8)
        line([(130, 100), (130, 910)], '#af633c', 14); line([(76, 760), (464, 760)], '#af633c', 14)
    screen(n, s, '#20284a')
    k = pop((n - 14.2) / .25)
    if k > 0: label(270, 830, 'IT\'S YOU', 90 * k + 1, red)

def stare(n):
    window_room(n)
    moon(300, 340, 150, n)
    line([(270, 140), (270, 600)], '#af633c', 12); line([(80, 370), (460, 370)], '#af633c', 12)
    actor(270, 640, .8, n, 'flat', [(-110, 220), (110, 220)], gaze=(0, 0))
    phone(270 + 110 * .8, 640 + 220 * .8 - 40, .3)
    label(270, 90, 'NICE PIC', 60, paper)

def hud(n):
    hudbadge(105, 62, 'ZOOM', f'{zoom(n)}x', 1, red if zoom(n) > 20 else '#e08a2e', 80)
    if n < 2.6:
        title(n, ['WHAT IF YOU TOOK A', 'PICTURE OF THE MOON?'], .05, y=178, sizes=[42, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.4, big_moon, (1, 270, 480)),
    (2.7, huge, (1, 270, 480)),
    (3.8, amazing, (1, 270, 480)),
    (5.2, zoom_in, (1, 270, 480)),
    (6.3, breath, (1, 270, 480)),
    (7.6, click, (1, 270, 480)),
    (8.3, dot_photo, (1, 270, 480)),
    (9.9, dot_face, (1, 270, 480)),
    (10.8, flash, (1, 270, 480)),
    (12.6, reflection, (1, 270, 480)),
    (14.6, stare, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.6, 2.4, 3.2, 3.8, 4.6, 5.2, 5.6, 6.4, 7.0, 7.6, 8.2, 8.8, 9.6, 10.4, 11.2, 12.0, 12.8, 13.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=14.2, test='test' in sys.argv, sheet_times=times, hud=hud)
