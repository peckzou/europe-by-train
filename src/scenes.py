from math import hypot
from city import *
import json
def loc(lat,lon):return ((lon-2.3)*2.13,(50.58-lat)*3.39)
A=loc(*places['Big Ben']);P=loc(*places['Gare du Nord']);H=loc(*places['Centraal'])
path1=[A,loc(51.22,.77),loc(51.09,1.14),loc(50.93,1.8),loc(50.63,3.05),loc(49.89,2.86),P]
path2=[P,loc(49.89,2.86),loc(50.63,3.05),loc(50.84,4.32),loc(51.22,4.42),loc(51.92,4.47),H]
def sample(path,u):
 p=np.array(path);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 return [np.interp(u*l[-1],l,p[:,i]) for i in range(2)]
def geography():
 import shapely.geometry as g,mapbox_earcut as ear
 box(0,-.448,0,92,.432,80,(.068,.386,-.471))
 area=g.box(-11,43,16,59)
 for item in json.load(open('cache/land.json'))['features']:
  obj=g.shape(item['geometry'])
  if not obj.intersects(area):continue
  shape=obj.intersection(area).simplify(.017)
  for poly in getattr(shape,'geoms',[shape]):
   if poly.area<.001:continue
   xy=np.array([loc(y,x) for x,y in poly.exterior.coords[:-1]],'f')
   if len(xy)<3:continue
   idx=ear.triangulate_float32(xy,np.array([len(xy)],'uint32'))
   pts=np.insert(xy,1,0,axis=1)
   triangle(pts[idx], '91b06b' if poly.contains(g.Point(0,52)) else 'eabd70')
   for i,p in enumerate(pts):
    q=pts[i-1];quad(p,q,q-V(0,.26,0),p-V(0,.26,0),'b67547')
   for j in range(int(min(510,poly.area*5.7))):
    x,y=uniform(*poly.bounds[::2]),uniform(*poly.bounds[1::2]);a,z=loc(y,x)
    if abs(a)<14 and abs(z)<12 and poly.contains(g.Point(x,y)) and min(hypot(a-X,z-Z) for X,Z in [A,P,H])>1.4:
     cyl(a,.14,z,.17,uniform(.22,.51),choice([G,T,'69954e','c38c46']),6,.05)
 for path in [path1,path2]:
  for a,b in zip(path,path[1:]):beam((a[0],.039,a[1]),(b[0],.039,b[1]),.097,N,7)
 for (x,z),c in zip([A,P,H],[R,B,T]):
  cyl(x,.057,z,.747,.114,c,28)
  for i in range(10):
   a=i*.62831;h=uniform(.22,.47);xx=x+.593*cos(a);zz=z+.607*sin(a)
   box(xx,h/2+.086,zz,.221,h,.217,C,a);cyl(xx,h+.157,zz,.204,.19,brick,4,.01)
 n=len(L);bigben(0,0);g=np.concatenate(L[n:]);del L[n:];apply(g,(A[0],.07,A[1]),.12,.161)
 eiffel(*P,.174)
def mill(x,z,h=1,u=None):
 if u==None:
  cyl(x,h*1.28,z,h,2.56*h,T,9,.677);cyl(x,2.919*h,z,1.17*h,.85*h,'694536',8,.213)
  for j in range(6):box(x+.819*h*sin(j*pi/3),1.27*h,z+.819*h*cos(j*pi/3),.369*h,.61*h,.11*h,C,j*pi/3)
  cyl(x,2.196*h,z,1.16*h,.132*h,O,16)
  for j in range(16):cyl(x+1.109*h*sin(j*pi/8),2.46*h,z+1.109*h*cos(j*pi/8),.032*h,.49*h,C,5)
  return
 for i in range(4):
  a=i*pi/2+u
  def pt(r,l):return (x+h*(r*cos(a)-l*sin(a)),h*(2.69+r*sin(a)+l*cos(a)),z+h*1.278)
  beam(pt(0,0),pt(2.45,0),.071*h,N)
  quad(pt(.661,0),pt(2.37,0),pt(2.37,.346),pt(.661,.346),C)
  for j in range(9):beam(pt(.675+j*.211,0),pt(.675+j*.211,.37),.023*h,wood)
 ball(x,2.69*h,z+1.35*h,.19*h,.19*h,.18*h,R)
wood='763f27'
def boat(x,z):
 ball(x,.202,z,2.261,.32,.816,N);box(x,.414,z,3.916,.172,1.36,R)
 for j in range(6):box(x-1.55+.62*j,.77,z,.565,.668,1.15,'83c5cd')
 box(x,1.11,z,3.76,.137,1.238,C)
 for s in [-1,1]:box(x+s*1.76,.742,z,.11,.651,1.191,W)
