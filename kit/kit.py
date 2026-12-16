"""Shared 2D cartoon kit for the Shorts 2 cartoons.
Drawing helpers and the actor come from group-project/short.py, plus:
- a camera (zoom + focus) so every shot can cut to a new angle with sharp vector redraws,
- extra cast colours (Leo, Mom), leg spread, arms anywhere,
- props (phone, bubbles, battery, bed, bike...),
- Sneak Mode / Extra Life music synthesis extended to any length (patterns from choices.py),
- render(): pipes frames to FFmpeg, adds the centered blurred Reel border, mixes Liam + music.
Logical canvas 540x960, K=2 -> 1080x1920, 24 fps.
"""
from PIL import Image, ImageDraw, ImageFont
from math import sin, cos, pi, ceil
from functools import lru_cache
from pathlib import Path
import subprocess, sys, os, re, wave
import numpy as np

_KIT = Path(__file__).resolve().parent
K = 2
FPS = 24
SPEED = 1.15
DELAY = 0.1
ink = '#251f39'; paper = '#fff9e8'; red = '#f54246'; gold = '#ffca44'; sea = '#15b4ad'; deep = '#126679'
shadow = '#cf6650'; sky = '#8fd3ff'; grass = '#7bd36a'; pink = '#ff8fb1'; lilac = '#c094ff'

def clamp(t): return max(0, min(1, t))
def ease(t):
    t = clamp(t); return t * t * (3 - 2 * t)
def pop(t):
    t = clamp(t) - 1; return 1 + 3 * t ** 3 + 2 * t ** 2
def lerp(a, b, u): return a + (b - a) * u

# ---------- camera + transforms ----------
CAM = [1.0, 270.0, 480.0]   # zoom, focus x, focus y
X = Y = 0; S = 1
D = None
def camera(z=1, fx=270, fy=480):
    CAM[0], CAM[1], CAM[2] = z, fx, fy
def tr(x=0, y=0, s=1):
    global X, Y, S
    X, Y, S = x, y, s
def xy(x, y):
    z, fx, fy = CAM
    return round(((X + x * S - fx) * z + 270) * K), round(((Y + y * S - fy) * z + 480) * K)
def w(n): return max(1, round(n * S * CAM[0] * K))

def rect(x, y, a, b, c=paper, r=0, o=ink, l=5):
    p, q = xy(x, y), xy(a, b)
    D.rounded_rectangle([min(p[0], q[0]), min(p[1], q[1]), max(p[0], q[0]), max(p[1], q[1])], w(r) if r else 0, fill=c, outline=o, width=w(l) if o else 0)
def oval(x, y, a, b, c=paper, o=ink, l=5):
    p, q = xy(x - a, y - b), xy(x + a, y + b)
    D.ellipse([p, q], c, o, w(l) if o else 0)
def dot(x, y, r, c): oval(x, y, r, r, c, None)
def line(p, c=ink, l=5):
    D.line([xy(*a) for a in p], fill=c, width=w(l), joint='curve')
    for a in (p[0], p[-1]): dot(*a, l / 2, c)
def poly(p, c, o=ink, l=5):
    D.polygon([xy(*a) for a in p], c)
    if o: line(p + [p[0]], o, l)
def curve(a, b, c, col=ink, l=5):
    line([tuple((1 - u) ** 2 * x + 2 * u * (1 - u) * y + u * u * z for x, y, z in zip(a, b, c)) for u in [i / 16 for i in range(17)]], col, l)

FONTS = {
    'arialbd': ['C:/Windows/Fonts/arialbd.ttf', _KIT / 'fonts/LiberationSans-Bold.ttf'],
    'comicbd': ['C:/Windows/Fonts/comicbd.ttf', _KIT / 'fonts/ComicNeue-Bold.ttf'],
    'comicz': ['C:/Windows/Fonts/comicz.ttf', _KIT / 'fonts/ComicNeue-BoldItalic.ttf'],
    'impact': ['C:/Windows/Fonts/impact.ttf', _KIT / 'fonts/Anton-Regular.ttf'],
}
@lru_cache(800)
def font(f, n):
    for p in FONTS[f]:
        if os.path.exists(p): return ImageFont.truetype(str(p), n)
    raise FileNotFoundError(f)
