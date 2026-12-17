import os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import json
lines=[
(.26,4.39,"Ten days. Three cities. And yes, I booked the window seat."),
(5.24,3.38,"We land in London. Hear that? Big Ben."),
(9.19,2.46,"Come hungry for Borough Market."),
(12.26,2.42,"Then walk it off at Tower Bridge."),
(15.19,2.49,"Street magic in Covent Garden."),
(18.23,2.27,"Curtain up in the West End."),
(21.25,3.57,"One tunnel, and suddenly, we're in Paris."),
(25.02,1.82,"Look up. There she is."),
(27.25,2.41,"Beat the crowds to the Louvre."),
(30.15,2.58,"Race little boats in the Tuileries."),
(33.36,2.29,"Get lost in Montmartre."),
(36.12,2.72,"And find all of Paris at our feet."),
(39.22,3.34,"Next stop, Amsterdam. Grab your bags!"),
(42.83,1.94,"Let's see it by water."),
(45.32,2.47,"Dutch masters in the morning."),
(48.19,2.2,"A picnic in the park."),
(51.19,2.44,"Sunday, we chase windmills."),
(54.26,2.28,"Back in time for dinner."),
(57.45,2.36,"One last coffee by the canal."),
(60.4,2.15,"Then it's wheels up."),
(64.08,4.14,"So... who's coming? I'll save you that window seat.")]
if __name__=='__main__':
 k=Kokoro(os.getenv('KOKORO','/tmp/kokoro.onnx'),os.getenv('VOICES','/tmp/voices.bin'))
 def ts(x):
  t=round(1000*x);return '00:%02d:%02d,%03d'%(t//60000,t//1000%60,t%1000)
 os.makedirs('voice',exist_ok=True);out=[]
 for j,(t,d,txt) in enumerate(lines):
  data,sr=k.create(txt,voice='bm_george',speed=1.025,lang='en-gb')
  ok=np.where(np.abs(data)>.006)[0];data=data[max(0,ok[0]-900):ok[-1]+2500]
  print(j,txt,len(data)/sr,d,flush=True)
  name='voice/%02d.wav'%j
  sf.write(name,data,sr)
  if len(data)/sr>d:
   os.system('ffmpeg -loglevel error -y -i %s -af atempo=%.5f /tmp/fixrail.wav'%(name,len(data)/sr/d));os.replace('/tmp/fixrail.wav',name)
  out.append('%d\n%s --> %s\n%s\n'%(j+1,ts(t),ts(t+min(d,len(data)/sr)+.1),txt))
 open('out/English.srt','w').write('\n'.join(out))
