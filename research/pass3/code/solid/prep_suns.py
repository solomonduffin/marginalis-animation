"""the painted hand, its sections with the page, and the village drawn round them"""
import sys,numpy as np; sys.path[:0]=['.','out/check/dim','out/check/solid']
import hand as HD; from geo import *; from PIL import Image
SCALE=1.10; TILT=np.radians(-9); MIR=np.array([1,-1,1.]); R=HD.rotx(TILT); Z=1.5
POSE=dict(curl=[(2,12,10),(-3,8,8),(4,13,12),(10,20,16)],fan=2.0,thumb=(31,-3,-6),tup=.18,tlen=1.17); HD.POSE['suns']=POSE
OFF=np.array([.10,-.36,.0])
def world(P): return P*MIR*SCALE@R.T+OFF
def field(pts_,detail=0.):
    Q=((pts_-OFF)@R)/SCALE*MIR; return HD.sdf((Q[...,0].astype(f32),Q[...,1].astype(f32),Q[...,2].astype(f32)),'suns',wrist=2.2,detail=detail)*SCALE
def section(z,xs,ys): X,Y=np.meshgrid(xs,ys); return field(np.stack([X,Y,np.full(X.shape,z)],-1))
if __name__=='__main__':
    D=section(Z,np.linspace(-1.9,1.5,340),np.linspace(-1.2,1.2,240)); lab,n=nd.label(D<0); c=[(round(-1.9+x*.01,2),round(-1.2+y*.01,2)) for y,x in nd.center_of_mass(D<0,lab,range(1,n+1))]; print('discs',c)
    if len(sys.argv)<2: sys.exit()
    h=.0095; g=grid((-1.5,-1.05,-2.0),(1.25,.62,2.62),h); F=HD.sdf(pts(g),'suns',wrist=2.2,detail=1.); V,T=march(F,g); no=vnormals(V,T); lo,hi=(-1.45,-1.0),(1.05,2.55); uv=np.stack([(V[:,0]-lo[0])/(hi[0]-lo[0]),(V[:,2]-lo[1])/(hi[1]-lo[1])],1)
    for i,im in enumerate(HD.paint(3000,'suns',lo,hi,skin=(236,186,148),backline=.9)): Image.fromarray(im).save(f'out/check/solid/tex/suns_{"pb"[i]}.png')
    W=world(V); print(V.shape,W.min(0),W.max(0)); np.savez('out/check/solid/suns.npz',V=W.astype(f32),F=T[:,::-1],U=uv.astype(f32),W=sm(.02,.38,-no[:,1]).astype(f32),Wb=sm(.02,.38,no[:,1]).astype(f32),Z=Z)
    th=min(c,key=lambda q:q[0]); s=open('out/check/dim/village.py').read()
    s=s.replace("from prep_hand import section","from prep_suns import section").replace("hx,hy=-1.27,-1.02",f"hx,hy={th[0]+.03},{th[1]-.27}").replace("float(sys.argv[1]) if len(sys.argv)>1 else 1.3",str(Z)).replace("out/check/dim/village","out/check/solid/tex/village").replace("out/check/dim/sec.npy","out/check/solid/sec.npy").replace("out/check/dim/flat.jpg","out/check/solid/look/flat.jpg")
    # the people run away from the nearest red sun
    s=s.replace("for n,x,y,f in PPL: put(f'{S15}{n}.png',x,y,.42,flip=bool(f))","SUN=%r\nfor n,x,y,f in PPL:\n    q=min(SUN,key=lambda c:(c[0]-x)**2+(c[1]-y)**2); away=x>q[0]; put(f'{S15}{n}.png',x+(.10 if away else -.10),y,.44,flip=bool(f),rot=-13 if away else 13)"%(c,))
    exec(compile(s,'village','exec'),{'__name__':'v'})
