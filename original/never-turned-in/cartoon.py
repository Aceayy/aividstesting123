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
def actor(x,y,s,t,m='smile',hands=None,job=False,gaze=(0,0),hat=False):
 # origin at eyes, articulated sleeves and independently moving head
 tr(x,y,s)
 shirt=red if job else sea
 low='#af2a44' if job else deep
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
  if blink or m=='squint':line([(a-18,2),(a+18,2)],ink,7)
  elif m=='smile':curve((a-18,6),(a,-17),(a+18,6),ink,7)
  else:
   r=35 if m=='shock' else 28
   oval(a,6,r-3,r,'white',ink,4)
   dot(a+gaze[0],6+gaze[1],7 if m=='shock' else 12,ink)
   dot(a+gaze[0]+3,2+gaze[1],3,'white')
  q=10 if m in ('sad','shock') else -4
  line([(a-d*15,-34-q),(a+d*13,-34+q*.35)],ink,7)
 if m=='smile':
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
def sheet(x,y,s,label='F'):
 tr(x,y,s)
 rect(-81,-98,81,98,paper,6)
 for i in range(5):line([(-58,i*19-8),(53-(i%2)*25,i*19-8)],'#aab1bc',4)
 txt(-25,-50,'QUIZ',21)
 oval(39,-51,28,30,None,red,4)
 txt(39,-51,label,37,red,'comicbd')
 tr()

