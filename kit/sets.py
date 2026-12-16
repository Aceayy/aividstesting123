"""Reusable backgrounds and props for the cartoons (draw in world coords, camera applies)."""
from kit import *

def bedroom(t, clean=False, night=False):
    rect(-200, -200, 740, 1160, '#ffcf8a' if not night else '#4a4378', 0, None)
    for i in range(-3, 12):
        line([(i * 60, -200), (i * 60, 1160)], '#ffc173' if not night else '#423b6c', 10)
    # window
    rect(40, 110, 230, 320, '#af633c', 10)
    rect(56, 126, 214, 304, sky if not night else '#151c44', 4)
    if night:
        dot(170, 170, 26, '#fff4b7'); dot(158, 160, 25, '#151c44')
        for i in range(5): star(70 + i * 31 % 130, 150 + i * 47 % 130, 5, paper)
    else:
        dot(180, 160, 26, '#fff4b7')
        oval(95, 250, 40, 16, 'white', None)
    line([(135, 126), (135, 304)], '#af633c', 8); line([(56, 215), (214, 215)], '#af633c', 8)
    # poster
    rect(330, 120, 480, 300, '#ff8fb1', 8)
    star(405, 190, 38, gold); txt(405, 268, 'GAME ON', 24, ink, 'impact')
    rect(-200, 820, 740, 1160, '#c9805a', 0, None)
    for i in range(-3, 12): line([(i * 70, 826), (i * 70 - 60, 1160)], '#b56f4c', 4)

def desk(y=648, c='#ae5b48'):
    rect(-200, y, 740, 1160, c)
    rect(-200, y, 740, y + 122, '#ffba66', 10)
    rect(-200, y + 116, 740, y + 146, '#ea8543', 6)

def classroom(t):
    rect(-200, -200, 740, 1160, '#ffdda1', 0, None)
    rect(-30, 56, 572, 471, '#af633c', 10)
    rect(-14, 74, 556, 448, '#23545b', 0)
    rect(-10, 91, 550, 427, '#306967', 0, None)
    for i in range(6): line([(0, 119 + i * 54), (540, 119 + i * 54)], '#397471', 2)
    txt(80, 149, 'x + 2', 32, '#96d1b8', 'comicbd')
    txt(423, 309, 'a² + b²', 26, '#96d1b8', 'comicbd')
    rect(-200, 543, 740, 1160, '#f6a665', 0, None)
    for i in range(-200, 760, 60): line([(i, 549), (i, 1160)], '#e68c50', 3)
    oval(493, 135, 57, 57, paper)
    line([(493, 98), (493, 135), (518, 145)], ink, 5)
    a = t * 3; line([(493, 135), (493 + 39 * sin(a), 135 - 39 * cos(a))], red, 3)

def calendar(x, y, s, num, sub='DAYS LEFT', rip=0, col=red):
    """wall calendar; rip 0..1 animates the old page flying off."""
    tr(x, y, s)
    rect(-110, -130, 110, 130, paper, 14)
    rect(-110, -130, 110, -66, col, 14)
    for d in (-60, 60): rect(d - 8, -148, d + 8, -112, '#aaa6c9', 6, ink, 3)
    txt(0, -98, sub, 26, paper, 'impact')
    txt(0, 20, str(num), 110, ink, 'impact')
    tr()
    if 0 < rip < 1:
        tr(x + 220 * rip * s, y - 160 * rip * s + 260 * rip * rip * s, s * (1 - .3 * rip))
        poly([(-100, -60), (100, -66), (96, 122), (-104, 128)], paper, ink, 5)
        tr()

def clockface(x, y, s, h, m, t=0):
    tr(x, y, s)
    oval(0, 0, 70, 70, paper, ink, 7)
    for i in range(12):
        a = i * pi / 6; line([(sin(a) * 54, -cos(a) * 54), (sin(a) * 62, -cos(a) * 62)], ink, 4)
    a = (h % 12 + m / 60) * pi / 6; line([(0, 0), (sin(a) * 34, -cos(a) * 34)], ink, 8)
    a = m * pi / 30; line([(0, 0), (sin(a) * 52, -cos(a) * 52)], red, 5)
    dot(0, 0, 7, ink)
    tr()

def hudbadge(x, y, top, big, k=1, c=red, w_=150):
    """the always-on counter badge (screen coords)."""
    tr(x, y, .9 + .1 * k)
    rect(-w_, -44, w_, 52, ink, 18)
    rect(-w_, -50, w_, 46, c, 18)
    txt(0, -24, top, 22, paper, 'impact')
    txt(0, 16, big, 40, paper, 'impact', ink, 3)
    tr()

def title(n, words, start=0.0, y=110, sizes=None, cols=None, gap=58):
    """pop in caption lines one after another (the on-screen promise)."""
    for i, wd in enumerate(words):
        k = pop((n - start - .28 * i) / .3)
        if k > 0:
            label(270, y + gap * i - 40 * (1 - k), wd, (sizes or [46] * 9)[i], (cols or [paper] * 9)[i])