def txt(x, y, t, n, c=ink, f='arialbd', outline=None, l=4):
    D.text(xy(x, y), t, font=font(f, w(n)), anchor='mm', fill=c, stroke_width=w(l) if outline else 0, stroke_fill=outline)
def label(x, y, word, size=43, c=gold):
    txt(x, y, word, size, c, 'impact', ink, 5)
def star(x, y, r, c=gold):
    poly([(x + cos(i * pi / 4) * r * (.35 if i % 2 else 1), y + sin(i * pi / 4) * r * (.35 if i % 2 else 1)) for i in range(8)], c, ink, 2)
def burst(x, y, t, c=gold, r0=40, r1=130):
    if 0 < t < .55:
        for i in range(12):
            a = i * pi / 6; r = r0 + r1 * ease(t / .55)
            line([(x + cos(a) * d, y + sin(a) * d) for d in (r, r + 34 * (1 - t / .55))], c, 7 * (1 - t / .55))
def box(x, y, words, k=1, c=paper, size=32, wide=211):
    if k <= .01: return
    tr(x, y, k)
    h = len(words) * 40 / 2 + 22
    rect(-wide, -h + 6, wide, h + 6, ink, 24)
    rect(-wide, -h, wide, h, c, 24)
    for j, word in enumerate(words): txt(0, 40 * j - h + 43, word, size, ink, 'comicbd')
    tr()
def speedlines(t, c='#ffffff', n=10, y0=80, y1=900, ln=120):
    for i in range(n):
        y = y0 + (y1 - y0) * ((i * 0.37) % 1)
        x = 560 - ((t * 900 + i * 173) % 760)
        line([(x, y), (x + ln, y)], c, 5)
def sweat(x, y, t, s=1):
    for i in range(3):
        u = (t * 1.8 + i / 3) % 1
        tr(x + (i - 1) * 34 * s, y - 30 * s + 60 * u * s, s)
        poly([(0, -17), (-11, 7), (11, 7)], '#70e7ff', ink, 3); oval(0, 6, 12, 12, '#70e7ff', ink, 3)
        tr()

# ---------- cast ----------
# role: 0 Max (hero), 1 Maya, 2 Jay, 3 Ms. Park, 4 Leo, 5 Mom
ROLES = [('#ffb67d', '#502c35', sea, deep), ('#b46a49', '#30233b', lilac, '#824cbd'), ('#ffe1ad', '#a64525', gold, '#ec782e'),
         ('#e79a70', '#453448', '#485383', '#27325c'), ('#8d5a3b', '#1f1a2e', red, '#a8282d'), ('#f2b48c', '#6b2f2a', pink, '#d4537e')]
def arches(x, y, s):
    for a in (-17, 17): curve((x + (a - 17) * s, y + 22 * s), (x + a * s, y - 75 * s), (x + (a + 17) * s, y + 22 * s), gold, 10 * s)
