from scenes import *
from data import times
import json,os,time
r=Render(1920,1080)
for i in range(20):
 print(i,time.time(),flush=True)
 setup(i,r)
 for f in range(times[i]*24,times[i+1]*24):
  dest='cache/f/%04d'%f
  if os.path.exists(dest+'.jpg'):continue
  args=move(i,(f/24-times[i])/(times[i+1]-times[i]));img=r.frame(arrays(),*args,f/24)
  if i in (0,6,12):json.dump([list(map(float,r.screen((x,0,z)))) for x,z in (A,P,H)],open(dest+'.json','w'))
  img.save(dest+'.tmp','JPEG',quality=96,subsampling=0);os.rename(dest+'.tmp',dest+'.jpg')
 r.free(r.st)
