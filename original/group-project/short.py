from PIL import Image, ImageDraw, ImageFont
from math import sin,cos,pi,exp
from functools import lru_cache
import subprocess,sys
K=2
ink='#251f39'; paper='#fff9e8'; red='#f54246'; gold='#ffca44'; sea='#15b4ad'; deep='#126679'; peach='#ffb67d'; hair='#502c35'; shadow='#cf6650'
def clamp(t):return max(0,min(1,t))
def ease(t):
 t=clamp(t);return t*t*(3-2*t)
def pop(t):
 t=clamp(t)-1;return 1+3*t**3+2*t**2
def tr(x=0,y=0,s=1):
 global X,Y,S
 X,Y,S=x,y,s
def xy(x,y):return round((X+x*S)*K),round((Y+y*S)*K)
def w(n):return max(1,round(n*S*K))
def rect(x,y,a,b,c=paper,r=0,o=ink,l=5):
 D.rounded_rectangle([xy(x,y),xy(a,b)],w(r) if r else 0,fill=c,outline=o,width=w(l))
def oval(x,y,a,b,c=paper,o=ink,l=5):
 D.ellipse([xy(x-a,y-b),xy(x+a,y+b)],c,o,w(l))
def dot(x,y,r,c):oval(x,y,r,r,c,None)
def line(p,c=ink,l=5):
 D.line([xy(*a) for a in p],fill=c,width=w(l),joint='curve')
 for a in (p[0],p[-1]):dot(*a,l/2,c)
def poly(p,c,o=ink,l=5):
 D.polygon([xy(*a) for a in p],c)
 if o:line(p+[p[0]],o,l)
def curve(a,b,c,col=ink,l=5):
 line([tuple((1-u)**2*x+2*u*(1-u)*y+u*u*z for x,y,z in zip(a,b,c)) for u in [i/16 for i in range(17)]],col,l)
@lru_cache(500)
def font(f,n):return ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',n)
def txt(x,y,t,n,c=ink,f='arialbd',outline=None,l=4):
 D.text(xy(x,y),t,font=font(f,w(n)),anchor='mm',fill=c,stroke_width=w(l) if outline else 0,stroke_fill=outline)
def star(x,y,r,c=gold):
 poly([(x+cos(i*pi/4)*r*(.35 if i%2 else 1),y+sin(i*pi/4)*r*(.35 if i%2 else 1)) for i in range(8)],c,ink,2)
def burst(x,y,t):
 if 0<t<.55:
  for i in range(12):
   a=i*pi/6;r=40+130*ease(t/.55)
   line([(x+cos(a)*d,y+sin(a)*d) for d in (r,r+34*(1-t/.55))],gold,7*(1-t/.55))
