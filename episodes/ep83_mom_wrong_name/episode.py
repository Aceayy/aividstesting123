"""Ep83: What if your mom called you by every name but yours?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Mom Called You by Every Name but Yours'
RIGHT = 12.3

def volume(n):
    return min(99, 20 + int(n * 5))

def wrong(n):
    return sum(n > t for t in (3.9, 5.4, 6.8, 8.4))

def home():
    rect(-200, -200, 740, 1160, '#ffe3c2', 0, None)
    rect(-200, 700, 740, 1160, '#c98a5a', 0)
    rect(360, 160, 500, 330, '#8fd3ff', 10)
    line([(430, 160), (430, 330)], ink, 5)

def mom(x, y, s, n, name, t0, m='angry'):
    actor(x, y, s, n, m, [(-130, 230), (150, 60)], role=5, talk=n > t0 and m != 'worry', gaze=(16, 0))
    k = pop((n - t0) / .25)
    if k > 0 and name: bubble(x + 40, y - 190 * s - 60, name, k, False, 40, 170)

def dog(x, y, s, n):
    tr(x, y, s)
    oval(0, 0, 110, 70, '#c98a5a')
    for d in (-1, 1):
        rect(d * 60 - 14, 40, d * 60 + 14, 110, '#c98a5a', 8)
    curve((100, -20), (150, -90 + 20 * sin(n * 20)), (170, -60), ink, 14)
    oval(-110, -60, 70, 60, '#c98a5a')
    oval(-150, -70, 22, 40, '#7a4a2a')
    oval(-70, -80, 22, 40, '#7a4a2a')
    dot(-125, -65, 9, ink); dot(-95, -65, 9, ink)
    oval(-110, -35, 18, 12, ink)
    tr()

def hook(n):
    home()
    names = ['LEO!', 'MAYA!', 'REX!', 'JAY!']
    mom(160, 480, .75, n, None, -1)
    bubble(300, 330, names[int(n * 3) % 4], 1, False, 44, 130)
    actor(420, 520, .6, n, 'flat', [(-120, 250), (120, 250)], gaze=(-16, 0))

def waiting(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    head(270, 540, 1.35, n, 'flat', gaze=(-16, 0))

def who(n, name, t0, lab, fn):
    home()
    mom(150, 420, .7, n, name, t0)
    fn(n)
    k = pop((n - t0 - .2) / .25)
    if k > 0: label(270, 870, lab, 68 * k + 1, red)

def bro(n): who(n, 'LEO!', 3.85, "BROTHER'S NAME", lambda n: actor(410, 520, .55, n, 'shock', [(-110, 240), (110, 240)], role=4, gaze=(-16, 0)))
def sis(n): who(n, 'MAYA!', 5.35, "SISTER'S NAME", lambda n: actor(410, 470, .6, n, 'shock', [(-110, 240), (110, 240)], role=1, gaze=(-16, 0)))
def dogshot(n): who(n, 'REX!', 6.75, "THE DOG'S NAME", lambda n: dog(400, 640, .9, n))

def cousin(n):
    rect(-200, -200, 740, 1160, '#8fd3ff', 0, None)
    poly([(60, 300), (480, 260), (500, 620), (90, 660)], grass)
    for i in range(10):
        u = (n * 1.5 + i * .1) % 1
        dot(140 + 280 * (i / 10), 560 - 220 * (i / 10) - 30 * sin(pi * i / 10), 7, red)
    dot(140, 560, 20, red)
    dot(420, 340, 20, red)
    head(420, 230, .5, n, 'shock', role=2, gaze=(0, 0))
    k = pop((n - 8.45) / .25)
    if k > 0: bubble(170, 470, 'JAY!', k, False, 40, 120)
    k = pop((n - 9.0) / .25)
    if k > 0: label(270, 860, '900 MILES AWAY', 74 * k + 1, red)

def cousin2(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    head(270, 470, 1.3, n, 'shock', role=2, gaze=(0, 0))
    label(270, 860, 'COUSIN JAY', 90, red)

def stand(n):
    home()
    actor(270, 400, .8, n, 'flat', [(-130, 250), (130, 250)], gaze=(0, 0))
    for i in range(3): dot(230 + i * 40, 180, 10 + 3 * sin(n * 8 + i), ink)
    k = pop((n - 10.85) / .25)
    if k > 0: label(270, 870, 'JUST STANDING', 78 * k + 1, '#4f8cff')

def right(n):
    home()
    mom(150, 420, .7, n, 'MAX!', RIGHT, 'smile')
    actor(410, 470, .6, n, 'grin', [(-110, 240), (150, 40)], gaze=(-16, 0))
    k = pop((n - RIGHT - .3) / .25)
    if k > 0:
        burst(410, 460, (n - RIGHT) * 2, gold)
        label(270, 840, 'FINALLY!', 104 * k + 1, sea)

def forgot(n):
    home()
    mom(160, 420, .75, n, 'UMM...', 14.1, 'worry')
    actor(420, 470, .6, n, 'flat', [(-120, 250), (120, 250)], gaze=(-16, 0))
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 870, 'SHE FORGOT', 94 * k + 1, red)

def momface(n):
    rect(-200, -200, 740, 1160, '#ffb6c6', 0, None)
    head(270, 480, 1.3, n, 'worry', role=5, gaze=(0, -10))
    label(270, 860, 'NEVER MIND', 94, red)

def hud(n):
    hudbadge(115, 62, 'MOM VOLUME', f'{volume(n)}', 1, red, 90)
    hudbadge(425, 62, 'WRONG NAMES', f'{wrong(n)}', 1, gold, 90)
    if n < 3.6:
        title(n, ['WHAT IF YOUR MOM CALLED', 'EVERY NAME BUT YOURS?'], .05, y=178, sizes=[34, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.2, 220, 500)),
    (2.55, waiting, (1, 270, 480)),
    (3.6, bro, (1, 270, 480)),
    (5.2, sis, (1, 270, 480)),
    (6.6, dogshot, (1, 270, 480)),
    (8.1, cousin, (1, 270, 480)),
    (9.5, cousin2, (1, 270, 480)),
    (10.7, stand, (1, 270, 480)),
    (12.1, right, (1, 270, 480)),
    (13.2, right, (1.15, 320, 520)),
    (14.0, forgot, (1, 270, 480)),
    (15.2, momface, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.5, 3.2, 3.8, 4.4, 5.0, 5.7, 6.4, 7.0, 7.6, 8.3, 9.0, 9.7, 10.4, 11.1, 11.8, 12.6, 13.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=RIGHT, test='test' in sys.argv, sheet_times=times, hud=hud)
