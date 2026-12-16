"""Estimate Liam word timings for a script with no voice yet, and make a silent placeholder voice.
usage: python tools/est_timings.py <episode_folder>   (reads script.txt, writes timings_est.txt + Liam.mp3 silent placeholder)
Pace from real Liam takes: about 0.27 s per word, 0.2 s pause after each sentence, 0.3 s extra after the title question."""
import re, subprocess, sys
from pathlib import Path
ep = Path(__file__).resolve().parents[1] / 'episodes' / sys.argv[1]
text = (ep / 'script.txt').read_text().strip()
sents = re.findall(r'[^.?!]+[.?!]', text)
t, out = 0.1, []
for i, s in enumerate(sents):
    nw = len(s.split())
    a = t; t += nw * .27
    out.append(f'{s.strip()} {a:.2f}-{t:.2f}')
    t += .2 + (.3 if i == 0 else 0)
dur = round(t, 2)
(ep / 'timings_est.txt').write_text('ESTIMATED (no voice yet)\n' + '\n'.join(out) + f'\ndur {dur}\n')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(dur), '-c:a', 'libmp3lame', '-b:a', '64k', str(ep / 'Liam.mp3')], check=True)
print('\n'.join(out)); print('dur', dur)
