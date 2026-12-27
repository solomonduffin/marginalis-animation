"""the Marotte and the snail, carved: their own drawings, swollen -> assets/plates/s39/prop_*.npz + .png"""
import sys,numpy as np; sys.path[:0]=['.','scenes/s39']
from PIL import Image; from scipy import ndimage as nd; from skimage import measure; from kit.puppet import Puppet
class D:
    def tex(s,*a): pass
def flat(path,pose,faces,W,H,k,ox,oy):
    P=Puppet(D(),path); M=P.solve(0,0,P.h,pose,jitter=0.); im=Image.new('RGBA',(W,H))
    for n in sorted(P.parts,key=lambda n:P.parts[n].get('z',0)):
        p=P.parts[n]
        if p.get('grp'): continue
        fa=p.get('faces',{}); fn=fa.get(faces.get(n),p['img']); A=np.array([[k,0,ox],[0,k,oy],[0,0,1]])@M[n]; I=np.linalg.inv(A); im.alpha_composite(Image.open(path+'/'+fn).convert('RGBA').transform(im.size,Image.AFFINE,tuple(I[:2].ravel()),Image.BICUBIC))
    return im
def carve(name,im,h,T,step=5,relief=.06):
    """h: height in units; T: greatest half thickness in pixels"""
    bb=im.getchannel('A').point(lambda v:255*(v>128)).getbbox(); print(name,bb); im=im.crop((bb[0]-12,bb[1]-12,bb[2]+12,bb[3]+12)); A=np.asarray(im).astype(np.float32); a=nd.gaussian_filter(A[...,3]/255,1.5)>.5; L,n=nd.label(a); sz=nd.sum(a,L,range(1,n+1)); a=np.isin(L,1+np.where(sz>400)[0]); a=nd.binary_erosion(a,iterations=5)
    d=nd.distance_transform_edt(a); R=np.minimum(T,nd.maximum_filter(d,41)); t=R*np.sqrt(np.clip(1-(1-np.clip(d/np.maximum(R,1),0,1))**2,0,1)); lum=A[...,:3].mean(-1); t=nd.gaussian_filter(t,3)*a+a*relief*np.clip(nd.gaussian_filter(lum,2)-nd.gaussian_filter(lum,16),-40,40)*np.clip(d/10,0,1); t=np.maximum(t,a*.6)
    core=nd.binary_erosion(a,iterations=3); idx=nd.distance_transform_edt(~core,return_distances=False,return_indices=True); C=A[idx[0],idx[1],:3]; Image.fromarray(C.astype(np.uint8)).save(f'assets/plates/s39/prop_{name}.png')
    H,W=a.shape; hs=t[::step,::step]; zz=np.arange(-T*1.3-2*step,T*1.3+3*step,step); vol=(np.where(a[::step,::step],hs,-2.*step)[...,None]-np.abs(zz)[None,None]); vol=np.pad(vol,((1,1),(1,1),(0,0)),constant_values=-10); V,F,_,_=measure.marching_cubes(nd.gaussian_filter(vol,.6),0.); V[:,:2]-=1; x=V[:,1]*step; y=V[:,0]*step; z=zz[0]+V[:,2]*step; s=h/H
    np.savez(f'assets/plates/s39/prop_{name}.npz',V=np.stack([(x-W/2)*s,z*s,(H-y)*s],1).astype(np.float32),F=F.astype(np.int32),U=np.stack([x/W,1-y/H],1).astype(np.float32)); print(name,im.size,V.shape,'width',W*s)
if __name__=='__main__':
    P=Puppet(D(),'assets/cut/fool/marotte'); k=2400/P.h; m=flat('assets/cut/fool/marotte',{},dict(eyes='happy',brows='up',mouth='laugh'),1000,2700,k,500,2600); carve('marotte',m,.62,62)
    P=Puppet(D(),'assets/cut/cast/snail'); k=800/P.h; s=flat('assets/cut/cast/snail',{},{},2400,1200,k,1200,1050); carve('snail',s,.16,150)
    for n,im in(('mar',m),('snail',s)): b=Image.new('RGBA',im.size,(120,120,120,255)); b.alpha_composite(im); b.thumbnail((700,700)); b.convert('RGB').save(f'out/check/s39/{n}.jpg')
