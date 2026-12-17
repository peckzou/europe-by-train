from engine import *
from data import *
from random import choice,uniform
C='ffe8ba';W='fffbde';D='233445';B='225975';R='c33933';T='177365';Y='f9b932';O='c68046';G='779849';M='80463a';N='46313e';lit=(1.44,1.04,.51);sea=(.115,.475,-.56);brick='ab533c'
def road(y=0,c='d1ad81'):box(0,y-.21,0,62,.41,60,c)
def tree(x,z,s=1,y=0):
 cyl(x,y+.78*s,z,.118*s,1.69*s,'654433',7,.57)
 for i in range(3):
  t=i*2.4
  ball(x+cos(t)*.274*s,y+(1.49+i*.285)*s,z+sin(t)*.293*s,.72*s,.75*s,.679*s,choice(['538445','377950','578b4a','83a64a','3d7942']),7)
def arch(x,y,z,r,c,th=.07):
 for i in range(14):
  a=i*pi/14;b=a+pi/14
  beam((x+r*cos(a),y+r*sin(a),z),(x+r*cos(b),y+r*sin(b),z),th,c,6)
def lamp(x,z,h=1.9,y=0):
 cyl(x,y+h*.45,z,.051,h*.91,D,8,.65);cyl(x,y+.155,z,.117,.31,D)
 cyl(x,y+h-.08,z,.139,.312,lit,6,1.16);cyl(x,y+h+.156,z,.227,.177,D,6,.09)
def flag(x,y,z):
 cyl(x,y+.362,z,.018,.925,C,5)
 for i,c in enumerate([R,W,B]):box(x+.331,y+.696-i*.119,z,.627,.121,.024,c)
def windows(x,z,w,h,cols,rows,light=False,y=0):
 for i in range(cols):
  a=x+w*((i+.5)/cols-.5)
  for j in range(rows):
   b=y+h*(j+.53)/rows;ww=w/cols*.485;hh=h/rows*.62
   box(a,b,z,ww,hh,.079,C)
   box(a,b,z+.045,ww*.79,hh*.849,.064,lit if light or random.random()<.084 else D)
   box(a,b,z+.087,.038,hh,.029,C)
   box(a,b-hh*.49,z+.077,ww*1.14,.061,.121,W)
def house(x,z,w,h,c,canal=False,y=0):
 box(x,y+h/2,z,w,h,2,c)
 windows(x,z+1,w,h,3,int(h/1.15)+1,False,y)
 box(x,h+y,z,w+.11,.143,2.13,C)
 if canal:
  for i in range(4):box(x,h+y+.126+i*.224,z,w*(1-i*.219),.244,2,c)
  box(x,y+h+.347,z+1,.318,.35,.077,D)
  box(x,y+h+.899,z,w*.371,.115,2.1,C)
 else:
  cyl(x,y+h+.425,z,1,.904,D,4,.705,R=rot(.785) if w==1 else Mx(w))
  for i in [-1,1]:box(x+i*w*.318,h+y+.652,z,.29,1.24,.39,brick)
def Mx(w):return np.diag([w*.74,1,1.51])@rot(pi/4)
def row(z,canal=False,y=0):
 for i in range(-5,6):
  house(i*3,z,2.978,uniform(3.51,6.21),choice([brick,N,'8f4432','874739','5d6973','bb6038'] if canal else ['efc999','e5b484','bf7858','f6d5a3','cc9d7a']),canal,y)
def person(x,z,t,k=0,y=0,s=1,ang=0,walk=True):
 # animated hips, knees and shoulders
 top=[R,B,T,O,'e89980',Y,N,W][k%8];skin=['c67c4c','e6a56d','9b5a3e','f9c997'][k%4]
 def p(a,b,c):return (x+s*(cos(ang)*a+sin(ang)*c),y+s*b,z+s*(-sin(ang)*a+cos(ang)*c))
 u=t*6+k;v=sin(u) if walk else 0
 for i in [-1,1]:
  hip=p(.089*i,.423,0);knee=p(.087*i,.242,.113*v*i+.051)
  foot=p(.093*i,.058+max(0,i*cos(u))*.066*int(walk),.188*v*i)
  beam(hip,knee,.072*s,D);beam(knee,foot,.06*s,D)
  ball(*foot,.078*s,.055*s,.111*s,N,6,rot(ang))
  a=p(.158*i,.791,0);b=p(.21*i,.637,-.089*v*i);c=p(.204*i,.511,-.17*v*i+.031)
  beam(a,b,.067*s,top);beam(b,c,.054*s,top);ball(*c,.061*s,.067*s,.06*s,skin,6)
 cyl(*p(0,.627,0),.19*s,.423*s,top,9,.78)
 ball(*p(0,1,0),.182*s,.201*s,.18*s,skin,9)
 for i in [-1,1]:ball(*p(.069*i,1.01,.166),.017*s,.022*s,.015*s,N,6)
 ball(*p(0,1.13,-.022),.194*s,.121*s,.182*s,N,8)
 if k%2==0:
  cyl(*p(0,1.169,0),.241*s,.035*s,O,12);cyl(*p(0,1.226,0),.158*s,.134*s,Y,12,.88)
 if k%3==0:box(*p(0,.662,-.178),.278*s,.321*s,.161*s,M,ang)
