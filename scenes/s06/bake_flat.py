"""The last picture of scene 5 without the Fool, in three sheets: backdrop, tub, front crowd. Drawn with scene 5's own code on the CPU; run again when scene 5 changes. python scenes/s06/bake_flat.py [t]"""
import sys,os; sys.path[:0]=['scenes/s06','.']
import numpy as np, importlib.util; from PIL import Image; from cpu import CPU
CPU.shader=lambda s,*a,**k:None
q=importlib.util.spec_from_file_location('s05','scenes/s05/scene.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); T=float(sys.argv[1]) if len(sys.argv)>1 else 15.95
S=CPU(1.); m.setup(S); O='assets/plates/s06/'
def pic(fn,name,alpha=True):
    F=[]
    for bg in((0,255) if alpha else (0,)):
        S.begin(T); S.b[:]=bg; S.camera(0,0,0,1.); fn(); F.append(S.b.copy())
    if alpha: a=1-np.clip((F[1]-F[0]).mean(-1,keepdims=True)/255,0,1); c=np.where(a>.004,F[0]/np.maximum(a,.004),0); im=np.dstack([c,a*255])
    else: im=np.dstack([F[0],np.full(F[0].shape[:2],255.)])
    Image.fromarray(im.clip(0,255).astype(np.uint8)).save(O+name+'.png'); print(name)
def back(): m.sky(S,T); m.clouds(S,T); m.town(S,T); m.birds(S,T); m.folk(S,T,(0,400))
def front(): m.folk(S,T,(400,999)); m.kneelers(S,T); m.bearers(S,T); m.marotte(S,T)
pic(back,'flat_back',False); pic(lambda:m.tub(S),'flat_tub'); pic(front,'flat_front')
def fool(): back(); m.tub(S); m.fool(S,T); front()
S.begin(T); S.camera(0,0,0,1.); fool(); Image.fromarray(S.finish()).resize((960,540)).save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/s05end.jpg')
