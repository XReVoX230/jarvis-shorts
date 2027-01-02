#!/bin/bash
# Donmuş zaman: dünya soğuk gri, kahraman (k_X.mp4 maskesi) renkli. bash don.sh <klasör> <çıktı klasörü> "SIRA"
U=$1; O=$2; mkdir -p $O; : > $O/l.txt
declare -A I=([A]="lt(n,58)" [M]="1" [N]="between(n,37,43)+between(n,52,57)+gte(n,64)" [P]="1" [Q]="1" [R]="1" [S]="1" [L]="gte(n,43)")
for c in $3; do
  if [ -n "${I[$c]}" ]; then
    ffmpeg -y -v error -i $U/p_$c.mp4 -i $U/k_$c.mp4 -filter_complex "[0:v]split[a][b];[b]hue=s=0.32:enable='${I[$c]}',colorbalance=rs=-.10:gs=.02:bs=.16:rm=-.10:gm=.02:bm=.15:rh=-.05:bh=.07:enable='${I[$c]}',format=gbrp[s];[a]format=gbrp[r];[1:v]scale=1080:1920:flags=bicubic,gblur=1.2,format=gray,format=gbrp[m];[s][r][m]maskedmerge,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 11 -preset veryfast -video_track_timescale 15360 $O/g_$c.mp4
  else ffmpeg -y -v error -i $U/p_$c.mp4 -an -c:v libx264 -crf 11 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 $O/g_$c.mp4; fi
  echo "file '$O/g_$c.mp4'" >> $O/l.txt
done
