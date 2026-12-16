"""Ep80: What if your alarm went off in class?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If Your Alarm Went Off in Class'
SKIN = ROLES[0][0]
BLAST = 4.2
TURN = 9.0
WRONG = 11.5
SPEAK = 13.1

def vol(n):
    if n < 2.4: return 30 + int(60 * abs(sin(n * 3)))
    if n < BLAST: return 0
    if n < WRONG: return min(100, int(40 + (n - BLAST) * 9))
    return min(300, 100 + int((n - WRONG) * 120))

def eyes(n):
    return 0 if n < TURN else min(24, int((n - TURN) * 30))

def waves(x, y, n, s=1, c=red):
    for i in range(3):
        r = (60 + i * 45 + 40 * ((n * 2) % 1)) * s
        for d in (-1, 1):
            curve((x + d * r * .7, y - r * .7), (x + d * r, y), (x + d * r * .7, y + r * .7), c, int(8 * s) + 1)

def alarmphone(x, y, s, n, txt_='7:00'):
    j = 6 * sin(n * 50) * s
    phone(x + j, y, s)
    txt(x + j, y - 30 * s, txt_, int(64 * s), ink)
    txt(x + j, y + 50 * s, 'ALARM', int(34 * s), red)

def bag(x, y, s, n):
    rect(x - 130 * s, y - 120 * s, x + 130 * s, y + 140 * s, '#4f8cff', 30)
    rect(x - 130 * s, y - 120 * s, x + 130 * s, y - 50 * s, '#2f5fb0', 30)
    curve((x - 70 * s, y - 120 * s), (x, y - 220 * s), (x + 70 * s, y - 120 * s), ink, int(14 * s) + 1)

def hook(n):
    classroom(n)
    desk(700)
    actor(190, 470, .75, n, 'shock', [(-130, 260), (130, 260)], gaze=(16, 10))
    bag(430, 820, .8, n)
    waves(430, 800, n, .9)
    dot(430, 780, 30 + 8 * sin(n * 30), '#fff07a')

def silent(n):
    classroom(n)
    desk(720)
    for i, (x, r) in enumerate([(110, 1), (270, 2), (430, 0)]):
        actor(x, 560, .5, n + i, 'squint' if r != 0 else 'worry', [(-90, 180), (90, 180)], role=r)
    k = pop((n - 2.6) / .25)
    if k > 0: label(270, 780, 'SILENT', 100 * k + 1, ink if False else '#4f8cff')

def blast(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    waves(270, 480, n, 1.6)
    alarmphone(270, 480, 1.4, n)
    k = pop((n - BLAST) / .25)
    if k > 0: label(270, 840, 'BEEP BEEP BEEP', 72 * k + 1, red)

def dig(n):
    rect(-200, -200, 740, 1160, '#ffe9b5', 0, None)
    bag(270, 620, 1.3, n)
    items = [('#ffca44', 0), ('#7bd36a', 1), ('#c094ff', 2), (paper, 3)]
    for c, i in items:
        u = ((n * 1.4) + i * .25) % 1
        x = 270 + (i - 1.5) * 120 * u * 2
        y = 420 - 300 * u + 400 * u * u
        rect(x - 40, y - 26, x + 40, y + 26, c, 8)
    for d in (-1, 1): oval(270 + d * 60 + 20 * sin(n * 20 + d), 470, 38, 36, SKIN)
    k = pop((n - 6.6) / .25)
    if k > 0: label(270, 880, 'WHERE IS IT?!', 80 * k + 1, red)

def louder(n):
    rect(-200, -200, 740, 1160, '#2e2a4a', 0, None)
    waves(270, 480, n, 2.2, gold)
    label(270, 480, f'{vol(n)}%', 150, red)
    k = pop((n - 7.8) / .25)
    if k > 0: label(270, 860, 'LOUDER', 110 * k + 1, gold)

def turn(n):
    classroom(n)
    for i, (x, r) in enumerate([(110, 1), (270, 2), (430, 4)]):
        u = ease(clamp((n - TURN - i * .15) / .3))
        head(x, 620, .95, n, 'shock' if u > .5 else 'squint', gaze=(0, 12 * u), role=r)
    k = pop((n - TURN - .3) / .25)
    if k > 0: label(270, 860, 'EVERYONE', 100 * k + 1, red)

def found(n):
    rect(-200, -200, 740, 1160, '#d9f0ff', 0, None)
    actor(200, 470, .85, n, 'grin', [(-130, 260), (220, -40)], gaze=(16, -10))
    alarmphone(390, 300, .6, n)
    k = pop((n - 10.35) / .25)
    if k > 0: label(270, 880, 'FOUND IT!', 96 * k + 1, sea)

def wrong(n):
    rect(-200, -200, 740, 1160, '#fff07a', 0, None)
    alarmphone(270, 470, 1.4, n)
    u = ease(clamp((n - 11.2) / .3))
    oval(330, 700 - 80 * u, 44, 40, SKIN)
    k = pop((n - WRONG) / .25)
    if k > 0:
        line([(130, 250), (410, 690)], red, int(30 * k) + 1)
        line([(410, 250), (130, 690)], red, int(30 * k) + 1)
        label(270, 880, 'WRONG BUTTON', 74 * k + 1, red)

def speaker(n):
    rect(-200, -200, 740, 1160, '#ff9aa8', 0, None)
    waves(270, 470, n, 2.0)
    j = 8 * sin(n * 50)
    phone(270 + j, 470, 1.3)
    poly([(230 + j, 440), (260 + j, 440), (300 + j, 400), (300 + j, 540), (260 + j, 500), (230 + j, 500)], ink)
    k = pop((n - SPEAK) / .25)
    if k > 0: label(270, 880, 'ON SPEAKER', 90 * k + 1, red)

def panic(n):
    rect(-200, -200, 740, 1160, '#c094ff', 0, None)
    head(270, 480, 1.35, n, 'shock', gaze=(0, 0))
    sweat(380, 360, n)
    label(270, 870, f'VOLUME {vol(n)}%', 74, paper)

def hand(n):
    classroom(n)
    u = ease(clamp((n - 14.5) / .4))
    actor(290, 440, .85, n, 'flat', [(-130, 260), (150 + 60 * u, 170 - 60 * u)], role=3, gaze=(-12, 6))
    k = pop((n - 14.8) / .25)
    if k > 0: label(270, 850, 'HAND IT OVER', 84 * k + 1, red)

def hud(n):
    hudbadge(115, 62, 'VOLUME', f'{vol(n)}%', 1, red, 90)
    hudbadge(425, 62, 'EYES ON YOU', f'{eyes(n)}', 1, gold, 90)
    if n < 2.4:
        title(n, ['WHAT IF YOUR ALARM', 'WENT OFF IN CLASS?'], .05, y=178, sizes=[42, 46], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.2, hook, (1.15, 290, 500)),
    (2.4, silent, (1.3, 270, 600)),
    (3.95, blast, (1, 270, 480)),
    (5.15, blast, (1.15, 270, 470)),
    (6.35, dig, (1, 270, 480)),
    (7.65, louder, (1, 270, 480)),
    (8.85, turn, (1.0, 270, 480)),
    (10.2, found, (1, 270, 480)),
    (11.1, wrong, (1, 270, 480)),
    (12.45, speaker, (1, 270, 480)),
    (13.6, panic, (1, 270, 480)),
    (14.45, hand, (1.0, 270, 480)),
    (15.75, hand, (1.15, 280, 520)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.7, 3.5, 4.3, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=11.5, test='test' in sys.argv, sheet_times=times, hud=hud)
