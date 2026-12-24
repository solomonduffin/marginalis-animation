"""python scenes/s21/mag.py out.png h name,name...   pieces on magenta side by side"""
import sys; sys.path.insert(0,'scenes/s21'); from lib21 import *
o,H,ns=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','); t=[]
for n in ns:
    a=np.asarray(Image.open((C if os.path.exists(C+n+'.png') else L)+n+'.png').convert('RGBA')).astype(np.float32); a=over(np.full(a.shape[:2]+(3,),(255,0,255),np.float32),a[...,:3],a[...,3]/255); k=min(H/a.shape[0],900/a.shape[1]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); t.append(np.pad(a,((0,H-a.shape[0]),(0,8),(0,0))))
rows=[]; cur=[]; w=0
for a in t:
    if cur and w+a.shape[1]>1900: rows.append(np.concatenate(cur,1)); cur=[]; w=0
    cur.append(a); w+=a.shape[1]
rows.append(np.concatenate(cur,1)); W=max(r.shape[1] for r in rows); show(o,np.concatenate([np.pad(r,((0,8),(0,W-r.shape[1]),(0,0))) for r in rows],0))
