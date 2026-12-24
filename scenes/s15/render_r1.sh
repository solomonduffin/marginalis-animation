#!/bin/sh
# round 1 of repairs: the land without the painted-out walkers, with the crooked house. frames_r1.txt: the frames the film shows. Skips what exists.
.venv/Scripts/python.exe tools/blend.py "s15 r1 fold" scenes/s15/world.py list out/frames3d/s15_r1 1920 1080 14 scenes/s15/frames_r1.txt
