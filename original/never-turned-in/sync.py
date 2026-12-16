import cartoon,subprocess,math
# Liam take 1, original speech seconds -> corresponding scene time
keys=[(0,0),(2.44,1.66),(3.9,2.08),(5.12,3.2),(8.25,6.65),(8.62,7.4),(9.57,8),(11.26,9.05),(12.75,10.6),(14.03,11.51),(15.59,12.8),(16.43,13.4),(17.48,15.68),(19.78,16.8),(21.06,17.65),(21.74,18.39),(22.76,20),(24.7,21.38),(26.22,21.71),(27.79,23.44),(30.65,24.99)]
def scene(t):
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if t<b:return x+(y-x)*(t-a)/(b-a)
 return 24.99
fps=24
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','Liam-take1.mp3','-af','atempo=1.15,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,adelay=110:all=1,apad','-shortest','-c:a','aac','-b:a','192k','-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','-metadata','title=What if you never turned in your work?','What if you never turned in your work - Liam.mp4'],stdin=subprocess.PIPE)
for i in range(642):
 p.stdin.write(cartoon.frame(scene(max(0,i/fps-.11)*1.15)).tobytes())
p.stdin.close()
raise SystemExit(p.wait())
