"""Ep10: What if you said "five minutes away" but you were still in bed?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Said Five Minutes Away'

def late(n): return int(n * 3.2)

def chat(n, msgs, bg='#7ec8ff'):
    """big phone; msgs = [(text, me, pop_n, y)] drawn on the screen."""
    rect(-200, -200, 740, 1160, bg, 0, None)
    for i in range(8): dot((i * 97) % 540, (i * 151) % 960, 40, mixc(bg, paper, .25))
    phone(270, 540, 2.3)
    rect(110, 280, 430, 330, '#e6e2f2', 0, None); txt(270, 305, 'BEST FRIEND', 22, ink, 'impact')
    for text, me, t0, y in msgs:
        bubble(300 if me else 240, y, text, pop((n - t0) / .25), me, 30, 140)

def bedscene(n, m='sleep', hands=None, gaze=(0, 0)):
    bedroom(n)
    rect(-200, 640, 740, 1160, '#5b7bd6', 30)
    rect(40, 560, 220, 640, paper, 30)
    head(160, 590, .8, n, m, gaze)
    if hands: phone(300, 540, .55)
    rect(210, 600, 740, 760, '#5b7bd6', 30)
    rect(-200, 700, 740, 1160, '#5b7bd6', 30)

def hook(n):
    chat(n, [('Where are you?', False, 1.45, 420)])
    head(270, 860, .6, n, 'worry', gaze=(0, -14))
    if n < 1.45:
        for i in range(3): dot(225 + i * 30, 420 - 8 * abs(sin(n * 8 + i)), 9, '#8a86a0')

def reply(n):
    bedroom(n)
    rect(-200, 720, 740, 1160, '#5b7bd6', 30)
    actor(270, 520, 1.0, n, 'grin', [(-40, 60), (60, 60)], pj=True)
    phone(285, 640, .55)
    rect(-200, 790, 740, 1160, '#5b7bd6', 30)
    bubble(270, 230, '5 minutes away!', pop((n - 3.4) / .25), True, 30, 170)
    for i in range(3): line([(250 + i * 20, 760), (250 + i * 20, 770)], gold, 4)

def still_bed(n):
    bedscene(n, 'smile', True)
    label(270, 420, 'STILL IN BED', 62, red)
    k = (n * 2) % 1
    txt(380, 470 - 40 * k, 'z', 40 + 10 * k, paper, 'impact', ink, 3)

def ten_later(n):
    bedscene(n, 'squint', True)
    rect(330, 210, 510, 380, paper, 20); txt(420, 270, '+10', 60, red, 'impact', ink, 3); txt(420, 340, 'MIN', 30, ink, 'impact')
    bubble(220, 260, 'Almost there!', pop((n - 8.13) / .25), True, 26, 120)

def shower(n):
    rect(-200, -200, 740, 1160, '#bfe9ff', 0, None)
    for i in range(-3, 12):
        for j in range(0, 16): rect(i * 64, j * 64, i * 64 + 60, j * 64 + 60, '#d6f2ff', 6, None)
    rect(330, 80, 420, 110, '#a0a0b0', 8); rect(360, 110, 390, 140, '#a0a0b0', 4)
    for i in range(9):
        y = 150 + ((n * 900 + i * 97) % 500)
        line([(300 + i * 14, y), (296 + i * 14, y + 30)], '#4fb6ff', 6)
    actor(270, 470, .95, n, 'grin', [(-130, 200), (120, -20)], gaze=(10, -8), talk=True)
    for i in range(6): oval(140 + i * 50, 330 + 20 * sin(n * 6 + i), 22, 22, paper, '#a0c8ff', 3)
    phone(420, 380, .45)
    label(270, 820, 'IN THE SHOWER', 56, gold)
    bubble(270, 200, 'Almost there!', 1, True, 30, 150)

def twenty(n):
    bedroom(n)
    rect(330, 140, 510, 310, paper, 20); txt(420, 200, '+20', 60, red, 'impact', ink, 3); txt(420, 270, 'MIN', 30, ink, 'impact')
    actor(220, 480, .9, n, 'worry', [(-20, 300 + 20 * sin(n * 14)), (100, 40)], legs=20 * sin(n * 8), gaze=(10, 6))
    phone(320, 520, .5)
    bubble(270, 690, 'Parking now.', pop((n - 11.87) / .25), True, 30, 140)

def scooter(n):
    rect(-200, -200, 740, 1160, sky, 0, None)
    for i in range(4):
        x = (600 - (n * 300 + i * 220)) % 900 - 150
        rect(x, 300, x + 140, 640, ['#ff8fb1', '#ffca44', '#c094ff', '#7bd36a'][i], 10)
        for r in range(3): rect(x + 30, 340 + r * 90, x + 110, 400 + r * 90, '#e6f2ff', 6)
    rect(-200, 640, 740, 1160, '#8a8aa0', 0, None)
    speedlines(n, paper, 8, 120, 600, 90)
    b = 6 * sin(n * 20)
    actor(270, 420 + b, .8, n, 'worry', [(-60, 140), (60, 140)], gaze=(-12, 0), legs=10)
    rect(150, 740 + b, 400, 760 + b, red, 8); line([(370, 750 + b), (360, 560 + b)], ink, 12)
    for x in (170, 380): oval(x, 785 + b, 26, 26, ink); dot(x, 785 + b, 10, '#a0a0b0')
    label(270, 200, 'NO CAR', 70, red)

def diner(n, door=0):
    rect(-200, -200, 740, 1160, '#ffb27a', 0, None)
    rect(20, 120, 520, 820, '#e85d5d', 12)
    rect(60, 160, 480, 260, paper, 16); txt(270, 210, 'DINER', 64, red, 'impact', ink, 3)
    rect(180, 400, 360, 820, '#7a3f2a', 10); rect(195, 420, 345, 600, '#bfe9ff', 6)
    rect(-200, 820, 740, 1160, '#8a8aa0', 0, None)

def run_in(n):
    diner(n)
    speedlines(n, paper, 10, 300, 900, 120)
    x = lerp(-60, 270, ease((n - 14.5) / 1.4))
    s = sin(n * 18)
    actor(x, 520, .8, n, 'shock', [(-130 * s, 200), (130 * s, 200)], gaze=(12, 0), legs=40 * s)

def panting(n):
    diner(n)
    actor(270, 470, 1.05, n, 'worry', [(-60, 280), (60, 280)], gaze=(0, -6), talk=True)
    sweat(380, 400, n, .7); sweat(150, 420, n + .3, .6)
    label(270, 330 + 8 * sin(n * 10), 'HUFF... HUFF...', 46, paper)

def leaving(n):
    chat(n, [('Parking now.', True, -9, 400), ('Leaving my', False, 18.84, 520), ('house now.', False, 19.1, 590)], '#ffb27a')

def stare(n):
    diner(n)
    actor(270, 460, 1.2, n, 'flat', [(-60, 200), (90, 120)], gaze=(0, 0))
    phone(270 + 90 * 1.2, 460 + 90 * 1.2, .45)

def hud(n):
    hudbadge(105, 62, 'MINUTES LATE', str(late(n)), 1, red if late(n) > 30 else '#e08a2e', 92)
    if n < 2.3:
        title(n, ['WHAT IF YOU SAID', '"5 MINUTES AWAY"?'], .05, y=178, sizes=[46, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (2.3, reply, (1.15, 270, 480)),
    (4.75, still_bed, (1, 270, 480)),
    (6.45, ten_later, (1.1, 270, 460)),
    (8.85, shower, (1, 270, 480)),
    (10.35, twenty, (1, 270, 480)),
    (12.85, scooter, (1, 270, 480)),
    (14.5, run_in, (1, 270, 480)),
    (16.4, panting, (1.1, 270, 460)),
    (17.55, leaving, (1.05, 270, 520)),
    (19.75, stare, (1.15, 270, 460)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.3, 5.1, 6.0, 7.0, 8.0, 9.0, 10.0, 10.8, 11.6, 12.6, 13.6, 14.6, 15.6, 16.6, 17.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=18.84, test='test' in sys.argv, sheet_times=times, hud=hud)