def actor(x, y, s, t, m='smile', hands=None, gaze=(0, 0), hat=False, role=0, talk=False, legs=0, body=True, tilt=0, pj=False):
    """origin at the eyes. m: smile flat sad shock squint sleep grin worry. hands: local coords."""
    tr(x, y, s)
    peach, hair, shirt, low = ROLES[role]
    if pj: shirt, low = '#9fb7ff', '#6c82d6'
    if body:
        if role == 1:
            for d in [-1, 1]: oval(d * 101, -100, 65, 70, hair)
        if role in (3, 5): oval(51 if role == 3 else -40, -144, 56, 52, hair)
        for dx in (-1, 1):
            fx = dx * (57 + legs)
            line([(dx * 44, 245), (fx, 345)], ink, 65)
            line([(dx * 44, 245), (fx, 345)], '#48446a' if not pj else low, 52)
            rect(fx - 42 if True else 0, 323, fx + 42, 365, paper, 18)
            line([(fx - 35, 352), (fx + 35, 352)], ink, 4)
        oval(0, 121, 119, 70, low)
        rect(-101, 100, 101, 275, shirt, 42)
        rect(-95, 242, 95, 270, low, 13, None)
        poly([(-60, 230), (-39, 198), (39, 198), (60, 230)], low, None)
        if pj:
            for i in range(3): dot(-40 + 40 * i, 160, 9, paper)
        else:
            for d in (-1, 1):
                line([(d * 49, 128), (d * 27, 173)], ink, 7); line([(d * 49, 128), (d * 27, 173)], paper, 3)
        if hands is None: hands = [(-126, 248), (126, 248)]
        for d, (hx, hy) in zip((-1, 1), hands):
            arm = [(d * 85, 142), (d * 137 + (hx - d * 120) * .22, 192 + (hy - 190) * .21), (hx, hy)]
            line(arm, ink, 61); line(arm, shirt, 49)
            oval(hx, hy, 30, 29, peach)
            oval(hx - d * 17, hy - 15, 13, 12, peach, ink, 3)
    head(x + tilt, y + s * (sin(t * 4) * 3), s, t, m, gaze, hat, role, talk)
    tr()
def head(x, y, s, t, m='smile', gaze=(0, 0), hat=False, role=0, talk=False):
    tr(x, y, s)
    peach, hair, shirt, low = ROLES[role]
    oval(0, -49, 121, 112, hair)
    for d in (-1, 1):
        oval(106 * d, 23, 26, 29, peach)
        curve((d * 116, 19), (d * 104, 10), (d * 105, 29), shadow, 5)
    rect(-107, -102, 107, 106, peach, 80)
    for d in (-1, 1): oval(d * 73, 43, 20, 8, '#f68366', None)
    curls = [(-90, -74, 34), (-56, -106, 43), (-10, -113, 50), (43, -102, 42), (86, -74, 32), (-43, -83, 34), (11, -97, 35)]
    if role == 5: curls = [(-95, -60, 36), (-60, -100, 44), (-10, -112, 50), (45, -100, 44), (92, -62, 36)]
    for a, b, r in curls: dot(a, b, r + 5, ink)
    for a, b, r in curls: dot(a, b, r, hair)
    if role == 0:
        curve((-83, -116), (-72, -140), (-46, -133), '#965047', 8)
        curve((-19, -142), (5, -154), (21, -135), '#965047', 8)
    if hat:
        rect(-111, -169, 106, -74, deep, 47)
        rect(-139, -101, 116, -67, sea, 18)
    blink = (t % 2.71 < .105)
    for d in (-1, 1):
        a = d * 45
        if m == 'sleep': curve((a - 18, 0), (a, 17), (a + 18, 0), ink, 6)
        elif m in ('squint',) or (blink and m not in ('shock',)): line([(a - 18, 2), (a + 18, 2)], ink, 7)
        elif m in ('smile', 'grin'): curve((a - 18, 6), (a, -17), (a + 18, 6), ink, 7)
        else:
            r = 35 if m == 'shock' else 28
            oval(a, 6, r - 3, r, 'white', ink, 4)
            dot(a + gaze[0], 6 + gaze[1], 7 if m == 'shock' else 12, ink)
            dot(a + gaze[0] + 3, 2 + gaze[1], 3, 'white')
        q = 10 if m in ('sad', 'shock', 'worry') else (-10 if m == 'angry' else -4)
        line([(a - d * 15, -34 - q), (a + d * 13, -34 + q * .35)], ink, 7)
    if role in (1, 3):
        for d in [-1, 1]: oval(d * 45, 5, 40, 38, None, ink, 6)
        line([(-6, 3), (6, 3)])
    if talk: oval(0, 57, 21, 6 + abs(sin(20 * t)) * 14, ink)
    elif m == 'smile': curve((-28, 49), (2, 79), (31, 45), ink, 7)
    elif m == 'grin':
        D.chord([xy(-34, 30), xy(34, 92)], 0, 180, fill='white', outline=ink, width=w(5))
    elif m == 'shock':
        oval(0, 64, 20, 23, ink); oval(1, 75, 12, 6, red, None)
    elif m in ('sad', 'worry'): curve((-24, 72), (0, 46), (24, 72), ink, 6)
    else: line([(-18, 60), (17, 57)], ink, 6)
    if m in ('sad', 'shock', 'worry'):
        yy = -36 + 55 * ((t * 1.6) % 1)
        poly([(102, yy - 17), (91, yy + 7), (112, yy + 7)], '#70e7ff', ink, 3); oval(102, yy + 6, 12, 12, '#70e7ff', ink, 3)
    tr()

