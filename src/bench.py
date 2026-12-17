from city import *
import time
r=Render(1920,1080);road();row(-6);bigben(1,0);tree(-3,1);r.scene(arrays());clear()
for i in range(5):
 t=time.time();clear();bus(-2+i,3);img=r.frame(arrays(),(6,3,16),(0,3.9,0),38,0);print(time.time()-t)
img.resize((800,450)).save('/tmp/rbench.jpg')
