"""Ep108: What if your cat sat on your keyboard?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Cat Sat on Your Keyboard'
DEL = 9.1
SENT = 16.2
ORANGE = '#ff9a3c'

def words(n):
    if n < 4.2: return int(300 + n * 210)
    if n < DEL: return 1182
    return max(0, int(1182 - (n - DEL) * 330))

def chaos(n):
    if n < 5.4: return int(n * 2)
    return min(100, int(10 + (n - 5.4) * 9))

def cat(x, y, s, n, m='smile', lie=False, sneeze=0.0, flip=False):
    d = -1 if flip else 1
    tr(x, y, s)
    if lie:
        oval(0, 30, 130, 55, ORANGE)
        curve((120 * d, 30), (190 * d, -20 + 20 * sin(n * 4)), (170 * d, -80), ink, 22)
        curve((120 * d, 30), (190 * d, -20 + 20 * sin(n * 4)), (170 * d, -80), ORANGE, 14)
    else:
        oval(0, 40, 100, 70, ORANGE)
        for i in (-1, 1):
            k = sin(n * 10 + i) * 14
            rect(i * 55 - 18, 70 + k * (i > 0), i * 55 + 18, 130, ORANGE, 12)
        curve((90 * d, 20), (170 * d, -10 + 30 * sin(n * 5)), (150 * d, -90), ink, 22)
        curve((90 * d, 20), (170 * d, -10 + 30 * sin(n * 5)), (150 * d, -90), ORANGE, 14)
    hx = -110 * d
    for i in (-1, 1): poly([(hx + i * 70, -90), (hx + i * 30, -150), (hx + i * 10, -100)], ORANGE)
    oval(hx, -50, 85, 70, ORANGE)
    for i in (-1, 1): line([(hx + i * 30, -110), (hx + i * 40, -90)], '#d9732a', 8)
    if m == 'sleep':
        for i in (-1, 1): curve((hx + i * 30 - 14, -60), (hx + i * 30, -50), (hx + i * 30 + 14, -60), ink, 5)
    elif m == 'sneeze':
        for i in (-1, 1): line([(hx + i * 30 - 14, -66), (hx + i * 30 + 14, -56), (hx + i * 30 - 14, -46)], ink, 5)
    else:
        for i in (-1, 1):
            oval(hx + i * 30, -58, 14, 18, '#c8f27a')
            oval(hx + i * 30, -58, 4, 13, ink, None)
    poly([(hx - 10, -30), (hx + 10, -30), (hx, -20)], pink, ink, 3)
    if sneeze > 0:
        oval(hx, -2, 16 * sneeze, 12 * sneeze, ink)
    else:
        curve((hx - 16, -12), (hx - 8, -4), (hx, -14), ink, 4); curve((hx, -14), (hx + 8, -4), (hx + 16, -12), ink, 4)
    for i in (-1, 1):
        for j in (-1, 1): line([(hx + i * 40, -24 + j * 6), (hx + i * 95, -30 + j * 14)], ink, 3)
    tr()

def screen(x, y, s, n, lines, sent=False):
    tr(x, y, s)
    rect(-200, -250, 200, 0, '#3a3a52', 16)
    rect(-180, -232, 180, -18, paper, 6)
    if sent:
        rect(-150, -200, 150, -50, grass, 12)
        txt(0, -155, 'SENT TO', 36, ink, 'impact'); txt(0, -100, 'TEACHER', 44, ink, 'impact')
    else:
        for i in range(lines):
            ww = 300 if i % 3 != 2 else 200
            rect(-160, -214 + i * 22, -160 + ww, -204 + i * 22, '#9fa0c8', 4, None)
    tr()

def keyboard(x, y, s, hot=None, glow=0):
    tr(x, y, s)
    rect(-230, 0, 230, 120, '#d8d4e8', 14)
    for r in range(3):
        for c in range(9):
            rect(-212 + c * 46, 12 + r * 34, -174 + c * 46, 40 + r * 34, paper, 5, ink, 3)
    for name, kx, ky, kw in (('DEL', 176, 12, 40), ('ENTER', 150, 80, 66)):
        col = red if hot == name and glow else '#ffe29a'
        rect(kx - kw, ky, kx + kw - 22, ky + 28, col, 5, ink, 3)
        txt(kx - 11, ky + 15, name, 16, ink, 'impact')
    tr()

def room(n):
    bedroom(n)
    desk(660)

def kid(x, y, s, n, m='grin', hands=None, g=(0, 0)):
    actor(x, y, s, n, m, hands, gaze=g)

def hook(n):
    room(n)
    kid(140, 430, .8, n, 'grin', [(140, 230 + 20 * sin(n * 30)), (180, 230 - 20 * sin(n * 30))], (14, 10))
    screen(360, 650, .75, n, min(8, int(2 + n * 5)))
    cat(440, 290, .45, n, 'smile', flip=True)
    for i in range(3):
        u = (n * 3 + i * .33) % 1
        txt(320 + 40 * i, 720 - 90 * u, 'TAP', 22, ink, 'impact')

def catclose(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    cat(330, 560, 1.5, n, 'smile')
    k = pop((n - 1.7) / .25)
    if k > 0: label(270, 870, 'WATCHING', 100 * k + 1, ORANGE)

def finish(n):
    room(n)
    screen(270, 560, 1.2, n, 9)
    keyboard(270, 600, 1.0)
    for d in (-1, 1): oval(270 + d * 90, 640 + 14 * sin(n * 30 + d), 40, 30, ROLES[0][0])
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 860, 'THE END', 110 * k + 1, gold)

def snack(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    rect(-200, 800, 740, 1160, '#e9d3b0', 0, None)
    rect(330, 300, 520, 800, paper, 10)
    line([(345, 500), (505, 500)], ink, 5)
    x = 120 + 90 * clamp((n - 4.2) / 1)
    kid(x, 430, .85, n, 'grin', [(150, 40), (-150, 220)], (16, 0))
    rect(x + 110, 360, x + 170, 440, red, 8)
    txt(x + 140, 400, 'CHIPS', 16, paper, 'impact')
    k = pop((n - 4.5) / .25)
    if k > 0: label(270, 220, 'SNACK RUN', 100 * k + 1, red)

def jump(n):
    room(n)
    screen(340, 650, .75, n, 9)
    u = clamp((n - 5.6) / .9)
    cx = lerp(90, 240, u); cy = 780 - 300 * sin(u * 3.14) - 120 * u
    cat(cx, cy, .55, n, 'smile', flip=True)
    if u >= 1: burst(240, 660, (n - 6.5) * 2, gold)
    k = pop((n - 6.3) / .25)
    if k > 0: label(270, 220, 'BOING', 110 * k + 1, ORANGE)

def walk(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    keyboard(270, 640, 1.1)
    x = 470 - 240 * clamp((n - 7.2) / 1.7)
    cat(x, 585, .9, n, 'smile')
    for i in range(4):
        u = (n * 2.5 + i * .25) % 1
        txt(120 + 100 * i, 380 - 120 * u, 'JJJKKK'[i:i + 3], 30, ink, 'impact')
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 230, 'KJHGFDSA', 80 * k + 1, red)

def lie(n):
    room(n)
    screen(270, 580, 1.0, n, 9)
    keyboard(270, 610, 1.0, 'DEL', 1)
    cat(370, 615, .6, n, 'sleep', lie=True)
    for i in range(2): txt(420 + 30 * i, 360 - 20 * i - 10 * sin(n * 3), 'Z', 40 + 10 * i, '#6a5fbf', 'impact')
    k = pop((n - 9.4) / .25)
    if k > 0: label(270, 860, 'ON DELETE', 90 * k + 1, red)

def vanish(n):
    rect(-200, -200, 740, 1160, '#3a3a52', 0, None)
    lines = max(0, 12 - int((n - 11.0) * 7))
    tr(270, 480, 1)
    rect(-230, -330, 230, 280, paper, 10)
    for i in range(lines):
        rect(-200, -300 + i * 44, 200 - 120 * (i == lines - 1), -282 + i * 44, '#9fa0c8', 6, None)
    rect(-200 + 0, -300 + lines * 44, -194, -270 + lines * 44, ink if int(n * 4) % 2 else paper, 0, None)
    tr()
    k = pop((n - 11.4) / .25)
    if k > 0: label(270, 860, 'NOOO', 130 * k + 1, red)

def runback(n):
    room(n)
    x = 520 - 260 * clamp((n - 12.7) / .9)
    kid(x, 430, .85, n, 'shock', [(-150, -80), (150, -80)], (-16, 0))
    speedlines(n, paper, 4, 300, 700)
    sweat(x + 60, 330, n)

def lift(n):
    room(n)
    u = clamp((n - 13.9) / .5)
    kid(270, 500, .9, n, 'worry', [(-130, -60 - 120 * u), (130, -60 - 120 * u)], (0, -10))
    cat(270, 360 - 140 * u, .55, n, 'smile')
    k = pop((n - 14.7) / .25)
    if k > 0: label(270, 870, 'GOTCHA', 110 * k + 1, sea)

def sneeze(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    u = clamp((n - 15.4) / .9)
    sz = 1.3 + .1 * sin(n * 20) * (u < 1)
    if u < 1:
        cat(340, 470, sz, n, 'sneeze', sneeze=0)
    else:
        cat(340, 470, 1.3, n, 'sneeze', sneeze=1)
        burst(200, 540, (n - 16.3) * 2, sky)
    k = pop((n - 16.2) / .25)
    if k > 0: label(270, 860, 'ACHOO', 140 * k + 1, sky)
    k2 = pop((n - 15.5) / .25)
    if k2 > 0 and u < 1: label(270, 220, 'AH... AH...', 70 * k2 + 1, ORANGE)

def entered(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    keyboard(270, 560, 1.15, 'ENTER', 1)
    px, py = 270 + 128 * 1.15, 560 + 94 * 1.15
    burst(px, py, n * 3, red)
    d = 60 * (1 - clamp((n - 16.8) / .2))
    oval(px, py - 60 - d, 50, 40, ORANGE)
    for i in (-1, 0, 1): dot(px + i * 22, py - 40 - d, 9, pink)
    k = pop((n - 16.8) / .25)
    if k > 0: label(270, 230, 'ENTER', 120 * k + 1, red)

def sent(n):
    room(n)
    screen(340, 640, 1.0, n, 0, True)
    kid(110, 420, .75, n, 'shock', [(-130, -100), (130, -100)], (16, 10))
    cat(450, 290, .45, n, 'smile', flip=True)
    k = pop((n - 17.4) / .25)
    if k > 0: label(270, 870, 'SENT', 130 * k + 1, grass)

def smug(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    cat(330, 560, 1.5, n, 'sleep')
    label(270, 870, 'A PLUS', 120, gold)

def hud(n):
    hudbadge(115, 62, 'ESSAY WORDS', str(words(n)), 1, sea, 90)
    hudbadge(425, 62, 'CAT CHAOS', str(chaos(n)) + '%', 1, ORANGE, 90)
    if n < 2.7:
        title(n, ['WHAT IF YOUR CAT SAT', 'ON YOUR KEYBOARD?'], .05, y=178, sizes=[38, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, catclose, (1, 270, 480)),
    (2.7, finish, (1, 270, 480)),
    (4.2, snack, (1, 270, 480)),
    (5.4, jump, (1, 270, 480)),
    (7.2, walk, (1, 270, 480)),
    (9.0, lie, (1, 270, 480)),
    (11.0, vanish, (1, 270, 480)),
    (12.7, runback, (1, 270, 480)),
    (13.8, lift, (1, 270, 480)),
    (15.3, sneeze, (1, 270, 480)),
    (16.7, entered, (1, 270, 480)),
    (17.2, sent, (1, 270, 480)),
    (18.8, smug, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.2, 2.0, 3.6, 4.8, 5.8, 6.6, 7.8, 8.6, 9.6, 10.6, 11.6, 12.4, 13.2, 14.2, 15.0, 15.8, 16.5, 17.0, 18.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=SENT, test='test' in sys.argv, sheet_times=times, hud=hud)
