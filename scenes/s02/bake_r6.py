"""Round 6 drawings: two more looks for the Fool's eyes (up to the side, down to the side), in the same ink as tools/fool/faces.py, and one more face for the digger: he has looked, and does not care.   python bake_r6.py"""
import os,sys,json,inspect; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'../../tools/fool')]
def eyes():
    import faces as f; f.__dict__['np']=f.np; s=inspect.getsource(f.eye).replace("down=(0,.42))","down=(0,.42),upleft=(-.38,-.40),downleft=(-.38,.40))"); assert 'upleft' in s; exec(s,f.__dict__)
    O='assets/cut/s02/fool2/'; r=json.load(open(O+'rig.json')); LE,RE=(1009,789),(1113,791); eb=(960,735,1185,850)
    for i,k in enumerate(('upleft','downleft')): f.part_png(O+f'eyes_{k}.png',eb,lambda c:(f.eye(c,*LE,25,18,k),f.eye(c,*RE,33,20,k)),20+i); r['parts']['eyes']['faces'][k]=f'eyes_{k}.png'
    json.dump(r,open(O+'rig.json','w'))
def digger():
    from bake_r3 import sk,path,st,fl,lay; from bakelib import src,save,poly,np
    d='assets/cut/s02/cast4/builder1/'; a=src(d+'head.png').copy(); b=src(d+'head_see.png'); h,w=a.shape[:2]; ex,ey=384+27,356+60+27; ds=np.abs(a[...,:3]-b[...,:3]).max(-1)>10; ys,xs=np.where(ds[:560]); print('eye box',xs.min(),xs.max(),ys.min(),ys.max()); yy=np.mgrid[0:h,0:w][0]; k=(yy<530).astype(np.float32)[...,None]; c=a.copy(); c[...,:3]=a[...,:3]*(1-k)+b[...,:3]*k
    return a,b,c,sk,path,st,fl,lay,save
if __name__=='__main__':
    for n in sys.argv[1:] or ['eyes','digger']: globals()[n]()
