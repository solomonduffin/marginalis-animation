Order of work (all from the project folder):
1 python -m kit.gpuq run "crumpleA bake" -- .venv/Scripts/python.exe scenes/s27/wayA/bake.py      cuts the valley of s02 into 40 parts (14 s)
2 .venv/Scripts/python.exe scenes/s27/wayA/prep.py                                                grounds, skins, hell parts (10 s). NEVER while Blender renders: missing pictures turn pink
3 .venv/Scripts/python.exe scenes/s27/wayA/sim.py                                                 the paper, writes fold.npz (25 s)
4 bash scenes/s27/wayA/look.sh DIR f0 f1 step 480 270 6                                           rough look on the processor, 1.5 s a frame, no waiting in line
5 bash scenes/s27/wayA/go.sh film2 0 109 1 48                                                     the frames, out/frames3d/s27A/film2 (94 s for 109). It skips frames that exist: use a new DIR and set DIR in crumple.py
6 in a scene: import crumple; crumple.setup(S); crumple.draw(S,t)
