"""Ep41: What if your little brother copied everything you said?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Little Brother Copied Everything You Said'
BRO = 4
COPIES = [0.5, 1.6, 2.6, 4.83, 7.6, 9.92]

def copies(n): return sum(1 for c in COPIES if n >= c)

def pair(n, mx='smile', bx='smile', ma=None, ba=None, mt=False, bt=False, my=480, s=.85):
    bedroom(n)
    actor(150, my, s, n, mx, ma, gaze=(14, 0), talk=mt)
    actor(400, my + 40, s * .85, n, bx, ba, role=BRO, gaze=(-14, 0), talk=bt)

def hook(n):
    up = sin(n * 5) > 0
    a = [(-120, 230), (140, -120 if up else 230)]
    b = [(-140, -120 if (sin((n - .25) * 5) > 0) else 230), (120, 230)]
    pair(n, 'grin', 'grin', a, b)
    label(270, 900, 'COPY... COPY...', 64, gold)

def heads(n):
    bedroom(n)
    f = ['shock', 'angry', 'grin', 'squint'][int(n * 2.5) % 4]
    g = ['shock', 'angry', 'grin', 'squint'][int((n - .2) * 2.5) % 4]
    head(150, 520, .95, n, f, gaze=(14, 0))
    head(400, 520, .85, n, g, gaze=(-14, 0), role=BRO)
    label(270, 820, 'COPYCAT', 90, red)

def say_max(n):
    pair(n, 'angry', 'flat', [(-120, 230), (180, 40)], None, mt=True)
    bubble(180, 250, 'Stop copying me.', pop((n - 3.4) / .25), True, 32, 190)

def say_bro(n):
    pair(n, 'flat', 'angry', None, [(-180, 40), (120, 230)], bt=True)
    bubble(360, 250, 'Stop copying me.', pop((n - 4.85) / .25), False, 32, 190)

def quiet(n, who):
    bedroom(n)
    role = 0 if who == 0 else BRO
    actor(270, 470, 1.0, n, 'flat', [(-60, 160), (60, 160)], role=role, gaze=(0, 0))
    tr(270, 470, 1.0); line([(-30, 57), (30, 57)], ink, 8); tr()
    label(270, 200, 'YOU GO QUIET' if who == 0 else 'HE GOES QUIET', 64, paper)

def quiet_me(n): quiet(n, 0)
def quiet_him(n): quiet(n, 1)

def blink(n, who, t0):
    rect(-200, -200, 740, 1160, '#e9d9ff', 0, None)
    m = 'squint' if t0 < n < t0 + .35 else 'flat'
    head(270, 480, 1.5, n, m, gaze=(0, 0), role=0 if who == 0 else BRO)
    label(270, 830, 'BLINK.' if who == 0 else 'BLINKS.', 100, ink if False else paper)

def blink_me(n): blink(n, 0, 9.3)
def blink_him(n): blink(n, 1, 10.2)

def bulb(x, y, s):
    tr(x, y, s)
    for i in range(8): line([(70 * cos(i * pi / 4), 70 * sin(i * pi / 4)), (100 * cos(i * pi / 4), 100 * sin(i * pi / 4))], gold, 8)
    oval(0, 0, 50, 50, gold, ink, 6); rect(-22, 44, 22, 80, '#a0a0b0', 6)
    tr()

def outsmart(n):
    bedroom(n)
    head(270, 540, 1.3, n, 'grin', gaze=(14, 0))
    bulb(270, 260, pop((n - 11.4) / .25) + .01)
    label(270, 840, 'OUTSMART HIM', 70, gold)

def potato(x, y, s):
    tr(x, y, s)
    oval(0, 0, 90, 60, '#c9955a', ink, 6)
    for a, b in [(-40, -10), (20, 15), (50, -20), (-10, 25)]: dot(a, b, 6, '#8a5a2a')
    for i in range(3): curve((-30 + i * 30, -80), (-20 + i * 30, -100), (-30 + i * 30, -120), '#9fe08a', 5)
    tr()

def potato_line(n):
    pair(n, 'grin', 'flat', [(-120, 230), (180, 40)], None, mt=True)
    bubble(270, 230, 'I am a big smelly potato.', pop((n - 12.8) / .25), True, 30, 245)
    if n > 13.8: potato(270, 360, pop((n - 13.8) / .25) * 1.1 + .01)

def points(n):
    bedroom(n)
    actor(330, 470, 1.0, n, 'grin', [(-260, 40), (130, 230)], role=BRO, gaze=(-14, 0))
    head(70, 560, .6, n, 'shock', gaze=(14, 0))
    label(270, 200, 'HE POINTS', 70, paper)

def said_it(n):
    bedroom(n)
    actor(270, 470, 1.0, n, 'grin', [(-200, 40), (130, 230)], role=BRO, gaze=(0, 0), talk=True)
    bubble(270, 230, 'Ha. You said it.', pop((n - 17.0) / .25), False, 34, 180)

def ending(n):
    rect(-200, -200, 740, 1160, '#ffd9f0', 0, None)
    head(270, 460, 1.3, n, 'flat', gaze=(0, 0))
    potato(270, 760, 1.0)
    for i in range(3): curve((400 + i * 22, 320), (412 + i * 22, 350), (400 + i * 22, 380), ink, 5)
    label(270, 180, 'BIG SMELLY POTATO', 56, '#c9955a')

def hud(n):
    hudbadge(105, 62, 'COPIES', str(copies(n)) if n < 15.0 else 'WIN: BRO', 1, red, 90)
    if n < 3.1:
        title(n, ['WHAT IF YOUR BROTHER', 'COPIED EVERYTHING?'], .05, y=178, sizes=[42, 44], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (1.6, heads, (1, 270, 480)),
    (3.3, say_max, (1, 270, 480)),
    (4.8, say_bro, (1, 270, 480)),
    (6.4, quiet_me, (1, 270, 480)),
    (7.5, quiet_him, (1, 270, 480)),
    (8.9, blink_me, (1, 270, 480)),
    (9.8, blink_him, (1, 270, 480)),
    (11.1, outsmart, (1, 270, 480)),
    (12.7, potato_line, (1, 270, 480)),
    (14.9, points, (1, 270, 480)),
    (16.8, said_it, (1, 270, 480)),
    (18.0, ending, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.4, 5.2, 6.0, 6.8, 7.6, 8.4, 9.2, 10.0, 10.8, 11.6, 12.4, 13.2, 14.0, 15.0, 16.0]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.4, test='test' in sys.argv, sheet_times=times, hud=hud)