def cup(x,y,z,s=1):
 cyl(x,y+.042*s,z,.626*s,.09*s,W,24)
 cyl(x,y+.326*s,z,.333*s,.52*s,W,28,1.36)
 cyl(x,y+.593*s,z,.398*s,.02*s,'4b2319',28)
 for j in range(14):
  def p(k):return (x+s*(.393+.187*cos(k*pi/7)),y+s*(.36+.17*sin(k*pi/7)),z)
  beam(p(j),p(j+1),.042*s,W)
def plate(x,y,z):
 cyl(x,y+.039,z,.78,.084,C,26);cyl(x,y+.096,z,.693,.04,W,26)
 for i in range(8):
  a=i*2.4;ball(x+.427*cos(a),y+.19,z+.398*sin(a),.134,.146,.146,choice([R,R,Y,'522547']),9)
def awning(x,z,y=2.65,clr=R):
 for i in range(10):
  c=clr if i%2 else C;X=x+(i-4.5)*.412
  box(X,y,z,.414,.088,1.88,c,R=tilt(.221));box(X,y-.359,z+.875,.411,.329,.082,c)
 for a in [-1,1]:cyl(x+a*1.96,1.211,z+.688,.047,2.45,wood)
def park():
 road(0,'81a448')
 for i in range(29):tree(uniform(-12,12),uniform(-9,-2.91),uniform(1,2.1))
 for j in range(380):
  x=uniform(-9,9);z=uniform(-2,6)
  if abs(x)>2.68:ball(x,.121,z,.093,.156,.104,choice(['fae78d',R,'ed814f',C,'f795ad']),6)
def canal(dinner=False):
 road(0,(.119,.344,-.426))
 box(0,.29,-4.61,37,.745,4.51,'ae8665')
 row(-5.64,True,.66)
 for j in range(-6,7):
  if j%2:tree(j*2.12,-3.03,1.188,.67)
  else:lamp(j*2.12,-2.686,1.967,.66)
 for j in range(-8,9):box(j*1.46,.611,-2.322,1.427,.154,.164,C)
 if dinner:
  box(0,.34,5.336,26,.69,5,'99745c');box(0,1.277,4.49,5.52,.25,2.48,wood)
  for j in [-1,1]:
   plate(j*1.377,1.419,4.69);cup(j*1.81,1.41,3.845,.71)
   cyl(j*.369,1.771,4.143,.095,.709,W);ball(j*.369,2.21,4.143,.07,.139,.07,lit)