# ---------- props ----------
def phone(x, y, s, screen=None, c=ink, battery=None):
    """phone centred at x,y; screen(t) draws in local coords (-70..70, -125..125)."""
    tr(x, y, s)
    rect(-82, -150, 82, 150, c, 26)
    rect(-70, -128, 70, 128, '#f4f1ff', 14, None)
    rect(-24, -142, 24, -136, '#55506e', 3, None)
    tr()
    if battery is not None: batt(x + 34 * s, y - 112 * s, .5 * s, battery)
    if screen:
        screen()
def batt(x, y, s, pct):
    tr(x, y, s)
    col = red if pct <= 5 else (gold if pct < 30 else grass)
    rect(-40, -18, 34, 18, paper, 6, ink, 4)
    rect(34, -8, 44, 8, ink, 2, None)
    if pct > 0: rect(-36, -14, -36 + 66 * max(.06, pct / 100), 14, col, 3, None)
    tr()
def bubble(x, y, text, k=1, me=True, size=22, wide=150):
    if k <= .01: return
    tr(x, y, k)
    c = '#4f8cff' if me else '#e6e2f2'
    rect(-wide, -24, wide, 24, c, 20, None)
    poly([(wide * (.75 if me else -.75), 16), (wide * (.95 if me else -.95), 34), (wide * (.55 if me else -.55), 22)], c, None)
    txt(0, 0, text, size, 'white' if me else ink, 'arialbd')
    tr()
def chatbubble(x, y, name, text, k=1, me=False, size=22, c=None, wide=200):
    """group-chat bubble with name tag; x is center."""
    if k <= .01: return
    tr(x, y, k)
    col = c or ('#4f8cff' if me else '#ffffff')
    rect(-wide, -30, wide, 30, ink, 22)
    rect(-wide + 3, -27, wide - 3, 27, col, 20, None)
    txt(0, 0, text, size, 'white' if me else ink, 'arialbd')
    tr()
def laptop(x, y, s, screen_c='#acaac9', glow=None):
    tr(x, y, s)
    rect(-105, -128, 105, 1, screen_c, 13)
    rect(-115, -11, 115, 9, '#ede3f6', 8)
    tr()

