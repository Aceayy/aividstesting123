"""Ep24: What if you sent a text to the family group chat by mistake?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If You Texted the Family Group Chat by Mistake'
MSG = "Mom's cooking is so bad today"

def panic(n): return int(n * 1.5) if n < 4.8 else min(100, int(7 + (n - 4.8) * 10))

def screen(n, header='BEST FRIEND', hc='#e6e2f2', typed=None, sent=False, seen=0, typing=False):
    rect(-200, -200, 740, 1160, '#3a3a50', 0, None)
    rect(40, 70, 500, 940, ink, 40)
    rect(56, 100, 484, 910, '#f4f1ff', 26, None)
    rect(56, 100, 484, 180, hc, 26, None)
    txt(310, 140, header, 32, ink, 'impact')
    if typed is not None:
        rect(70, 820, 470, 890, paper, 20, ink, 4)
        t = MSG[:typed]
        txt(270, 855, t + ('|' if int(n * 4) % 2 else ''), 22, ink, 'arialbd')
    if sent:
        bubble(280, 420, MSG, 1, True, 22, 190)
        if seen:
            txt(380, 470, 'Seen by ' + str(seen), 20, '#8a86a0', 'arialbd')
    if typing:
        rect(70, 560, 260, 620, '#e6e2f2', 26, None)
        for i in range(3): dot(120 + i * 45, 590 - 10 * abs(sin(n * 6 + i)), 12, '#8a86a0')
        txt(165, 650, 'Mom is typing...', 22, '#8a86a0', 'arialbd')

def hook(n):
    bedroom(n)
    actor(270, 470, 1.0, n, 'grin', [(-30, 160 + 10 * sin(n * 20)), (40, 160 - 10 * sin(n * 20))], gaze=(0, 12))
    phone(275, 640, .5)
    label(270, 820, 'TYPING...', 56, paper)

def type1(n): screen(n, typed=int(clamp((n - 2.1) / 2.6) * len(MSG)))
def type2(n):
    screen(n, typed=None if n > 4.6 else int(clamp((n - 2.1) / 2.6) * len(MSG)), sent=n > 4.6)

def family(n):
    k = ease((n - 4.75) / .4)
    screen(n, 'FAMILY CHAT', mixc('#e6e2f2', '#ff8a8a', k), sent=True)
    if k > .5:
        for i, r in enumerate((5, 4, 1)): head(170 + i * 100, 270, .25, n, 'smile', role=r)
        label(270, 640, 'WRONG CHAT', 70, red)

def shock(n):
    bedroom(n)
    head(270, 480, 1.5, n, 'shock', gaze=(0, 10))
    phone(270, 820, .6)

def unsend(n):
    screen(n, 'FAMILY CHAT', '#ff8a8a', sent=True)
    rect(260, 470, 470, 560, paper, 16, ink, 4)
    txt(365, 515, 'UNSEND', 32, red, 'impact')
    oval(450, 540 + 10 * sin(n * 10), 34, 30, ROLES[0][0], ink, 4)

def too_late(n):
    screen(n, 'FAMILY CHAT', '#ff8a8a', sent=True, seen=3)
    label(270, 650, 'TOO LATE', 90, red)

def seen(n):
    screen(n, 'FAMILY CHAT', '#ff8a8a', sent=True, seen=3)
    for i, (r, nm) in enumerate(((5, 'MOM'), (4, 'DAD'), (1, 'SIS'))):
        k = pop((n - 9.5 - i * .25) / .25)
        if k > 0:
            head(150 + i * 120, 640, .35 * k + .01, n, 'shock', role=r)
            txt(150 + i * 120, 720, nm, 26, ink, 'impact')
    label(270, 290, 'SEEN BY 3', 64, red)

def typing1(n):
    screen(n, 'FAMILY CHAT', '#ff8a8a', sent=True, seen=3, typing=True)

def sweating(n):
    bedroom(n)
    actor(270, 470, 1.0, n, 'worry', [(-30, 160), (40, 160)], gaze=(0, 12))
    phone(275, 640, .5)
    sweat(390, 420, n, .9); sweat(150, 430, n + .3, .8)
    label(270, 210, 'STILL TYPING...', 60, gold)

def toast(n):
    rect(-200, -200, 740, 1160, '#ffe0b0', 0, None)
    rect(-200, 600, 740, 1160, '#b0673f', 10)
    oval(270, 640, 200, 60, paper, ink, 6)
    rect(190, 560, 350, 650, '#e8b56a', 20, ink, 6)
    rect(205, 575, 335, 640, '#f4d08a', 14, None)
    label(270, 300, 'DINNER:', 70, paper)
    label(270, 390, 'ONE PLAIN TOAST', 54, gold)

def dinner(n):
    rect(-200, -200, 740, 1160, '#ffe0b0', 0, None)
    actor(400, 470, .85, n, 'smile', [(-130, 230), (120, 230)], role=5, gaze=(-12, 0))
    actor(140, 520, .8, n, 'flat', [(-110, 230), (120, 120 - 20 * abs(sin(n * 6)))], gaze=(10, 0), talk=True)
    rect(-200, 700, 740, 1160, '#b0673f', 10)
    rect(150, 640, 260, 700, '#e8b56a', 14, ink, 5)
    oval(400, 720, 120, 30, paper, ink, 5); dot(380, 710, 20, red); dot(420, 712, 20, grass)

def hud(n):
    p = panic(n)
    hudbadge(105, 62, 'PANIC', f'{p}%', 1, red if p > 40 else '#e08a2e', 80)
    if n < 2.1:
        title(n, ['WHAT IF YOU TEXTED', 'THE WRONG CHAT?'], .05, y=178, sizes=[44, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.05, 270, 520)),
    (2.1, type1, (1, 270, 480)),
    (3.5, type2, (1.0, 270, 480)),
    (4.75, family, (1, 270, 480)),
    (6.3, shock, (1, 270, 480)),
    (7.4, unsend, (1.0, 270, 480)),
    (8.6, too_late, (1, 270, 480)),
    (9.4, seen, (1, 270, 480)),
    (11.0, typing1, (1.0, 270, 480)),
    (12.3, sweating, (1, 270, 480)),
    (14.1, toast, (1, 270, 480)),
    (15.8, dinner, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2, 9.0, 9.8, 10.6, 11.4, 12.2, 13.0, 13.8, 14.6, 15.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=15.12, test='test' in sys.argv, sheet_times=times, hud=hud)
