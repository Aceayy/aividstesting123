"""Ep53: What if you opened a present in front of the whole family?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Opened a Present in Front of Everyone'
GRAN = 3
ROLES[GRAN] = (ROLES[GRAN][0], '#d8d4e4', '#9a6aff', '#6a4ac0')
WRAP = red

def hype(n):
    if n < 8.3: return min(100, int(50 + n * 7))
    if n < 14.15: return 3
    return 999

def present(x, y, s, n, lid=0, inside=None):
    if inside: inside()
    rect(x - 120 * s, y - 80 * s, x + 120 * s, y + 100 * s, WRAP, 10 * s)
    rect(x - 15 * s, y - 80 * s, x + 15 * s, y + 100 * s, gold, 0, None)
    ly = y - 90 * s - 900 * s * lid
    rect(x - 135 * s, ly - 30 * s, x + 135 * s, ly + 10 * s, '#d8363a', 8 * s)
    rect(x - 15 * s, ly - 30 * s, x + 15 * s, ly + 10 * s, gold, 0, None)
    oval(x - 30 * s, ly - 50 * s, 30 * s, 20 * s, gold); oval(x + 30 * s, ly - 50 * s, 30 * s, 20 * s, gold)

def living(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], '#f5c993', 8)
    rect(-200, 780, 740, 1160, '#c9805a', 0)
    for i in range(6): dot(20 + i * 100, 330, 10, [red, gold, sea, lilac, pink, grass][i])
    line([(-20, 325), (560, 335)], ink, 3)

def sock(x, y, s, c=lilac):
    rect(x - 30 * s, y - 100 * s, x + 30 * s, y + 30 * s, c, 10 * s)
    oval(x + 20 * s, y + 30 * s, 50 * s, 32 * s, c)
    for i in range(3): line([(x - 30 * s, y - 80 * s + i * 25 * s), (x + 30 * s, y - 80 * s + i * 25 * s)], paper, int(6 * s) + 1)

def controller(x, y, s, n):
    for i in range(8):
        a = i * pi / 4 + n
        line([(x + 130 * s * cos(a), y + 130 * s * sin(a)), (x + 190 * s * cos(a), y + 190 * s * sin(a))], gold, 10)
    oval(x - 70 * s, y + 10 * s, 60 * s, 55 * s, '#55506e'); oval(x + 70 * s, y + 10 * s, 60 * s, 55 * s, '#55506e')
    rect(x - 90 * s, y - 40 * s, x + 90 * s, y + 30 * s, '#55506e', 30 * s)
    rect(x - 80 * s, y - 10 * s, x - 40 * s, y, paper, 2, None); rect(x - 65 * s, y - 25 * s, x - 55 * s, y + 15 * s, paper, 2, None)
    for dx, dy, c in [(55, -15, red), (75, 0, sea), (55, 15, gold)]: dot(x + dx * s, y + dy * s, 9 * s, c)

def fam_heads(n, face='grin', y=300):
    for i, (r, hat) in enumerate([(2, True), (5, False), (GRAN, False), (4, False)]):
        x = 70 + i * 133
        head(x, y + 8 * sin(n * 3 + i), .42, n, face, gaze=(0, 14), role=r, hat=hat)

def hook(n):
    living(n)
    actor(270, 560, .7, n, 'grin', [(-120, 230), (120, 230)])
    present(270 + 12 * sin(n * 14), 790, .85, n)

def watching(n):
    rect(-200, -200, 740, 1160, '#ffd9a8', 0, None)
    for i, r in enumerate([2, 5, GRAN, 4]):
        x = 140 + (i % 2) * 260; y = 360 + (i // 2) * 330
        head(x, y, .8, n, 'flat', gaze=(0, 0), role=r, hat=(r == 2))
    k = pop((n - 3.4) / .25)
    if k > 0: label(270, 880, 'EVERYONE IS WATCHING', 52 * k + 1, red)

def smile(n):
    rect(-200, -200, 740, 1160, '#fff0c4', 0, None)
    head(270, 460, 1.3, n, 'grin', gaze=(0, 10))
    present(270, 840, .7, n)
    k = pop((n - 4.9) / .25)
    if k > 0: label(270, 180 + 60, 'SMILE FIRST', 70 * k + 1, grass)

def smile2(n):
    living(n)
    fam_heads(n, 'smile', 250)
    actor(270, 560, .7, n, 'grin', [(-120, 160), (120, 160)])
    present(270, 720, .85, n)
    label(270, 880, "YOU HAVEN'T SEEN IT YET", 46, paper)

def open_(n):
    living(n)
    u = ease(clamp((n - 7.3) / .6))
    present(270, 620, 1.3, n, lid=u)
    if u > .3:
        for i in range(6): star(120 + i * 60, 420 - 60 * u + 20 * sin(i), 18)
    label(270, 900, 'OPEN THE BOX', 64, paper)

def socks(n):
    living(n)
    present(270, 680, 1.3, n, lid=1, inside=lambda: (sock(220, 560, 1.1, lilac), sock(320, 570, 1.1, sea)))
    k = pop((n - 8.4) / .25)
    if k > 0: label(270, 240, "IT'S SOCKS", 84 * k + 1, '#9a6aff')

def wow(n):
    rect(-200, -200, 740, 1160, '#fff0c4', 0, None)
    head(270, 520, 1.2, n, 'grin', gaze=(0, 0), talk=True)
    sweat(430, 420, n)
    sock(110, 820, .9, lilac); sock(430, 820, .9, sea)
    k = pop((n - 10.2) / .25)
    bubble(270, 240, 'Wow, I love it.', k, True, 36, 210)

def proud(n):
    living(n)
    fam_heads(n, 'grin', 380)
    for i in range(4): txt(70 + i * 133, 220 + 10 * sin(n * 6 + i), '♥' if False else '!', 1, paper)
    actor(270, 650, .55, n, 'grin', [(-150, -40), (150, -40)])
    sock(140, 560, .6, lilac); sock(400, 560, .6, sea)
    label(270, 240, 'FAKE SMILE: 100%', 50, gold)

def grandma(n):
    living(n)
    actor(330, 480, .85, n, 'smile', [(-200, 120), (130, 230)], role=GRAN, talk=True, gaze=(-14, 0))
    for d in (-1, 1): oval(330 + d * 45 * .85, 480, 30, 26, None, ink, 5)
    k = pop((n - 12.6) / .25)
    bubble(270, 220 + 40, 'Look underneath.', k, False, 34, 220)
    label(140, 870, 'GRANDMA', 52, paper)

def game(n):
    living(n)
    u = ease(clamp((n - 14.2) / .5))
    present(270, 720, 1.3, n, lid=1, inside=lambda: controller(270, 620 - 120 * u, 1.0, n))
    sock(140 - 200 * u, 520 - 200 * u, 1.0, lilac)
    sock(400 + 200 * u, 520 - 200 * u, 1.0, sea)
    k = pop((n - 14.6) / .25)
    if k > 0: label(270, 240, 'A VIDEO GAME!', 76 * k + 1, gold)

def jump(n):
    living(n)
    hop = abs(sin(n * 8)) * 90
    actor(270, 470 - hop, .8, n, 'shock', [(-60, -150), (60, -150)])
    controller(270, 200 - hop, .55, n)
    fam_heads(n, 'grin', 860)
    sock(80, 650, .7, lilac)

def hud(n):
    h = hype(n)
    hudbadge(115, 62, 'HYPE', f'{h}%', 1, grass if h > 50 else red, 90)
    if n < 3.25:
        title(n, ['WHAT IF YOU OPENED A GIFT', 'IN FRONT OF EVERYONE?'], .05, y=178, sizes=[34, 42], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 520)),
    (1.6, hook, (1.12, 270, 540)),
    (3.25, watching, (1, 270, 480)),
    (4.7, smile, (1, 270, 480)),
    (5.9, smile2, (1, 270, 480)),
    (7.0, open_, (1, 270, 480)),
    (8.25, socks, (1, 270, 480)),
    (9.55, wow, (1, 270, 480)),
    (10.9, proud, (1, 270, 480)),
    (12.0, grandma, (1, 270, 480)),
    (14.1, game, (1, 270, 480)),
    (15.6, jump, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.4, 7.0, 7.6, 8.4, 9.2, 9.8, 10.4, 11.0, 11.8, 12.6, 13.4, 14.2]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=14.2, test='test' in sys.argv, sheet_times=times, hud=hud)
