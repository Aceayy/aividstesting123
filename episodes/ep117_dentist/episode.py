"""Ep117: What if the dentist asked you questions with his hands in your mouth?  python episode.py [test]   (voice pending: timings estimated)"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
from kit import *
from sets import *

TITLE = 'What If the Dentist Asked You Questions with His Hands in Your Mouth'
GARGLE = 13.2
ROLES.append(('#e7b48a', '#6b4a2f', '#f4f4f4', '#7fb8e8'))
DOC = len(ROLES) - 1
SILVER = '#c8d0e0'

def tools(n):
    if n < 1.4: return 3
    return sum(1 for t in (6.3, 7.8, 8.8) if n >= t)

def chairmin(n): return 1 + int(n * 2.5)

def clinic(n):
    rect(-200, -200, 740, 1160, '#d6f2ef', 0, None)
    for i in range(-2, 10): line([(i * 90, -200), (i * 90, 1160)], '#c4ebe6', 6)
    rect(-200, 780, 740, 1160, '#9fc8d8', 0, None)

def doc(x, y, s, n, m='grin', hands=None, talk=False):
    actor(x, y, s, n, m, hands, role=DOC, talk=talk)
    oval(x, y - 105 * s, 34 * s, 34 * s, SILVER, ink, 4)
    dot(x, y - 105 * s, 12 * s, paper)

def tool(x0, y0, x1, y1, kind):
    line([(x0, y0), (x1, y1)], ink, 16)
    line([(x0, y0), (x1, y1)], SILVER, 10)
    if kind == 'mirror': oval(x1, y1, 18, 18, '#cfe8ff', ink, 4)
    if kind == 'hook': curve((x1, y1), (x1 + 20, y1 + 10), (x1 + 10, y1 + 30), ink, 6)
    if kind == 'vac':
        rect(x1 - 12, y1 - 12, x1 + 12, y1 + 12, '#7fb8e8', 4, ink, 4)

def mouthface(n, k=None, wig=0.0):
    k = tools(n) if k is None else k
    head(270, 420, 1.6, n, 'shock', gaze=(0, 12))
    mx, my = 270, 420 + 58 * 1.6
    ends = [('mirror', 560, 560), ('hook', 540, 720), ('vac', 20, 720)]
    for i in range(k):
        kind, ex, ey = ends[i]
        w = 8 * sin(n * 14 + i) * (1 + wig)
        tool(ex, ey, mx + (-20 + 20 * i) + w, my - 4 + w * .5, kind)

def hook(n):
    clinic(n)
    mouthface(n, 3, 1)
    k = pop((n - .1) / .25)
    if k > 0: label(270, 880, 'OPEN WIDE', 110 * k + 1, sea)

def docclose(n):
    clinic(n)
    doc(270, 430, 1.0, n, 'grin', [(-150, 220), (160, -40)])
    tool(270 + 160, 430 - 40, 270 + 200, 300, 'mirror')

def chairwalk(n):
    clinic(n)
    rect(260, 560, 520, 640, '#7fb8e8', 20)
    rect(440, 380, 520, 600, '#7fb8e8', 20)
    x = 80 + 160 * clamp((n - 2.8) / 1.2)
    actor(x, 470, .75, n, 'worry', gaze=(16, 0), legs=15 * sin(n * 10))
    doc(450, 420, .7, n, 'grin', [(-140, 100), (130, 220)])

def lieback(n):
    clinic(n)
    u = ease((n - 4.2) / 1.0)
    rect(40, 560, 500, 640, '#7fb8e8', 20)
    tr(470, 600, 1); poly([(-40 - 200 * u, -230 + 180 * u), (40 - 200 * u, -230 + 180 * u), (40, 0), (-40, 0)], '#7fb8e8'); tr()
    head(lerp(470, 300, u), lerp(380, 500, u), .7, n, 'worry', gaze=(0, -12))
    rect(120, 520, 440, 600, ROLES[0][2], 30)
    k = pop((n - 4.6) / .25)
    if k > 0: label(270, 880, 'BIG CHAIR', 110 * k + 1, sea)

def mirror(n):
    clinic(n)
    mouthface(n)
    k = pop((n - 6.4) / .25)
    if k > 0: label(270, 880, 'MIRROR', 120 * k + 1, sky)

def scraper(n):
    clinic(n)
    mouthface(n)
    k = pop((n - 7.9) / .25)
    if k > 0: label(270, 880, 'SCRAPER', 120 * k + 1, red)

def vacuum(n):
    clinic(n)
    mouthface(n)
    for i in range(3): oval(80 - 30 * ((n * 3 + i * .33) % 1) * 3, 700 - 20 * i, 10, 10, '#cfe8ff', ink, 3)
    k = pop((n - 8.9) / .25)
    if k > 0: label(270, 880, 'SLURP', 140 * k + 1, sea)

def asks(n):
    clinic(n)
    doc(270, 470, .95, n, 'grin', [(-150, 220), (150, 220)], talk=True)
    k = pop((n - 10.1) / .25)
    if k > 0: bubble(270, 230, "SO HOW'S SCHOOL", k, False, 34, 230)

def answer(n):
    clinic(n)
    mouthface(n, 3, 2)
    sweat(430, 300, n)
    k = pop((n - 12.0) / .25)
    if k > 0: label(270, 880, 'TRY TO TALK', 100 * k + 1, gold)

def gargle(n):
    clinic(n)
    mouthface(n, 3, 3)
    k = pop((n - GARGLE) / .2)
    if k > 0: bubble(270, 200, 'GHLAGHLAGH', k, True, 38, 230)
    for i in range(4): oval(240 + 20 * i, 520 - ((n * 2 + i * .25) % 1) * 200, 12, 12, '#cfe8ff', ink, 3)

def nods(n):
    clinic(n)
    doc(270, 470 + 20 * abs(sin(n * 8)), .95, n, 'smile', [(-150, 220), (150, 220)])
    k = pop((n - 15.1) / .25)
    if k > 0: label(270, 880, 'MM HMM', 130 * k + 1, sea)

def followup(n):
    clinic(n)
    doc(200, 470, .85, n, 'grin', [(-150, 220), (160, 60)], talk=True)
    tool(200 + 160 * .85, 470 + 60 * .85, 520, 620, 'hook')
    k = pop((n - 16.6) / .25)
    if k > 0: bubble(270, 220, 'AND YOUR GRADES', k, False, 34, 240)

def endshot(n):
    clinic(n)
    mouthface(n, 3, .5)
    label(270, 880, 'SEND HELP', 120, red)

def hud(n):
    hudbadge(115, 62, 'IN THE CHAIR', '%d MIN' % chairmin(n), 1, sea, 90)
    hudbadge(425, 62, 'TOOLS IN MOUTH', str(tools(n)), 1, red, 90)
    if n < 3.65:
        title(n, ['WHAT IF THE DENTIST', 'ASKED YOU QUESTIONS', 'MID CLEANING?'], .05, y=178, sizes=[36, 34, 38], cols=[paper, paper, gold])

SHOTS = [
    (0, hook, (1.0, 270, 480)),
    (1.4, docclose, (1, 270, 480)),
    (2.8, chairwalk, (1, 270, 480)),
    (4.0, lieback, (1, 270, 480)),
    (6.1, mirror, (1, 270, 480)),
    (7.6, scraper, (1, 270, 480)),
    (8.7, vacuum, (1, 270, 480)),
    (10.0, asks, (1, 270, 480)),
    (11.8, answer, (1, 270, 480)),
    (13.1, gargle, (1, 270, 480)),
    (14.9, nods, (1, 270, 480)),
    (16.4, followup, (1, 270, 480)),
    (18.4, endshot, (1, 270, 480)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.3, 1.4, 2.6, 3.6, 4.5, 5.3, 6.0, 7.0, 7.9, 8.6, 9.4, 10.2, 11.0, 11.8, 12.5, 13.3, 14.2, 15.0, 15.8, 16.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=GARGLE, test='test' in sys.argv, sheet_times=times, hud=hud)
