# bash scenes/s27/wayA/film.sh DIR OUT.mp4     frames 0..108 as a small film (missing first ones: the first picture of s02)
D=out/frames3d/s27A/$1; ffmpeg -y -loglevel error -framerate 24 -start_number ${3:-6} -i $D/%05d.png -c:v libx264 -crf 20 -pix_fmt yuv420p $2
