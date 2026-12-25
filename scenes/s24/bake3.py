"""s24, round c1r2, two small repairs of parts: the snow at the foot of the oak (it was a smeared block) and the bites in the lower edge of the bundle in the young man's arms.
python scenes/s24/bake3.py     (after bake2.py; reads and rewrites s2_oak.png and blue2_rig/bundle.png; the parts before it are in out/versions/s24_c1r2/assets)"""
import json,numpy as np,cv2
P='assets/plates/s24/'; C='assets/cut/s24/'; X0,Y0=290,268
rd=lambda f:cv2.cvtColor(cv2.imread(f,-1),cv2.COLOR_BGRA2RGBA) if cv2.imread(f,-1).shape[2]==4 else cv2.cvtColor(cv2.imread(f,-1),cv2.COLOR_BGR2RGB)
wr=lambda f,a:cv2.imwrite(f,cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGBA2BGRA))
sm=lambda z,s,sy=None:cv2.GaussianBlur(z.astype(np.float32),(0,0),s,sigmaY=sy or s)
def foot():
    """the snow of the ground runs on over the foot of the trunk: low in the middle, banked at both sides, its upper edge breaks along the strokes of the bark; the painted twigs across the foot carry a line of white"""
    j=json.load(open(P+'oak.json')); s=rd(P+'s2_oak.png').astype(np.float32); o=rd(P+'oak.png').astype(np.float32); bg=rd(P+'s2_bg.png').astype(np.float32); y0=2150; h=s.shape[0]-y0; x0,x1=1150,1460
    W=(slice(y0,None),slice(x0,x1)); q=o[W][...,3]/255; g=o[W][...,:3].mean(2); B=bg[j['y']-Y0+y0:j['y']-Y0+y0+h,j['x']-X0+x0:j['x']-X0+x1]; rs=np.random.RandomState(5); Y,X=np.mgrid[0:h,0:x1-x0].astype(np.float32); Y+=y0
    n=rs.normal(0,1,q.shape); a=sm(n,1.3,6); a/=a.std(); b=sm(rs.normal(0,1,q.shape),17,9); b/=b.std(); c=sm(rs.normal(0,1,q.shape),6,1.2); c/=c.std()
    u=(X+x0-1180)/250.; top=2322-9-46*np.clip((.26-u)/.26,0,1)**1.4-58*np.clip((u-.70)/.30,0,1)**1.4; e=np.clip((Y-top+7*a+6*b+3*c)/3.,0,1)*(q>.5)
    hp=sm(g,.9)-sm(g,8); tw=np.clip((hp-9)/7,0,1)*(Y>2190)*(Y<2322)*(q>.6)*(sm(o[W][...,2]-o[W][...,0],2)>-4); tw=np.maximum(tw,np.roll(tw,-2,0))      # the pale twigs
    od=np.maximum(e*np.clip(B[...,0]/255*.75+.28+.05*c,0,.95),tw*.60); out=s.copy(); w=out[W]; w[...,0]=od*255; w[...,1]=np.where(e>.2,np.clip(B[...,1],190,245),222); w[...,2]=np.clip(np.maximum(e,tw),0,1)*255; w[...,3]=np.where(od>.02,255,0); w[...,3]=sm(w[...,3],.7); out[W]=w; wr(P+'s2_oak.png',out); print('foot')
def bundle():
    """the notches where the scan had cut his leg out of the bundle are filled with its own twigs"""
    b=rd(C+'bundle.png'); a=b[...,3]; h,w=a.shape
    m=np.zeros_like(a); cv2.fillPoly(m,[np.array([(150,190),(205,232),(262,262),(318,287),(380,290),(470,288),(500,250),(440,200),(300,170),(180,150)],np.int32)],255); need=(m>0)&(a<200)
    src=b.astype(np.float32); al=src[...,3:]/255; fill=np.zeros_like(src); tot=np.zeros((h,w,1),np.float32)
    for dx,dy in((-34,-52),(-20,-40),(-60,-58),(26,-34)):      # twigs from a little higher up, along their own direction
        q=np.roll(np.roll(src,-dx,1),-dy,0); k=(np.roll(np.roll(al,-dx,1),-dy,0)>.95)*(tot<=0); fill+=q*k; tot+=k
    M=need&(tot[...,0]>0); out=src.copy(); out[M]=fill[M]*np.array([.86,.86,.88,1]); out[...,3]=np.where(M,255,a); ed=(sm(M*1.,1.0)*(a>0))[...,None]; out=np.where((a[...,None]>0)&(ed>.02)&(~M[...,None]),out*np.array([.9,.9,.9,1.]),out); al2=sm(out[...,3],.8); out[...,3]=np.where(sm(M*1.,2)>.02,np.minimum(out[...,3],al2*1.05),out[...,3]); wr(C+'blue2_rig/bundle.png',out); print('bundle',M.sum())
if __name__=='__main__': foot(); bundle()
