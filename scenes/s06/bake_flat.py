"""The last picture of scene 5 without the Fool, in three sheets: backdrop, tub, front crowd. Scene 5's own draw() runs on the CPU stand-in; at its calls of tub() and fool() the sheet is changed.
Run again when scene 5 changes: python scenes/s06/bake_flat.py [t]"""
import sys,os; sys.path[:0]=['scenes/s06','.']
import numpy as np, importlib.util; from PIL import Image; from cpu import CPU
CPU.shader=lambda s,*a,**k:None
q=importlib.util.spec_from_file_location('s05','scenes/s05/scene.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); T=float(sys.argv[1]) if len(sys.argv)>1 else 15.95
S=CPU(1.); m.setup(S); O='assets/plates/s06/'; tub0,fool0=m.tub,m.fool; L={}
def run(bg):
    L.clear(); S.begin(T); S.b[:]=0
    def next_(n,b=None): L[n]=S.b.copy(); S.b[:]=bg
    m.tub=lambda *a:(next_('back'),tub0(*a)); 
    def fool(*a,**k): next_('tub'); keep=S.b; S.b=S.b.copy(); r=fool0(*a,**k); S.b=keep; return r
    m.fool=fool; m.draw(S,T); L['front']=S.b.copy(); return {k:v for k,v in L.items()}
A,B=run(0),run(255)
yy,xx=np.mgrid[:1080,:1920]; d=np.hypot((xx-960)/540,(yy-540+236)/540); A['back']+=(np.array([1.,.80,.42])*255*.45*(.16*np.exp(-d*d*1.1)+.05)[...,None])     # its warm light, which the stand-in leaves out
for n in('back','tub','front'):
    if n=='back': im=np.dstack([A[n],np.full(A[n].shape[:2],255.)])
    else: a=1-np.clip((B[n]-A[n]).mean(-1,keepdims=True)/255,0,1); im=np.dstack([np.where(a>.004,A[n]/np.maximum(a,.004),0),a*255])
    Image.fromarray(im.clip(0,255).astype(np.uint8)).save(O+f'flat_{n}.png'); print(n)
