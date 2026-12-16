"""Ep2: What if four friends tried to pick a place to eat?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Four Friends Picked a Place to Eat'
# Max=0, Maya=1, Jay=2, Leo=4
WALLS = {0: '#ffcf8a', 1: '#c9b6ff', 2: '#9fe0c9', 4: '#ffb3a7'}

def night(n): return clamp((n - 9) / 9)

def room(n, role):
    wall = mixc(WALLS[role], '#2e2a55', .75 * night(n))
    rect(-200, -200, 740, 1160, wall, 0, None)
    for i in range(-3, 12): line([(i * 60, -200), (i * 60, 1160)], mixc(wall, '#000000', .06), 10)
    rect(60, 120, 230, 300, '#af633c', 10); rect(74, 134, 216, 286, mixc(sky, '#151c44', night(n) * 1.3), 4)
    if night(n) > .4: dot(180, 170, 22, '#fff4b7')

def friend(n, role, m='flat', talk=False, hands=None, blanket=True, eat=False, glow=True):
    room(n, role)
    rect(-200, 640, 740, 1160, ['#5b7bd6', 0, 0, 0, '#e07a5f'][role] if role in (0, 4) else ('#8e6bd6' if role == 1 else '#3fae8f'), 30)
    rect(-200, 600, 740, 660, paper, 14)
    actor(270, 470 + 4 * sin(2 * n + role), 1.0, n + role, m, hands or [(-90, 170 + 6 * sin(9 * n + role)), (90, 170 + 6 * sin(9 * n + role + 2))],
          gaze=(0, 14), role=role, hat=role == 2, talk=talk, pj=True)
    if eat:
        bowl(270, 680, 1.1)
        u = abs(sin(n * 5 + role))
        line([(340, 650 - 150 * u), (300, 600 - 150 * u)], '#c0c0d0', 9)
    else:
        phone(270, 650, .62)
        if glow: oval(270, 560, 120, 30, None, '#bfe6ff', 3)
    if blanket: rect(-200, 760, 740, 1160, ['#5b7bd6', 0, 0, 0, '#e07a5f'][role] if role in (0, 4) else ('#8e6bd6' if role == 1 else '#3fae8f'), 30)

def bowl(x, y, s):
    tr(x, y, s)
    for i in range(7): dot(-60 + i * 20, -10 + 6 * sin(i * 2), 13, [gold, '#ffa94d', red][i % 3])
    poly([(-95, -10), (95, -10), (60, 60), (-60, 60)], paper, ink, 6)
    line([(-80, 20), (80, 20)], sea, 7)
    tr()

def pizza(x, y, s):
    tr(x, y, s)
    poly([(-60, -50), (60, -50), (0, 80)], gold, ink, 6)
    rect(-66, -66, 66, -44, '#d9883f', 10)
    for a, b in [(-20, -20), (18, -10), (0, 30)]: dot(a, b, 12, red)
    tr()

def burger(x, y, s):
    tr(x, y, s)
    kit.D.chord([xy(-80, -70), xy(80, 30)], 180, 360, fill='#e8a04a', outline=ink, width=w(6))
    rect(-84, -22, 84, -4, grass, 6, ink, 4)
    rect(-80, -6, 80, 18, '#7a3f2a', 8, ink, 5)
    rect(-80, 18, 80, 44, '#e8a04a', 12, ink, 5)
    tr()

def nope(x, y, s, k):
    if k < .01: return
    tr(x, y, s * k)
    oval(0, 0, 110, 110, None, red, 16)
    line([(-78, 78), (78, -78)], red, 16)
    tr()

def chat(n, msgs, title='FOOD SQUAD (4)'):
    """phone screen full-frame. msgs: (t_appear, role, text)."""
    rect(-200, -200, 740, 1160, '#2a2350', 0, None)
    rect(46, 120, 494, 820, '#14112b', 40)
    rect(62, 136, 478, 804, '#f4f1ff', 28, None)
    rect(62, 136, 478, 196, '#4f8cff', 28, None); rect(62, 170, 478, 196, '#4f8cff', 0, None)
    txt(270, 168, title, 26, paper, 'impact')
    shown = [m for m in msgs if n >= m[0]][-6:]
    for j, (t0, role, text) in enumerate(shown):
        y = 250 + j * 90
        k = pop((n - t0) / .25)
        head(110, y + 4, .2, n, 'flat', role=role, hat=role == 2)
        tr(300, y, k)
        rect(-160, -30, 160, 30, '#ffffff', 20)
        txt(0, 0, text, 22, ink, 'arialbd')
        tr()

MSGS = [(0.3, 0, 'where we eating??'), (1.2, 1, 'idk'), (3.1, 2, "idc anything works"), (5.7, 1, 'anything but pizza'),
        (8.6, 0, 'anything but burgers'), (9.3, 4, 'ok so... what then'), (9.9, 2, 'idc anything works')]

def hook(n):
    friend(n, 0, 'flat', hands=[(-90, 160 + 20 * sin(30 * n)), (90, 160 + 20 * sin(30 * n + 2))])
    bubble(270, 385, 'where we eating??', pop((n - .3) / .25), True, 26, 170)

def grid_type(n):
    def f(r, m='flat'): return lambda n: (friend(n, r, m, hands=[(-90, 160 + 25 * sin(28 * n + r)), (90, 160 + 25 * sin(28 * n + r + 2))]),
                                           [dot(220 + 50 * i, 300, 14 + 6 * (int(n * 6 + i) % 2), paper) for i in range(3)])
    grid4(n, [f(0), f(1), f(2), f(4)])

def jay(n):
    friend(n, 2, 'smile', talk=True, hands=[(-150, 40 - 30 * abs(sin(4 * n))), (150, 40 - 30 * abs(sin(4 * n)))])
    box(270, 228, ["I don't care,", 'anything works.'], pop((n - 3.1) / .3), paper, 30)

def chat_a(n): chat(n, MSGS)

def maya(n):
    friend(n, 1, 'squint', talk=True, hands=[(-90, 170), (130 + 40 * sin(14 * n), -30)])
    box(270, 228, ['Anything but', 'pizza.'], pop((n - 5.8) / .3), paper, 30)

def pizza_no(n):
    rect(-200, -200, 740, 1160, '#ffcf6b', 0, None)
    for i in range(8): line([(270, 480), (270 + 600 * cos(i * pi / 4 + n), 480 + 600 * sin(i * pi / 4 + n))], '#ffd98a', 60)
    pizza(270, 420, 2.0 + .1 * sin(8 * n))
    nope(270, 440, 1.6, pop((n - 7.2) / .3))
    head(120, 800, .6, n, 'squint', role=1)
    label(270, 720, 'NO PIZZA', 56, red)

def max_(n):
    friend(n, 0, 'flat', talk=True, hands=[(-90, 170), (130 + 40 * sin(14 * n), -30)])
    box(270, 228, ['Anything but', 'burgers.'], pop((n - 8.6) / .3), paper, 30)

def burger_no(n):
    def f(r): return lambda n: friend(n, r, 'shock' if r != 0 else 'flat', hands=[(-120, 80), (120, 80)])
    grid4(n, [f(0), f(1), f(2), f(4)])
    burger(270, 480, 1.1 + .05 * sin(10 * n))
    nope(270, 470, 1.0, pop((n - 10.0) / .3))

def poll(n, k_close=0, results=0):
    rect(-200, -200, 740, 1160, '#2a2350', 0, None)
    rect(46, 120, 494, 820, '#14112b', 40)
    rect(62, 136, 478, 804, '#f4f1ff', 28, None)
    count = min(40, max(1, int((n - 11.0) * 18))) if not results else 40
    txt(270, 180, f'POLL: {count} OPTIONS', 32, deep, 'impact')
    opts = ['Tacos', 'Sushi', 'Pasta', 'Ramen', 'Salad', 'Wings', 'Soup', 'Curry', 'Fries', 'Pancakes', 'Hot dogs', 'Rice',
            'Noodles', 'Waffles', 'Kebab', 'Dumplings', 'Steak', 'Toast', 'Nachos', 'Cereal?']
    scroll = 0 if results else (n - 11.0) * 220
    for i in range(18):
        y = 250 + i * 64 - scroll % 64
        if 220 < y < 760:
            idx = (i + int(scroll // 64)) % len(opts)
            rect(90, y - 24, 450, y + 24, paper, 12, ink, 3)
            txt(200, y, opts[idx], 22, ink, 'arialbd')
            txt(420, y, '0', 22, '#9a95b5', 'arialbd')
    if k_close:
        tr(270, 480, k_close)
        rect(-200, -60, 200, 60, red, 14, ink, 6)
        txt(0, 2, 'POLL CLOSED', 46, paper, 'impact', ink, 3)
        tr()

def poll_a(n): poll(n)

def tired(n):
    def f(r): return lambda n: friend(n, r, 'squint', hands=[(-90, 160 + 6 * sin(3 * n + r)), (90, 160)])
    grid4(n, [f(0), f(1), f(2), f(4)])
    label(270, 480, 'STILL VOTING...', 50, gold)

def leo(n):
    k = pop((n - 15.4) / .3)
    friend(n, 4, 'shock' if k < .5 else 'grin', talk=n < 16.6, hands=[(-90, 170), (100, -120 * k + 170 * (1 - k))])
    if k > .1:
        tr(400, 250, k)
        oval(0, 0, 50, 50, gold); rect(-20, 44, 20, 74, '#cfc8e6', 6)
        tr()
    box(270, 820 - 100 * k, ['...cereal?'], k, paper, 34, 130)

def chat_b(n):
    chat(n, MSGS[-3:] + [(14.6, 4, 'cereal?'), (15.5, 1, '...'), (16.0, 2, '...'), (16.4, 0, '...')])

def three_am(n):
    def f(r): return lambda n: friend(n, r, 'sleep', hands=[(-90, 175), (90, 175)])
    grid4(n, [f(0), f(1), f(2), f(4)])
    tr(270, 480, pop((n - 17.0) / .3)); rect(-130, -55, 130, 55, ink, 18); txt(0, 0, '3:00 AM', 60, gold, 'impact'); tr()

def closed(n): poll(n, k_close=pop((n - 18.7) / .3), results=1)

def results(n):
    rect(-200, -200, 740, 1160, '#2a2350', 0, None)
    rect(46, 120, 494, 820, '#14112b', 40)
    rect(62, 136, 478, 804, '#f4f1ff', 28, None)
    txt(270, 180, 'RESULTS', 40, deep, 'impact')
    u = ease((n - 20.3) / 1.0)
    for i, (name, v) in enumerate([('Whatever you', 4), ('Tacos', 0), ('Sushi', 0), ('Cereal?', 0), ('Pancakes', 0)]):
        y = 270 + i * 100
        rect(86, y - 34, 454, y + 34, paper, 14, ink, 3)
        if v: rect(90, y - 30, 90 + 360 * u, y + 30, '#b6f0a8', 12, None)
        txt(200, y - (8 if i == 0 else 0), name, 24 if i else 22, ink, 'arialbd')
        if i == 0: txt(200, y + 18, 'guys want', 22, ink, 'arialbd')
        txt(420, y, str(round(v * u)) if v else '0', 28, ink, 'impact')
    for i, r in enumerate([0, 1, 2, 4]):
        head(110 + i * 107, 820, .34, n + i, 'flat', role=r, hat=r == 2)

def cereal_grid(n):
    def f(r): return lambda n: friend(n, r, 'flat', eat=True, hands=[(-90, 175), (90, 120 - 60 * abs(sin(5 * n + r)))])
    grid4(n, [f(0), f(1), f(2), f(4)])

def max_end(n):
    friend(n, 0, 'flat', eat=True, hands=[(-90, 175), (90, 120 - 60 * abs(sin(5 * n)))])
    phone(430, 330, .55)
    bubble(300, 230, 'great hangout guys', pop((n - 24.4) / .25), False, 22, 150)

def hud(n):
    if n < 11: mins = 21 * 60 + n * 5
    elif n < 14.48: mins = 23 * 60 + (n - 11) * 15
    elif n < 16.88: mins = 24 * 60 + (n - 14.48) * 20
    else: mins = 27 * 60 + (n - 16.88) * 2
    h = int(mins // 60) % 24; mm = int(mins % 60)
    hudbadge(105, 62, 'TIME', f'{(h - 1) % 12 + 1}:{mm:02d} {"AM" if h < 12 else "PM"}', 1, deep if n < 14.48 else red, 88)
    if n < 3.0:
        title(n, ['WHAT IF 4 FRIENDS PICKED', 'A PLACE TO EAT?'], .05, y=178, sizes=[40, 48], cols=[paper, gold])

SHOTS = [
    (0, hook, (1.3, 270, 470)),
    (2.0, grid_type, (1, 270, 480)),
    (3.04, jay, (1.05, 270, 430)),
    (4.3, chat_a, (1, 270, 480)),
    (5.68, maya, (1.05, 270, 430)),
    (7.0, pizza_no, (1, 270, 480)),
    (8.56, max_, (1.05, 270, 430)),
    (9.8, burger_no, (1, 270, 480)),
    (11.04, poll_a, (1, 270, 480)),
    (12.8, tired, (1, 270, 480)),
    (14.48, leo, (1.05, 270, 430)),
    (16.0, chat_b, (1, 270, 480)),
    (16.88, three_am, (1, 270, 480)),
    (18.6, closed, (1, 270, 480)),
    (20.1, results, (1, 270, 480)),
    (22.4, cereal_grid, (1, 270, 480)),
    (24.0, max_end, (1.2, 280, 470)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.8, 2.9, 4.2, 5.4, 6.6, 7.8, 8.9, 9.9, 11.0, 12.2, 13.2, 14.2, 15.0, 15.7, 16.6, 17.6, 18.6, 20.1, 21.8]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=20.1, test='test' in sys.argv, sheet_times=times, hud=hud)
