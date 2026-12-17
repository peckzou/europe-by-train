set -e
python3 src/cut.py
ffmpeg -loglevel error -y -i out/Europe.mp4 -vf scale=1280:720 -c:v libx264 -preset veryfast -threads 3 -b:v 1200k -maxrate 1450k -bufsize 2100k -force_key_frames 0,5,9,15,21,27,33,39,45,51,57,63 -g 24 -c:a aac -b:a 112k -movflags +faststart out/Share.mp4
for i in {1..10}; do
 start=$((i*6-3)); len=6
 if [ $i = 1 ]; then start=5;len=4;fi
 ffmpeg -y -loglevel error -ss "$start" -t "$len" -i out/Europe.mp4 -i cache/mix.wav -map 0:v -map 1:a -vf scale=1280:720 -c:v libx264 -threads 3 -preset veryfast -crf 18 -af "atrim=start=$start:duration=$len,asetpts=PTS-STARTPTS,afade=in:d=0.11,afade=out:st=$((len-1)).82:d=0.18" -c:a aac -b:a 160k -movflags +faststart "out/days/Day$(printf %02d $i).mp4"
done
(cd out; zip -qr Daily.zip days cards)
