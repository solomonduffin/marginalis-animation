"""the hug seen in the frame of his chest (picture pixels of torso.png), for drawing arms on it. python scenes/s17/look_peak.py out.jpg t scale x0 y0 x1 y1 kind [hide,hide]"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cpu_poses import *
def look(p,z,box,kind,hide=(),grid=True,late=lambda im,T:None):
    x0,y0,x1,y1=box; im=np.tile(np.array((214,188,140),np.float32),(int((y1-y0)*z),int((x1-x0)*z),1)); o=X.fool(p,p); m=X.marotte(p); v=o['view']; P=F.p[v,kind]; M=F.M=F.solve(v,o['pose'],p); T=np.array([[z,0,-x0*z],[0,z,-y0*z],[0,0,1.]])@np.linalg.inv(M['torso'])
    hid=set(NOSL)|(ARMS-set(o['arms']))|set(hide); its=sorted([(q.get('z',0) if n!='crest' else 11.9,n) for n,q in P.parts.items() if n not in hid]); its=[i for i in its if not 9.15<=i[0]<=9.7]+[(0,'MAR')]+[i for i in its if 9.15<=i[0]<=9.7]
    for _,n in its:
        if n=='MAR':
            mm=X_M.solve(m[0],m[1],1156*X.KM,m[4],rot=m[2],squash=m[3],jitter=0,flip=True)
            for k in sorted(MP,key=lambda k:MP[k].get('z',0)): g=MP[k]; f=g.get('faces',{}); comp(im,os.path.join(X_M.dir,f.get(m[5],g['img']) if f else g['img']),T@mm[k])
            continue
        if n=='crest': continue
        q=P.parts[n]; f=q.get('faces',{}); i=f.get(o['swap'].get(n),q['img']) if f else q['img']; comp(im,os.path.join(P.dir,i),T@M[n])
    late(im,T)
    pi=Image.fromarray(im.clip(0,255).astype(np.uint8))
    if grid:
        d=ImageDraw.Draw(pi)
        for x in range(int(x0//100)*100,int(x1),100): d.line([((x-x0)*z,0),((x-x0)*z,pi.height)],fill=(0,90,0)); d.text(((x-x0)*z+2,2),str(x),fill=(0,60,0))
        for y in range(int(y0//100)*100,int(y1),100): d.line([(0,(y-y0)*z),(pi.width,(y-y0)*z)],fill=(0,90,0)); d.text((2,(y-y0)*z+2),str(y),fill=(0,60,0))
    return pi
if __name__=='__main__':
    a=sys.argv; look(float(a[2]),float(a[3]),tuple(float(v) for v in a[4:8]),a[8],a[9].split(',') if len(a)>9 else ()).save(a[1],quality=92)
