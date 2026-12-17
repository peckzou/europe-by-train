import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import gaussian_filter1d
from narrate import lines
R=48000;N=70*R
rng=np.random.default_rng(39)
M,F,V=[np.zeros((N,2),'f') for _ in range(3)]
def put(a,t,y,p=0):
 i=int(t*R);y=y[:max(0,N-i)]
 if len(y):a[i:i+len(y)]+=y[:,None]*np.sqrt([1-p,1+p])
def note(t,k,d,v,p=0,s='pluck',a=M):
 x=np.arange(int(d*R))/R;w=x*6.2831853*440*2**((k-69)/12)
 y=np.sin(w)+.28*np.sin(2.001*w)+.11*np.sin(w*3.006)
 if s=='pad':y=(y+.7*np.sin(.996*w)+.6*np.sin(w*1.004))*.52*np.sin(np.pi*x/d)**1.3
 else:
  if s=='bell':y+=.48*np.sin(2.71*w)+.17*np.sin(4.21*w)
  y*=np.exp(-4*x/d)*(1-np.exp(-x*220))*np.minimum(1,(d-x)*30)
 put(a,t,v*y,p)
def air(t,d,v,l,h,p=0,a=F):
 x=np.arange(int(R*d))/R
 y=sosfilt(butter(2,[l,h],fs=R,btype='bandpass',output='sos'),rng.normal(size=len(x)))
 put(a,t,v*y/np.std(y)*np.sin(np.pi*x/d)**1.6,p)
ch=[[50,57,62,66,69],[45,52,61,64,69],[47,54,62,66,69],[43,50,59,62,69],[40,52,59,64,67],[45,52,57,62,64],[42,49,57,61,66]]
for b in range(46):
 t=b*1.5;c=ch[[0,1,2,3,0,6,4,5,3,0,4,1,2,5,3,1][b%16] if b<42 else [3,1,0,0][b-42]]
 for j,k in enumerate(c[1:]):note(t,k,2.7,.024,(-1)**j*.42,'pad')
 note(t,c[0],1.67,.069)
 for j,k in enumerate(([1,2,4,3,2,3] if t<21 else [2,3,4,1,3,4] if t<39 else [1,4,2,3,4,2])):
  if t>=57 and j%2:continue
  note(t+j*.25,c[k],.97,.041 if j%2==0 else .026,.33*(-1)**j)
 if b%4!=2:
  for j,k in enumerate([[3,4,2],[4,3],[3],[2,3,4]][b%4]):
   note(t+j*.5,c[k]+12,1.42,.028 if j else .036,-.17,'bell' if t>=39 else 'pluck')
 if 4<=t<57:
  for j in range(3):
   air(t+j*.5+.22,.115,.008,5500,11600,.44,M)
   if j:air(t+j*.5,.094,.013,650,3500,-.35,M)
  note(t,35,.48,.074)
for t in [4.46,20.6,23.51,38.52,41.5,62.5]:air(t,.92,.036,100,1300)
for t,k in [(7.76,52),(8.23,59),(37.6,68),(38.07,64),(45.92,89),(46.09,89),(55.9,90),(58.6,95),(58.75,94)]:
 note(t,k,2.4,.082,.23,'bell',F)
for t in [21,39,51]:
 air(t,2.95,.047,50,520,-.27)
 for j in range(14):
  for z in [0,.06]:air(t+j*.202+z,.063,.032,150,2200,.07*j-.49)
for t in [12,24,30,42,57]:
 for j in range(6):air(t+.39*j,.72,.013,300,3300,(-1)**j*.6)
for t in [9,15,27,33,54]:
 air(t,2.94,.016,320,1200)
 for j in range(7):air(t+j*.39,.112,.028,100,700,(-1)**j*.22)
for t in [48,51]:
 air(t,2.7,.016,190,1800)
 for j in range(3):
  x=np.arange(6500)/R;put(F,t+.5+j*.19,.027*np.sin(6.283*(2300*x+4900*x*x))*np.sin(np.pi*x/x[-1]),-.6)
air(60,3.28,.066,48,390);air(60.6,2.6,.021,1100,9000,.5)
duck=np.zeros(7000)
for i,(t,d,txt) in enumerate(lines):
 y,r=sf.read('voice/%02d.wav'%i);y=resample_poly(y,R,r)
 put(V,t,y*.122/np.std(y));duck[int(t*100):int(t*100+len(y)/480)]=1
duck=gaussian_filter1d(duck,12).repeat(480)[:,None]
mix=V+M*(1-.49*duck)+F*(1-.31*duck)
mix[-R*2:]*=np.linspace(1,0,R*2)[:,None]
sf.write('cache/mix.wav',.96*np.tanh(mix*1.44),R)
