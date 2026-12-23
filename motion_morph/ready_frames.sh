# Когда придёт настоящий ролик Forge Vision: bash ready_frames.sh C|D <ролик.mp4> <секунда лучшего момента> [доля высоты без субтитров=.64]
# Меняет кадры-заглушки на кадры ролика; потом: python3 reel_cd.py C render world,no3,fvi,fv  (D: flip,layers,fv) и READY=… READY_SS=… OUT_NAME=…_v2 python3 reel_cd.py C|D build
F="$2"; T=$3; H=${4:-.64}; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F"); CR="crop=ih*$H*9/16:ih*$H:(iw-ow)/2:0"
x(){ ffmpeg -nostdin -v error -y -ss $1 -t 4 -i "$F" -vf "fps=30,$CR,scale=720:1280" -q:v 3 a/$2%03d.jpg; }
s(){ ffmpeg -nostdin -v error -y -ss $1 -i "$F" -frames:v 1 -vf "$CR,scale=540:960" -q:v 3 a/$2.jpg; }
p(){ python3 -c "print(round($D*$1,2))"; }
if [ $1 = C ]; then x $T CB & x $(p .03) CA & x $(p .3) CC & x $(p .55) CE & for i in 0 1 2 3 4 5 6 7; do s $(p "(($i+.5)/8)") q$i & done
else x $T DB & x $(p .05) DA & fi; wait; echo готово
