#!/bin/sh
# round 1 of repairs: the land without the painted-out walkers, with the crooked house. Skips frames that exist.
P=.venv/Scripts/python.exe; O=out/frames3d/s15_r1
$P tools/blend.py "s15 r1 N" scenes/s15/world.py frames $O 1920 1080 16 2406 2423
$P tools/blend.py "s15 r1 H" scenes/s15/world.py still $O/hr 3264 1836 24 100
$P tools/blend.py "s15 r1 N0" scenes/s15/world.py frames $O 1920 1080 16 2400 2401
$P tools/blend.py "s15 r1 C" scenes/s15/world.py frames $O 1920 1080 14 223 432
$P tools/blend.py "s15 r1 A" scenes/s15/world.py frames $O 1920 1080 14 50 102
