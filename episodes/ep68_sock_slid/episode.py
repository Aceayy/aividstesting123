"""Ep68: What if your sock slid off inside your shoe?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Sock Slid Off Inside Your Shoe'
SKIN = ROLES[0][0]

def slip(n):
    return clamp((n - 2.6) / 8.0)

def hallway(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    for i in range(-2, 8): rect(i * 120 - (n * 60) % 120, 200, i * 120 + 70 - (n * 60) % 120, 560, '#7fa6d6', 8)
    rect(-200, 640, 740, 1160, '#c9b79a', 0)

def xray(cx, cy, s, n, sl, ball=False, leg=True):
    if leg:
        rect(cx - 175 * s, cy - 360 * s, cx - 45 * s, cy - 60 * s, '#48446a', 0)
        rect(cx - 165 * s, cy - 200 * s, cx - 55 * s, cy - 60 * s, SKIN, 0, None)
    rect(cx - 230 * s, cy + 50 * s, cx + 250 * s, cy + 100 * s, '#3a3550', 20 * s)
    rect(cx - 220 * s, cy - 130 * s, cx + 240 * s, cy + 60 * s, '#e8453c', 70 * s)
    rect(cx - 195 * s, cy - 100 * s, cx + 215 * s, cy + 40 * s, '#ffe9d0', 50 * s, ink, 3)
    oval(cx + 10 * s, cy - 25 * s, 190 * s, 55 * s, SKIN)
    for i in range(5): dot(cx + 170 * s + i * 4 * s, cy - 60 * s + i * 18 * s, 14 * s, SKIN)
    toe = cx + 205 * s
    if not ball:
        x0 = cx - 185 * s + sl * 330 * s
        if x0 < toe - 30 * s:
            rect(x0, cy - 85 * s, toe - 10 * s, cy + 35 * s, paper, 40 * s)
            line([(x0 + 20 * s, cy - 20 * s), (toe - 30 * s, cy - 20 * s)], red, int(12 * s) + 1)
        oval(toe - 40 * s, cy - 25 * s, (20 + 50 * sl) * s, (40 + 30 * sl) * s, paper)
    else:
        oval(toe - 50 * s, cy - 25 * s, 80 * s, 70 * s, paper)
        for i in range(3): curve((toe - 110 * s, cy - 60 * s + i * 30 * s), (toe - 50 * s, cy - 80 * s + i * 30 * s), (toe + 10 * s, cy - 60 * s + i * 30 * s), red, 6)

def walker(x, y, s, n, m='worry', speed=7):
    actor(x, y, s, n, m, [(-150, 200 + 50 * sin(n * speed)), (150, 200 - 50 * sin(n * speed))], legs=30 * sin(n * speed))

def hook(n):
    hallway(n)
    walker(200, 420, .75, n, 'worry')
    oval(390, 780, 150, 110, paper, ink, 6)
    xray(390, 790, .55, n, slip(n) + .1, leg=False)

def xclose(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    xray(260, 520, 1.05, n, slip(n))
    if n > 3.1:
        k = pop((n - 3.2) / .25)
        if k > 0: label(270, 860, 'IT STARTS AT THE HEEL', 50 * k + 1, paper)

def steps(n):
    hallway(n)
    walker(270, 420, .85, n, 'squint', 9)
    k = pop((n - 4.6) / .25)
    if k > 0: label(270, 880, 'EVERY STEP', 84 * k + 1, red)

def xmore(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    xray(260, 520, 1.05, n, slip(n))
    label(270, 860, 'SLIPPING...', 80, gold)

def face(n):
    rect(-200, -200, 740, 1160, '#ffcf8a', 0, None)
    head(270, 480, 1.3, n, 'worry', gaze=(0, 18))
    sweat(400, 340, n, 1.2)

def toes(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    xray(250, 520, 1.1, n, slip(n))
    k = pop((n - 7.6) / .25)
    if k > 0: label(270, 860, 'UNDER YOUR TOES', 64 * k + 1, red)

def cantstop(n):
    hallway(n * 1.8)
    walker(270, 420, .85, n, 'shock', 12)
    speedlines(n, '#ffffff', 8, 150, 800, 80)
    k = pop((n - 9.2) / .25)
    if k > 0: label(270, 880, "CAN'T STOP WALKING", 56 * k + 1, paper)

def balled(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    xray(250, 520, 1.1, n, 1, ball=True)
    k = pop((n - 10.9) / .25)
    if k > 0: label(270, 860, "IT'S A BALL NOW", 68 * k + 1, gold)

def sockball(n):
    rect(-200, -200, 740, 1160, '#ffe3f1', 0, None)
    r = 170 + 10 * sin(n * 6)
    oval(270, 480, r, r * .9, paper)
    for i in range(4): curve((140, 380 + i * 60), (270, 340 + i * 60 + 20 * sin(n * 3 + i)), (400, 380 + i * 60), red, 8)
    k = pop((n - 12.2) / .25)
    if k > 0: label(270, 860, 'SOCK BALL', 96 * k + 1, red)

def hours(n):
    rect(-200, -200, 740, 1160, '#bfe8ff', 0, None)
    clockface(270, 450, 2.6, 12, int((n - 13.6) * 60) % 60, n)
    k = pop((n - 13.8) / .25)
    if k > 0: label(270, 860, '3 MORE HOURS', 80 * k + 1, red)

def limp(n):
    hallway(n)
    actor(270, 420, .85, n, 'sad', [(-150, 220), (150, 220)], legs=20 * sin(n * 5), tilt=14 * sin(n * 5))
    oval(390, 820, 110, 80, paper, ink, 6)
    xray(390, 825, .4, n, 1, ball=True, leg=False)

def hud(n):
    hudbadge(115, 62, 'SOCK SLIP', f'{int(slip(n) * 100)}%', 1, red, 90)
    hudbadge(425, 62, 'STEPS', f'{int(n * 4)}', 1, gold, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOUR SOCK', 'SLID OFF IN YOUR SHOE?'], .05, y=178, sizes=[42, 40], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.3, hook, (1.12, 300, 560)),
    (2.4, xclose, (1, 270, 480)),
    (4.4, steps, (1, 270, 480)),
    (5.2, xmore, (1, 270, 480)),
    (6.4, face, (1, 270, 480)),
    (7.4, toes, (1, 270, 480)),
    (8.9, cantstop, (1, 270, 480)),
    (10.6, balled, (1, 270, 480)),
    (11.9, sockball, (1, 270, 480)),
    (13.4, hours, (1, 270, 480)),
    (14.8, limp, (1, 270, 480)),
    (16.1, limp, (1.1, 270, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.7, 2.4, 3.1, 3.8, 4.5, 5.2, 5.9, 6.6, 7.3, 8.0, 8.7, 9.4, 10.1, 10.8, 11.5, 12.2, 13.0, 14.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=10.8, test='test' in sys.argv, sheet_times=times, hud=hud)
