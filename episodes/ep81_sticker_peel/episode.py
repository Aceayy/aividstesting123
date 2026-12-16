"""Ep81: What if you tried to peel a sticker off in one piece?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Tried to Peel a Sticker Off in One Piece'
SKIN = ROLES[0][0]
RIP = 11.8
MANY = 13.8

def pct(n):
    pts = [(0, 0), (3.5, 6), (5.0, 10), (6.1, 20), (9.1, 45), (9.4, 50), (11.7, 55)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if n < b: return va + (vb - va) * (n - a) / (b - a)
    return 55

def pieces(n):
    if n < RIP: return 1
    if n < MANY: return 2
    return min(40, 2 + int((n - MANY) * 28))

def lid():
    rect(-200, -200, 740, 1160, '#b9bfd0', 0, None)
    for i in range(-200, 760, 90): line([(i, -200), (i + 300, 1160)], '#c6ccdb', 18)

def sticker(cx, cy, s, n, p, ripped=False):
    x0, x1, y0, y1 = cx - 200 * s, cx + 200 * s, cy - 150 * s, cy + 150 * s
    xp = x0 + (x1 - x0) * p
    rect(xp, y0, x1, y1, '#ff8fb1', 30)
    if xp < cx + 30 * s: star(cx, cy, 90 * s, gold)
    if ripped:
        for i in range(8):
            a = x0 + (i * 53 % 400) * s * .5 + 20 * s
            b = y0 + (i * 97 % 300) * s
            poly([(a, b), (a + 26 * s, b + 6 * s), (a + 14 * s, b + 24 * s)], '#f4f4f4', ink, 3)
        return xp, y0
    if p > 0.01:
        lift = 30 * s * (1 + .2 * sin(n * 6))
        poly([(xp, y0), (xp, y1), (xp - (xp - x0) * .9, y1 - lift * 3), (xp - (xp - x0) * .9, y0 - lift)], '#f4f4f4')
    return xp, y0

def nail(x, y, s, n):
    j = 6 * sin(n * 25)
    rect(x - 40 * s + j, y, x + 40 * s + j, y + 260 * s, SKIN, 36)
    oval(x + j, y + 34 * s, 26 * s, 22 * s, '#ffe2d6', ink, 3)

def hook(n):
    lid()
    xp, y0 = sticker(270, 500, 1.1, n, pct(n) / 100)
    nail(xp - 10, y0 + 10, 1.0, n)

def face(n, m='squint', bg='#ffe9b5', lab=None, t0=0, col=red, puff=False):
    rect(-200, -200, 740, 1160, bg, 0, None)
    head(270, 480, 1.35, n, m, gaze=(0, 10))
    if puff:
        for d in (-1, 1): oval(270 + d * 100, 560, 40, 36, '#ff9e8a')
    if m in ('squint', 'worry'): sweat(390, 360, n)
    if lab:
        k = pop((n - t0) / .25)
        if k > 0: label(270, 860, lab, 84 * k + 1, col)

def focus(n): face(n, 'squint', '#c094ff')

def corner(n):
    lid()
    xp, y0 = sticker(420, 620, 2.2, n, pct(n) / 100)
    nail(xp - 10, y0 + 30, 1.6, n)
    k = pop((n - 3.7) / .25)
    if k > 0: label(270, 220, 'PICK THE CORNER', 66 * k + 1, red)

def lifts(n):
    lid()
    xp, y0 = sticker(300, 520, 1.3, n, pct(n) / 100)
    nail(xp - 10, y0 + 10, 1.1, n)
    k = pop((n - 5.1) / .25)
    if k > 0: label(270, 860, 'IT LIFTS!', 100 * k + 1, sea)

def slow(n):
    lid()
    xp, y0 = sticker(270, 480, 1.1, n, pct(n) / 100)
    nail(xp - 10, y0 + 10, 1.0, n)
    k = pop((n - 6.3) / .25)
    if k > 0: label(270, 860, 'SLOW...', 100 * k + 1, red)

def reallyslow(n): face(n, 'squint', '#8fd3ff', 'REALLY SLOW', 7.6)

def halfway(n):
    lid()
    xp, y0 = sticker(270, 480, 1.1, n, pct(n) / 100)
    nail(xp - 10, y0 + 10, 1.0, n)
    k = pop((n - 9.3) / .25)
    if k > 0: label(270, 860, 'HALFWAY', 100 * k + 1, sea)

def nobreath(n): face(n, 'flat', '#a7e8ff', "DON'T BREATHE", 10.5, '#4f8cff', puff=True)

def rip(n):
    lid()
    sticker(270, 480, 1.1, n, .55, ripped=True)
    burst(170, 420, (n - RIP) * 2.5, red)
    nail(120, 500 - 80 * ease(clamp((n - RIP) / .2)), 1.0, n)
    k = pop((n - RIP) / .25)
    if k > 0: label(270, 860, 'RIIIP', 120 * k + 1, red)

def sigh(n): face(n, 'sad', '#c9c9d9')

def scraps(n, count):
    for i in range(count):
        a = 90 + (i * 137) % 360
        b = 300 + (i * 211) % 380
        poly([(a - 10, b - 6), (a + 34, b + 4), (a + 10, b + 34)], '#ffffff', ink, 4)

def many(n):
    lid()
    rect(70, 280, 470, 700, '#ff8fb1', 30)
    star(270, 490, 70, gold)
    scraps(n, pieces(n))
    k = pop((n - 14.4) / .25)
    if k > 0: label(270, 830, f'{pieces(n)} PIECES', 92 * k + 1, red)

def forever(n):
    lid()
    rect(70, 280, 470, 700, '#ff8fb1', 30)
    star(270, 490, 70, gold)
    scraps(n, 40)
    k = pop((n - 16.5) / .25)
    if k > 0: label(270, 830, 'FOREVER', 110 * k + 1, red)
    k = pop((n - 17.2) / .25)
    if k > 0: label(270, 225, 'YEAR 2099', 70 * k + 1, ink if False else '#4f8cff')

def hud(n):
    hudbadge(115, 62, 'PEELED', f'{int(pct(n))}%', 1, sea, 90)
    hudbadge(425, 62, 'PIECES', f'{pieces(n)}', 1, red, 90)
    if n < 3.5:
        title(n, ['WHAT IF YOU PEELED A', 'STICKER IN ONE PIECE?'], .05, y=178, sizes=[38, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.25, hook, (1.2, 230, 470)),
    (2.5, focus, (1, 270, 480)),
    (3.5, corner, (1, 270, 480)),
    (4.95, lifts, (1, 270, 480)),
    (6.1, slow, (1, 270, 480)),
    (7.5, reallyslow, (1, 270, 480)),
    (8.4, reallyslow, (1.15, 270, 500)),
    (9.15, halfway, (1, 270, 480)),
    (10.4, nobreath, (1, 270, 480)),
    (11.7, rip, (1, 270, 480)),
    (12.85, sigh, (1, 270, 480)),
    (13.75, many, (1, 270, 480)),
    (15.1, many, (1.15, 270, 500)),
    (16.4, forever, (1, 270, 480)),
    (17.8, forever, (1.12, 270, 490)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.1, 2.0, 2.8, 3.5, 4.3, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.5, 11.3, 12.1, 12.9, 13.7, 14.6, 16.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=RIP, test='test' in sys.argv, sheet_times=times, hud=hud)
