"""Ep8: What if you said "just one more episode" at 10 PM?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Said Just One More Episode'

def episode_no(n):
    return 1 if n < 4.0 else 2 if n < 6.5 else 3 if n < 8.0 else 4 + int((n - 8.0) * 1.3) if n < 11.28 else 9 + int((n - 11.28) * .6)

def clock(n):
    m = 22 * 60 + n * 30 if n < 11.28 else 22 * 60 + 11.28 * 30 + (n - 11.28) * 40
    m = min(m, 30 * 60 + 40)
    h = int(m // 60) % 24
    return f'{(h - 1) % 12 + 1}:{int(m % 60):02d} {"AM" if h < 12 else "PM"}'

def living(n, morning=0):
    wall = mixc('#3b3570', '#ffd7a0', morning)
    rect(-200, -200, 740, 1160, wall, 0, None)
    rect(-200, 820, 740, 1160, mixc('#5a3d50', '#c9805a', morning), 0, None)

def tv(x, y, s, screen, worried=0, n=0):
    tr(x, y, s)
    rect(-200, -130, 200, 130, ink, 18)
    rect(-186, -116, 186, 116, '#5ec8ff', 10, None)
    tr()
    screen(x, y, s)
    if worried:
        tr(x, y, s)
        for d in (-1, 1):
            oval(d * 70, -20, 34, 38, 'white', ink, 5); dot(d * 70, -10, 14, ink)
            line([(d * 100, -62), (d * 40, -88)], ink, 7)
        curve((-50, 70), (0, 40), (50, 70), ink, 7)
        yy = -60 + 50 * ((n * 1.4) % 1)
        poly([(150, yy - 17), (139, yy + 7), (160, yy + 7)], '#70e7ff', ink, 3); oval(150, yy + 6, 12, 12, '#70e7ff', ink, 3)
        tr()
    tr(x, y, s); rect(-20, 130, 20, 170, ink, 4, None); rect(-90, 165, 90, 180, ink, 6, None); tr()

def show(x, y, s, t=0):
    tr(x, y, s)
    rect(-186, -116, 186, 116, '#7ec8ff', 10, None)
    rect(-186, 40, 186, 116, grass, 0, None)
    bx = 60 * sin(t * 4)
    oval(-60 + bx, 0, 30, 40, red); oval(60 - bx, 0, 30, 40, gold)
    tr()

def couch_max(n, m='smile', hands=None, glow=True, x=270, y=520, s=1.0, gaze=(0, -6)):
    rect(-200, 600, 740, 900, '#e0625e', 30)
    actor(x, y, s, n, m, hands or [(-120, 200), (130, 140)], gaze=gaze)
    rect(-200, 760, 740, 900, '#c94f4b', 30)

def hook(n):
    living(n)
    couch_max(n, 'grin', [(-120, 200), (150, -60 + 15 * sin(8 * n))], y=540)
    tr(270 + 150, 540 - 60 - 40, 1); rect(-20, -40, 20, 40, paper, 8); txt(0, 0, '1', 40, ink, 'impact'); tr()

def wide(n):
    living(n)
    tv(270, 260, .9, lambda x, y, s: show(x, y, s, n))
    couch_max(n, 'smile', y=600, s=.8)
    tr(420, 720, 1); oval(0, 0, 60, 24, '#f0d080', ink, 4); tr()

def countdown(n):
    living(n)
    tv(270, 420, 1.3, lambda x, y, s: None)
    c = 5 - int((n - 4.0) * 2.4)
    tr(270, 420, 1.3)
    txt(0, -60, 'NEXT EPISODE IN', 30, ink, 'impact')
    oval(0, 30, 55, 55, paper, ink, 6); txt(0, 30, str(max(0, c)), 60, red, 'impact')
    tr()
    if c <= 0: label(270, 720, 'AUTOPLAY!', 60, gold)

def too_late(n):
    living(n)
    tv(270, 230, .75, lambda x, y, s: show(x, y, s, n))
    u = ease((n - 6.2) / 1.0)
    couch_max(n, 'flat', [(-120, 200), (150 + 60 * u, 120 - 40 * u)], y=600, s=.85, gaze=(14, 0))
    tr(470, 700, 1); rect(-20, -45, 20, 45, '#55506e', 8); dot(0, -25, 8, red); tr()
    box(270, 470, ["I didn't even", 'decide...'], pop((n - 6.6) / .3), paper, 28)

def cliff(n):
    rect(-200, -200, 740, 1160, '#2b2856', 0, None)
    tv(270, 420, 1.3, lambda x, y, s: None)
    tr(270, 420, 1.3)
    poly([(-186, -40), (40, -40), (40, 116), (-186, 116)], '#a86b3a', None)
    line([(40, -40), (40, 116)], ink, 5)
    hx = 50 + 4 * sin(n * 9)
    dot(hx, -30, 9, ROLES[2][0]); line([(hx, -30), (hx + 6, 20)], ink, 6); oval(hx + 8, 40, 12, 18, gold, ink, 3)
    tr()
    label(270, 720, 'TO BE CONTINUED...', 48, gold)

def lean(n):
    living(n)
    couch_max(n, 'shock', [(-150, -40 + 20 * sin(10 * n)), (150, -40 + 20 * sin(10 * n + 1))], y=520, s=1.1, gaze=(0, -10))
    label(270, 200, 'ONE MORE!', 72, gold)

def birds(n):
    living(n, morning=1)
    rect(100, 120, 440, 420, '#af633c', 12); rect(116, 136, 424, 404, '#ffcf8a', 6)
    dot(270, 400, 70, '#ffb347')
    for i in range(4):
        x = 140 + i * 80 + 20 * sin(n * 3 + i); y = 220 + 30 * sin(n * 5 + i * 2)
        curve((x - 20, y), (x - 10, y - 14 * sin(n * 20 + i)), (x, y), ink, 5); curve((x, y), (x + 10, y - 14 * sin(n * 20 + i)), (x + 20, y), ink, 5)
        txt(x + 30, y - 30 - 20 * ((n * 2 + i / 4) % 1), '♪', 30, ink, 'arialbd')
    head(270, 690, .8, n, 'squint', gaze=(0, -10))
    for d in (-1, 1): curve((270 + d * 36 - 20, 702), (270 + d * 36, 716), (270 + d * 36 + 20, 702), '#6c5fa8', 6)

def sandpaper(n):
    rect(-200, -200, 740, 1160, '#d9b98a', 0, None)
    for i in range(200): dot((i * 97) % 560, (i * 53) % 980, 3, '#b8955f')
    head(270, 480, 1.9, n, 'flat', gaze=(int(4 * sin(n * 40)), 0))
    for d in (-1, 1):
        for k in range(4): line([(270 + d * 85 + k * 6, 480 - 10 + k * 8), (270 + d * 60 + k * 6, 480 + k * 8)], red, 3)
        curve((270 + d * 85 - 40, 540), (270 + d * 85, 565), (270 + d * 85 + 40, 540), '#6c5fa8', 8)
    label(270, 170, 'SANDPAPER EYES', 54, paper)

def still(n):
    living(n, morning=.6)
    tv(270, 420, 1.3, lambda x, y, s: None)
    tr(270, 420, 1.3)
    txt(0, -55, 'Are you still', 32, ink, 'arialbd')
    txt(0, -18, 'watching?', 32, ink, 'arialbd')
    rect(-150, 30, -10, 80, paper, 12, ink, 4); txt(-80, 55, 'Yes', 24, ink, 'arialbd')
    rect(10, 30, 150, 80, gold, 12, ink, 4); txt(80, 55, 'Go to bed', 20, ink, 'arialbd')
    tr()
    head(110, 790, .6, n, 'squint', gaze=(12, -10))

def worried_tv(n):
    living(n, morning=.7)
    tv(270, 420, 1.3, lambda x, y, s: None, worried=1, n=n)
    label(270, 700, 'THE TV IS WORRIED', 46, paper)

def standoff(n):
    living(n, morning=.8)
    tv(390, 300, .7, lambda x, y, s: None, worried=1, n=n)
    couch_max(n, 'squint', [(-120, 200), (120, 200)], y=600, x=170, s=.8, glow=False, gaze=(14, -10))

def hud(n):
    hudbadge(105, 62, 'EPISODE', str(episode_no(n)), 1, red if episode_no(n) > 4 else deep, 88)
    tr(270, 62, 1); rect(-62, -26, 62, 26, ink, 12); txt(0, 0, clock(n), 24, gold, 'impact'); tr()
    if n < 2.3:
        title(n, ['WHAT IF YOU SAID', '"JUST ONE MORE EPISODE"?'], .05, y=178, sizes=[46, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.15, 270, 540)),
    (2.3, wide, (1, 270, 480)),
    (4.0, countdown, (1, 270, 480)),
    (6.16, too_late, (1, 270, 480)),
    (7.95, cliff, (1, 270, 480)),
    (9.6, lean, (1, 270, 480)),
    (11.28, birds, (1, 270, 480)),
    (12.94, sandpaper, (1, 270, 480)),
    (15.01, still, (1, 270, 480)),
    (16.3, still, (1.35, 270, 430)),
    (17.6, worried_tv, (1, 270, 480)),
    (19.1, standoff, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.2, 2.0, 3.0, 4.0, 5.0, 5.8, 6.6, 7.4, 8.3, 9.2, 10.0, 10.8, 11.6, 12.6, 13.6, 14.6, 15.6, 16.6, 17.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.01, test='test' in sys.argv, sheet_times=times, hud=hud)
