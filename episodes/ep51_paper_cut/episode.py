"""Ep51: What if you got a paper cut?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Got a Paper Cut'
SKIN = ROLES[0][0]
LEMON = '#fff06a'

def pain(n):
    if n < 5.6: return int(1 + n * 1.5)
    if n < 7.0: return int(lerp(9, 100, (n - 5.6) / 1.4))
    if n < 10.5: return 100
    return 999

def finger(x, y, s, cut=0, throb=0):
    k = s * (1 + .08 * throb * abs(sin(throb * 0 + 1)))
    rect(x - 55 * k, y - 220 * k, x + 55 * k, y + 220 * k, SKIN, 55 * k)
    rect(x - 35 * k, y - 205 * k, x + 35 * k, y - 120 * k, '#ffd9c4', 25 * k, ink, 4)
    for i in range(2): line([(x - 40 * k, y + 20 * k + i * 30 * k), (x - 10 * k, y + 25 * k + i * 30 * k)], '#d98a60', 4)
    if cut > 0: line([(x - 20 * k, y - 60 * k), (x - 20 * k + 40 * k * cut, y - 70 * k)], red, max(2, int(5 * s)))

def hook(n):
    rect(-200, -200, 740, 1160, '#cfe8ff', 0, None)
    u = clamp((n - .3) / .9)
    finger(270, 720, 1.3)
    px = lerp(-200, 700, u)
    poly([(px - 220, 600), (px + 40, 610), (px + 50, 650), (px - 210, 640)], paper)
    for i in range(3): line([(px - 190, 618 + i * 8), (px + 10, 622 + i * 8)], '#b8c8ff', 2)
    if u > .45:
        finger(270, 720, 1.3, cut=clamp((u - .45) * 3))
        speedlines(n, paper, 4, 580, 660, 100)

def smallest(n):
    rect(-200, -200, 740, 1160, '#e7dbff', 0, None)
    finger(270, 640, 1.3, cut=1)
    u = clamp((n - 1.9) / .6)
    gx, gy = lerp(500, 290, u), lerp(250, 510, u)
    line([(gx + 90, gy + 90), (gx + 200, gy + 200)], ink, 30); line([(gx + 90, gy + 90), (gx + 200, gy + 200)], '#8a5a3a', 20)
    oval(gx, gy, 110, 110, '#ffffff', ink, 14)
    if u >= 1:
        rect(gx - 60, gy - 14, gx + 60, gy + 14, SKIN, 0, None)
        line([(gx - 50, gy + 2), (gx + 50, gy - 4)], red, 8)
    k = pop((n - 2.3) / .25)
    if k > 0: label(270, 230, 'SMALLEST CUT EVER', 56 * k + 1, '#9a6aff')

def barely(n):
    rect(-200, -200, 740, 1160, '#cfe8ff', 0, None)
    actor(270, 470, .9, n, 'squint', [(60, 60), (150, 230)], gaze=(8, 14))
    rect(30 + 270 - 0, 520, 60 + 270, 560, SKIN, 10, ink, 3) if False else None
    label(270, 860, 'CAN YOU EVEN SEE IT?', 54, paper)
    k = pop((n - 4.7) / .25)
    if k > 0: label(400, 320, '0.1 MM', 50 * k + 1, red)

def hurts(n):
    p = abs(sin(n * 8))
    rect(-200, -200, 740, 1160, mixc('#ffb0b0', red, p * .5), 0, None)
    finger(270, 640, 1.35 + .06 * p, cut=1)
    for i in range(8):
        a = i * pi / 4
        line([(270 + (140 + 30 * p) * cos(a), 560 + (140 + 30 * p) * sin(a)), (270 + (190 + 40 * p) * cos(a), 560 + (190 + 40 * p) * sin(a))], red, 10)
    k = pop((n - 5.8) / .25)
    if k > 0: label(270, 220, 'BUT SOMEHOW...', 64 * k + 1, paper)

def agony(n):
    rect(-200, -200, 740, 1160, '#ff9a8a', 0, None)
    actor(270 + 8 * sin(n * 30), 470, .9, n, 'shock', [(-60, -180), (160, 230)])
    burst(200, 250, n, gold, 30, 110)
    k = pop((n - 7.4) / .25)
    if k > 0: label(270, 860, 'MORE THAN ANYTHING', 56 * k + 1, red)

def wash(n):
    rect(-200, -200, 740, 1160, '#d9f4ff', 0, None)
    for i in range(6): rect(-200 + i * 160, -200, -120 + i * 160, 1160, '#c4ecff', 0, None)
    rect(40, 640, 500, 760, paper, 30)
    rect(230, 300, 300, 330, '#a0a0b0', 8); rect(280, 300, 300, 400, '#a0a0b0', 8)
    for i in range(5): line([(290 + 6 * sin(n * 20 + i), 400 + i * 40), (290, 440 + i * 40)], '#4f8cff', 10)
    for d in (-1, 1):
        oval(290 + d * 70, 560 + 10 * sin(n * 10 + d), 70, 60, SKIN)
    label(270, 880, 'WASH YOUR HANDS', 62, paper)

def soap(n):
    rect(-200, -200, 740, 1160, '#fff8c0', 0, None)
    rect(170, 340, 370, 760, LEMON, 40)
    rect(240, 250, 300, 340, '#a0a0b0', 6); rect(180, 240, 300, 270, '#a0a0b0', 8)
    oval(270, 540, 70, 50, '#ffd400')
    dot(270, 540, 10, grass)
    k = pop((n - 10.1) / .25)
    if k > 0: label(270, 880, 'LEMON SOAP', 84 * k + 1, gold)
    for i in range(3): oval(140 + i * 130, 200 + 20 * sin(n * 4 + i), 30, 30, '#ffffff', '#4f8cff', 3)

def scream(n):
    rect(-200, -200, 740, 1160, red, 0, None)
    for i in range(9):
        x = i * 70; h = 150 + 60 * sin(n * 14 + i)
        poly([(x - 50, 1000), (x + 50, 1000), (x, 1000 - h * 2)], gold)
    head(270 + 10 * sin(n * 40), 540, 1.35, n, 'shock')
    label(270, 160 + 60, 'AAAAAH', 100, paper)

def hud(n):
    p = pain(n)
    hudbadge(115, 62, 'PAIN', f'{p}%', 1, red if p > 50 else gold, 90)
    if n < 1.75:
        title(n, ['WHAT IF YOU GOT', 'A PAPER CUT?'], .05, y=178, sizes=[42, 52], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 520)),
    (1.75, smallest, (1, 270, 480)),
    (3.85, barely, (1.1, 270, 480)),
    (5.4, hurts, (1, 270, 480)),
    (7.0, agony, (1, 270, 480)),
    (8.55, wash, (1, 270, 480)),
    (9.9, soap, (1, 270, 480)),
    (10.75, scream, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, .6, 1.0, 1.4, 1.8, 2.4, 3.0, 3.6, 4.2, 4.8, 5.4, 6.0, 6.6, 7.2, 7.8, 8.4, 9.0, 9.6, 10.2, 10.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=10.75, test='test' in sys.argv, sheet_times=times, hud=hud)