def bus(x,z,k=R):
 box(x,.918,z,3.39,1.416,1.064,k)
 for j in range(2):
  for i in range(6):box(x-1.388+i*.548,.677+j*.652,z+.543,.458,.434,.025,D)
  box(x+1.7,.677+j*.652,z,.034,.44,.969,B)
 box(x,.98,z+.551,2.71,.128,.041,'ffba43')
 for a in [-1,1]:
  for b in [-1,1]:
   cyl(x+a*1.146,.29,z+b*.49,.281,.16,N,16,1,tilt(pi/2))
   cyl(x+a*1.146,.29,z+b*.49,.121,.18,C,12,1,tilt(pi/2))
  ball(x+1.71,.413,z+.386*a,.06,.081,.082,lit)
def bigben(x,z):
 for a in [-1,1]:
  box(x+3.41*a,1.49,z,5.465,2.98,1.73,'ca8a43');windows(x+3.41*a,z+.892,5.46,2.78,11,2)
  for j in range(12):
   X=x+a*(.87+j*.471);box(X,1.66,z+.95,.075,3.32,.158,'f7c369')
   cyl(X,3.473,z+.95,.11,.516,D,4,.01)
 box(x,3.224,z,1.467,6.448,1.54,'cc9248')
 for i in range(7):box(x-.637+i*.213,2.46,z+.79,.059,4.88,.084,'ffe29d')
 for y in [1.23,4.93,5.09,6.614,6.794]:box(x,y,z,1.706,.122,1.755,'fbcd76')
 for i in range(4):box(x-.485+.32*i,5.82,z+.78,.235,1.372,.033,'855630')
 for p,ang in [((x,5.836,z+.845),tilt(pi/2)),((x+.81,5.836,z),spin(pi/2)),((x-.81,5.836,z),spin(pi/2))]:
  for r,l,c in [(.683,.114,N),(.611,.134,Y),(.547,.173,W)]:cyl(*p,r,l,c,40,1,ang)
 for i in range(12):
  t=i*pi/6;box(x+.455*sin(t),5.836+.455*cos(t),z+.946,.026,.099,.025,N,R=spin(-t))
 for a in [-.58,pi]:beam((x,5.836,z+.967),(x+.338*sin(a),5.836+.338*cos(a),z+.967),.031,N)
 for y,r,h,q,c in [(7.192,1.278,.718,.472,D),(7.743,.614,.392,.928,O),(8.58,.731,1.227,.029,D),(9.22,.128,.31,0,Y)]:cyl(x,y,z,r,h,c,4,q,rot(pi/4))
def eiffel(x,z,s=1):
 def node(i,j,l):
  y,r=[(0,2.3),(1.99,1.348),(3.876,.749),(6,.386),(9.69,.164)][l]
  return V(x+i*r*s,y*s,z+j*r*s)
 for i in [-1,1]:
  for j in [-1,1]:
   for l in range(4):
    a=node(i,j,l);b=node(i,j,l+1)
    beam(a,b,.134*s if l<2 else .077*s,'693e31',6,.84)
    c=node(-i,j,l) if i==j else node(i,-j,l);d=node(-i,j,l+1) if i==j else node(i,-j,l+1)
    for k in range(6):
     m=k/6;n=(k+1)/6
     p=a+(b-a)*m;q=b*n+a*(1-n);v=c+(d-c)*m;w=d*n+c*(1-n)
     if l>0 or k>4:
      beam(p,w,.035*s,'955432',4);beam(q,v,.028*s,'773c2e',4)
     else:
      beam(p,q*.778+w*.222,.036*s,M,4);beam(p*.778+v*.222,q,.036*s,M,4)
 for a in [-1,1]:arch(x,0,z+a*1.76*s,1.79*s,M,.074*s)
 for l in [1,2,4]:
  p=node(1,1,l);r=(p[0]-x)*2+.46*s
  box(x,p[1],z,r,.214*s,r,'633d33');box(x,p[1]+.124*s,z,r,.057*s,r,'dbae72')
 cyl(x,10.21*s,z,.059*s,1.111*s,D,8,.27)
