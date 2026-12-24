"""Only the painted cloth, as it hangs at 0.0 s, with this scene's own light and print. For bake_cloth.py."""
import importlib.util,sys
sys.path.insert(0,'scenes/s06'); q=importlib.util.spec_from_file_location('s06real','scenes/s06/scene.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); DUR=m.DUR
def setup(S): m.setup(S); m.fool_wide=lambda *a:None; m.marotte_hill=lambda *a:None
draw=m.draw
