"""Ep20: What if you hit snooze on a 7 AM alarm?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Hit Snooze on Your Alarm'

def secs(n):
    if n < 2.88: return 6 * 3600 + 59 * 60 + 50 + int(n * 3.5)
    if n < 4.72: return 7 * 3600 + int((n - 2.88) * 8)
    if n < 6.64: return 7 * 3600 + 9 * 60 + int((n - 4.72) * 8)
    if n < 15.28: return 7 * 3600 + 18 * 60 + int((n - 6.64) * 40)
    return 11 * 3600 + 42 * 60 + int((n - 15.28) * 2)
def tstr(n):
    s = secs(n); return f'{s // 3600}:{s // 60 % 60:02d}'
def ringing(n): return 0 <= n < 3.8 or 4.72 <= n < 5.75 or 6.64 <= n < 8.3

def bed(n, m='sleep', eyes_y=600, gaze=(0, 0)):
    rect(-200, 640, 740, 1160, '#5b7bd6', 30)
    rect(40, 560, 220, 640, paper, 30)
    head(150, eyes_y, .8, n, m, gaze)
    rect(200, 600, 740, 760, '#5b7bd6', 30)
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)

def alarm(x, y, s, n, txt_=None):
    r = ringing(n)
    sh = 8 * sin(n * 60) if r else 0
    tr(x + sh, y, s)
    for d in (-1, 1): oval(d * 55, -70, 28, 24, gold, ink, 5)
    line([(-50, 70), (-70, 100)], ink, 8); line([(50, 70), (70, 100)], ink, 8)
    oval(0, 0, 90, 90, red, ink, 6); oval(0, 0, 70, 70, paper, ink, 4)
    tr()
    txt(x + sh, y, txt_ or tstr(n), int(40 * s), ink, 'impact')
    if r:
        for d in (-1, 1):
            for i in range(3): curve((x + d * (110 + i * 22) * s, y - 40 * s), (x + d * (125 + i * 22) * s, y), (x + d * (110 + i * 22) * s, y + 40 * s), ink, 5)

def hook(n):
    bedroom(n, night=False)
    bed(n, 'sleep')
    alarm(390, 470, 1.0, n)
    label(390, 660, 'RING RING', 54, red)

def snooze(n, t_slam):
    bedroom(n)
    alarm(270, 450, 2.0, n)
    u = clamp((n - (t_slam - .35)) / .35)
    if u > 0:
        oval(270, lerp(80, 250, u), 60, 50, ROLES[0][0], ink, 5)
        line([(270, -100), (270, lerp(30, 200, u))], '#9fb7ff', 70)
    if n > t_slam: label(270, 760, 'SNOOZE', 90, gold)

def snooze1(n): snooze(n, 3.8)
def snooze2(n): snooze(n, 5.75)

def third(n):
    bedroom(n)
    alarm(270, 450, 2.2, n)
    label(270, 760, '7:18 ...', 80, red)

def off(n):
    bedroom(n)
    bed(n, 'squint')
    alarm(390, 470, 1.0, n, None)
    u = clamp((n - 8.0) / .4)
    oval(lerp(250, 360, u), lerp(560, 420, u), 34, 30, ROLES[0][0], ink, 5)
    if n > 8.4: label(270, 300, 'OFF.', 90, red)

def five_more(n):
    bedroom(n)
    bed(n, 'sleep', 580)
    bubble(270, 380, 'Just 5 more minutes...', pop((n - 9.36) / .25), True, 28, 190)
    k = (n * 1.5) % 1
    txt(260 + 20 * k, 500 - 50 * k, 'z', 40 + 14 * k, paper, 'impact', ink, 3)

def wake(n):
    bedroom(n)
    for i in range(6):
        a = i * pi / 3 + n
        line([(135 + 40 * cos(a), 215 + 40 * sin(a)), (135 + 70 * cos(a), 215 + 70 * sin(a))], gold, 8)
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)
    actor(270, 470, 1.0, n, 'smile' if n < 11.4 else 'grin', [(-150, -80 - 20 * sin(n * 4)), (150, -80 - 20 * sin(n * 4))], pj=True)
    rect(-200, 760, 740, 1160, '#5b7bd6', 30)

def amazing(n):
    bedroom(n)
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)
    actor(270, 470, 1.05, n, 'grin', [(-150, -60), (150, -60)], pj=True)
    for i in range(6): star(60 + i * 85, 280 + 25 * sin(n * 8 + i), 16)
    label(270, 200, 'FEELING AMAZING', 60, gold)

def rested(n):
    bedroom(n)
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)
    actor(270, 480, .95, n, 'smile', [(-130, 60), (130, 60)], pj=True, tilt=8 * sin(n * 3))
    rect(150, 230, 390, 290, paper, 14); rect(160, 240, 380, 280, grass, 10, None)
    txt(270, 260, '100%', 34, ink, 'impact')
    label(270, 170, 'FULLY RESTED', 64, gold)

def reveal(n):
    bedroom(n)
    k = pop((n - 15.28) / .3)
    alarm(270, 450, 2.2 * max(.3, k), n, '11:42')
    if k > .5: label(270, 760, '11:42 AM', 90, red)

def shock(n):
    bedroom(n)
    head(270, 480, 1.5, n, 'shock', gaze=(0, 0))
    label(270, 200, 'SCHOOL STARTED AT 8', 50, red)

def hud(n):
    hudbadge(105, 62, 'TIME', tstr(n), 1, red if n > 15.28 else '#6c5ce7', 80)
    if n < 2.85:
        title(n, ['WHAT IF YOU', 'HIT SNOOZE?'], .05, y=178, sizes=[46, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.4, 280, 540)),
    (1.45, hook, (1.0, 270, 480)),
    (2.85, snooze1, (1, 270, 480)),
    (4.7, snooze2, (1.05, 270, 460)),
    (6.6, third, (1, 270, 480)),
    (8.0, off, (1, 270, 480)),
    (9.3, five_more, (1.05, 230, 520)),
    (10.9, wake, (1, 270, 480)),
    (12.3, amazing, (1, 270, 480)),
    (13.7, rested, (1, 270, 480)),
    (15.25, reveal, (1, 270, 480)),
    (16.45, shock, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.28, test='test' in sys.argv, sheet_times=times, hud=hud)
