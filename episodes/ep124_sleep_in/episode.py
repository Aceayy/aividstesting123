"""Ep124: What if you tried to sleep in on a Saturday?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Sleep In on a Saturday'
NOON = 16.2
BLANK = '#7f6ad0'

def clock_min(n): return min(720, int(420 + n * 18.6))

def clockstr(n):
    m = clock_min(n)
    h = m // 60
    return '%d:%02d' % (h if h <= 12 else h - 12, m % 60)

def noise(n):
    if n < 1.4: return int(80 + 10 * sin(n * 13))
    if n < 6.3: return 10
    if n < 12.0: return min(105, int(60 + (n - 6.3) * 7 + 5 * sin(n * 13)))
    if n < 14.1: return 40
    return 5

def bed(n, m='sleep', pillow=False, x=270, y=560):
    rect(-20, y - 20, 560, y + 300, '#c98a5a', 20)
    rect(40, y - 90, 300, y + 10, paper, 30)
    head(170, y - 55, .75, n, m)
    if pillow: rect(60, y - 200, 290, y - 110, paper, 30)
    rect(-20, y + 30, 560, y + 260, BLANK, 30)
    for i in range(3): line([(60 + 160 * i, y + 60), (60 + 160 * i, y + 240)], '#6a55b8', 6)

def zzz(n, x=300, y=400):
    for i in range(3): txt(x + 30 * i, y - 30 * i - 10 * sin(n * 3 + i), 'Z', 40 + 10 * i, '#6a5fbf', 'impact')

def room(n):
    bedroom(n)

def mower(x, y, s, n):
    j = 3 * sin(n * 50)
    tr(x + j, y, s)
    rect(-90, -40, 90, 40, red, 12)
    oval(-60, 50, 26, 26, ink); oval(60, 50, 26, 26, ink)
    line([(80, -30), (160, -140)], ink, 8)
    tr()

def dog(x, y, s, n, bark=True):
    tr(x, y, s)
    oval(0, 0, 90, 55, '#c98a5a')
    for d in (-1, 1): rect(d * 50 - 14, 30, d * 50 + 14, 90, '#c98a5a', 8)
    oval(-100, -50, 55, 48, '#c98a5a')
    oval(-130, -80, 20, 34, '#8a5a3a', None)
    dot(-110, -60, 7, ink); dot(-150, -40, 9, ink)
    if bark: oval(-125, -20, 18, 12 + 6 * abs(sin(n * 14)), ink)
    tr()

def tv(x, y, s, n):
    rect(x - 150 * s, y - 100 * s, x + 150 * s, y + 100 * s, ink, 14)
    rect(x - 130 * s, y - 80 * s, x + 130 * s, y + 80 * s, mixc('#8fd3ff', '#ff8fb1', .5 + .5 * sin(n * 9)), 6, None)
    star(x, y, 40 * s, gold)

def hook(n):
    room(n)
    bed(n, 'angry', True)
    for i, (fn, c) in enumerate([('MOWER', red), ('WOOF', '#c98a5a'), ('TV', sky)]):
        a = n * 2 + i * 2.09
        label(270 + 170 * cos(a), 330 + 90 * sin(a), fn, 44, c)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 920, 'SO LOUD', 110 * k + 1, red)

def sleeping(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    rect(-200, 560, 740, 1160, BLANK, 30)
    head(270, 480, 1.5, n, 'sleep')
    zzz(n, 400, 300)

def saturday(n):
    room(n)
    calendar(270, 470, 1.5, 'SAT', 'NO SCHOOL')
    k = pop((n - 3.35) / .25)
    if k > 0: label(270, 880, 'NO SCHOOL', 110 * k + 1, grass)

def noalarm(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    clockface(270, 470, 2.0, 7, 0, n)
    k = pop((n - 4.05) / .2)
    if k > 0:
        line([(110, 310), (430, 630)], red, 22 * k)
        label(270, 880, 'NO ALARM', 120 * k + 1, red)

def blanket(n):
    room(n)
    u = ease((n - 4.9) / .8)
    rect(-20, 540, 560, 860, '#c98a5a', 20)
    rect(40, 500, 300, 600, paper, 30)
    head(170, 550, .75, n, 'sleep')
    rect(-20, 830 - 240 * u, 560, 840, BLANK, 30)
    k = pop((n - 5.3) / .25)
    if k > 0: label(270, 220, 'SO COZY', 110 * k + 1, lilac)

def mowershot(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    rect(-200, 560, 740, 1160, grass, 0, None)
    x = 60 + 300 * clamp((n - 6.3) / 1.4)
    mower(x, 640, 1.3, n)
    for i in range(6):
        u = (n * 3 + i * .16) % 1
        line([(x - 120 - 80 * u, 680 - 40 * u), (x - 130 - 80 * u, 650 - 40 * u)], '#4a9a3a', 6)
    k = pop((n - 6.4) / .2)
    if k > 0: label(270, 300, 'VROOOM', 120 * k + 1, red)

def dogshot(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    rect(-200, 640, 740, 1160, grass, 0, None)
    dog(300, 560, 1.6, n)
    k = pop((n - 7.95) / .2)
    if k > 0: label(270, 260, 'WOOF WOOF', 110 * k + 1, '#8a5a3a')

def brother(n):
    room(n)
    tv(380, 440, 1.0, n)
    actor(140, 520, .6, n, 'grin', [(-120, 230), (150, 40)], role=4, gaze=(16, 0))
    k = pop((n - 9.6) / .25)
    if k > 0: label(270, 880, 'CARTOONS', 120 * k + 1, sky)

def loud(n):
    rect(-200, -200, 740, 1160, '#ff8fb1', 0, None)
    for i in range(4):
        r = 80 + i * 70 + (n * 200) % 70
        oval(270, 480, r, r, None, ink, 8)
    tv(270, 480, .8, n)
    k = pop((n - 11.52) / .2)
    if k > 0: label(270, 880, 'LOUD', 160 * k + 1, red)

def pillowshot(n):
    room(n)
    u = ease((n - 12.1) / .5)
    rect(-20, 540, 560, 860, '#c98a5a', 20)
    rect(40, 500, 300, 600, paper, 30)
    head(170, 530, .75, n, 'angry')
    rect(60, 300 + 60 * u, 290, 400 + 60 * u, paper, 30)
    rect(-20, 590, 560, 840, BLANK, 30)
    k = pop((n - 12.4) / .25)
    if k > 0: label(270, 220, 'PILLOW', 130 * k + 1, lilac)

def quiet(n):
    room(n)
    bed(n, 'sleep', True)
    k = pop((n - 14.1) / .25)
    if k > 0: label(270, 220, 'FINALLY', 130 * k + 1, grass)

def asleep(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    rect(-200, 560, 740, 1160, BLANK, 30)
    head(270, 480, 1.5, n, 'sleep')
    zzz(n, 400, 300)
    k = pop((n - 15.1) / .25)
    if k > 0: label(270, 870, 'ASLEEP', 130 * k + 1, lilac)

def momwake(n):
    room(n)
    bed(n, 'shock')
    actor(440, 400, .7, n, 'grin', [(-140, -60), (140, 220)], role=5, talk=True, gaze=(-16, 0))
    k = pop((n - 16.2) / .25)
    if k > 0: bubble(270, 220, "WAKE UP, IT'S NOON", k, False, 32, 240)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe3a8', 0, None)
    clockface(270, 400, 1.3, 12, 0, n)
    head(270, 720, .8, n, 'flat')
    label(270, 900, 'NOON', 120, red)

def hud(n):
    hudbadge(115, 62, 'CLOCK', clockstr(n), 1, sea, 90)
    hudbadge(425, 62, 'NOISE', '%d DB' % noise(n), 1, red, 90)
    if n < 2.85:
        title(n, ['WHAT IF YOU TRIED TO', 'SLEEP IN ON A SATURDAY?'], .05, y=178, sizes=[36, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, sleeping, (1, 270, 480)),
    (2.8, saturday, (1, 270, 480)),
    (3.9, noalarm, (1, 270, 480)),
    (4.7, blanket, (1, 270, 480)),
    (6.2, mowershot, (1, 270, 480)),
    (7.8, dogshot, (1, 270, 480)),
    (9.3, brother, (1, 270, 480)),
    (11.4, loud, (1, 270, 480)),
    (11.9, pillowshot, (1, 270, 480)),
    (14.0, quiet, (1, 270, 480)),
    (15.0, asleep, (1, 270, 480)),
    (16.0, momwake, (1, 270, 480)),
    (18.3, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.5, 4.2, 5.2, 6.0, 7.0, 7.8, 8.6, 9.4, 10.1, 10.7, 11.6, 12.4, 13.4, 14.2, 15.0, 15.8, 16.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=NOON, test='test' in sys.argv, sheet_times=times, hud=hud)
