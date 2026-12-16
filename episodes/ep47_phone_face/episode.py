"""Ep47: What if you were using your phone in bed?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Phone Fell on Your Face in Bed'
SKIN = ROLES[0][0]
HX, HY = 270, 640

def grip(n):
    if n < 10.5: return max(5, int(100 - n * 9))
    return 0 if n < 13.3 else 100

def bed(n):
    rect(-200, -200, 740, 1160, '#2f2a5a', 0, None)
    for i in range(12): dot((i * 137) % 560 - 10, (i * 89) % 300 + 20, 4, '#8a82c8')
    rect(40, 380, 500, 1160, '#e6e2f2', 40)
    oval(270, 600, 190, 110, paper)
    rect(30, 790, 510, 1160, '#4f8cff', 30)
    for i in range(4): line([(30, 840 + i * 70), (510, 840 + i * 70)], '#3a6ad0', 8)

def vid(x, y, s, n):
    def d():
        tr(x, y, s)
        rect(-70, -128, 70, 128, '#ffca44', 14, None)
        dot(-20, -40, 30, red); dot(25, 10, 24, sea)
        poly([(-20, 60), (-20, 110), (25, 85)], paper)
        rect(-60, 115, -60 + 120 * ((n * .4) % 1), 122, red, 2, None)
        tr()
    return d

def arms_to(px, py, shake=0):
    for d in (-1, 1):
        j = shake * sin(n_glob * 30 + d)
        p = [(HX + d * 150, 860), (HX + d * 160, 700), (px + d * 70 + j, py + 110 + j)]
        line(p, ink, 50); line(p, sea, 38)
        oval(px + d * 70 + j, py + 110 + j, 26, 24, SKIN)
n_glob = 0

def lying(n, face, px, py, shake=0, nose=False, glow=True, s=1.0):
    global n_glob; n_glob = n
    bed(n)
    head(HX, HY, s, n, face, gaze=(0, -14))
    if nose: dot(HX, HY + 30 * s, 14 * s, red)
    if glow:
        for i in range(3): line([(px - 60 + i * 60, py + 150), (HX - 80 + i * 80, HY - 60)], '#fff6a0', 4)
    arms_to(px, py, shake)
    phone(px, py, .9, vid(px, py, .9, n))

def hook(n):
    lying(n, 'grin', 270, 370 + 8 * sin(n * 3))

def hold(n):
    lying(n, 'grin', 270, 280)
    label(270, 1000, 'RIGHT OVER YOUR FACE', 50, gold)

def tired(n):
    lying(n, 'worry', 270, 290 + 6 * sin(n * 20), shake=8)
    sweat(420, 560, n)
    label(270, 920, 'ARMS GET TIRED', 60, paper)

def weak(n):
    global n_glob; n_glob = n
    bed(n)
    u = clamp((n - 6.0) / 1.3)
    head(HX, HY + 40, 1, n, 'worry', gaze=(0, -14))
    phone(270, 360, 1.3, vid(270, 360, 1.3, n))
    for d in (-1, 1):
        fx = 270 + d * lerp(120, 150, u)
        oval(fx, 400 + 30 * u, 40, 50, SKIN)
        for i in range(3): oval(fx - d * 20, 320 + i * 45 + 40 * u, 22, 16, SKIN, ink, 3)
    k = pop((n - 6.6) / .25)
    if k > 0: label(270, 880, 'GRIP: WEAK', 76 * k + 1, red)

def more(n):
    rect(-200, -200, 740, 1160, '#2f2a5a', 0, None)
    phone(270, 480, 2.4, vid(270, 480, 2.4, n))
    k = pop((n - 7.5) / .25)
    if k > 0: label(270, 900, 'JUST ONE MORE VIDEO', 54 * k + 1, gold)

def slip(n):
    u = clamp((n - 9.3) / 1.0)
    lying(n, 'shock' if u > .5 else 'worry', 270, 290 + 40 * u, shake=12)
    k = pop((n - 9.8) / .25)
    if k > 0: label(300, 215, 'SLIP', 90 * k + 1, red)

def falls(n):
    global n_glob; n_glob = n
    bed(n)
    u = ease(clamp((n - 10.6) / 1.0))
    head(HX, HY, 1, n, 'shock', gaze=(0, -14))
    py = lerp(320, HY - 40, u)
    speedlines(n, paper, 6, 150, py - 140, 90)
    phone(270, py, .9 + .3 * u, vid(270, py, .9 + .3 * u, n))
    label(270, 1000, 'THE PHONE FALLS', 60, paper)

def nose(n):
    global n_glob; n_glob = n
    bed(n)
    hit = n > 11.85
    head(HX, HY, 1.05, n, 'shock' if hit else 'sleep', gaze=(0, 0))
    if hit:
        dot(HX, HY + 32, 16, red)
        u = clamp((n - 11.85) / .4)
        phone(270 + 120 * u, HY - 230 * u - 40, 1.1, vid(270 + 120 * u, HY - 230 * u - 40, 1.1, n))
        burst(HX, HY + 30, n, gold, 40, 170)
        for i in range(3): star(HX + 150 * cos(n * 5 + i * 2.1), HY - 160 + 30 * sin(n * 5 + i * 2.1), 24)
        k = pop((n - 11.85) / .2)
        label(270, 880, 'RIGHT ON YOUR NOSE', 56 * k + 1, red)
    else:
        phone(270, HY - 40, 1.2, vid(270, HY - 40, 1.2, n))

def pickup(n):
    u = clamp((n - 13.4) / .7)
    lying(n, 'flat', 270, lerp(560, 280, u), nose=True)
    label(270, 900, 'PICK IT BACK UP', 60, paper)

def watch(n):
    lying(n, 'grin', 270, 280, nose=True)
    k = pop((n - 14.6) / .25)
    if k > 0: label(270, 880, 'KEEP WATCHING', 66 * k + 1, gold)

def hud(n):
    g = grip(n)
    hudbadge(115, 62, 'GRIP', f'{g}%', 1, grass if g > 50 else red, 90)
    if n < 2.5:
        title(n, ['WHAT IF YOUR PHONE', 'FELL ON YOUR FACE?'], .05, y=178, sizes=[40, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 440)),
    (1.3, hook, (1.15, 270, 450)),
    (2.5, hold, (1, 270, 560)),
    (4.5, tired, (1.1, 270, 520)),
    (6.0, weak, (1, 270, 480)),
    (7.4, more, (1, 270, 480)),
    (9.25, slip, (1.1, 270, 500)),
    (10.5, falls, (1, 270, 560)),
    (11.7, nose, (1.15, 270, 600)),
    (13.3, pickup, (1, 270, 560)),
    (14.5, watch, (1.1, 270, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.6, 6.4, 7.0, 7.6, 8.4, 9.2, 9.8, 10.4, 11.0, 11.6, 12.4, 13.2, 14.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=11.85, test='test' in sys.argv, sheet_times=times, hud=hud)
