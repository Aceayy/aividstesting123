"""Ep122: What if you forgot to mute in online class?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If You Forgot to Mute in Online Class'
STOP = 10.0
NOTE = 8.45

def volume(n):
    if n < 1.4: return int(80 + 15 * sin(n * 9))
    if n < 6.1: return 20
    if n < 10.0: return min(110, int(40 + (n - 6.1) * 18 + 6 * sin(n * 11)))
    return 0

def staring(n):
    if n < 1.4: return min(30, int(n * 22))
    if n < STOP: return 0
    return min(30, int((n - STOP) * 25))

def micicon(x, y, s, on=True):
    oval(x, y, 60 * s, 60 * s, grass if on else red)
    rect(x - 14 * s, y - 34 * s, x + 14 * s, y + 10 * s, paper, 14, None)
    curve((x - 26 * s, y), (x, y + 30 * s), (x + 26 * s, y), paper, 6)
    line([(x, y + 22 * s), (x, y + 36 * s)], paper, 6)
    if not on: line([(x - 40 * s, y - 40 * s), (x + 40 * s, y + 40 * s)], paper, 10)

def notes(n, x=380, y=340):
    for i in range(4):
        u = (n * 1.2 + i * .25) % 1
        txt(x + 60 * u + 20 * sin(n * 5 + i), y - 200 * u, '♪', 46, [gold, pink, sky, paper][i])

def grid(n, m='shock', rows=3, cols=3, x0=20, y0=170, w=500, h=640):
    tw, th = w / cols, h / rows
    rs = [0, 1, 2, 3, 4, 5, 1, 2, 4, 0, 5, 3]
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * tw, y0 + r * th
            rect(x + 4, y + 4, x + tw - 4, y + th - 4, ['#cfe8ff', '#ffd9c7', '#d6f2ef', '#e8dcff'][(r + c) % 4], 10, ink, 4)
            role = rs[(r * cols + c) % len(rs)]
            head(x + tw / 2, y + th / 2 + 6 * sin(n * 3 + r + c) * (m != 'shock'), min(tw, th) / 300, n, m, role=role)

def bedroom_desk(n):
    bedroom(n)
    desk(720)

def hook(n):
    bedroom_desk(n)
    actor(270, 470, .9, n, 'grin', [(-120, 230), (150, -40 + 20 * sin(n * 8))], talk=True)
    micicon(450, 360, .9, True)
    notes(n, 100, 400)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 900, 'MIC ON', 130 * k + 1, grass)

def grid1(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    grid(n, 'shock')

def teacher(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    rect(20, 200, 520, 760, '#cfe8ff', 14, ink, 5)
    oval(270 + 51 * 1.3, 470 - 144 * 1.3, 56 * 1.3, 52 * 1.3, ROLES[3][1])
    head(270, 470, 1.3, n, 'smile', role=3, talk=True)
    k = pop((n - 3.2) / .25)
    if k > 0: bubble(270, 840, 'AND SO THE ATOMS', k, False, 30, 220)

def thinkmuted(n):
    bedroom_desk(n)
    actor(270, 470, .9, n, 'smile', [(-120, 230), (120, 230)])
    k = pop((n - 4.5) / .25)
    if k > 0:
        bubble(270, 250, 'MIC IS OFF', k, True, 32, 180)
    micicon(440, 380, .7 * max(.01, k), False) if k > 0 else None

def singing(n):
    bedroom_desk(n)
    a = 20 * sin(n * 8)
    actor(270, 460 + 10 * sin(n * 8), .9, n, 'grin', [(-120, 230), (100, -30 + a)], talk=True)
    rect(270 + 100 * .9 - 14, 460 - 30 * .9 + a, 270 + 100 * .9 + 14, 460 - 30 * .9 + a + 80, '#c879ff', 8)
    oval(270 + 100 * .9, 460 - 30 * .9 + a - 10, 30, 26, ink)
    notes(n)
    k = pop((n - 6.3) / .25)
    if k > 0: label(270, 900, 'FAVORITE SONG', 90 * k + 1, pink)

def loud(n):
    rect(-200, -200, 740, 1160, '#ffd36a', 0, None)
    for i in range(4):
        r = 80 + i * 70 + (n * 200) % 70
        oval(270, 480, r, r, None, red, 8)
    head(270, 480, 1.0, n, 'grin', talk=True)
    k = pop((n - 7.95) / .2)
    if k > 0: label(270, 880, 'LOUD', 160 * k + 1, red)

def highnote(n):
    rect(-200, -200, 740, 1160, '#c879ff', 0, None)
    head(270, 520, 1.5, n, 'sleep', gaze=(0, -16), talk=True)
    notes(n, 380, 300)
    burst(270, 300, (n - NOTE) * 2, gold)
    k = pop((n - NOTE) / .25)
    if k > 0: label(270, 880, 'HIGH NOTE', 120 * k + 1, gold)

def frozen(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    grid(n, 'shock')
    k = pop((n - STOP) / .2)
    if k > 0: label(270, 900, 'SILENCE', 120 * k + 1, paper)

def thirty(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    grid(n, 'squint', 6, 5, 10, 160, 520, 680)
    k = pop((n - 11.1) / .25)
    if k > 0: label(270, 900, 'THIRTY FACES', 100 * k + 1, red)

def micgreen(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    micicon(270, 480, 3.0 + .1 * sin(n * 10), True)
    k = pop((n - 12.9) / .25)
    if k > 0: label(270, 880, 'NEVER MUTED', 100 * k + 1, grass)

def nicevoice(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    rect(20, 200, 520, 760, '#cfe8ff', 14, ink, 5)
    oval(270 + 51 * 1.3, 470 - 144 * 1.3, 56 * 1.3, 52 * 1.3, ROLES[3][1])
    head(270, 470, 1.3, n, 'grin', role=3, talk=True)
    k = pop((n - 14.4) / .25)
    if k > 0: bubble(270, 840, 'NICE VOICE', k, False, 34, 200)

def again(n):
    rect(-200, -200, 740, 1160, '#2a2a40', 0, None)
    rect(20, 200, 520, 760, '#cfe8ff', 14, ink, 5)
    oval(270 + 51 * 1.3, 470 - 144 * 1.3, 56 * 1.3, 52 * 1.3, ROLES[3][1])
    head(270, 470, 1.3, n, 'grin', role=3, talk=True)
    k = pop((n - 16.0) / .25)
    if k > 0: bubble(270, 840, 'ONE MORE TIME', k, False, 34, 220)

def shocked(n):
    bedroom_desk(n)
    actor(270, 470, .9, n, 'shock', [(-150, -60), (150, -60)])
    for i in range(3): sweat(170 + 100 * i, 340, n + i)
    micicon(450, 250, .8, True)

def endshot(n):
    rect(-200, -200, 740, 1160, '#c879ff', 0, None)
    head(270, 480, 1.5, n, 'flat')
    label(270, 870, 'ENCORE', 140, gold)

def hud(n):
    hudbadge(115, 62, 'VOLUME', '%d DB' % volume(n), 1, red, 90)
    hudbadge(425, 62, 'STARING', str(staring(n)), 1, sea, 90)
    if n < 2.6:
        title(n, ['WHAT IF YOU FORGOT TO', 'MUTE IN ONLINE CLASS?'], .05, y=178, sizes=[36, 34], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, grid1, (1, 270, 480)),
    (2.6, teacher, (1, 270, 480)),
    (4.3, thinkmuted, (1, 270, 480)),
    (6.0, singing, (1, 270, 480)),
    (7.9, loud, (1, 270, 480)),
    (8.4, highnote, (1, 270, 480)),
    (9.9, frozen, (1, 270, 480)),
    (11.0, thirty, (1, 270, 480)),
    (12.7, micgreen, (1, 270, 480)),
    (14.2, nicevoice, (1, 270, 480)),
    (15.8, again, (1, 270, 480)),
    (17.3, shocked, (1, 270, 480)),
    (18.2, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.3, 2.4, 3.4, 4.3, 5.3, 6.1, 7.0, 7.5, 8.3, 9.0, 9.8, 10.6, 11.3, 12.1, 12.8, 13.5, 14.2, 15.3, 16.1]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'sneak', punch_n=STOP, test='test' in sys.argv, sheet_times=times, hud=hud)
