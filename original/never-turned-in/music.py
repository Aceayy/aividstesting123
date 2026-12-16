from pathlib import Path
import numpy as np,subprocess,wave
sr=48000
N=sr*27
rng=np.random.default_rng(34)
def play(a,n,k,g=.4,d=.45,b=1,pan=0):
 i=int(a*sr*b)
 if i>=N:return
 t=np.arange(min(N-i,int(sr*d)))/sr
 p=2*np.pi*440*2**((n-69)/12)*t
 r=rng.normal(size=len(t))
 if k=='pluck': y=(np.sin(p)+.52*np.sin(2*p)+.31*np.sin(3*p)+.15*np.sin(4*p))*np.exp(-10*t)+r*.09*np.exp(-110*t)
 if k=='reed':y=(np.sin(p)+.38*np.sin(3*p)+.16*np.sin(p*5))*np.exp(-5*t)*np.minimum(1,t*55)
 if k=='keys':y=np.sin(p+.75*np.sin(2*p)*np.exp(-6*t)+.03*np.sin(23*t))*np.exp(-2.3*t)
 if k=='sub':y=(np.sin(p)+.24*np.sin(p*2))*np.exp(-2.9*t)
 if k=='snare':y=(np.sin(1150*t)*np.exp(-29*t)+r*.49*np.exp(-20*t))
 if k=='hat':y=np.diff(r,prepend=0)*np.exp(-65*t)
 if k=='kick':y=np.sin(2*np.pi*(52*t+2*(1-np.exp(-54*t))))*np.exp(-14*t)
 if k=='chip':y=(np.sin(p)+.44*np.sin(3*p)+.18*np.sin(5*p))*(.55+.45*np.exp(-16*t))
 if k=='bell':y=np.sin(p+1.6*np.sin(2.01*p)*np.exp(-6*t))*np.exp(-5*t)
 y*=g*np.minimum(1,t*450)*np.minimum(1,(d-t)*60)
 out[i:i+len(t)]+=y[:,None]*[1-pan,1+pan]
for ix,title in [(1,'Sneak Mode')]:
 out=np.zeros((N,2))
 if not ix:
  with wave.open('Class Clown.wav') as f:
   f.setpos(int(3.35*sr));out=np.frombuffer(f.readframes(N),'<i2').reshape(-1,2)/32768.
 else:
  b=60/[124,118,84,150][ix]
  for j in range(16):
   def add(a,n,k,g=.4,d=.45,pan=0):play(4*j+a,n,k,g,d,b,pan)
   if ix==1:
    root=[45,45,41,40][j%4]
    for a in [0,2]:
     add(a,root+(7 if a else 0),'pluck',.92)
     add(a+.5,root+19,'pluck',.34,.28,.19)
     add(a+1.5,90,'hat',.057)
    for a,n in [[(.5,69),(1,72),(1.5,76),(3,75)],[(0,76),(1.5,72),(2,69)],[(.5,65),(1,69),(1.5,72),(3,76)],[(0,71),(1,68),(2.5,64),(3.5,68)]][j%4]:
     add(a,n,'reed' if j%2 else 'pluck',.32,.29,-.14)
   if ix==2:
    root,notes=[(38,[53,57,60,64]),(43,[53,57,59,64]),(36,[52,55,59,62]),(33,[52,55,59,60])][j%4]
    for a in [0,1.77,2.52]:
     for h,n in enumerate(notes):add(a+h*.017,n,'keys',.205,1.16 if not a else .51,(h-1.5)*.16)
    for a in [0,1.77,2.52,3.75]:
     add(a,0,'kick',.79)
     add(a,root+(7 if a==2.52 else 0),'sub',.58,.88 if not a else .31)
    for a in [1.03,3.03]:add(a,0,'snare',.38)
    for m in range(16):add(m*.5+.052*(m%2),0,'hat',.074 if m%2 else .042,.14,.22)
    for a,n in [(0,notes[-1]+12),(1.56,notes[-2]+12),(2.56,notes[1]+12)]:add(a,n,'bell',.155,.69,-.26)
   if ix==3:
    root=[36,43,45,41][j%4]
    for a in range(4):
     add(a,root,'sub',.77,.24)
     add(a+.5,root+12,'chip',.146,.115,.28)
     add(a,0,'snare' if a%2 else 'kick',.32 if a%2 else .76)
     add(a+.5,0,'hat',.073,.1)
    for a,n in [[(0,72),(.5,76),(1,79),(2.5,76),(3,72)],[(0,71),(1.5,67),(2,74)],[(0,69),(.5,72),(1,76),(2,79),(3,76)],[(0,77),(1,76),(2,72),(3.5,67)]][j%4]:
     add(a,n,'chip',.176,.13 if a%1 else .22,-.16)
  out[3700:]+=out[:-3700,::-1]*.11
 out*=np.clip(np.arange(N)[::-1]/(sr*.24),0,1)[:,None]
 def measure(data):
  import re
  s=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128','-f','null','-'],input=data.astype('<f4').tobytes(),capture_output=True).stderr.decode(errors='ignore')
  return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',s)[-1])
 target=-28.1
 out*=10**((target-measure(out))/20)
 print(title,measure(out))
 name='Sneak Mode - Full'
 with wave.open(name+'.wav','wb') as f:
  f.setparams((2,2,sr,0,'NONE','NONE'));f.writeframes((out*32767).astype('<i2').tobytes())

subprocess.run(['ffmpeg','-v','error','-y','-i','What if you never turned in your work - Liam.mp4','-i','Sneak Mode - Full.wav','-filter_complex','[0:a]pan=stereo|c0=c0|c1=c0[v];[1:a]afade=t=in:d=0.12,afade=t=out:st=23.5:d=0.55[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.88:level=false:latency=1[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','What if you never turned in your work - Music.mp4'],check=True)
