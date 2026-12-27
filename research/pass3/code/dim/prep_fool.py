"""parts of the Fool as inflated carvings -> npz (V,F,UV per part) + textures. Run: prep_fool.py out.npz"""
import sys,os,json,numpy as np; sys.path.insert(0,'.')
from PIL import Image; from scipy import ndimage as nd
from kit.puppet import Puppet
class D:                                   # no stage needed
    def tex(s,*a): pass
P=Puppet(D(),'assets/cut/fool/motley'); DR='assets/cut/fool/motley/'
def build(pose,face,show,out,texdir,H=1.0,step=3):
    os.makedirs(texdir,exist_ok=True); M=P.solve(0,0,P.h,pose,jitter=0.); hid=set()
    for g in show: hid|=set(P.rig.get('hides',{}).get(g,()))
    f=lambda n:P.parts[n]['faces'].get(face.get(n) if isinstance(face,dict) else face,P.parts[n]['img'])
    hd=Image.open(DR+P.parts['head']['img']).convert('RGBA')          # face painted onto the head
    for n in('mouth','eyes','brows'):
        im=Image.open(DR+f(n)).convert('RGBA'); a,p=P.parts[n]['at'],P.parts[n]['pivot']; hd.alpha_composite(im,(max(0,round(a[0]-p[0])),max(0,round(a[1]-p[1]))))
    # part: (depth of its middle, half thickness), pixels of the body; minus = towards us
    Z=dict(hips=(0,150),torso=(-10,165),legR=(70,85),shinR=(75,75),legL=(-85,85),shinL=(-90,75),armR=(-60,85),foreR=(-110,62),handR=(-150,70),armL=(-150,90),foreL=(-190,62),foreLo=(-200,60),handL=(-200,60),head=(-40,215),crest=(-30,60),earL=(-60,45),earR=(-60,45),tasL=(-120,55),tasR=(-120,55),tasA=(-170,45),tasB=(-120,45),tasC=(-60,45),tasD=(-60,45),crown=(-40,200),h_compass=(-175,28),m_stick=(-175,30),m_head=(-180,90))
    o={}; names=[]
    for n,p in P.parts.items():
        if n in('mouth','eyes','brows') or n in hid or n.startswith('m_') or (p.get('grp') and p['grp'] not in show) or n not in Z: continue
        im=hd if n=='head' else Image.open(DR+p['img']).convert('RGBA'); A=np.asarray(im).astype(np.float32); sc=np.hypot(*M[n][:2,0]); st=max(2,round(step/sc))
        a=nd.gaussian_filter(A[...,3]/255.,1.2/sc if sc<1 else 1.)>.5; d=nd.distance_transform_edt(np.pad(a,1))[1:-1,1:-1]*sc; z0,T=Z[n]
        R=max(8.,min(T*1.15,d.max())); T=min(T,d.max()*1.05); h=T*np.sqrt(np.clip(1-(1-np.clip(d/R,0,1))**2,0,1)); h=nd.gaussian_filter(h,5/sc)*(a)
        if n=='head':       # brow, cheek and nose: a little real carving under the paint
            g=nd.gaussian_filter(A[...,:3].mean(-1),6)-nd.gaussian_filter(A[...,:3].mean(-1),40); h=h+np.clip(g,-25,25)*.45*np.clip((d-14)/30,0,1)
        g=nd.gaussian_filter(A[...,:3].mean(-1),2.5)-nd.gaussian_filter(A[...,:3].mean(-1),14); h=h+np.clip(g,-30,30)*.05*np.clip(d/12,0,1)
        # colours run past the edge so that the rim takes the paint, not the background
        m2=nd.binary_erosion(a,iterations=max(3,round(9/sc))); a=nd.binary_erosion(a,iterations=max(1,round(5/sc))); idx=nd.distance_transform_edt(~m2,return_distances=False,return_indices=True); C=A[idx[0],idx[1],:3]; Image.fromarray(np.dstack([C,np.where(a,255,0)]).astype(np.uint8)).save(f'{texdir}/{n}.png')
        hh,ww=a.shape; ys=np.arange(0,hh,st); xs=np.arange(0,ww,st); aa=nd.binary_dilation(a,iterations=st+1)[np.ix_(ys,xs)]; hs=h[np.ix_(ys,xs)]; Y,X=np.meshgrid(ys,xs,indexing='ij'); q=np.stack([X.ravel(),Y.ravel(),np.ones(X.size)]); w=(M[n]@q)[:2].T
        i=np.arange(X.size).reshape(X.shape); ok=(aa[:-1,:-1]&aa[1:,:-1]&aa[:-1,1:]&aa[1:,1:]); f0=np.stack([i[:-1,:-1][ok],i[1:,:-1][ok],i[1:,1:][ok],i[:-1,1:][ok]],1)
        uv=np.stack([X.ravel()/ww,1-Y.ravel()/hh],1)
        for side,sg in(('f',-1),('b',1)):
            V=np.stack([w[:,0],z0+sg*hs.ravel(),-w[:,1]],1)/P.h*H; F=f0 if side=='f' else f0[:,::-1]
            o[f'{n}_{side}_V']=V.astype(np.float32); o[f'{n}_{side}_F']=F.astype(np.int32); o[f'{n}_{side}_U']=uv.astype(np.float32)
        names.append(n)
    np.savez(out,names=np.array(names),**o); print(out,names)
if __name__=='__main__':
    Pz=dict(torso=-4,head=-4,crest=10,armL=62,foreLo=88,armR=-6,foreR=-26,legL=27,shinL=-30,legR=-10,shinR=9,tasL=8,tasR=-6,tasB=14)
    build(Pz,dict(eyes='wide',brows='up',mouth='o'),('crown','openL'),'out/check/dim/fool3d.npz','out/check/dim/tex_fool')
    from kit.puppet import mat
