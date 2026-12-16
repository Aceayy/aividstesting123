import numpy as np, wave,subprocess
sr=48000
beat=60/124
mix=np.zeros((round(sr*646/24),2))
rng=np.random.default_rng(49)
def sound(at,n,kind,amp,pan=0,dur=.46):
 t=np.arange(int(sr*dur))/sr
 p=2*np.pi*440*2**((n-69)/12)*t
 noise=rng.normal(size=len(t))
 if kind=='bass':
  p*=1+.027*np.exp(-60*t)
  v=(np.sin(p)+.48*np.sin(2*p)+.17*np.sin(3*p))*np.exp(-5*t)
 elif kind=='wood':
  v=(np.sin(p)*np.exp(-8*t)+.33*np.sin(3.97*p)*np.exp(-25*t)+.12*np.sin(9.3*p)*np.exp(-50*t))
 elif kind=='keys':
  v=(np.sin(p+.77*np.sin(2*p)*np.exp(-10*t))+.3*np.sin(1.004*p))*np.exp(-6*t)
 elif kind=='brush':
  v=np.diff(noise,prepend=0)*np.exp(-38*t)
 elif kind=='tap':
  v=(np.sin(p)+.4*np.sin(1.54*p)+noise*.3)*np.exp(-43*t)
 elif kind=='kick':
  v=np.sin(2*np.pi*(63*t+1.7*(1-np.exp(-38*t))))*np.exp(-21*t)
 elif kind=='slide':
  v=(np.sin(p*(1-.34*t))+.22*np.sin(2*p*(1-.34*t)))*np.exp(-4*t)
 v*=np.minimum(1,t*420)*np.minimum(1,(dur-t)*80)*amp
 a=int(sr*at);mix[a:a+len(v)]+=v[:,None]*[1-pan,1+pan]
chart=[(36,[52,57,62,67]),(33,[55,61,64,69]),(38,[53,57,60,64]),(31,[53,59,62,69]),(36,[52,55,59,62]),(40,[55,59,62,67]),(41,[52,57,60,67]),(31,[53,59,62,69]),(36,[52,55,57,62]),(33,[55,61,64,69]),(38,[53,57,60,64]),(31,[53,59,62,68])]
for i,(root,chord) in enumerate(chart):
 def pos(j):return (i*4+j)*beat
 for j,n in [(0,root),(1.61,root+12),(2,root+7),(3.61,chart[(i+1)%12][0]-1)]:
  if j==1.61 and i%2:continue
  sound(pos(j),n,'bass',.75 if int(j)==j else .32,dur=.44 if int(j)==j else .17)
 for j in [0,2]:
  sound(pos(j),0,'kick',.55)
 for j in [1,3]:
  sound(pos(j),77 if j==1 else 73,'tap',.26,.27)
 for j in [0,1,1.61,2,3,3.61]:
  sound(pos(j),0,'brush',.058 if j%1 else .086,-.22,.16)
 for j in ([.61,2.61] if i%2==0 else [.61,1.61,3]):
  for k,n in enumerate(chord):sound(pos(j)+k*.009,n,'keys',.18,-.19,.31)
 riffs=[[(0,72),(1,76),(1.61,79),(2,81)],[(2,76),(2.61,73),(3,69)],[(0,74),(1,77),(1.61,81),(2,84)],[(1.61,83),(2,81),(3,79)]]
 for j,n in riffs[i%4]:
  sound(pos(j),n-12*(i in [4,5,6]),'wood',.44,.17)
for delay,gain in [(.047,.085),(.083,.061),(.121,.04)]:
 z=int(sr*delay);mix[z:]+=mix[:-z,::-1]*gain
t=np.arange(len(mix))/sr
mix*=np.clip((23.62-t)/.46,0,1)[:,None]
for a,n in [(25.23,67),(25.43,64),(25.64,60)]:
 sound(a,n,'wood',.64,.13)
sound(25.66,43,'slide',.68,dur=.87)
sound(25.66,36,'bass',.56,dur=.75)
mix*=10**(-30/20)/np.sqrt(np.mean(mix**2))
with wave.open('Class Clown.wav','wb') as f:
 f.setparams((2,2,sr,0,'NONE','NONE'));f.writeframes((mix*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-y','-v','error','-i','Group Project.mp4','-i','Class Clown.wav','-filter_complex','[0:a]pan=stereo|c0=c0|c1=c0[voice];[voice][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.88:level=false:latency=1[m]','-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','Group Project - Music.mp4'],check=True)
