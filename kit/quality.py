"""One switch for the whole project: edit/quality.json. "draft" until Solomon says go ahead in their own words, then "full".
draft: render.py --final draws without supersampling (a quarter of the pixels), still 1920 x 1080 so that all joins fit; film.py encodes fast; Blender at 1280 x 720 and at most 64 samples.
In every Blender script for the film:   import sys; sys.path.append('kit'); from quality import cap; W,H,SPP = cap(1920,1080,160)
(not "from kit.quality" there: the package kit needs modules that Blender does not have)"""
import json,os
def mode():
    try: return json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'edit','quality.json'),encoding='utf-8'))['mode']
    except (OSError,KeyError,ValueError): return 'draft'
def full(): return mode()=='full'
def cap(w,h,spp):
    if full(): return w,h,spp
    k=min(1.,1280/w); return round(w*k/2)*2,round(h*k/2)*2,min(spp,64)