# ---------- music (patterns from group-project/choices.py) ----------
SR = 48000
def music(kind, dur, path, punch=None, level=-28.1, seed=34):
    rng = np.random.default_rng(seed)
    N = int(SR * dur)
    out = np.zeros((N, 2))
    def play(a, n, k, g=.4, d=.45, b=1, pan=0):
        i = int(a * SR * b)
        if i >= N: return
        t = np.arange(min(N - i, int(SR * d))) / SR
        p = 2 * np.pi * 440 * 2 ** ((n - 69) / 12) * t
        r = rng.normal(size=len(t))
        if k == 'pluck': y = (np.sin(p) + .52 * np.sin(2 * p) + .31 * np.sin(3 * p) + .15 * np.sin(4 * p)) * np.exp(-10 * t) + r * .09 * np.exp(-110 * t)
        if k == 'reed': y = (np.sin(p) + .38 * np.sin(3 * p) + .16 * np.sin(p * 5)) * np.exp(-5 * t) * np.minimum(1, t * 55)
        if k == 'sub': y = (np.sin(p) + .24 * np.sin(p * 2)) * np.exp(-2.9 * t)
        if k == 'snare': y = (np.sin(1150 * t) * np.exp(-29 * t) + r * .49 * np.exp(-20 * t))
        if k == 'hat': y = np.diff(r, prepend=0) * np.exp(-65 * t)
        if k == 'kick': y = np.sin(2 * np.pi * (52 * t + 2 * (1 - np.exp(-54 * t)))) * np.exp(-14 * t)
        if k == 'chip': y = (np.sin(p) + .44 * np.sin(3 * p) + .18 * np.sin(5 * p)) * (.55 + .45 * np.exp(-16 * t))
        y = y * g * np.minimum(1, t * 450) * np.minimum(1, (d - t) * 60)
        out[i:i + len(t)] += y[:, None] * [1 - pan, 1 + pan]
    ix = {'sneak': 1, 'extra': 3}[kind]
    b = 60 / [124, 118, 84, 150][ix]
    bars = ceil(dur / (4 * b)) + 1
    for j in range(bars):
        def add(a, n, k, g=.4, d=.45, pan=0): play(4 * j + a, n, k, g, d, b, pan)
        if ix == 1:
            root = [45, 45, 41, 40][j % 4]
            for a in [0, 2]:
                add(a, root + (7 if a else 0), 'pluck', .92)
                add(a + .5, root + 19, 'pluck', .34, .28, .19)
                add(a + 1.5, 90, 'hat', .057)
            for a, n in [[(.5, 69), (1, 72), (1.5, 76), (3, 75)], [(0, 76), (1.5, 72), (2, 69)], [(.5, 65), (1, 69), (1.5, 72), (3, 76)], [(0, 71), (1, 68), (2.5, 64), (3.5, 68)]][j % 4]:
                add(a, n, 'reed' if j % 2 else 'pluck', .32, .29, -.14)
        else:
            root = [36, 43, 45, 41][j % 4]
            for a in range(4):
                add(a, root, 'sub', .77, .24)
                add(a + .5, root + 12, 'chip', .146, .115, .28)
                add(a, 0, 'snare' if a % 2 else 'kick', .32 if a % 2 else .76)
                add(a + .5, 0, 'hat', .073, .1)
            for a, n in [[(0, 72), (.5, 76), (1, 79), (2.5, 76), (3, 72)], [(0, 71), (1.5, 67), (2, 74)], [(0, 69), (.5, 72), (1, 76), (2, 79), (3, 76)], [(0, 77), (1, 76), (2, 72), (3.5, 67)]][j % 4]:
                add(a, n, 'chip', .176, .13 if a % 1 else .22, -.16)
    out[3700:] += out[:-3700, ::-1] * .11
    def measure(data):
        s = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', '48000', '-ac', '2', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=data.astype('<f4').tobytes(), capture_output=True).stderr.decode(errors='ignore')
        return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', s)[-1])
    out *= 10 ** ((level - measure(out)) / 20)
    # envelope: fade in, duck under the punchline, fade out at the end
    env = np.ones(N)
    env[:int(SR * .12)] = np.linspace(0, 1, int(SR * .12))
    if punch is not None:
        i = int(punch * SR); j = min(N, i + int(.35 * SR))
        env[i:j] = np.linspace(1, .32, j - i); env[j:] = .32
    tail = int(SR * .5); env[-tail:] *= np.linspace(1, 0, tail)
    out *= env[:, None]
    out = np.clip(out, -1, 1)
    with wave.open(str(path), 'wb') as f:
        f.setparams((2, 2, SR, 0, 'NONE', 'NONE')); f.writeframes((out * 32767).astype('<i2').tobytes())

# ---------- shots ----------
def check_shots(shots, end_n):
    """shots: list of (n_start, draw_fn, cam). Max shot length 2.2 s in output time."""
    starts = [s[0] for s in shots] + [end_n]
    worst = max((b - a) / SPEED for a, b in zip(starts, starts[1:]))
    return worst
