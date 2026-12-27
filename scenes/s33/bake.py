"""Plates of the scene: python scenes/s33/bake.py  (through the queue by itself). A = wide valley, B = near view.
sky_X.png, land_X.png (painted, own outline), bare_X.png (the same land as vellum with the first pen drawing), h_NAME.png (bare shape of every thing), patch.png (the last piece of grass), fool_dot.png"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=['.','scenes/s02','scenes/s33']
import numpy as np,cv2; from PIL import Image; from kit import *; from kit.engine import Stage; from kit.gpuq import gpu_slot; import valley; from things import *
Q=2          # the plates are baked at 3840 x 2160: the camera goes near them twice
cv2.setNumThreads(4); P='assets/plates/s33/'; SKIP=('near_branch','near_tree','bush_a','bush_b','clump_a','cliff','reeds','castle','clump_b','patmos','clump_far')
PL=dict(valley.PLANES); f,x,y,sc,z,h,fl=PL['july']; PL['july']=(f,1010,-205,.72,z,h,fl)
CAM=dict(A=dict(x=1330.,y=0.,zoom=1.),B=dict(x=1480.,y=-24.,zoom=1.30))
def grab(S,g):
    a=np.frombuffer(g['fbo'].read(components=4,dtype='f2'),'f2').reshape(1080*Q,1920*Q,4)[::-1].astype('f4'); al=np.clip(a[...,3:],0,1); return np.clip(np.concatenate([a[...,:3]/np.maximum(al,1e-3),al],-1),0,1)
def bare(land,vel,seed):
    c=land[...,:3]; al=land[...,3]; lum=c@np.array([.3,.59,.11],'f4'); f=lambda s:cv2.GaussianBlur(lum,(0,0),s*Q)
    line=np.clip((f(3.2)-f(.8))*13.-.12,0,1)*.78+np.clip((f(9)-f(1.6))*3.4-.10,0,1)*.30; line+=np.clip((np.abs(c-cv2.GaussianBlur(c,(0,0),2.5*Q)).sum(2)-.16)*2.,0,1)*.22
    r=np.random.default_rng(seed); n=cv2.GaussianBlur(r.normal(size=(1080,1920)).astype('f4'),(0,0),14); n/=n.std(); n=cv2.resize(n,(1920*Q,1080*Q)); vel=cv2.resize(vel,(1920*Q,1080*Q),interpolation=cv2.INTER_CUBIC); line=np.clip(line*(.85+.22*n),0,.80)
    v=vel*np.array([1.10,1.08,1.05],'f4'); v=v*(1+.018*n[...,None]); ink=np.array([.36,.20,.12],'f4'); o=v*(1-line[...,None])+ink*line[...,None]
    e=al-cv2.erode(al,np.ones((3,3)),iterations=1); o=o*(1-.55*e[...,None]); return np.dstack([np.clip(o,0,1),al])
def hole(o,vel,i):
    a=np.asarray(Image.open(o['f']).convert('RGBA')).astype('f4')/255; k=min(1.,o['h']*2.2/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h,w=a.shape[:2]; y,x=(i*37)%200,(i*211)%900; q=np.tile(vel,(2,2,1))[y:y+h,x:x+w].copy()*np.array([1.16,1.13,1.09],'f4'); al=a[...,3]; lum=a[...,:3].mean(2); f=lambda s:cv2.GaussianBlur(lum,(0,0),s)
    line=np.clip((f(3)-f(.7))*8-.08,0,1)*.60*al; q=q*(1-line[...,None])+np.array([.36,.20,.12],'f4')*line[...,None]; sh=cv2.GaussianBlur(1-np.roll(al,(5,3),(0,1)),(0,0),3.2); q*=(1-.66*np.clip(sh,0,1)*al)[...,None]; ed=al-cv2.erode(al,np.ones((3,3)),iterations=2); q=q*(1-.45*ed[...,None]); return np.dstack([np.clip(q,0,1),al])
save=lambda a,n:(Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(P+n+'.png'),print(n,a.shape))
vel=np.asarray(Image.open('assets/plates/s15/land_back.jpg').convert('RGB').resize((1920,1920),Image.LANCZOS)).astype('f4')[300:1380]/255; vel=vel/vel.mean((0,1))*np.array([.80,.755,.655],'f4')
def foot(src,dst,seed,cut=.10):
    "a building whose scan ends in a straight line gets a foot that stands in the grass"
    a=np.asarray(Image.open(src).convert('RGBA')).astype('f4')/255; h,w=a.shape[:2]; r=np.random.default_rng(seed); b=np.interp(np.arange(w),np.linspace(0,w,40),r.random(40))*.6+np.interp(np.arange(w),np.linspace(0,w,170),r.random(170))*.4; y=h*(1-cut*b); a[...,3]*=np.clip((y[None]-np.arange(h)[:,None])/2.,0,1); g=np.clip((np.arange(h)[:,None]-(y[None]-h*.07))/(h*.07),0,1)[...,None]*.45; a[...,:3]=a[...,:3]*(1-g)+np.array([.42,.50,.22])*g*(.6+.5*a[...,:3].mean(2,keepdims=True)); Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(dst)
def chibi(a):
    "the Fool as fifteen dots can say him: a large crowned head, short legs"
    al=a[...,3]; ys,xs=np.nonzero(al>.5); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=a.shape[:2]; y=np.linspace(0,1,560); src=np.interp(y,[0,.46,.74,1],[0,.262,.62,1]); k=np.interp(y,[0,.42,.52,1],[1.75,1.7,1.12,1.05]); cx=np.interp(src,[0,.25,.6,1],[w*.56]*4); X=(np.arange(420)[None]-210)*(h/560*1.0)/k[:,None]+cx[:,None]; Y=np.repeat((src*(h-1))[:,None],420,1); return cv2.remap(a,X.astype('f4'),Y.astype('f4'),cv2.INTER_AREA,borderValue=0)
if __name__=='__main__':
    foot('assets/cut/s15/p_castle.png',P+'castle.png',1); foot('assets/plates/s05/chapel.png',P+'chapel.png',2,.05)
    a=np.asarray(Image.open('assets/cut/s02/cow1.png').convert('RGBA')).copy(); a[...,3]=cv2.erode(a[...,3],np.ones((3,3)),iterations=3); Image.fromarray(a).save(P+'cow.png')          # without its pale rim
    os.makedirs(P,exist_ok=True); out={}
    with gpu_slot('s33 plates'):
        S=Stage(ss=Q); V=valley.load(S); S.begin(0.)
        for n,c in CAM.items():
            S.camera(**c); 
            with S.group(keep=True) as g: valley.draw_valley(S,0.,V,acts={},planes=PL,skip=[k for k in valley.ORDER if k not in('sky','far')])
            out['sky_'+n]=grab(S,g)
            with S.group(keep=True) as g: valley.draw_valley(S,0.,V,acts={},planes=PL,skip=('sky','far')+SKIP)
            out['land_'+n]=grab(S,g)
            with S.group(keep=True) as g: valley.draw_valley(S,0.,V,acts={},planes=PL,skip=('sky','far','flowers','near_grass','near_grass2')+SKIP)
            out['nf_'+n]=grab(S,g)
        S.camera(); F=Puppet(S,'assets/cut/fool/motley')
        with S.group(keep=True) as g: F.draw(0,500,980,t=0,pose=dict(armL=-6,armR=-48,legL=7,legR=-9),face='calm',show=('compass','crown'),flip=True)
        out['fool_dot']=grab(S,g)
    out['fool_dot']=chibi(out['fool_dot']); a=out['land_A'][...,3]; m=np.zeros_like(a); m[430*Q:640*Q,:330*Q]=1; out['land_A'][...,3]=a*(1-m)+m*np.clip((a-.72)/.2,0,1)
    # two loose strokes in the field beside him go
    for k in('land_A','nf_A'):
        a=out[k]; y0,y1,x0,x1=[v*Q for v in(885,950,140,172)]; q=(np.clip(a[y0-40:y1+40,x0-40:x1+40,:3],0,1)*255).astype('u1'); m=np.zeros(q.shape[:2],'u1'); m[40:-40,40:-40]=255; a[y0-40:y1+40,x0-40:x1+40,:3]=cv2.inpaint(q,m,5,cv2.INPAINT_TELEA).astype('f4')/255
    for n,a in out.items():
        if n[:2]!='nf': save(a[...,:3] if n[:3]=='sky' else a,n)
    for n in 'AB': L=out['land_'+n]; N_=out['nf_'+n]; N_[...,3]=L[...,3]; save(bare(N_,vel,5),'bare_'+n)
    for i,o in enumerate(ALL): save(hole(o,vel,i),'h_'+o['n'])
    # the last piece of ground, under his feet
    L=out['land_A'].copy(); yy,xx=np.mgrid[0:1080*Q,0:1920*Q]/Q; r=np.random.default_rng(3); an=np.arctan2((yy-1003)/50.,(xx-322)/172.); rad=np.hypot((yy-1003)/50.,(xx-322)/172.); kn=r.normal(size=64); kn=np.interp((an+np.pi)/(2*np.pi)*64,np.arange(65),np.r_[kn,kn[0]]); L[...,3]*=np.clip((1+.035*kn-rad)*30,0,1); save(L,'patch')
    # the clean ruled page of s34 (the same page as in out/check/solid/prep_suns.py, without a village)
    from PIL import ImageDraw
    v=Image.open('assets/plates/s01/vel_a.jpg').convert('RGB').resize((3840,2160),Image.LANCZOS).convert('RGBA'); ov=Image.new('RGBA',v.size,(0,0,0,0)); d=ImageDraw.Draw(ov); px=lambda x,y:(1920+x*720,1080-y*720)
    for y in np.arange(-1.42,1.45,.142): X0,Y=px(-2.6,y); X1,_=px(2.6,y); d.line((X0,Y,X1,Y),fill=(150,84,62,150),width=4)
    v.alpha_composite(ov); v.convert('RGB').save(P+'page.png')
    yy,xx=np.mgrid[-1:1:64j,-1:1:200j]; a=np.zeros((64,200,4),'f4'); a[...,:3]=(.06,.05,.02); a[...,3]=np.clip(1-np.hypot(yy,xx),0,1)**1.2; save(a,'shade')
