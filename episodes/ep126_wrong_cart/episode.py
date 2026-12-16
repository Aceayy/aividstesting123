"""Ep126: What if you walked off with the wrong cart at the store?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Walked Off with the Wrong Cart at the Store'
NOTMOM = 15.7
ROLES.append(('#c98a5c', '#2b2b2b', '#4fb06a', '#2f5a3a'))
LADY = len(ROLES) - 1

def aisle(n):
    if n < 1.4: return 3 + int(n * 2)
    if n < 7.2: return 3
    return min(6, 3 + int((n - 7.2) * .45))

def words(n):
    if n < 9.3: return 0
    return min(999, int((n - 9.3) * 14))

def lady(x, y, s, n, m='smile', hands=None, g=(0, 0), talk=False):
    oval(x - 40 * s, y - 144 * s, 56 * s, 52 * s, ROLES[LADY][1])
    actor(x, y, s, n, m, hands, role=LADY, gaze=g, talk=talk)

def ladyhead(x, y, s, n, m='smile', g=(0, 0), talk=False):
    oval(x - 40 * s, y - 144 * s, 56 * s, 52 * s, ROLES[LADY][1])
    head(x, y, s, n, m, gaze=g, role=LADY, talk=talk)

def mom(x, y, s, n, m='grin', hands=None, g=(0, 0)):
    actor(x, y, s, n, m, hands, role=5, gaze=g)

def cart(x, y, s, stuff=True):
    tr(x, y, s)
    if stuff:
        rect(-110, -80, -30, 10, red, 6); rect(-20, -100, 50, 10, gold, 6); oval(90, -20, 40, 40, grass)
    poly([(-140, -40), (150, -40), (120, 110), (-110, 110)], None if False else '#cfd6e4')
    for i in range(5): line([(-120 + 60 * i, -40), (-100 + 55 * i, 110)], '#8a93a8', 4)
    line([(150, -40), (190, -110)], ink, 8)
    for d in (-1, 1): oval(d * 90, 150, 20, 20, ink)
    tr()

def store(n, num=None):
    rect(-200, -200, 740, 1160, '#f4f7ff', 0, None)
    rect(-200, 760, 740, 1160, '#e0e4ee', 0, None)
    for side, c in ((-1, '#ffd36a'), (1, '#9fd8ff')):
        x0 = -200 if side < 0 else 480
        rect(x0, 250, x0 + 260, 760, '#b9c2d6', 4)
        for r in range(4):
            for i in range(3):
                rect(x0 + 20 + 80 * i, 280 + r * 120, x0 + 80 + 80 * i, 370 + r * 120, [red, gold, grass, sky][(i + r) % 4], 4, ink, 3)
    num = aisle(n) if num is None else num
    if n > 3.45:
        rect(200, 110, 340, 190, sea, 8)
        txt(270, 150, 'AISLE %d' % num, 30, paper, 'impact')

def hook(n):
    store(n)
    cart(330, 650, .8)
    actor(150, 470, .75, n, 'grin', [(-130, 220), (160, 100)], gaze=(16, 0), talk=True, legs=10 * sin(n * 9))
    lady(430, 440, .7, n, 'worry', [(-140, 220), (140, 220)], (-16, 0))
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'WRONG CART', 95 * k + 1, red)

def ladyclose(n):
    store(n)
    ladyhead(270, 500, 1.4, n, 'smile')

def momcart(n):
    store(n)
    mom(150, 440, .75, n, 'smile', [(-130, 220), (160, 120)], (16, 0))
    cart(320, 660, .7)
    actor(440, 520, .55, n, 'grin', gaze=(-16, 0))

def cereal(n):
    rect(-200, -200, 740, 1160, '#b9c2d6', 0, None)
    for i in range(3):
        for r in range(2):
            rect(30 + 165 * i, 200 + 300 * r, 180 + 165 * i, 460 + 300 * r, [gold, red, sky, grass, pink, lilac][i + 3 * r], 10)
            star(105 + 165 * i, 300 + 300 * r, 30, paper)
    head(270, 560, 1.0, n, 'grin', gaze=(0, -16))
    k = pop((n - 4.2) / .25)
    if k > 0: label(270, 880, 'ONE SECOND', 110 * k + 1, gold)

def turn(n):
    store(n)
    actor(270, 440, .9, n, 'smile', [(-150, 220), (150, 220)], gaze=(16 * cos(n * 6), 0))
    k = pop((n - 6.3) / .25)
    if k > 0: label(270, 880, 'TURN AROUND', 100 * k + 1, sea)

def grab(n):
    store(n)
    x = 140 + 80 * clamp((n - 7.3) / 1.6)
    cart(x + 200, 650, .75)
    lady(x + 330, 430, .65, n, 'worry', [(-140, 220), (140, 220)], (-16, 0))
    actor(x, 470, .75, n, 'grin', [(-130, 220), (160, 100)], gaze=(16, 0), legs=12 * sin(n * 9))
    k = pop((n - 7.5) / .25)
    if k > 0: label(270, 900, 'LETS GO', 120 * k + 1, grass)

def talking(n):
    store(n)
    actor(150, 470, .8, n, 'grin', [(-130, 220), (160, 100)], gaze=(16, -10), talk=True)
    lady(400, 430, .8, n, 'worry', [(-140, 220), (140, 220)], (-16, 6))
    k = pop((n - 9.4) / .25)
    if k > 0: bubble(270, 220, 'AND THEN AT RECESS', k, True, 30, 230)

def candy(n):
    store(n)
    actor(150, 470, .8, n, 'grin', [(-130, 220), (160, 100)], gaze=(16, -10), talk=True)
    lady(400, 430, .8, n, 'squint', [(-140, 220), (140, 220)], (-16, 6))
    k = pop((n - 11.7) / .25)
    if k > 0: bubble(270, 220, 'CAN I GET CANDY', k, True, 32, 220)

def sure(n):
    store(n)
    lady(270, 440, .95, n, 'grin', [(-150, 220), (150, 220)], (-16, 6), True)
    k = pop((n - 13.0) / .25)
    if k > 0: bubble(270, 220, 'SURE, SWEETIE', k, False, 34, 220)

def weird(n):
    store(n)
    head(270, 480, 1.5, n, 'squint')
    k = pop((n - 14.0) / .25)
    if k > 0: label(270, 880, 'WEIRD', 140 * k + 1, lilac)

def lookup(n):
    rect(-200, -200, 740, 1160, '#f4f7ff', 0, None)
    ladyhead(270, 420, 1.6, n, 'smile', (0, 14))
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 880, 'LOOK UP', 120 * k + 1, sea)

def notmom(n):
    store(n)
    burst(270, 300, (n - NOTMOM) * 2, red)
    actor(150, 470, .8, n, 'shock', [(-150, -60), (150, -60)], gaze=(16, -10))
    lady(400, 430, .8, n, 'smile', [(-140, 220), (140, 220)], (-16, 6))
    k = pop((n - NOTMOM) / .2)
    if k > 0: label(270, 880, 'NOT YOUR MOM', 82 * k + 1, red)

def aisles(n):
    rect(-200, -200, 740, 1160, '#f4f7ff', 0, None)
    rect(-200, 700, 740, 1160, '#e0e4ee', 0, None)
    for i in range(3):
        x = 60 + 180 * i
        rect(x - 60, 300, x + 60, 700, '#b9c2d6', 4)
        rect(x - 50, 220, x + 50, 280, sea, 6)
        txt(x, 250, str(3 + i), 34, paper, 'impact')
    mom(60, 560 - 10 * abs(sin(n * 8)), .35, n, 'grin', [(-130, 220), (130, -120 + 40 * sin(n * 10))])
    actor(420, 520, .55, n, 'shock', gaze=(-16, 0))
    k = pop((n - 17.0) / .25)
    if k > 0: label(270, 880, 'THREE AISLES BACK', 62 * k + 1, sea)

def momwave(n):
    store(n, 3)
    a = 50 * sin(n * 10)
    mom(270, 440, .95, n, 'grin', [(-150, 220), (170 + a * .3, -120 + a)])
    k = pop((n - 18.2) / .25)
    if k > 0: label(270, 880, 'HI HONEY', 105 * k + 1, pink)

def endshot(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    head(270, 480, 1.5, n, 'flat')
    label(270, 870, 'KEPT THE CANDY', 78, gold)

def hud(n):
    hudbadge(115, 62, 'AISLE', str(aisle(n)), 1, sea, 90)
    hudbadge(425, 62, 'WORDS SAID', str(words(n)), 1, red, 90)
    if n < 3.4:
        title(n, ['WHAT IF YOU WALKED OFF', 'WITH THE WRONG CART', 'AT THE STORE?'], .05, y=178, sizes=[34, 36, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, ladyclose, (1, 270, 480)),
    (2.8, momcart, (1, 270, 480)),
    (3.8, cereal, (1, 270, 480)),
    (6.1, turn, (1, 270, 480)),
    (7.1, grab, (1, 270, 480)),
    (9.2, talking, (1, 270, 480)),
    (11.5, candy, (1, 270, 480)),
    (12.8, sure, (1, 270, 480)),
    (13.8, weird, (1, 270, 480)),
    (14.6, lookup, (1, 270, 480)),
    (15.6, notmom, (1, 270, 480)),
    (16.9, aisles, (1, 270, 480)),
    (18.1, momwave, (1, 270, 480)),
    (19.3, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.6, 4.6, 5.6, 6.6, 7.4, 8.4, 9.4, 10.4, 11.3, 11.9, 12.6, 13.4, 14.1, 15.0, 15.9, 16.8, 17.5]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=NOTMOM, test='test' in sys.argv, sheet_times=times, hud=hud)
