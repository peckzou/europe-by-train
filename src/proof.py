from scenes import *
r=Render(640,360)
for i in range(20):
 setup(i,r);args=move(i,.58);img=r.frame(arrays(),*args,1);img.save('/tmp/rail%02d.jpg'%i);r.free(r.st)