def actor(x,y,s,t,m='smile',hands=None,job=False,gaze=(0,0),hat=False,role=0,talk=False):
 # origin at eyes, articulated sleeves and independently moving head
 tr(x,y,s)
 peach,hair,shirt,low=[('#ffb67d','#502c35',sea,deep),('#b46a49','#30233b','#c094ff','#824cbd'),('#ffe1ad','#a64525',gold,'#ec782e'),('#e79a70','#453448','#485383','#27325c')][role]
 if role==1:
  for d in [-1,1]:oval(d*101,-100,65,70,hair)
 if role==3:oval(51,-144,56,52,hair)

 for dx in (-1,1):
  line([(dx*44,245),(dx*57,345)],ink,65)
  line([(dx*44,245),(dx*57,345)],'#48446a',52)
  rect(dx*62-42,323,dx*62+42,365,paper,18)
  line([(dx*62-35,352),(dx*62+35,352)],ink,4)
 oval(0,121,119,70,low)
 rect(-101,100,101,275,shirt,42)
 rect(-95,242,95,270,low,13,None)
 if not job:
  poly([(-60,230),(-39,198),(39,198),(60,230)],low,None)
  for d in (-1,1):
   line([(d*49,128),(d*27,173)],ink,7);line([(d*49,128),(d*27,173)],paper,3)
 else:
  rect(-65,156,19,191,paper,7,ink,3);txt(-23,174,'TRAINEE',14)
  arches(55,172,.53)
 if hands is None:hands=[(-126,248),(126,248)]
 for d,(hx,hy) in zip((-1,1),hands):
  arm=[(d*85,142),(d*137+(hx-d*120)*.22,192+(hy-190)*.21),(hx,hy)]
  line(arm,ink,61);line(arm,shirt,49)
  oval(hx,hy,30,29,peach)
  oval(hx-d*17,hy-15,13,12,peach,ink,3)
 tr(x,y+s*(sin(t*4)*3),s)
 oval(0,-49,121,112,hair)
 for d in (-1,1):
  oval(106*d,23,26,29,peach)
  curve((d*116,19),(d*104,10),(d*105,29),shadow,5)
 rect(-107,-102,107,106,peach,80)
 for d in (-1,1):oval(d*73,43,20,8,'#f68366',None)
 # curls
 for i,(a,b,r) in enumerate([(-90,-74,34),(-56,-106,43),(-10,-113,50),(43,-102,42),(86,-74,32),(-43,-83,34),(11,-97,35)]):
  dot(a,b,r+5,ink)
 for a,b,r in [(-90,-74,34),(-56,-106,43),(-10,-113,50),(43,-102,42),(86,-74,32),(-43,-83,34),(11,-97,35)]:dot(a,b,r,hair)
 curve((-83,-116),(-72,-140),(-46,-133),'#965047',8)
 curve((-19,-142),(5,-154),(21,-135),'#965047',8)
 if job or hat:
  rect(-111,-169,106,-74,red if job else deep,47)
  rect(-139,-101,116,-67,red if job else sea,18)
  if job:arches(0,-132,.62)
 blink=(t%2.71<.105)
 for d in (-1,1):
  a=d*45
  if m=='sleep':curve((a-18,0),(a,17),(a+18,0),ink,6)
  elif blink or m=='squint':line([(a-18,2),(a+18,2)],ink,7)
  elif m=='smile':curve((a-18,6),(a,-17),(a+18,6),ink,7)
  else:
   r=35 if m=='shock' else 28
   oval(a,6,r-3,r,'white',ink,4)
   dot(a+gaze[0],6+gaze[1],7 if m=='shock' else 12,ink)
   dot(a+gaze[0]+3,2+gaze[1],3,'white')
  q=10 if m in ('sad','shock') else -4
  line([(a-d*15,-34-q),(a+d*13,-34+q*.35)],ink,7)
 if role in (1,3):
  for d in [-1,1]:oval(d*45,5,40,38,None,ink,6)
  line([(-6,3),(6,3)])
 if talk:oval(0,57,21,6+abs(sin(20*t))*14,ink)
 elif m=='smile':
  curve((-28,49),(2,79),(31,45),ink,7)
 elif m=='shock':
  oval(0,64,20,23,ink);oval(1,75,12,6,red,None)
 elif m=='sad':curve((-24,72),(0,46),(24,72),ink,6)
 else:line([(-18,60),(17,57)],ink,6)
 if m in ('sad','shock'):
  yy=-36+55*((t*1.6)%1)
  poly([(102,yy-17),(91,yy+7),(112,yy+7)],'#70e7ff',ink,3);oval(102,yy+6,12,12,'#70e7ff',ink,3)
 tr()
def arches(x,y,s):
 for a in (-17,17):curve((x+(a-17)*s,y+22*s),(x+a*s,y-75*s),(x+(a+17)*s,y+22*s),gold,10*s)
def room(t):
 rect(-10,-10,550,970,'#ffdda1',0,None)
 rect(-30,56,572,471,'#af633c',10)
 rect(-14,74,556,448,'#23545b',0)
 rect(-10,91,550,427,'#306967',0,None)
 for i in range(6):
  line([(0,119+i*54),(540,119+i*54)],'#397471',2)
 txt(80,149,'x + 2',32,'#96d1b8','comicbd')
 txt(423,309,'a² + b²',26,'#96d1b8','comicbd')
 poly([(31,363),(73,267),(106,363)],None,'#96d1b8',4)
 rect(371,414,440,428,paper,5)
 rect(-20,543,560,980,'#f6a665',0,None)
 for i in range(0,560,60):line([(i,549),(i,960)],'#e68c50',3)
 oval(493,135,57,57,paper)
 line([(493,98),(493,135),(518,145)],ink,5)
 a=t*3;line([(493,135),(493+39*sin(a),135-39*cos(a))],red,3)
