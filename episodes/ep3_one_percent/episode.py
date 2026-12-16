"""Ep3: What if your phone hit 1% and the charger was across the room?  python episode.py [test]"""
import sys; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import kit
from kit import *
from sets import *

TITLE = 'What If Your Phone Hit 1 Percent'

def pct(n):
    if n < 10.3: return 1
    if n < 13.4: return 2
    if n < 20.0: return 1
    return 0

def living(n, x0=0):
    rect(-400, -200, 1400, 1160, '#a8dcff', 0, None)
    for i in range(-6, 24): line([(i * 60 - x0 % 60, -200), (i * 60 - x0 % 60, 1160)], '#97d0f7', 10)
    rect(-400, 820, 1400, 1160, '#c9805a', 0, None)
    # couch at left (world x 0..300), outlet + charger at right (world x 900)
    tr(-x0, 0, 1)
    rect(-40, 560, 330, 840, '#e0625e', 30); rect(-40, 520, 330, 640, '#f07c72', 30)
    rect(-60, 600, 20, 840, '#c94f4b', 20); rect(290, 600, 370, 840, '#c94f4b', 20)
    rect(800, 700, 860, 780, paper, 8, ink, 4)
    for d in (-12, 12): rect(830 + d - 4, 725, 830 + d + 4, 750, ink, 2, None)
    curve((760, 900), (700, 860), (640, 930), '#3a3a50', 8)
    rect(770, 880, 820, 920, paper, 8, ink, 4)
    for d in (-8, 8): line([(820, 892 + d), (840, 892 + d)], '#c0c0d0', 5)
    tr()

def screen(n, pct_, dim=0, apps=None, dead=False):
    rect(-200, -200, 740, 1160, '#2a2350', 0, None)
    rect(80, 110, 460, 850, '#14112b', 46)
    rect(98, 128, 442, 832, '#141414' if dead else '#ffffff', 32, None)
    if dead:
        txt(270, 480, '0%', 90, '#3a3a3a', 'impact')
        return
    batt(400, 160, .7, pct_)
    txt(330, 160, f'{pct_}%', 26, red, 'impact')
    if apps is not None:
        for i in range(apps):
            y = 300 + i * 120 - (i * 0)
            rect(130, y - 50, 410, y + 50, [gold, sea, lilac, pink, grass][i % 5], 18, ink, 4)
            txt(270, y, ['GAMES', 'VIDEOS', 'MUSIC', 'CHAT', 'MAPS'][i % 5], 28, ink, 'impact')
    if dim:
        img = kit.D._image
        from PIL import Image as _I
        dark = _I.new('RGB', img.size, (10, 10, 20))
        img.paste(_I.blend(img, dark, dim * .8))

def max_couch(n, m='shock', hands=None, x=180, y=470, s=.95):
    actor(x, y, s, n, m, hands or [(-90, 150), (90, 150)], gaze=(4, 14))

def hook(n):
    living(n)
    blink = int(n * 4) % 2
    max_couch(n, 'shock', [(-70, 130 + 10 * sin(20 * n)), (70, 130 + 10 * sin(20 * n))], x=270, y=460, s=1.0)
    phone(270, 610, .7, battery=1)
    if blink: label(270, 610, '1%', 60, red)
    sweat(270, 330, n)

def wide(n):
    living(n, x0=280)
    k = sin(n * 7)
    actor(150 - 280 + 280, 470, .8, n, 'worry', [(-90, 150), (260 + 40 * k, 60)], gaze=(14, 0))
    phone(110, 640, .45, battery=1)
    for i in range(6): dot(330 + i * 60, 740, 6, ink)
    label(400, 640, 'SO FAR AWAY', 40, gold)
    star(560, 720, 14 + 6 * sin(9 * n))

def bright(n):
    screen(n, pct(n), dim=ease((n - 4.9) / 1.4))
    u = ease((n - 4.9) / 1.4)
    rect(130, 420, 410, 440, '#d0d0e0', 8, None)
    dot(lerp(390, 150, u), 430, 22, gold)
    txt(270, 380, 'BRIGHTNESS', 30, ink, 'impact')
    head(270, 790, .6, n, 'squint')

def apps(n):
    k = min(5, max(0, 5 - int((n - 6.9) * 3.5)))
    screen(n, pct(n), apps=k)
    u = ((n - 6.9) * 3.5) % 1
    if k:
        tr(270 + 300 * u, 300 - 200 * u, 1 - .5 * u); rect(-140, -50, 140, 50, red, 18, ink, 4); txt(0, 0, 'SWIPE', 28, paper, 'impact'); tr()
    label(270, 760, f'APPS OPEN: {k * 4 + (3 if k else 0)}', 44, gold)

def sky_bg(n):
    rect(-200, -200, 740, 1160, '#7ec8ff', 0, None)
    for i in range(12):
        a = i * pi / 6 + n * .8
        poly([(400, 170), (400 + 700 * cos(a), 170 + 700 * sin(a)), (400 + 700 * cos(a + .2), 170 + 700 * sin(a + .2))], '#9ad6ff', None)
    dot(400, 170, 90, '#fff27a'); oval(400, 170, 90, 90, None, gold, 8)
    rect(-200, 760, 740, 1160, grass, 0, None)