def bridge():
 for x in [-3.68,3.68]:
  box(x,.496,0,2.25,1.41,2.786,'d9ac84');box(x,3.112,0,1.79,4.371,1.927,'dcad81')
  windows(x,1,1.72,3.584,3,3,False,1.619)
  box(x,1.8,1.018,.873,1.345,.109,D);arch(x,2.1,1.084,.511,C)
  for i in [-1,1]:
   for j in [-1,1]:
    cyl(x+.82*i,3.28,j*.85,.221,4.56,C,8)
    cyl(x+.82*i,5.965,j*.85,.292,1.219,B,8,.02)
  box(x,5.24,0,2.045,.28,2.145,C);cyl(x,5.906,0,1.217,1.285,D,4,.03,rot(.785));flag(x,6.54,0)
  for s in [-1,1]:
   for j in range(14):
    def pt(k):return (x+s*k*.551,4.48-2.985*(1-(1-k/14)**2),.828)
    if s*x>0:
     a=pt(j);beam(a,pt(j+1),.104,'308ec6');beam(a,(a[0],1.33,.828),.034,W)
 box(0,1.169,0,25,.284,1.613,'287db1');box(0,4.54,0,6.24,.497,1.16,B)
 for j in range(22):beam((-2.85+j*.27,4.344,.626),(-2.58+j*.27,4.743,.626),.035,W)
 for j in range(70):box(j*.341-12,1.43,.791,.056,.34,.055,W)
 box(0,1.597,.785,24,.066,.066,B)
def sail(x,z,s=1):
 ball(x,.167*s,z,1.48*s,.301*s,.45*s,M)
 box(x,.36*s,z,2.626*s,.106*s,.692*s,C)
 cyl(x,1.53*s,z,.037*s,2.43*s,O)
 triangle([(x,2.69*s,z),(x+.09*s,.482*s,z),(x+1.238*s,.482*s,z)],C)
 for i in range(5):
  h=i*.371;f=lambda k:(x-1.05*s*(1-k/1.96),(.49+k)*s,z)
  quad((x-.08*s,(.49+h)*s,z),f(h),f(h+.37),(x-.08*s,(.86+h)*s,z),R if i%2==0 else W)
def dome(x,y,z,r):
 cyl(x,y+r*.424,z,r,r*.85,C,20)
 for i in range(12):
  a=i*pi/6;box(x+r*sin(a),y+.443*r,z+r*cos(a),r*.219,r*.65,.08,B,a)
 ball(x,y+.813*r,z,r,r*1.227,r,'f8ebd7',20)
 for i in range(12):
  a=i*pi/6
  for j in range(6):
   def pt(q):return (x+r*sin(a)*cos(q*.26),y+r*(.814+1.243*sin(q*.26)),z+r*cos(a)*cos(q*.26))
   beam(pt(j),pt(j+1),.032,O)
 cyl(x,y+2.112*r,z,.05,.61,Y);box(x,y+2.158*r,z,.32,.065,.053,Y)
def church():
 box(0,1.738,-.6,7.14,3.48,3.81,C)
 dome(0,3.47,-.966,1.672)
 for s in [-1,1]:dome(2.63*s,3.41,.21,.971)
 box(0,2.01,1.242,4.066,4.025,.675,W)
 triangle([(-2.18,3.95,1.613),(2.18,3.95,1.613),(0,5.45,1.613)],W)
 for i in [-1,0,1]:
  x=i*1.28
  box(x,1.21,1.607,.976,2.06,.062,'644135')
  cyl(x,2.12,1.63,.515,.085,D,18,1,tilt(pi/2));arch(x,2.13,1.696,.542,O,.067)
  cyl(x,1.44,1.71,.093,2.36,C,10)
 for j in range(9):box(0,.34-.04*j,1.91+j*.267,5.6,.47-.045*j,.395,W)
 cyl(0,3.646,1.644,.538,.167,B,24,1,tilt(pi/2))
 for j in range(8):beam((0,3.646,1.741),(.53*cos(j*.786),3.646+.53*sin(j*.786),1.741),.032,C)
