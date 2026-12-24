"""s11's own last frame without the film's final paper and vignette: s12 rolls this picture away. Bake again whenever s11 has changed:
.venv/Scripts/python.exe render.py s12last11 --scene scenes/s12/last11.py --at 16.95833 --out assets/plates/s12/last11.png"""
import importlib.util,os,sys
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','s11','scene.py'); sys.path.insert(0,os.path.dirname(_p)); _s=importlib.util.spec_from_file_location('s11scene',_p); _m=importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DUR=_m.DUR; setup=_m.setup
def draw(S,t):
    _m.draw(S,t); S.post.update(vig=0.,bloom=0.,paper=0.,sat=1.,contrast=1.,grain=0.,sharpen=0.)