def desk():
 rect(-20,648,560,970,'#ae5b48')
 rect(-20,648,560,770,'#ffba66',10)
 rect(-20,764,560,794,'#ea8543',6)
 for i in range(5):line([(31+100*i,817),(31+100*i,970)],'#94483f',3)
def label(x,y,word,size=43,c=gold):
 txt(x,y,word,size,c,'impact',ink,5)
def box(x,y,words,k=1,c=paper,size=32):
 if k<=.01:return
 tr(x,y,k)
 h=len(words)*40/2+22
 rect(-211,-h+6,211,h+6,ink,24)
 rect(-211,-h,211,h,c,24)
 for j,word in enumerate(words):txt(0,40*j-h+43,word,size,ink,'comicbd')
 tr()
def pc(x,y,s,sticker,clr):
 tr(x,y,s)
 rect(-105,-128,105,1,'#acaac9',13)
 rect(-115,-11,115,9,'#ede3f6',8)
 dot(0,-65,34,clr);txt(0,-65,sticker,27,ink,'comicbd')
 tr()
def group(t):
 room(t)
 rect(-10,82,558,415,'#306967',0,None)
 for x,d,role in [(99,1,1),(441,-1,2)]:
  a=sin(t*23)*31
  actor(x,438+4*sin(t*10),.66,t+role,'flat', [(-117,197+a),(119,197-a)],gaze=(d*9,6 if t<1.9 else 0),role=role,hat=role==2)
 actor(270,481+7*sin(t*3),.77,t,'sleep',[(-126,177),(126,177)])
 desk()
 for x,c,name in [(96,'#c094ff','M'),(444,gold,'J')]:pc(x,694,.82,name,c)
 pc(270,732,.93,'?',sea)
 if t<3.85:
  for i,(start,msg,c,n) in enumerate([(0,'WHAT IF YOU DID',paper,49),(1.02,'ABSOLUTELY',gold,54),(1.8,'NOTHING',red,75),(2.35,'IN A GROUP PROJECT?',paper,43)]):
   k=pop((t-start)/.31)
   if k:label(270,124+62*i-65*(1-k),msg,n,c)
  for j in range(2):
   u=(t*.86+j/2)%1
   label(307+52*u,389-69*u,'z',int(18+17*u),paper)
  for x,amount,clr in [(100,'50%',paper),(270,'0%',red),(440,'50%',paper)]:label(x,810,amount,48,clr)
def days(t):
 room(t)
 rect(-10,85,555,422,'#306967',0,None)
 day=t<6.84
 a=t-(3.85 if day else 6.84)
 label(270,140,'DAY ONE' if day else 'DAY THREE',61)
 k=pop((a-.68)/.42)
 actor(245,493+5*sin(6*t),1.06,t,'smile' if day else 'flat',[(-149,219),(155,172-308*k if day else 131-70*k)],gaze=(10,-5),talk=.78<a<2.2)
 desk()
 pc(253,779,1.22,'?',sea)
 box(263,259,["I'll make the","title slide!"] if day else ["Wait. What's our","project about?"],k)
 if not day:
  for j in (0,2):
   if a>1.45+j*.19:label(68+198*j,420-36*sin(7*a+j),'?',52,red)
def volcano(x,y,s,t):
 tr(x,y,s)
 oval(0,46,103,14,'#704555')
 poly([(-86,43),(-29,-51),(29,-51),(88,43)],'#ad6151')
 poly([(-46,-17),(-29,-51),(29,-51),(54,-11),(25,-26),(11,6),(-6,-30),(-31,-8),(-31,-26)],red,ink,3)
 oval(0,-50,30,9,gold)
 for i in range(9):
  u=(t*1.1+i/9)%1
  dot(sin(i*13)*58*u,-51-200*u+203*u*u,3+6*(1-u),red if i%2 else gold)
 tr()
