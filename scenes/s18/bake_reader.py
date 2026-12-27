"""The pictures of the Reader for the way home. After bl_hand18.py and bl_reader18.py (out/frames3d/s18/hand, leaf): the arm sinks into the dark of the hole. -> assets/cut/s18/reader/hand00..14.png, leaf00..28.png"""
import numpy as np,os,sys; from PIL import Image
O='assets/cut/s18/reader/'; I='out/frames3d/s18/'; os.makedirs(O,exist_ok=True)
for n,d,N in(('hand','hand',15),('leaf','leaf',29)):
    for i in range(N):
        j={10:9,15:16}.get(i,i) if n=='leaf' else i; p=f'{I}{d}/{j:05d}.png'          # two pictures where the front leaf shines white like a mirror
        if not os.path.exists(p): print('missing',p); a=np.zeros((720,1280,4),np.uint8) if n=='leaf' else np.asarray(Image.open('out/frames3d/s33/hand/00084.png').convert('RGBA').resize((1280,720),3))
        else: a=np.asarray(Image.open(p).convert('RGBA'))
        a=a.astype(float); a[...,:3]*=.8 if n=='leaf' and i in(11,14) else 1.; x=np.linspace(0,1,a.shape[1])[None,:]
        if n=='hand': k=1-np.clip((x-.76)/.17,0,1); k=k*k*(3-2*k); a[...,:3]*=(.35+.65*k)[...,None]; a[...,3]*=k
        Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'{O}{n}{i:02d}.png')
