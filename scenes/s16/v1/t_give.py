"""CPU look at the close shot of the giving (no GPU):  python scenes/s16/t_give.py out.jpg plaster.png s1,s2,..   poses come from scene.py's give_pose()"""
import sys,os; sys.path[:0]=['.','scenes/s16']; import numpy as np; from PIL import Image,ImageDraw; from kit.puppet import Puppet; import give
class D:
    def tex(s,*a,**k): return None
P=Puppet(D(),'assets/cut/fool/outline'); C='assets/cut/fool/motley/h_compass.png'; W,H=960,540
def shot(bg,s):
    p=np.floor(s*8+1e-6)/8; o=Image.new('RGBA',(W,H),(9,9,10,255)); b=Image.open(bg).convert('RGBA').resize((W,H)); o.alpha_composite(b)
    def put(path,m,k=1.): im=Image.open(path).convert('RGBA'); S=np.array([[.5,0,W/2],[0,.5,H/2],[0,0,1.]]); q=np.linalg.inv(S@m); im=im.transform((W,H),Image.AFFINE,tuple(q[:2].ravel()),Image.BICUBIC); a=np.asarray(im).astype(float); a[...,:3]*=k; o.alpha_composite(Image.fromarray(a.clip(0,255).astype('u1')))
    pose=give.pose(p); face,sw=give.face(p); x,y,h=give.PLACE; M=P.solve(x,y,h,pose,False,give.lean(p),1.,0,5,0); has=p<give.LAY; show=('crown',) if has else ('crown','openR'); hid=set()
    for g in show: hid|=set(P.rig.get('hides',{}).get(g,()))
    def draw(names,k=.93):
        for n in sorted(names,key=lambda n:P.parts[n].get('z',0)):
            q=P.parts[n]
            if n in hid or(q.get('grp') and q['grp'] not in show): continue
            f=q.get('faces',{}); put(os.path.join(P.dir,f.get(sw.get(n,face),q['img']) if f else q['img']),M[n],k)
    draw(set(P.parts)-({'handR'} if has else set()))
    im=Image.open(C); m=M['h_compass'] if has else give.compass_matrix(s,im.size,P,M); put(C,m,1.1)
    if has: draw({'handR'})
    d=ImageDraw.Draw(o); d.text((6,4),f'{s:.3f} {face}',fill=(255,200,90)); return o.convert('RGB')
T=[float(x) for x in sys.argv[3].split(',')]; c=min(3,len(T)); r=(len(T)+c-1)//c; o=Image.new('RGB',(c*W,r*H))
for i,s in enumerate(T): o.paste(shot(sys.argv[2],s),((i%c)*W,(i//c)*H))
o.save(sys.argv[1],quality=90)
