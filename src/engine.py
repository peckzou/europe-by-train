import numpy as np, moderngl as gl, os, random, math,functools
from math import pi,sin,cos,sqrt
from PIL import Image
from functools import lru_cache
V=lambda *p:np.array(p,dtype='f')
def unit(x):return x/(np.linalg.norm(x)+1e-10)
def look(p,q):
 f=unit(q-p);r=unit(np.cross(f,V(0,1,0)));u=np.cross(r,f)
 a=np.eye(4,dtype='f');a[:3,:3]=[r,u,-f];a[:3,3]=-a[:3,:3]@p;return a
def perspective(angle):
 f=1/math.tan(math.radians(angle)/2)
 return np.array([[f*9/16,0,0,0],[0,f,0,0],[0,0,-1.001,-.2001],[0,0,-1,0]],'f')
@lru_cache(None)
def col(c):return np.array(bytes2(c),'f')/255
def bytes2(c):return tuple(bytes.fromhex(c))
@lru_cache(None)
def rot(a):
 s,c=sin(a),cos(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]],'f')
@lru_cache(None)
def spin(a):
 s,c=sin(a),cos(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]],'f')
@lru_cache(None)
def tilt(a):
 s,c=sin(a),cos(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]],'f')
M=np.eye(3,dtype='f');L=[]
def clear():L.clear()
def arrays():return np.concatenate(L) if L else np.zeros((0,9),'f')
def add(g,p,scale,c,R=M):
 a=np.empty((len(g),9),'f');a[:,:3]=(g*scale)@R.T+p
 a[:,6:]=col(c) if isinstance(c,str) else c;L.append(a)
def triangle(points,c):add(np.array(points,dtype='f').reshape(-1,3),(0,0,0),1,c)
def quad(a,b,c,d,k):triangle([a,b,c,c,d,a],k)
def apply(a,at=(0,0,0),angle=0,scale=1,R=None):
 m=rot(angle) if R is None else R
 b=a.copy();b[:,:3]=((a[:,:3]*scale)@m.T)+at;L.append(b)
@lru_cache(None)
def shape(n=12,q=1):
 verts=[]
 for i in range(n):
  a,b=2*pi*i/n,2*pi*(i+1)/n
  A=(sin(a),-.5,cos(a));B=(sin(b),-.5,cos(b));C=(sin(b)*q,.5,cos(b)*q);D=(sin(a)*q,.5,cos(a)*q)
  verts.extend([A,B,C,C,D,A,(0,-.5,0),B,A,(0,.5,0),D,C])
 return np.array(verts,'f')
cube=shape(4)@rot(pi/4)*V(.70710678,1,.70710678)
def box(x,y,z,w,h,d,c,a=0,R=None):add(cube,(x,y,z),V(w,h,d),c,rot(a) if R is None else R)
def cyl(x,y,z,r,h,c,n=12,q=1,R=M):add(shape(n,q),(x,y,z),V(r,h,r),c,R)
def beam(p,q,r,c,n=6,r2=1):
 a=V(*p);b=V(*q);v=b-a;h=math.sqrt(v@v)
 if h<1.e-6:return
 R=rot(math.atan2(v[0],v[2]))@tilt(math.acos(max(-1,min(1,v[1]/h))))
 add(shape(n,r2),(a+b)*.5,V(r,h,r),c,R)
