"""The hole in the page IS his outline: the wooden rig itself, flat as paper, in the pose OUTL, seen from the front. -> assets/plates/s37/hole.png (blue: torn pale rim, green: shade round it, alpha 0 = open)
1. python -m kit.gpuq cpu "s37 outline" -- tools/bin/blender-4.5.18-windows-x64/blender.exe -b --factory-startup -P scenes/s37/hole37.py      -> outline.png
2. python scenes/s37/hole37.py"""
import sys,os; sys.path[:0]=['scenes/s37','scenes/s37/rig','kit']
O='assets/plates/s37/'; HS,HZ=.965,.012; SPAN=1.3; WY=.36          # size against him, lowest point above the floor; units across the picture
if 'bpy' in sys.modules:
    from solidfool import *; import act37 as A
    s=start(1024,1024,1); s.cycles.device='CPU'; s.cycles.use_denoising=False; s.render.resolution_x=s.render.resolution_y=2600; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; s.cycles.max_bounces=0; s.cycles.samples=4; s.cycles.use_adaptive_sampling=False
    F=Fool(faces=('look',),hands=(('open',),('open',))); P=dict(A.OUTL); F.pose(P); F.swell({**{j:.03 for j in J},'nose':0.,'footL':.6,'footR':.6}); F.place(0,0,0)
    c=camera((0,-5,.5),(0,0,.5)); c.data.type='ORTHO'; c.data.ortho_scale=SPAN; world((1,1,1)); shoot(O+'outline.png')
TEARS=[((.045,.85),(.080,.90),(.125,.935),.016),((-.165,.66),(-.215,.665),(-.255,.70),.013),((.075,.43),(.125,.445),(.165,.425),.014),((-.10,.36),(-.145,.335),(-.165,.29),.012),((.10,.24),(.13,.215),(.142,.17),.010)]          # from, bend, to (x from his middle, height), half width at the root
if 'bpy' not in sys.modules:
    import cv2,numpy as np; from scipy import ndimage as nd; from page37c import *
    a=cv2.imread(O+'outline.png',-1)[...,3].astype(np.float32)/255; n0=a.shape[0]; H,W=int(PH)*2,int(PW)*2; pu=PU*2; HX=1.30
    k=HS*SPAN/n0*pu          # page pixels for one pixel of the outline
    M=np.array([[k,0,W/2+HX*pu-n0/2*k],[0,k,0]],np.float32); low=np.where(a.max(1)>.5)[0].max(); M[1,2]=H/2-(HZ-ZA)*pu-low*k
    b=cv2.warpAffine(a if k>1 else cv2.GaussianBlur(a,(0,0),.5/k*.8),M,(W,H),flags=cv2.INTER_LINEAR); print('k',k,'x',[(np.where(b.max(0)>.5)[0][i]-W/2)/pu for i in(0,-1)],'z',[ZA-(np.where(b.max(1)>.5)[0][i]-H/2)/pu for i in(0,-1)])
    rng=np.random.default_rng(5); N=lambda q:cv2.resize(rng.normal(size=(H//q+2,W//q+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    b=cv2.GaussianBlur(b,(0,0),2.2); y,x=np.mgrid[0:H,0:W].astype(np.float32); dx,dy=N(46)*2.2+N(9)*.55,N(46)*2.2+N(9)*.55          # a tear follows the line but not like a knife: long soft waves, few small teeth
    b=cv2.remap(b,x+dx,y+dy,cv2.INTER_LINEAR); s=(b>.5).astype(np.uint8)
    P=lambda q:np.array([W/2+(HX+q[0])*pu,H/2-(q[1]-ZA)*pu])          # (from his middle, height) -> pixels of the page
    for p0,p1,p2,w in TEARS:          # a few long rips that run out of the shape
        t=np.linspace(0,1,24)[:,None]; c=(1-t)**2*P(p0)+2*t*(1-t)*P(p1)+t*t*P(p2); d=np.gradient(c,axis=0); n=np.stack([-d[:,1],d[:,0]],1)/np.linalg.norm(d,axis=1)[:,None]; r=w*pu*(1-t)**1.15*(1+.35*np.sin(t*17+w*900)+.25*np.sin(t*41)); cv2.fillPoly(s,[np.concatenate([c+n*r,(c-n*r)[::-1]]).round().astype(np.int32)],1)
    s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); lab,m=nd.label(s); s=lab==1+np.argmax(nd.sum(s,lab,range(1,m+1))); hol,m=nd.label(~s); sz=nd.sum(~s,hol,range(1,m+1)); s=s|np.isin(hol,1+np.where(sz<900)[0])
    d=nd.distance_transform_edt(~s); w=np.clip(5.+2.2*N(16)+1.2*N(5),1.5,11); rim=np.clip((w-d)*.8,0,1)*(~s); out=np.zeros((H,W,4),np.uint8); out[...,3]=np.clip((d)*170,0,255); out[...,2]=rim*255; out[...,1]=np.exp(-d/20.)*255; cv2.imwrite(O+'hole.png',out); cv2.imwrite(O+'hole_look.png',cv2.resize(out[...,3][:,int(W/2+.6*pu):],None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA))
    # the lip: five rings of points along the line
    VV=[];FF=[];o=0; cs,_=cv2.findContours(s.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        c=c[:,0].astype(float)
        if len(c)<120: continue
        c=nd.gaussian_filter1d(c,1.6,axis=0,mode='wrap')[::3]; n=len(c); T=np.roll(c,-1,0)-np.roll(c,1,0); T=nd.gaussian_filter1d(T,1.5,axis=0,mode='wrap'); nn=np.stack([T[:,1],-T[:,0]],1); nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9; q=(c+nn*4).round().astype(int); q[:,0]=q[:,0].clip(0,W-1); q[:,1]=q[:,1].clip(0,H-1); nn*=-1 if s[q[:,1],q[:,0]].mean()>.5 else 1          # points away from the hole
        g=lambda f:(lambda a:(a-a.min())/(np.ptp(a)+1e-9))(nd.gaussian_filter1d(rng.normal(size=n),f,mode='wrap')); curl=.0010+.011*g(22)**3.; wide=.003+.012*g(12)**1.5; inn=.0015+.0050*g(4)**1.5
        for off,yy in((wide,-.0004+0*curl),(wide*.45,-curl*.75),(wide*.05,-curl),(-inn*.6,-curl*.45+.003),(-inn,.004+.010*g(7)),(-inn*.2,.018+0*curl)):
            X=c+nn*(off*pu)[:,None]; VV.append(np.stack([(X[:,0]-W/2)/pu,WY+yy,np.maximum(.004,ZA-(X[:,1]-H/2)/pu)],1))
        for r in range(5):
            i=np.arange(n); j=(i+1)%n; FF.append(np.stack([o+r*n+i,o+r*n+j,o+r*n+n+j,o+r*n+n+i],1))
        o+=6*n
    np.savez(O+'edge.npz',V=np.concatenate(VV),F=np.concatenate(FF)); print('edge',o)