def make_frame(shots, hud=None):
    def frame(n):
        global D
        pic = Image.new('RGB', (540 * K, 960 * K), ink)
        D = ImageDraw.Draw(pic); tr()
        i = 0
        for j, sh in enumerate(shots):
            if n >= sh[0]: i = j
        start, fn, cam = shots[i]
        nxt = shots[i + 1][0] if i + 1 < len(shots) else start + 2.5
        u = clamp((n - start) / max(.1, nxt - start))
        z, fx, fy = cam
        camera(z * (1 + .035 * u), fx, fy)   # slow push-in inside every shot
        fn(n)
        camera(); tr()
        if hud: hud(n); camera(); tr()
        return pic
    return frame

# ---------- render ----------
def render(shots, title, outdir, voice, kind, punch_n, tail=.85, test=False, sheet_times=None, hud=None):
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    vdur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(voice)], capture_output=True, text=True).stdout)
    end_n = vdur
    dur = round((vdur / SPEED + DELAY + tail) * FPS) / FPS
    worst = check_shots(shots, (dur - DELAY) * SPEED)
    print(f'{title}: {dur:.2f} s, longest shot {worst:.2f} s')
    assert worst <= 2.2, 'a shot is longer than 2.2 s'
    frame = make_frame(shots, hud)
    if test or sheet_times is not None:
        ts = sheet_times or [i * dur / 20 for i in range(20)]
        grid = Image.new('RGB', (1080, 1536 * ((len(ts) + 4) // 5) // 4 + 0))
        cols = 5; tw, th = 216, 384
        grid = Image.new('RGB', (tw * cols, th * ((len(ts) + cols - 1) // cols)))
        for i, t in enumerate(ts):
            grid.paste(frame(max(0, t - DELAY) * SPEED).resize((tw, th)), (tw * (i % cols), th * (i // cols)))
        grid.save(outdir / 'check.jpg', quality=90)
        if test: return
    vid = outdir / f'{title} - video only.mp4'
    blur = ('[0:v]split[a][b];[b]scale=1080:1920,boxblur=28:2,eq=brightness=-0.04:saturation=1.15[bg];'
            '[a]scale=864:1536:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]')
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                          '-filter_complex', blur, '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(vid)], stdin=subprocess.PIPE)
    nf = round(dur * FPS)
    for i in range(nf):
        p.stdin.write(frame(max(0, i / FPS - DELAY) * SPEED).tobytes())
    p.stdin.close(); assert p.wait() == 0
    narr = outdir / 'narration.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(voice), '-af', f'atempo={SPEED},loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,adelay={int(DELAY*1000)}:all=1,apad', '-t', f'{dur}', '-ac', '2', str(narr)], check=True)
    mus = outdir / 'music.wav'
    music(kind, dur, mus, punch=punch_n / SPEED + DELAY)
    aud = outdir / f'{title} - audio.m4a'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(narr), '-i', str(mus), '-filter_complex',
                    '[0:a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.88:level=false:latency=1[a]', '-map', '[a]', '-c:a', 'aac', '-b:a', '224k', str(aud)], check=True)
    final = outdir / f'{title}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(vid), '-i', str(aud), '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart',
                    '-metadata', f'title={title}', str(final)], check=True)
    print('done', final)

# ---------- split screen ----------
def grid4(n, fns, zoom=1.0, focus=(270, 480)):
    """2x2 split screen: each fn(n) is drawn full-frame then shrunk into its quarter."""
    global D
    main = D._image
    for i, fn in enumerate(fns):
        img = Image.new('RGB', (540 * K, 960 * K), ink)
        D = ImageDraw.Draw(img); camera(zoom, *focus); tr(); fn(n)
        main.paste(img.resize((270 * K, 480 * K), Image.LANCZOS), ((i % 2) * 270 * K, (i // 2) * 480 * K))
    D = ImageDraw.Draw(main); camera(); tr()
    line([(270, -10), (270, 970)], ink, 8); line([(-10, 480), (550, 480)], ink, 8)
def mixc(a, b, u):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(lerp(x, y, clamp(u))) for x, y in zip(a, b))
