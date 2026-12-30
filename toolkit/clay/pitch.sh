#!/bin/sh
# usage: sh pitch.sh <factor> work/vo/s2_0.wav ...   (raises pitch, keeps length; Pip 1.22, Dee 1.08)
F=$1; shift
for f in "$@"; do ffmpeg -v error -y -i "$f" -af "asetrate=24000*$F,aresample=24000,atempo=$(python3 -c "print(1/$F)")" "$f.tmp.wav" && mv "$f.tmp.wav" "$f"; done
