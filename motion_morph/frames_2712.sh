# bash frames_2712.sh <готовый.mp4> <префикс> — первые 4 с (120 кадров) и 8 кадров по всему ролику; 16:9 вписывается на размытый фон
f=$1;p=$2;W=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 $f|tr ',' ' ');set -- $W;D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
if [ $1 -gt $2 ];then V='split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,gblur=30,eq=brightness=-0.12[c];[b]scale=720:-2[d];[c][d]overlay=0:(H-h)/2';else V='scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280';fi
ffmpeg -nostdin -v error -y -t 4 -i $f -filter_complex "fps=30,$V" -q:v 3 a/$p%03d.jpg
for i in 0 1 2 3 4 5 6 7;do ffmpeg -nostdin -v error -y -ss $(python3 -c "print($D*($i+.6)/8)") -i $f -frames:v 1 -vf 'scale=540:960:force_original_aspect_ratio=increase,crop=540:960' -q:v 3 a/${p}q$i.jpg;done