def sun(n):
    sky_bg(n)
    actor(200, 520, .9, n, 'grin', [(-120, 160), (150, -160 + 10 * sin(6 * n))], gaze=(12, -14))
    phone(200 + 150 * .9, 520 - 160 * .9 - 20, .4, battery=pct(n))

def sun2(n):
    sky_bg(n)
    phone(270, 520, 1.3, battery=pct(n))
    k = pop((n - 10.3) / .3)
    label(270, 470, f'{pct(n)}%', 110, grass if pct(n) > 1 else red)
    if k: label(270, 610, '+1%!', 60 * k + 1, gold)
    burst(270, 500, n - 10.3)

def jacks(n, big=False):
    living(n, x0=60)
    u = abs(sin(n * 6))
    y = 470 - 50 * u
    actor(270, y, .95 if not big else 1.25, n, 'grin' if not big else 'worry', [(-160 - 20 * u, 240 - 380 * u), (160 + 20 * u, 240 - 380 * u)], legs=55 * u, gaze=(0, -10))
    count = int((n - 11.5) * 1.9) + 1
    label(270, 160 if not big else 170, f'JUMPS: {count}', 50, gold)

def jacks2(n):
    jacks(n, True)
    sweat(270, 330, n, 1.2)
    phone(430, 720, .55, battery=pct(n))
    if n > 13.4: label(430, 620, '-1%', 46, red)

def walk(n):
    u = ease((n - 15.0) / 1.5)
    x0 = lerp(0, 560, u)
    living(n, x0=x0)
    step = sin(n * 12)
    actor(180 + lerp(0, 560, u) - x0, 470 - 8 * abs(step), .9, n, 'smile', [(-120 + 40 * step, 230), (120 - 40 * step, 230)], legs=20 * step, gaze=(14, 0))

def plug(n):
    rect(-200, -200, 740, 1160, '#a8dcff', 0, None)
    k = ease((n - 16.7) / .9)
    phone(200, 520, 1.25, battery=1)
    rect(lerp(480, 210, k) - 26, 700, lerp(480, 210, k) + 26, 760, paper, 6, ink, 5)
    line([(lerp(480, 210, k), 760), (lerp(480, 210, k), 980)], '#3a3a50', 10)
    head(420, 300, .55, n, 'smile', gaze=(-12, 14))
    if n > 17.7: label(200, 380, '1%', 60, red)

def cable(n):
    living(n, x0=520)
    k = pop((n - 18.6) / .3)
    if k:
        tr(780 - 520, 600, k)
        rect(-200, -55, 200, 55, red, 16, ink, 6)
        txt(0, 0, 'NOT PLUGGED IN', 40, paper, 'impact', ink, 3)
        tr()
    oval(795 - 520, 900, 110, 60, None, gold, 6)
    head(120, 470, .7, n, 'shock', gaze=(14, 10))

def dead(n):
    living(n, x0=520)
    actor(270, 470, 1.15, n, 'shock', [(-80, 140), (80, 140)], gaze=(0, 14))
    phone(270, 640, .75)
    tr(270, 640, .75); rect(-70, -128, 70, 128, '#111111', 14, None); txt(0, 0, '0%', 40, '#555555', 'impact'); tr()

def hud(n):
    p = pct(n)
    changes = [0, 10.3, 13.4, 20.0]
    last = max(c for c in changes if c <= n)
    k = pop((n - last) / .3) if last else 1
    hudbadge(105, 62, 'BATTERY', f'{p}%', k, red if p < 2 else grass, 88)
    if n < 4.6:
        title(n, ['WHAT IF YOUR PHONE', 'HIT 1%?'], .05, y=178, sizes=[44, 64], cols=[paper, red])

SHOTS = [
    (0, hook, (1.1, 270, 530)),
    (2.2, wide, (1, 270, 480)),
    (4.64, bright, (1, 270, 480)),
    (6.64, apps, (1, 270, 480)),
    (8.6, sun, (1, 270, 480)),
    (10.0, sun2, (1, 270, 480)),
    (11.5, jacks, (1, 270, 480)),
    (13.2, jacks2, (1, 270, 480)),
    (14.96, walk, (1, 270, 480)),
    (16.6, plug, (1, 270, 480)),
    (18.28, cable, (1, 270, 480)),
    (19.9, dead, (1.1, 270, 500)),
]

if __name__ == '__main__':
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'out'
    times = [.2, 1.5, 2.6, 4.4, 5.0, 5.8, 6.6, 7.6, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 15.8, 16.6, 17.4, 18.6]
    render(SHOTS, TITLE, out, HERE / 'Liam.mp3', 'extra', punch_n=18.28, test='test' in sys.argv, sheet_times=times, hud=hud)