def night(t):
 rect(-8,-8,560,970,'#302952',0,None)
 rect(46,53,494,510,'#151c44',13)
 dot(380,164,56,'#fff4b7');dot(356,141,55,'#151c44')
 for i in range(16):star(75+i*93%361,80+i*121%312,4+i%6,paper)
 label(235,224,'11:59 PM',58,paper)
 actor(270,419,1.04,t,'sleep' if t<10.48 else 'shock',gaze=(0,11))
 desk()
 k=pop((t-10.62)/.63)
 pc(270,771,1.9,'?',sea)
 rect(84,745-164*k,456,788,ink,12)
 if k>.11:rect(95,752-164*k,445,776,'#b0c8ff',9,None)
 if k>.4:txt(270,756-80*k,'Science project',30)
def cursor(x,y):
 tr(x,y)
 poly([(0,0),(2,46),(14,35),(25,53),(36,47),(24,30),(40,28)],paper,ink,3)
 tr()
def slide(t):
 rect(-4,-4,550,970,'#c2bde6',0,None)
 rect(-5,0,548,179,paper,0,None)
 rect(21,66,64,120,gold,6,ink,3)
 rect(28,79,57,104,paper,2,ink,2)
 txt(239,92,'Volcano experiment',33)
 for i in range(3):
  dot(421+41*i,99,20,[sea,'#c094ff',gold][i]);txt(421+41*i,99,'YMJ'[i],17)
 rect(18,145,521,211,'#f2edff',14)
 if t<15.17:
  txt(270,179,'Last edited by Maya and Jay',24)
  u=ease((t-11.54)/2.9)
  header=D._image.crop((0,0,540*K,220*K))
  for j in range(4):
   y=237+j*323-u*648
   if y>900 or y<-80:continue
   if y<-310:continue
   rect(29,y,510,y+306,paper,12)
   txt(268,y+36,['Our hypothesis','Materials','Procedure','Results'][j],31,deep)
   for i in range(3):
    for z in range(4):
     yy=y+78+i*72+z*13
     line([(62,yy),(470-110*(z==3)-((i+j+z)*19)%48,yy)],'#65596f',6)
  D._image.paste(header,(0,0))
  rect(-8,789,550,980,ink,0,None)
  label(270,836,str(1+int(11*u))+(' PARAGRAPH' if 11*u<1 else ' PARAGRAPHS'),46,gold)
 else:
  done=t>=16
  txt(268,180,'Comic Sans' if done else 'Arial',29)
  rect(25,262,515,661,paper,16)
  txt(270,343,'VOLCANOES',58 if done else 63,ink,'comicz' if done else 'arialbd')
  volcano(270,534,1.26,t)
  txt(270,624,'MAYA   +   JAY   +   MAX',20)
  if not done:
   rect(105,212,429,365,paper,6)
   txt(260,247,'Arial',30)
   rect(109,282,425,358,'#a0e1dc',3,None)
   txt(262,318,'Comic Sans',34,ink,'comicbd')
   u=ease((t-15.16)/.75)
   cursor(452-140*u,594-263*u)
  else:
   cursor(312+100*ease((t-16)/.38),331+88*ease((t-16)/.38))
   burst(270,355,t-16)
   box(270,769,['+1 edit by Max'],pop((t-16)/.39),gold,33)
def projector():
 rect(-6,-6,550,970,'#f7b179',0,None)
 rect(-8,0,552,558,'#23545b',0,None)
 rect(21,65,519,489,paper,6)
 rect(9,50,531,81,'#aaa6c9',10)
 rect(9,476,531,501,'#aaa6c9',10)
 for j in range(9):line([(0,620+46*j),(540,620+46*j)],'#cf8855',3)
