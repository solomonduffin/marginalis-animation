"""Split a cut-out figure into a jointed puppet.  python tools/rig.py spec.json --check check.jpg
Spec (all coordinates are pixels in the cut-out PNG):
{"src":"assets/cut/people/ploughman.png","out":"assets/cut/people/ploughman_rig","foot":[x,y],
 "parts":{
  "torso":{"rest":true,"pivot":[x,y],"z":0,"fill":["armR","head"]},              rest = everything not claimed by another part; fill = patch the holes those parts leave (only where they overlapped the body)
  "head":{"poly":[[x,y]..],"pivot":[x,y],"parent":"torso","z":5},
  "armR":{"poly":[[x,y]..],"pivot":[x,y],"parent":"torso","z":6,"cap":28},        cap = round joint of this radius added at the pivot so the limb never detaches
  "foreR":{"poly":..,"pivot":..,"parent":"armR","z":7,"cap":20}}}
Use the standard names (head torso armL foreL armR foreR legL shinL legR shinR earL earR) so the stock moves work. R = the figure's part on screen right. Few joints done well beat many done badly: head + one arm is enough for a background figure.
"over":{"head":[[..]]} extra polygon a part should ALSO keep even if another part claims it. "extra":{"name":{"img":"path.png","pivot":[..],"parent":..,"at":[x,y],"scale":1,"z":9}} attaches a separate cut-out (tool, hat)."""
import sys,json,os,math,urllib.request
import numpy as np,cv2
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,R); sys.path.insert(0,os.path.join(R,'tools'))
from cut import call
def poly(sh,p,ox=0,oy=0,ss=4):
    z=np.zeros((sh[0],sh[1]),np.uint8); cv2.fillPoly(z,[(np.array(p,float)-[ox,oy]).round().astype(np.int32)],255,lineType=cv2.LINE_AA); return z.astype(np.float32)/255