def school(t):
 room(t)
 if t<3.2:
  rect(430,76,548,209,'#23545b',0,None);rect(430,91,548,209,'#306967',0,None)
 if t<3.2:
  b=pop((t-1.65)/.56)
  actor(270,468+10*sin(t*4),1.04,t+.3,'smile' if t<2.1 else 'flat',[(-146,190-140*b),(155,180-92*b)],gaze=(-9,9))
  desk()
  sheet(244-136*b,663-75*b,.94,'?')
  rect(296,681,476,742,sea,14)
  txt(386,711,'TURN IN',27,paper)
  for i,(a,n,col) in enumerate([('WHAT IF YOU',55,paper),('NEVER TURNED IN',55,gold),('YOUR WORK?',65,paper)]):
   k=pop((t-.16*i+.1)/.42)
   if k>0:txt(270,114+i*69-(1-k)*90,a,n,col,'impact',ink,6)
  if t>2:
   u=pop((t-2)/.34)
   if u>0:
    tr(382,574,u);rect(-113,-37,113,37,paper,25);txt(0,0,'Tomorrow.',30,ink,'comicbd');tr()
  return
 t-=3.2
 n=min(24,int(t*7))
 actor(269,426+sin(t*7)*6,.95,t+.6,'shock' if t>2 else 'sad' if t>.8 else 'flat',[(-135,178-110*ease(t-1)),(135,178-110*ease(t-1))],gaze=(int(10*sin(t*11)),9))
 desk()
 for i in range(min(n+1,24)):
  u=ease((t-i/7)*7);x=(94 if i%2==0 else 446)+sin(i*6.78)*11
  y=-120+(802-(i//2)*38)*u
  sheet(x,y,.88,'0')
 rect(105,92,435,187,red,18)
 txt(270,140,f'{n} MISSING',54,paper,'impact')
 for i in range(3):
  u=ease((t-3.04-i*.14)/.37)
  if u:sheet(195+78*i,-144+u*(846-i*45),1.05,'0')
 if t>3.7:
  u=ease((t-3.7)/.5)
  rect(50,990-u*925,490,1800-u*925,ink,54)
def phone(t):
 rect(-4,-5,550,970,'#fda476',0,None)
 for i in range(8):
  for j in range(5):star(j*140+i%2*60,i*129+16,15,'#ffc88d')
 bump=sum(9*sin((t-a)*53)*exp(-9*(t-a)) for a in (.6,1.65,3.2,4.1) if t>a)
 tr(bump,0)
 rect(50,65,490,875,ink,54)
 rect(64,81,476,853,'#fff6e5',41)
 rect(211,90,329,112,ink,14)
 txt(270,218,'MOM',28)
 oval(270,163,37,37,red)
 for d in (-1,1):
  dot(270+12*d,161,4,ink)
  line([(270+d*5,155),(270+d*19,148)],ink,4)
 curve((258,180),(270,167),(282,180),ink,4)
 line([(78,246),(462,246)],'#e6d8ca',3)
 tr()
 for j,(start,x,y,lines) in enumerate([(0,92,268,['I checked your','grades.']),(.6,92,385,['24 zeros?!']),(1.65,191,476,['It’s a glitch.']),(3.2,92,570,['Then why did your','teacher send me']),(4.1,92,693,['24 EMAILS?!'])]):
  k=pop((t-start)/.32)
  if k<=0:continue
  tr(x+bump,y,k)
  a=[277,229,249,324,294][j];h=36+39*len(lines)
  c=sea if j==2 else red if j in (1,4) else '#e9dfd9'
  rect(0,0,a,h,c,21,ink,3)
  for i,m in enumerate(lines):txt(a/2,37+39*i,m,27 if j in (0,3) else 32,paper if j in (1,2,4) else ink)
  tr()
 if 2.35<t<3.2:
  for i in range(3):dot(113+i*20,595+sin(13*t+i)*5,6,ink)
 for d in (-1,1):
  x=270+d*243
  tr(x,713+sin(t*5)*7)
  rect(-41,-73,41,310,peach,41)
  line([(0,50),(-d*39,3),(-d*61,-49)],ink,65)
  line([(0,50),(-d*39,3),(-d*61,-49)],peach,54)
  tr()
def graph(t):
 rect(-10,-10,550,970,'#fff5d6',0,None)
 for i in range(32):
  line([(0,i*32),(540,i*32)],'#dfdacc',2)
 line([(62,0),(62,960)],'#ffb9af',3)
 txt(270,108,'YOUR GRADES',61,ink,'impact')
 pts=[(113,360),(206,437),(275,504),(350,610),(452,729)]
 u=4*ease(t/3)
 i=min(3,int(u));v=u-i
 x,y=[(1-v)*a+v*b for a,b in zip(pts[i],pts[i+1])]
 for j,((px,py),l) in enumerate(zip(pts,'ABCDF')):
  txt(34,py,l,39,red if j==4 else ink,'comicbd')
  if j<=u:dot(px,py,12,red)
 line(pts[:i+1]+[(x,y)],red,10)
 for j in range(3):
  a=(t*3+.29*j)%1
  line([(x-31-a*90,y-43-j*16-a*76),(x-8-a*90,y-28-j*16-a*76)],'#dc9c55',4)
 actor(x,y-117+6*sin(14*t),.34,t+.5,'shock' if t<3 else 'squint',[(-184,-45+sin(19*t)*47),(172,-54+cos(18*t)*58)])
 burst(445,728,t-2.88)
 if t>2.99:
  k=pop((t-2.99)/.44)
  tr(204,594,k);oval(0,0,94,94,paper,red,10);txt(0,1,'F',139,red,'comicbd');tr()
def office(t):
 rect(-10,-10,560,975,'#b0b6ec',0,None)
 for i in range(10):line([(i*59,0),(i*59,940)],'#989ed7',3)
 rect(38,48,502,963,'#955644',8)
 rect(59,69,481,964,'#b7704d',3)
 rect(83,103,457,211,gold,12)
 txt(270,158,"PRINCIPAL",51,ink,'impact')
 rect(93,247,447,528,'#accddb',13)
 poly([(99,403),(262,253),(349,253),(99,492)],'#ccedf0',None)
 oval(429,608,26,26,gold)
 a=pop((t-.1)/.6)
 actor(-130+349*a,452+10*sin(9*t),1.07,t+.32,'shock' if t>1.56 else 'sad',[(-137,200),(129,159)],gaze=(10,8))
 u=pop((t-.77)/.58)
 tr(270,1210-u*457,1)
 rect(-198,-178,198,190,paper,6)
 txt(0,-129,'SCHOOL OFFICE',27)
 line([(-165,-101),(165,-101)],ink,3)
 for i in range(5):line([(-153,-71+34*i),(144-i%2*48,-71+34*i)],'#bbb4b2',6)
 if t>1.58:
  z=1+1.35*(1-ease((t-1.58)/.19))
  tr(270,1210-u*457,z)
  rect(-182,-65,182,61,paper,11,red,8);txt(0,-1,'EXPELLED',72,red,'impact')
 tr()
 for d in (-1,1):
  oval(270+191*d,1275-u*457,38,46,peach)
  line([(270+169*d,1272-u*457),(270+182*d,1271-u*457)],shadow,4)
 burst(270,750,t-1.74)
 if t>2.75:
  x=540*(1-ease((t-2.75)/.48))
  rect(x,-10,x+560,980,red,0,None)
def job(t):
 rect(-20,-10,560,980,'#ffe5ae',0,None)
 for j in range(10):
  for i in range(7):rect(i*90-35*(j%2),j*70,i*90+90,j*70+70,None,0,'#ecc891',2)
 rect(-10,0,550,285,'#c32f39')
 rect(21,46,519,253,ink,16)
 arches(107,142,1.73)
 txt(338,115,'McDonald’s',45,paper,'impact')
 txt(339,175,'NOW HIRING',32,gold,'arialbd')
 for j in range(3):
  rect(410+j*42,345,447+j*42,519,'#d16b40',9)
  rect(406+j*42,342,451+j*42,386,red,5)
 rect(-20,504,555,657,'#bd6d4f',8)
 k=pop((t-.7)/.64)
 sad=ease((t-3.42)/.3)
 actor(254,445+8*sin(t*4)+17*sad,1.03,t+.4,'shock' if t>3.48 else 'smile' if t>1.1 else 'flat',[(-149,187-68*k),(139,161-41*k)],True,(0,10))
 rect(-20,655,559,970,'#c83842')
 rect(-20,651,560,761,'#fff3d6',4)
 rect(-20,755,560,779,'#d2ac8b')
 # bag sliding across the counter
 x=-135+247*k
 tr(x,644)
 poly([(-86,-113),(-63,-130),(-37,-113),(-4,-129),(29,-115),(74,-130),(91,93),(-88,93)],'#e79d50')
 rect(-88,-100,91,93,'#ffc176',3)
 rect(-88,47,91,93,red,2)
 dot(0,-27,57,red);arches(0,-27,1.27)
 tr()
 if t<1.4:
  rect(59,788,481,864,gold,18)
  txt(270,827,'A FEW YEARS LATER',36,ink,'impact')
 if t>1.7:
  z=pop((t-1.7)/.36)
  tr(62,86,z);rect(0,0,417,166,paper,30)
  poly([(302,158),(434,214),(378,158)],paper)
  line([(302,158),(378,158)],paper,9)
  txt(208,54,'You forgot',40,ink,'comicbd')
  txt(208,113,'my fries.',46,red,'comicbd');tr()
 if t>3.42:
  k=pop((t-3.42)/.45)
  tr(270,769,k)
  rect(-205,-62,205,62,red,17,ink,7)
  txt(0,1,'1 MISSING',68,paper,'impact');tr()
  burst(270,780,t-3.42)
def frame(t):
 global D
 pic=Image.new('RGB',(540*K,960*K),ink)
 D=ImageDraw.Draw(pic);tr()
 if t<7.4:school(t)
 elif t<12.8:phone(t-7.4)
 elif t<16.8:graph(t-12.8)
 elif t<20:office(t-16.8)
 else:job(t-20)
 return pic
if __name__=='__main__':
 if 'test' in sys.argv:
  grid=Image.new('RGB',(1080,1440))
  for i,t in enumerate([1,2.7,4.8,6.8,10,12.3,14.3,16.5,17.56,19,21.55,24.5]):
   grid.paste(frame(t).resize((270,480)),(270*(i%4),480*(i//4)))
  grid.save('check.jpg',quality=92)
 else:
  fps=24
  p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(fps),'-i','-','-an','-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','-metadata','title=What if you never turned in your work?','What if you never turned in your work.mp4'],stdin=subprocess.PIPE)
  for i in range(25*fps):
   p.stdin.write(frame(i/fps).tobytes())
  p.stdin.close()
  sys.exit(p.wait())