def show(t):
 projector()
 txt(270,147,'VOLCANOES',56,ink,'comicz')
 volcano(388,342,.97,t)
 for i,m in enumerate(['Hot lava','comes out.']):txt(154,257+52*i,m,37,deep,'comicbd')
 a=ease((t-17.78)/.79)
 x=241-71*a;y=645-18*a
 winner=pop((t-20.03)/.44)
 hx=x+151*.91;hy=y+.91*(36-68*a-59*winner)
 actor(x,y,.91,t,'smile' if winner else 'flat',[(-129,188-284*winner),(151,36-68*a-59*winner)],gaze=(7,-10),talk=t>18.35)
 line([(hx,hy),(365-127*a+144*winner,264+48*ease((t-18.64)/.68))],ink,7)
 dot(365-127*a+144*winner,264+48*ease((t-18.64)/.68),10,red)
 if t<18.28:box(270,805,['Presentation day'],1,gold,34)
 if winner:
  for x,y in [(44,436),(304,521),(338,681),(78,779)]:star(x,y,17*winner+4*sin(14*t))
def teacher(t):
 room(t)
 rect(-20,79,565,427,'#306967',0,None)
 a=pop((t-22.28)/.36)
 actor(271,485,1.13,t,'flat',[(-123,200),(126,173-116*a)],role=3,talk=t>22.33)
 desk()
 box(269,217,['And what did YOU','contribute, Max?'],a)
 rect(122,684,418,779,gold,13)
 txt(270,732,'MS. PARK',39,ink,'impact')
def end(t):
 projector()
 reveal=t>=27.68
 k=pop((t-27.68)/.33)
 if not reveal:
  txt(270,144,'SLIDE 12 OF 12',26,deep)
  dot(270,274,80,gold)
  actor(270,259,.32,t,'smile')
  rect(116,368,424,446,sea,18)
  txt(270,409,'MAX',52,paper,'impact')
 else:
  tr(270,208,.8+.2*k)
  txt(0,-43,'SOURCES OF',55,ink,'impact')
  txt(0,34,'ERROR',92,red,'impact')
  tr()
  for j,word in enumerate(['Wind','Bad measurements','Max']):
   if t>27.71+.27*j:
    y=314+j*57
    if j==2:
     rect(62,y-28,476,y+27,gold,11,ink,3)
     burst(261,y,t-28.25)
    txt(270,y,word,35 if j==2 else 29,ink,'comicbd')
 u=ease((t-28.17)/.25)
 for i,x in enumerate([89,451]):
  actor(x,632,.65,t+i+.3,'smile' if u else 'flat',role=i+1,hat=i==1,gaze=(9 if i==0 else -9,2))
 actor(270,641+u*33,.79+.1*u,t,'shock' if u else 'smile',[(-128,196-193*(1-u)),(128,196-193*(1-u))],gaze=(0,-10))
 if u:
  for x in (130,398):line([(x,525),(x+(x-270)*.12,493)],gold,7)
def frame(t):
 global D
 pic=Image.new('RGB',(540*K,960*K),ink)
 D=ImageDraw.Draw(pic);tr()
 for cut,f in [(3.85,group),(9.36,days),(11.55,night),(16.94,slide),(21.65,show),(24.3,teacher),(99,end)]:
  if t<cut:f(t);break
 return pic

if __name__=='__main__':
 if 'test' in sys.argv:
  grid=Image.new('RGB',(1080,1536))
  for i,t in enumerate([.7,3.4,5.7,8.87,10,11.34,12.7,14.77,15.94,16.58,17.54,19.43,20.97,23.43,26.48,29.23]):
   grid.paste(frame(t).resize((216,384)),(216*(i%5),384*(i//5)))
  grid.save('check.jpg',quality=93)
 else:
  p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','Liam-take1.mp3','-af','atempo=1.15,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,adelay=100:all=1,apad','-shortest','-c:a','aac','-b:a','192k','-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','-metadata','title=What If You Did Nothing in a Group Project?','Group Project.mp4'],stdin=subprocess.PIPE)
  for i in range(646):p.stdin.write(frame(max(0,i/24-.1)*1.15).tobytes())
  p.stdin.close()
  sys.exit(p.wait())

