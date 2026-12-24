"""Freezes the pieces of scene 02 this scene is built from, and bakes forest rows and the hill. Run again if scene 02 repaints: then bake_ground.py."""
import numpy as np, cv2, shutil; from PIL import Image
P='assets/plates/s02/'; K='assets/cut/s02/'; Q='assets/plates/s06/'; O='assets/cut/s06/'
import sys
if 'copy' in sys.argv:
    for f in ('sky2','far3','castle','patmos','clump_b','house_done','field2','water2','near_grass','verge'): shutil.copy(P+f+'.png',Q+'v_'+f+'.png')
    m=Image.open(P+'meadow2.png').convert('RGBA'); m.save(Q+'v_meadow2.png'); m.crop((0,60,2300,823)).transpose(Image.FLIP_LEFT_RIGHT).save(Q+'hill.png')
# forest rows, as in the hunting book: big trees in front, small dark ones between them, dark ground
T=[Image.open(O+f'ph_{k}.png').convert('RGBA') for k in 'abcdefgh']; r=np.random.RandomState(5)
def row(name,w,h,step):
    I=Image.new('RGBA',(w,h+26)); g=np.zeros((h+26,w,4),np.float32); yy,xx=np.mgrid[:h+26,:w]; n=cv2.resize(r.rand(3,w//40).astype(np.float32),(w,h+26),interpolation=cv2.INTER_CUBIC); a=np.clip((yy-(h-34+8*n))/6,0,1)*np.clip((h+22-yy+4*n)/5,0,1); a*=np.clip(np.minimum(xx,w-xx)/14,0,1); g[...,:3]=np.array([34,62,46])+n[...,None]*14; g[...,3]=a*255; I.alpha_composite(Image.fromarray(g.clip(0,255).astype(np.uint8)))
    for lay,(s,dx,dk,dy) in enumerate(((.86,.5,.52,-10),(1.,0,1.,8))):
        x=step*(.5+dx)
        while x<w-step*.3:
            t=T[r.randint(8)]; k=h*.95*s/t.height; q=t.resize((int(t.width*k),int(t.height*k)),Image.LANCZOS); q=q.transpose(Image.FLIP_LEFT_RIGHT) if r.rand()<.5 else q; b=np.asarray(q).astype(np.float32); b[...,:3]*=dk; q=Image.fromarray(b.clip(0,255).astype(np.uint8)); I.alpha_composite(q,(int(np.clip(x-q.width/2,0,w-q.width)),int(h+dy-q.height))); x+=step
    I.save(Q+name+'.png'); print(name,I.size)
row('row_a',1900,210,100); row('row_b',1900,180,82); row('row_c',1900,150,66)
