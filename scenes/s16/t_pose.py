"""CPU pose sheet of the ink Fool with the gold compass, no GPU:  python scenes/s16/t_pose.py out.png"""
import sys,os; sys.path[:0]=['.','scenes/s16']; import numpy as np; from PIL import Image,ImageDraw; from kit.puppet import Puppet
class D:
    def tex(s,*a,**k): return None
F={k:Puppet(D(),'assets/cut/fool/'+k) for k in('motley','outline')}
def pic(pose,kind='outline',face='wonder',eyes=None,h=640,size=(620,740)):
    P=F[kind]; M=P.solve(0,0,h,pose,True,0,1.,0,5,0); buf=Image.new('RGBA',size,(18,18,20,255)); hidden=set()
    def put(path,m): im=Image.open(path).convert('RGBA'); q=np.linalg.inv(np.array([[1,0,size[0]/2],[0,1,size[1]-40],[0,0,1.]])@m); buf.alpha_composite(im.transform(size,Image.AFFINE,tuple(q[:2].ravel()),Image.BICUBIC))
    N=[n for n in sorted(P.parts,key=lambda n:P.parts[n].get('z',0)) if not P.parts[n].get('grp') and n!='handR']
    def src(n):
        q=P.parts[n]; f=q.get('faces',{}); return os.path.join(P.dir,f.get(eyes if n=='eyes' and eyes else face,q['img']))
    for n in N: put(src(n),M[n])
    C=F['motley'].parts['h_compass']; put(os.path.join(F['motley'].dir,C['img']),M['h_compass']); put(src('handR'),M['handR']); return buf
if __name__=='__main__':
    B=dict(armL=10,foreL=8,torso=4); T=[]
    for armR,foreR,hc,hd,aL in ((75,45,-120,12,4),(85,30,-115,12,2),(70,65,-135,12,0),(88,55,-140,10,0),(100,45,-145,6,0),(105,20,-125,4,0),(95,0,-95,-4,10),(80,-5,-60,-6,12)): T.append(dict(B,armR=armR,foreR=foreR,h_compass=hc,head=hd,armL=aL))
    o=Image.new('RGB',(4*465,2*555)); d=ImageDraw.Draw(o)
    for i,p in enumerate(T): o.paste(pic(p,eyes='down').convert('RGB').resize((465,555)),((i%4)*465,(i//4)*555)); d.text(((i%4)*465+6,(i//4)*555+4),str((p['armR'],p['foreR'],p['h_compass'],p['head'])),fill=(255,200,90))
    o.save(sys.argv[1])