def setup(i,r):
 clear();random.seed(12+i)
 if i in (0,6,12):
  geography();mill(*H,.42)
 elif i==1:
  road(0,'9a8471');row(-6.9);bigben(1,0)
  box(0,.011,3.84,38,.041,3.211,'615863')
  for j in range(-10,11):box(j*1.8,.042,4,.859,.02,.062,W)
  for j in [-7,-4,6,9]:tree(j,2,1.29);lamp(j+.99,2.16,2.36)
 elif i in [2,4,10]:
  road();row(-5)
  for j in [-1,1]:
   tree(j*5.61,1.386,1.32);lamp(j*3.27,-.29,2.3)
  if i==2:
   for j in range(-1,2):
    awning(j*4.21,-1.363,2.981,T)
    box(j*4.21,.571,-1,3.94,1.12,1.181,wood)
    for n in range(66):
     ball(j*4.21+(n%17-8)*.21,1.2+uniform(0,.068),-1.41+n//17*.228,.123,.124,.12,choice([R,O,Y,G]),7)
   for j in range(27):
    x=(j-13)*.503;z=.247;y=2.89+.02*x*x
    ball(x,y,z,.072,.096,.072,lit)
   box(0,.621,2.76,5.11,1.239,1.37,O)
  elif i==4:
   for j in range(-2,3):
    x=j*3.239;box(x,3.764,-2.25,3.239,.942,.562,'b1724b')
    arch(x,1.89,-1.953,1.536,C,.124)
    cyl(x-1.57,1.03,-1.91,.198,2.12,'edd2aa')
    box(x,4.294,-2.272,3.29,.164,.855,C)
   for x in [-2.82,3.12]:ball(x,.321,.1,.561,.643,.625,T);cyl(x,.26,.1,.403,.522,O)
  else:
   for j in [-1,1]:awning(j*2.8,-2.3,2.86,R);tree(j*4.27,-.03,1.47)
   for j in [-1,1]:beam((.349+j*.807,.02,1),(.349+j*.399,2.89,.81),.067,wood)
   box(.35,1.872,1,1.936,2.213,.107,C)
   for j in [-1,0,1]:
    x=.35+j*.566;h=1.872 if j else 2.26
    box(x,(1.09+h)/2,1.061,.499,h-1.075,.03,'d39672');ball(x,h,1.078,.255,.357,.039,'527a91',12)
    for a in [-1,1]:box(x+a*.12,1.398,1.096,.091,.434,.022,N)
   box(.35,1.028,1.071,1.781,.112,.035,G)
 elif i==3:
  road(0,sea);row(-8.3);bridge()
 elif i==5:
  road(0,wood);box(0,3.2,-1.41,22,7,.38,'281a37')
  for j in [-1,1]:
   for w in range(7):cyl(j*(3.282+w*.445),2.687,-.604,.399,5.497,choice(['ab1f32','921d31','741933']))
   box(0,5.23,0,12,.79,.634,brick)
   for k in range(40):ball((k-20)*.278,5.42, .39,.058,.058,.074,lit,6)
   for k in range(14):ball(j*3.206,k*.349+.16,.057,.077,.077,.126,lit)
  ball(.33,2.68,-.711,1.306,1.306,.115,Y,28);ball(.779,2.944,-.602,1.133,1.133,.109,'281a37',26)
  for j in range(53):ball(uniform(-3,3),uniform(.13,4.9),-1.061,.029,.029,.031,lit,6)
 elif i==7:
  road(0,sea);box(0,.027,-5,60,.25,12.41,'90a05d');row(-9.81);eiffel(1,-1,.998)
  for j in range(-9,10):
   if abs(j)>2:tree(j*1.57,.36,1.24)
  for j in [-1,1]:lamp(j*6.8,3.6,3.7)
 elif i==8:
  road()
  for j in [-1,0,1]:
   box(j*6,2.63,-4.11,6.1,5.24,2,'deae7b');windows(j*6,-3.06,6,5.2,6,3)
   box(j*6,5.29,-4.11,6.19,.24,2.19,C)
   cyl(j*6,6.01,-4.11,1.3,1.46,D,4,.67,Mx(4.786))
   for k in range(7):cyl(j*6-2.93+k*.984,2.56,-2.911,.086,5.21,C)
  for j in [-1,1]:
   tip=(0,3.944,0)
   for a,b in [((-3.1,0,3.1*j),(3.1,0,3.1*j)),((3.1*j,0,3.1),(3.1*j,0,-3.1))]:
    A,Bb,E=V(*a),V(*b),V(*tip)
    triangle([A,Bb,E],'5296ae' if a[0]!=b[0] else '427290')
    for k in range(15):
     t=k/15
     beam(A+(Bb-A)*t,A+(E-A)*t,.023,C,4);beam(Bb+(A-Bb)*t,Bb+(E-Bb)*t,.024,C,4)
 elif i==9:
  park();box(0,.028,.622,18,.162,5.22,sea)
  box(0,.188,-1.949,18,.327,.315,C)
  for j in range(8):ball(j*1.74-6,.62,-2.58,.674,.758,.634,T)
 elif i==11:
  road();church()
  for j in [-6,-5,5,6]:tree(j,.7,1.47)
 elif i in [13,17,18]:canal(i!=13)
 elif i==14:
  road();row(-8)
  box(0,2.18,-1.32,17.9,4.369,2.03,brick);windows(0,-.276,17.9,4.21,18,2)
  for j in [-1,1]:
   x=j*2.677;box(x,3.14,-.809,1.62,6.292,1.77,brick);windows(x,.109,1.57,6.226,2,4)
   cyl(x,7.3,-.806,1.357,2.06,N,4,.03,rot(.785))
   tree(j*6.164,1.27,1.75)
  box(0,2.44,-.797,4.65,4.88,2.37,brick);triangle([(-2.37,4.88,.4),(2.37,4.88,.4),(0,6.366,.4)],brick)
  for j in [-1,1]:beam((j*2.38,4.85,.466),(0,6.417,.466),.086,C);flag(j*2.666,8.25,-.786)
  for j in range(-3,4):box(j*.489,3.77,.443,.325,1.448,.09,B)
  box(0,1.02,.494,2.106,2.1,.083,D);arch(0,1.776,.558,1.08,C,.13)
  cyl(0,5.397,.451,.448,.142,Y,16,1,tilt(pi/2))
 elif i==15:
  park()
  for j in range(18):
   for k in range(12):box((j-8.5)*.279,.031,(k-5.5)*.279,.28,.056,.28,[R,'f18a72',W][j%2+k%2])
  plate(1.051,.072,.156);cup(-1.26,.073,.685,.63);cup(-.614,.073,1.158,.59)
  box(-.77,.481,-.462,1.935,.819,1.24,O)
  for j in range(6):box(-.77,.143+j*.129,-.462,1.955,.035,1.269,'f4b960')
  for j in range(9):ball(-1.44+(j%5)*.328,.871,-.696+j//5*.34,.181,.19,.177,choice([R,Y,G]))
 elif i==16:
  park();box(0,.036,4.994,36,.19,5.33,sea)
  for x,z,h in [(-5,-2.3,.928),(1,0,1.361),(7,-2,.797)]:mill(x,z,h)
 elif i==19:
  road(-.2,'9fc599')
  for j in range(37):ball(uniform(-27,27),uniform(1.3,6),uniform(-18,-9),2.927,.589,1.56,W,9)
  box(0,-.132,0,53,.12,3.63,D)
  for i0 in range(-15,16):box(i0*1.89,-.06,0,1.3,.017,.156,W)
 if i in [0,6,12]:r.scene(arrays(),26,'6aadb6','fae7ba',fog=.002)
 elif i in [5,17]:r.scene(arrays(),16,'30214e','d77b6c',(.732,.452,.335),.029)
 elif i in [1,7,11,13,16]:r.scene(arrays(),17,'7ca1c7','ffdda0',(1.11,.798,.56),.014)
 else:r.scene(arrays())
def plane(x,y,z,h=1):
 ball(x,y,z,1.873*h,.284*h,.326*h,W,18)
 for i in range(12):ball(x+(.119*i-.776)*h,y+.079*h,z+.314*h,.038*h,.044*h,.027*h,D)
 for j in [-1,1]:
  quad((x+.566*h,y,z),(x-.716*h,y,z+j*2.319*h),(x-1.114*h,y,z+j*2.298*h),(x-.366*h,y,z),C)
  cyl(x-.201*h,y-.137*h,z+j*1.099*h,.182*h,.648*h,B,12,1,spin(1.57))
 triangle([(x-1.57*h,y,z),(x-1.89*h,y+.864*h,z),(x-.759*h,y,z)],R)
def move(i,u):
 clear()
 t=u*(5 if i==0 else 4 if i==1 else 3);a=u-.5
 def crowd(z,h=.85,n=6):
  for j in range(n):
   x=(j-(n-1)/2)*2.16+(u-.5)*(2 if j%2 else -2)
   person(x,z+.193*cos(j),t,j,s=h,ang=1.44 if j%2 else -1.44)
 if i in (0,6,12):
  mill(*H,.42,t)
  path=path1+path2[1:] if not i else path1 if i==6 else path2
  for k in range(58):
   if k/58>u:break
   x,z=sample(path,k/58);cyl(x,.15,z,.081,.085,Y,7)
  for j in range(4):
   s=u-j*.047 if i else u-j*.021
   if s<0:continue
   x,z=sample(path,s);X,Z=sample(path,s+.009);ang=math.atan2(X-x,Z-z)
   box(x,.316,z,.326,.389,.552,W,ang);box(x,.363,z,.334,.105,.471,B,ang);box(x,.532,z,.31,.047,.516,R,ang)
  if not i:
   plane(-9+u*4,1.24+cos(u*3)*.18,-3+u*1.76,.56)
   return ((2.8-3*u,20-3.8*u,11-u*3),(-2.7,-.18,-.15),42)
  x,z=sample(path,u)
  return ((x*.46+.4,12.89-2.7*u,z*.43+6.1),(x*.574-.37,0,z*.62),44)
 if i==1:
  bus(-6+u*11,2.85);crowd(1.56,.844)
  return ((7-4.9*u,2.9+1.42*u,16-1.13*u),(.18,3.858,0),40)
 if i==2:
  person(.241,-.153,t,1,s=1.87,walk=False)
  for i0 in range(6):
   y=1.363+i0*.11;ball(0,y,2.59,1.319 if i0 in [0,5] else 1.229,.237 if i0 in [0,5] else .104,.534,[O,G,R,Y,T,'e69b42'][i0],16)
  for j in range(9):ball(-.922+j*.218,2.061-.103*(j/5-1)**2,2.794,.031,.019,.061,W,7)
  for j in [-1,1]:ball(j*1.32,1.381,2.776,.267,.263,.273,'eab27e')
  return ((1.01-2*u,2.876-.53*u,7.088-1.18*u),(0,1.77,2.18),38)
 if i==3:
  sail(2.15-u*3,3,.84);crowd(.071,.54)
  return ((-6.71+4.51*u,2.078+1.25*u,15.417),(0,2.777,0),37)
 if i==4:
  person(.536,1,t,3,s=2.134,walk=False)
  for j in range(3):
   q=t*3.1+j*2.094;ball(.55+.89*cos(q),1.49+1.821*abs(sin(q)),1.63,.162,.162,.162,[Y,R,B][j],12)
  for j in [-1,1]:person(j*2.6,.681,t,2+j,s=1.5,ang=-j*1.026,walk=False)
  return ((-1.138+u*3.117,1.729,8.198-u*1.095),(.255,1.756,.351),36)
 if i==5:
  for j in [-1,1]:
   for n in range(10):cyl(j*(.14+n*.364+min(1,u*1.64)*3.041),2.362,.51,.248,4.912,brick if n%2 else R)
  person(-1.17+.458*u,.39,t,0,s=1.847)
  return ((1.61-u*2,2.037,10.924-u*1.35),(0,2.62,0),35)
 if i==7:
  sail(-3+5*u,2.5,.628)
  return ((-5.9+5.3*u,2.15+u*1.9,17.9-u*1.71),(.39,4.07+.45*u,-.9),41)
 if i==8:
  crowd(3.86,1,7)
  return ((-6.821+u*4.62,2.417+1.79*u,13.12-1.12*u),(0,2.094,0),34)
 if i==9:
  sail(-1.5+u*3,.387,.849);person(1.31,-2.177,t,1,s=1.287)
  return ((2.4-u*2,1.032+.325*u,6.151-u*.5),(.09,.993,.377),32)
 if i==10:
  person(-1.09,.966,t,4,s=1.927,ang=1.406,walk=False)
  beam((-1.1,1.32,1.348),(.177+.319*sin(t*4),1.699+.214*cos(t*3),1.154),.034,Y)
  return ((-2.65+1.92*u,2.18,7.961-1.649*u),(.04,1.561,1),35)
 if i==11:
  crowd(4.52,.85)
  return ((2.52-3.614*u,1.526+1.88*u,14.829-u*1.254),(.09,3.242,0),37)
 if i==13:
  boat(-3.774+u*7.293,.655)
  for j in range(6):person(j*2.29-5.7+u*1.8,-2.934,t,j,.69,.664,1.502)
  return ((-5.52+u*3.95,1.572+.433*u,9.743-u*2),(-1.713+u*3.61,1.87,-1.109),39)
 if i==14:
  crowd(1.216,1.065,7)
  for j in [-1,1]:
   x=-4.278+u*7.949;z=2.35
   for n in range(12):
    def rim(k):return (x+.566*j+.419*cos(k*.5236),.427+.419*sin(k*.5236),z)
    beam(rim(n),rim(n+1),.038,D)
   beam((x+.566*j,.427,z),(x+.213*j,.955,z),.052,R)
   beam((x-.213,.95,z),(x+.213,.95,z),.052,R)
  return ((-4.73+u*4.6,2.284,17.26-2.24*u),(0,3.413,-.165),39)
 if i==15:
  theta=min(1,u*1.684)*1.974
  box(-.77,.9+.619*sin(theta),-1.078+.619*cos(theta),2.01,.134,1.28,'bc6c39',R=tilt(-theta))
  person(2.66-u*.78,-1.74,t,1,s=1.37,ang=-.26)
  return ((2.121-u*3.372,3.727-u*1.32,6.038-.91*u),(-.1,.637,-.109),37)
 if i==16:
  for x,z,h in [(-5,-2.3,.928),(1,0,1.361),(7,-2,.797)]:mill(x,z,h,t*.752+x)
  person(-2.1+u*2.34,1.66,t,0,s=1.225,ang=1.4)
  return ((-4+u*5.381,1.57+u*.941,14.38-1.214*u),(.196,2.91,0),36)
 if i in [17,18]:
  boat(4.45-2.43*u,-.29)
  if i==17:return ((-1.21+u*2.021,2.09+.491*u,8.46+u*.81),(0,1.759,3.55),43)
  return ((3.324-u*1.766,5.849-u*2.335,6.218+u*1.133),(1.366,1.642,4.46),40)
 if i==19:
  plane(-4.6+u*10, .392+4.41*u*u,0,1.29)
  return ((-1.68+u*8.71,2.08+u*2.37,8.5+u*2.886),(-3.24+u*8.25,.407+u*u*3.84,0),36)
