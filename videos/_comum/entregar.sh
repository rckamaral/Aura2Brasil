#!/bin/bash
# uso: entregar.sh <pasta> <título> <legenda> <hashtags>   (rodar de dentro de videos/)
set -e
export PYTHONIOENCODING=utf-8
v="$1"; D="/c/Users/erick/Downloads/AURA2 BRASIL DOCUMENTOS/Prontos para postar/$v"; mkdir -p "$D"
python _comum/motor.py $v > /dev/null
ffmpeg -v error -i $v/${v}_v01.mp4 -f null -
cp $v/${v}_v01.mp4 "$D/video.mp4"
python _comum/motor.py $v capa "C:/Users/erick/Downloads/AURA2 BRASIL DOCUMENTOS/Prontos para postar/$v/capa.png" > /dev/null
printf '\xef\xbb\xbfTÍTULO\r\n%s\r\n\r\nLEGENDA\r\n%s\r\n%s\r\n' "$2" "$3" "$4" > "$D/titulo-e-legenda.txt"
rm -rf $v/_CLAUDE/check
echo "PRONTO $v $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/video.mp4")"
