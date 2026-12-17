from data import *
from PIL import Image, ImageDraw,ImageFont,ImageOps
from functools import lru_cache
import math,os
ink='#102c39';paper='#fff5df';gold='#ffd26c';colors=['#a23e30','#1c6064','#34557d']
@lru_cache(None)
def font(n,s=0):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVu'+['Sans-Bold','Serif-Bold','Sans','SansMono'][s]+'.ttf',n)
def txt(d,x,y,t,n,c=ink,s=0,a='lm',w=3000):
 while font(n,s).getlength(t)>w:n-=1
 d.text((x,y),t,font=font(n,s),fill=c,anchor=a)
def shot(i):return Image.open('cache/f/%04d.jpg'%int(24*(times[i]+.57*(times[i+1]-times[i]))))
key=[1,3,5,7,8,11,13,14,16,19]
heads=['The first chime','Market to bridge','Showtime','Across the Channel','Art & toy boats','Above Paris','On the canals','Paint & picnics','Windmill country','The last coffee']
def color(d):return colors[(min(9,d)-1)//3]
@lru_cache(None)
def stamp(k,size):
 p=Image.new('RGBA',(300,360),paper);d=ImageDraw.Draw(p);c=color(k)
 p.paste(ImageOps.fit(shot(key[k-1]),(248,230)),(26,26))
 d.rectangle((17,17,282,342),outline=c,width=5);d.rectangle((25,256,275,334),c)
 txt(d,150,294,'DAY %02d'%k,51,paper,0,'mm')
 for x in range(15,300,30):
  for y in (0,359):d.ellipse((x-7,y-7,x+7,y+7),fill=(0,0,0,0))
 for y in range(15,360,30):
  for x in (0,299):d.ellipse((x-7,y-7,x+7,y+7),fill=(0,0,0,0))
 return p.resize((size,int(size*1.2)),Image.Resampling.LANCZOS)
def summary():
 p=Image.new('RGB',(1920,1080),paper);d=ImageDraw.Draw(p)
 txt(d,68,84,'Europe by train',82,ink,1);txt(d,1846,68,'10 DAYS    /    9 NIGHTS    /    3 CITIES',36,ink,0,'rm')
 txt(d,1846,120,'Suggested local times and hotel areas   •   Check tickets before travel',29,ink,2,'rm')
 for j,c in enumerate(colors):
  x=64+j*608
  d.rounded_rectangle((x,182,x+578,316),20,c)
  txt(d,x+26,227,cities[j],50,paper,1);txt(d,x+26,286,'3 NIGHTS    /    '+bases[j].upper(),28,gold)
 for z in days:
  k=z['day'];x=66+min(2,(k-1)//3)*608;y=342+((k-1)%3 if k<10 else 3)*177;c=color(k)
  s=stamp(k,108);p.paste(s,(x,y+4),s)
  txt(d,x+128,y+22,z['week']+'    /    '+heads[k-1],30,c,0,w=450)
  for j,o in enumerate([z['items'][0 if k not in (4,7) else 1],z['items'][-1]]):
   name=o['name'] if j or k not in (4,7) else 'Eurostar → '+z['city']
   if k==10 and j:name='Flight from Schiphol'
   txt(d,x+128,y+74+j*44,(o['start'] if not j and k in (4,7) else o['end'])+'   '+name,32,ink,2,w=450)
  d.line((x,y+155,x+575,y+155),'#cfbe9e',2)
 for j,route in enumerate(['09:30  London    →    12:50  Paris','09:30  Paris    →    12:50  Amsterdam']):
  x=64+j*608;txt(d,x,923,route,32,ink,0,w=575);txt(d,x,977,['Eurostar   /   2h 20   /   clocks +1h','Eurostar   /   3h 20   /   via Belgium'][j],29,colors[j],2)
 p.save('out/Itinerary.png')
def cards():
 for z in days:
  k=z['day'];c=color(k);p=Image.new('RGB',(1080,1350),paper);d=ImageDraw.Draw(p)
  p.paste(ImageOps.fit(shot(key[k-1]),(1080,516)),(0,0))
  s=stamp(k,163).rotate(-6,expand=True,resample=2);p.paste(s,(852,365),s)
  txt(d,54,573,'%02d    /    '%k+z['week']+'    /    '+z['city'].upper(),34,c)
  txt(d,50,653,heads[k-1],68,ink,1,w=972)
  for j,o in enumerate(z['items']):
   y=759+j*126;d.line((53,y-50,1025,y-50),'#cdbe9f',2)
   txt(d,54,y,o['end'],42,c);txt(d,240,y,o['name'],41,w=760)
   txt(d,240,y+48,((o['start']+'  '+o['mode']+'  ·  '+str(o['minutes'])+' min     /     ') if o['start'] else '')+o['meet'],30,ink,2,w=795)
  d.rectangle((0,1240,1080,1350),c)
  txt(d,48,1295,'Stay near '+z['night'] if k<10 else 'Departure day',34,paper);txt(d,1032,1295,'SUGGESTED   /   LOCAL TIME',28,paper,0,'rm')
  p.save('out/cards/%02d.jpg'%k,quality=91);stamp(k,154).save('cache/%02d.png'%k)
if __name__=='__main__':summary();cards()
