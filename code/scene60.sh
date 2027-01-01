# cuanto pesa cada uno para la misma calidad medida (PSNR-Y)
FF=ffmpeg; IN="-f rawvideo -pix_fmt yuv420p -s 1920x818 -r 24 -i s.yuv"
m(){ python3 -c "
from scene60 import *
print('$1',peso('$2'),video('$2'),flush=True)" >> otros.log; }
for q in 25 28 31; do [ -s o264_$q.mkv ] || $FF -v error -y $IN -c:v libx264 -preset slow -tune psnr -crf $q o264_$q.mkv; m "x264 $q" o264_$q.mkv; done
for q in 27 31; do $FF -v error -y $IN -c:v libx265 -preset slow -tune psnr -x265-params log-level=error -crf $q o265_$q.mkv; m "x265 $q" o265_$q.mkv; done
for q in 35 45; do $FF -v error -y $IN -c:v libsvtav1 -preset 4 -g 240 -svtav1-params tune=1 -crf $q oav1_$q.mkv 2>/dev/null; m "AV1 $q" oav1_$q.mkv; done
echo listo >> otros.log
