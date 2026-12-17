from data import *
import base64
def url(path,mime):return 'data:'+mime+';base64,'+base64.b64encode(open(path,'rb').read()).decode()
for z in days:
 i=z['day'];z.update(card=url('out/cards/%02d.jpg'%i,'image/jpeg'),stamp=url('cache/%02d.png'%i,'image/png'),origin=places[bases[(i-2)//3]] if i>1 else places['Heathrow'])
 z['fromName']=bases[(i-2)//3] if i>1 else 'Heathrow'
s=open('src/book.html').read().replace('@DATA@',json.dumps(days,ensure_ascii=False)).replace('@SUB@',json.dumps('WEBVTT\n\n'+'\n'.join(l.replace(',','.') if '-->' in l else l for l in open('out/English.srt').read().splitlines())+'\n\n')).replace('@VIDEO@',url('out/Share.mp4','video/mp4')).replace('@PLAN@',url('out/Itinerary.png','image/png'))
open('out/Europe.html','w').write(s)
