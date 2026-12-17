from printshop import *
import subprocess,sys
shade=Image.new('L',(1,1080));shade.putdata([int(232*max(0,min(1,(y-687)/338))**.86) for y in range(1080)]);shade=shade.resize((1920,1080))
def plate(i,u):
 k,title,when,msg,start,end=shots[i];z=days[k-1];c=color(k)
 p=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(p)
 if not i:
  d.rounded_rectangle((62,314,693,770),33,ink);d.rounded_rectangle((76,328,679,756),27,outline=gold,width=2)
  txt(d,122,402,'A   R A I L   J O U R N E Y',31,gold)
  txt(d,113,503,'Europe',115,paper,1);txt(d,115,607,'by train',92,paper,1)
  txt(d,123,704,'10 DAYS    •    9 NIGHTS',35,gold);return p
 d.rounded_rectangle((92,58,537,166),25,ink)
 txt(d,204,93,z['city'],41,paper,1,w=316);txt(d,206,140,z['week']+'    /    DAY %02d'%k,25,gold)
 s=stamp(k,128).rotate(-5,expand=True,resample=2);p.alpha_composite(s,(47,31))
 txt(d,71,806,when,47,gold);txt(d,66,896,title,91,paper,1,w=1390)
 txt(d,73,993,msg,38,paper,0,w=1280)
 txt(d,1845,925,'SUGGESTED STAY' if k<10 else 'DEPARTURE',27,gold,0,'rm')
 txt(d,1845,986,z['base'] if k<10 else 'Schiphol',45,paper,1,'rm')
 for j in range(10):d.rounded_rectangle((72+j*179,1045,241+j*179,1054),4,gold if j<k else '#6c8387')
 d.rounded_rectangle((1505,44,1860,220),24,ink)
 for x in range(1530,1838,38):d.line((x,59,x,151),'#244659',1)
 for y in range(64,152,23):d.line((1520,y,1842,y),'#244659',1)
 a,b=places[start];e,f=places[end];dx=(f-b)*.63;dy=a-e;m=max(abs(dx)/106,abs(dy)/34)
 X,Y=dx/m,dy/m
 for h in [-1,1]:
  x,y=1680+h*X,105+h*Y
  if h<0:d.line((x,y,1680+X,105+Y),paper,4)
  d.ellipse((x-9,y-9,x+9,y+9),gold if h>0 else paper)
 txt(d,1682,185,start+' → '+end,26,paper,0,'mm',316)
 return p,X,Y
def frame(i,f):
 u=(f/24-times[i])/(times[i+1]-times[i])
 if i==20:return Image.open('out/Itinerary.png').convert('RGB')
 fn='cache/f/%04d'%f;p=Image.open(fn+'.jpg').convert('RGB')
 if i:
  p.paste((3,20,33),(0,0,1920,1080),shade)
  q,X,Y=still(i);p.paste(q,(0,0),q)
  x=1680+X*(2*u-1);y=105+Y*(2*u-1);ImageDraw.Draw(p).ellipse((x-11,y-11,x+11,y+11),'#fc6a39',paper,3)
 else:
  q=still(i);p.paste(q,(0,0),q)
 d=ImageDraw.Draw(p)
 if i in (0,6,12):
  for j,(x,y) in enumerate(json.load(open(fn+'.json'))):
   if i and (y<78 or y>770 or x>1320 or (j==2 if i==6 else j==0)):continue
   x=int(min(1690,x));y=int(y)
   x+=(-202 if j==1 else 0);y+=(-48 if j==1 else 78)
   d.rounded_rectangle((x-159,y-52,x+159,y+52),21,ink)
   txt(d,x,y-16,cities[j],38,paper,1,'mm');txt(d,x,y+26,bases[j]+'  /  3 nights',25,gold,0,'mm')
 return p
@lru_cache(2)
def still(i):return plate(i,0)
if __name__=='__main__':
 if len(sys.argv)>1:
  for i in range(21):frame(i,int((times[i]+times[i+1])*12)).resize((640,360)).save('/tmp/rp%02d.jpg'%i,quality=92)
  quit()
 proc=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -video_size 1920x1080 -framerate 24 -i - -i cache/mix.wav -pix_fmt yuv420p -c:v libx264 -threads 3 -preset veryfast -crf 17 -g 24 -bf 2 -force_key_frames 0,5,9,15,21,27,33,39,45,51,57,63 -c:a aac -b:a 192k -movflags +faststart out/Europe.mp4'.split(),stdin=subprocess.PIPE)
 for i in range(21):
  print(i,flush=True)
  for f in range(24*times[i],24*times[i+1]):
   if i!=20 or f==1512:p=frame(i,f)
   n=f-times[i]*24
   if i and n<7 and i not in (1,2,4,6,8,10,12,14,16,18):
    if n==0:prev=last
    last=Image.blend(prev,p,(n+1)/7)
   else:last=p
   proc.stdin.write(last.tobytes())
 proc.stdin.close();assert proc.wait()==0