def build(sp):
    im=np.asarray(Image.open(sp['src']).convert('RGBA')).astype(np.float32); h,w=im.shape[:2]; A=im[...,3]/255; P=sp['parts']; out=sp['out']; os.makedirs(out,exist_ok=True)
    pm={}
    for n,p in P.items():
        if 'poly' in p: pm[n]=poly((h,w),p['poly'])
    rig={'parts':{},'src':sp['src']}; orig={}
    for n,p in P.items():
        rgb=im[...,:3]
        if 'poly' in p: m=pm[n]*A
        else:
            u=np.zeros((h,w),np.float32)
            for k,v in pm.items(): u=np.maximum(u,v)
            m=A*(1-u)
        if p.get('over'): m=np.maximum(m,poly((h,w),p['over'])*A)
        fl=[k for k in p.get('fill',[]) if k in pm]
        if fl:
            u=np.zeros((h,w),np.float32)
            for k in fl: u=np.maximum(u,pm[k])
            b=(m>.5).astype(np.uint8); r=int(max(20,p.get('grow',.10*h))); el=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*(r//4)+1,)*2); sm=cv2.resize(np.pad(b,r),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); hull=cv2.erode(cv2.dilate(sm,el),el); hull=cv2.resize(hull,(w+2*r,h+2*r),interpolation=cv2.INTER_LINEAR)[r:-r,r:-r]; F=np.minimum(u*A,(hull>0).astype(np.float32)); F=np.where(F>.02,F,0)
            if p.get('fillpoly'): F=np.maximum(F,poly((h,w),p['fillpoly'])*(1-m))
            t='assets/cut/_tmp'; os.makedirs(t,exist_ok=True); s=f'{t}/{os.getpid()}_{n}'; bg=np.where((A>.5)[...,None],rgb,rgb[(m>.9)].mean(0)); Image.fromarray(bg.astype(np.uint8)).save(s+'.png'); kill=np.where((m>.5),0,255).astype(np.uint8); kill=cv2.dilate(kill,np.ones((5,5),np.uint8)); near=cv2.dilate((np.maximum(m,F)>.02).astype(np.uint8),np.ones((41,41),np.uint8)); Image.fromarray(np.where(near>0,kill,0).astype(np.uint8)).save(s+'_m.png')
            q=call('patch',dict(src=s+'.png',mask=s+'_m.png',out=s+'_o.png'))
            if 'error' in q: print(q)
            else: o=np.asarray(Image.open(s+'_o.png').convert('RGB')).astype(np.float32); k=np.clip(1-m,0,1)[...,None]; rgb=rgb*(1-k)+o*k
            m=np.maximum(m,cv2.GaussianBlur(F,(0,0),1.2)*(F>.02)); [os.remove(s+e) for e in('.png','_m.png','_o.png') if os.path.exists(s+e)]
        c=p.get('cap',0)
        if c: z=np.zeros((h,w),np.float32); cv2.circle(z,tuple(int(round(v)) for v in p['pivot']),int(c),1.,-1,cv2.LINE_AA); m=np.maximum(m,z*A)
        ys,xs=np.where(m>.02)
        if not len(ys): print('EMPTY part',n); continue
        x0,x1,y0,y1=max(0,xs.min()-3),min(w,xs.max()+4),max(0,ys.min()-3),min(h,ys.max()+4); m=cv2.GaussianBlur(m,(0,0),.7); a=np.dstack([np.clip(rgb,0,255),m*255]).astype(np.uint8)[y0:y1,x0:x1]; Image.fromarray(a).save(f'{out}/{n}.png',compress_level=3); orig[n]=(x0,y0); px,py=p['pivot']; d=dict(img=n+'.png',pivot=[float(px-x0),float(py-y0)],z=p.get('z',0))
        if p.get('parent'): d['parent']=p['parent']
        rig['parts'][n]=d
    for n,d in rig['parts'].items():
        if d.get('parent'): ox,oy=orig[d['parent']]; px,py=P[n]['pivot']; d['at']=[float(px-ox),float(py-oy)]
    for n,e in sp.get('extra',{}).items():
        i=Image.open(e['img']).convert('RGBA'); i.save(f'{out}/{n}.png'); ox,oy=orig[e['parent']]; rig['parts'][n]=dict(img=n+'.png',pivot=e['pivot'],parent=e['parent'],at=[float(e['at'][0]-ox),float(e['at'][1]-oy)],scale=e.get('scale',1),z=e.get('z',9),rest=e.get('rot',0))
    root=next(n for n,d in rig['parts'].items() if not d.get('parent')); f=sp.get('foot',[w/2,h-4]); rig['foot']=[float(f[0]-orig[root][0]),float(f[1]-orig[root][1])]; rig['height']=sp.get('height',h); json.dump(rig,open(out+'/rig.json','w'),indent=1); print('rig',out,list(rig['parts'])); return out
def check(dirs,path,H=430):
    import importlib.util
    s=importlib.util.spec_from_file_location('kp',os.path.join(R,'kit','puppet.py'),submodule_search_locations=None)
    import types; pk=types.ModuleType('kit'); pk.__path__=[os.path.join(R,'kit')]; sys.modules['kit']=pk
    from kit.puppet import Puppet; from kit.motion import walk
    class D: tex=staticmethod(lambda *a:None)
    poses=[{},walk(.15),walk(.45),dict(armL=70,armR=-70,foreL=30,foreR=-30,head=14,torso=-6),dict(armL=-35,armR=35,head=-14,torso=6,legL=20,legR=-20)]; S=Image.new('RGB',(len(poses)*H,len(dirs)*(H+60)),(120,126,134))
    for j,d in enumerate(dirs):
        p=Puppet(D,d)
        for i,q in enumerate(poses):
            M=p.solve(H/2+i*H,H+30+j*(H+60),H*.92,q,jitter=0)
            for n in sorted(p.parts,key=lambda n:p.parts[n].get('z',0)):
                a=np.asarray(Image.open(os.path.join(d,p.parts[n]['img'])).convert('RGBA')); m=M[n]; sc=math.sqrt(abs(np.linalg.det(m[:2,:2])))
                if sc<.5: k=max(.05,sc*1.6); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=m@np.diag([1/k,1/k,1])
                b=cv2.warpAffine(a,m[:2],S.size,flags=cv2.INTER_LINEAR); S.paste(Image.fromarray(b[...,:3]),(0,0),Image.fromarray(b[...,3]))
    S.save(path,quality=90); print('check',path,S.size)
if __name__=='__main__':
    sp=json.load(open(sys.argv[1],encoding='utf-8')); sp=sp if isinstance(sp,list) else [sp]; ds=[build(s) for s in sp]
    if '--check' in sys.argv: check(ds,sys.argv[sys.argv.index('--check')+1])
