# bash one.sh <сцена> <кадров> <дорожка> <начало> <длина> <выход>
F=/tmp/claude-0/s/528700751458/scratchpad/nm/r_$1; rm -rf $F; mkdir -p $F; H=$(($2/4+1))
for k in 0 1 2 3; do a=$((k*H)); b=$(((k+1)*H)); [ $b -gt $2 ] && b=$2; SCENE=$1.html node render.js $F $a $b 6 & done; wait
bash mix.sh $F "$6" sfx_$1.wav "$3" $4 $5; echo "$1 $(ls $F | wc -l)"