@lru_cache(None)
def sp(n):
 tri=[]
 def pt(i,j):
  t=i*2*pi/n;v=pi*(j/(n//2)-.5);return (sin(t)*cos(v),sin(v),cos(t)*cos(v))
 for i in range(n):
  for j in range(n//2):
   a,b,c,d=pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1);tri.extend([a,b,c,c,d,a])
 return np.array(tri,'f')
def ball(x,y,z,w,h,d,c,n=8,R=M):add(sp(n),(x,y,z),V(w,h,d),c,R)
def mesh(a):
 x=a[:,:3].reshape(-1,3,3);n=np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-10
 a[:,3:6]=np.repeat(n,3,axis=0);return a
class Render:
 def __init__(self,w,h):
  self.W=w;self.H=h
  c=self.c=gl.create_standalone_context(backend='egl')
  self.rt=c.simple_framebuffer((w,h),components=3)
  self.shadow=c.depth_texture((1536,1536));self.shadow.repeat_x=self.shadow.repeat_y=False;self.shadow.compare_func='<='
  self.light=c.framebuffer(depth_attachment=self.shadow)
  self.sp=c.program(vertex_shader='''#version 330
in vec3 p;uniform mat4 sm;void main(){gl_Position=sm*vec4(p,1);}''',fragment_shader='''#version 330
void main(){}''')
  self.prog=c.program(vertex_shader='''#version 330
uniform mat4 vp,sm;in vec3 p,n,k;out vec3 world,normal,base;out vec4 sh;void main(){world=p;normal=n;base=k;gl_Position=vp*vec4(p,1);sh=sm*vec4(p,1);}''',fragment_shader='''#version 330
in vec3 world,normal,base;in vec4 sh;out vec4 frag;uniform sampler2DShadow depth;uniform vec3 eye,sun,haze,lit;uniform float clock,fog;
void main(){
 vec3 n=normalize(normal);vec3 v=eye-world;
 if(dot(n,v)<0)n=-n;
 float nd=max(dot(n,sun),0.);
 vec3 u=sh.xyz*.5+.5;
 float occ=1.;
 if(max(abs(sh.x),abs(sh.y))<.996){
 u.z-=.00042+.00075*(1.-nd);
 occ=texture(depth,u);
 }
 float d=length(v);
 vec3 c=base*((.69+.11*n.y)*mix(vec3(1.),haze,.16)+lit*(.19+.48*nd)*(.13+.87*occ));
 if(base.r>1.05)c=base;
 if(base.b<0.){
 float s=sin(world.x*3.+sin(world.z*12.+clock*1.64))+sin(world.z*36.+sin(world.x*2.)+clock*3.);
 c=mix(abs(base),haze,.24+.06*s)*(.71+.25*occ);
 c+=.45*smoothstep(1.74,2.,s)*(.75+.25*sin(world.x*9.));
 }
 float f=clamp((d-8.)*fog,0.,.78);
 c=mix(c,haze,f);
 frag=vec4(c,1);
}''')
  self.bg=c.program(vertex_shader='''#version 330
out vec2 uv;void main(){uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(uv*2.-1.,.9999,1);}''',fragment_shader='''#version 330
in vec2 uv;out vec4 frag;uniform vec3 bg,sky;uniform float clock;
void main(){
 vec3 c=mix(bg,sky,smoothstep(.32,1.12,uv.y));vec2 p=(uv-vec2(.795,.751))*vec2(1.78,1);
 float d=dot(p,p);
 c+=vec3(1.,.79,.51)*(.31*exp(-17.*d)+.59*(1.-smoothstep(.0021,.0023,d)));
 frag=vec4(c,1);
}'''.replace('uniform float clock;',''))
  self.bgv=c.vertex_array(self.bg,[])
 def upload(self,a):
  if not len(a):return None
  buf=self.c.buffer(mesh(a).tobytes());return (buf,self.c.vertex_array(self.sp,[(buf,'3f 24x','p')]),self.c.vertex_array(self.prog,[(buf,'3f 3f 3f','p','n','k')]))
 def free(self,o):
  if o:
   for q in o[::-1]:q.release()
 def scene(self,a,sz=17,sky='68b9cb',haze='ffe7bb',lit=(1,.875,.68),fog=.012):
  self.st=self.upload(a);sm=np.diag([1/sz,1/sz,-1/66,1]).astype('f');sm[2,3]=-1
  light=unit(V(-.72,1,.53));self.sm=sm@look(light*60,V(0,0,0))
  for pr in [self.prog,self.sp]:pr['sm'].write(self.sm.T.copy())
  self.bg['sky'].value=tuple(col(sky));self.bg['bg'].value=tuple(col(haze))
  self.prog['haze'].value=tuple(col(haze));self.prog['lit'].value=lit;self.prog['fog'].value=fog;self.prog['sun'].value=tuple(light)
 def frame(self,a,eye,at,angle,clock):
  c=self.c;eye=V(*eye);self.vp=perspective(angle)@look(eye,V(*at))
  self.prog['vp'].write(self.vp.T.copy());self.prog['eye'].value=tuple(eye);self.prog['clock'].value=clock
  mov=self.upload(a);objs=[o for o in (self.st,mov) if o]
  self.light.use();self.light.clear();c.enable(gl.DEPTH_TEST)
  for o in objs:o[1].render()
  self.rt.use();self.rt.clear();c.disable(gl.DEPTH_TEST);self.bgv.render(vertices=3);c.enable(gl.DEPTH_TEST);self.shadow.use(0)
  for o in objs:o[2].render()
  self.free(mov)
  return Image.frombytes('RGB',(self.W,self.H),self.rt.read(components=3),'raw','RGB',0,-1)
 def screen(self,p):
  x,y,z,w=self.vp@V(*p,1);return ((1+x/w)*self.W/2,(1-y/w)*self.H/2)
