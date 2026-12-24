"""Round 8: the Fool from behind (parts of scene 12's back view, copied, plus his Marotte and a head that looks back over his shoulder), and the first trunk of the wood as a layer of its own, so that he can go between the trees.
Reads assets/cut/s12/fool_back, assets/cut/s02/fool2, assets/plates/s02/closing4.png. Writes assets/cut/s02/fool_back, assets/plates/s02/wood_trunk.png."""
import json,os,shutil,copy,numpy as np,cv2
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
def back():
    A='assets/cut/s12/fool_back/'; O='assets/cut/s02/fool_back/'; os.makedirs(O,exist_ok=True); r=json.load(open(A+'rig.json')); P=r['parts']; f=json.load(open('assets/cut/s02/fool2/rig.json'))['parts']
    for n in('robe','crown','h_compass'): P.pop(n,None)
    for p in P.values(): shutil.copy(A+p['img'],O+p['img'])
    for n,p in f.items():
        if n[:2]=='m_': P[n]=copy.deepcopy(p)
    ren=dict(head='headF',crest='crestF',earL='earLF',tasL='tasLF',earR='earRF',tasR='tasRF')      # his face, turned back over the shoulder
    for n in('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth'):
        p=copy.deepcopy(f[n]); p['grp']='lookback'; p['parent']=ren.get(p['parent'],p['parent']); P[ren.get(n,n)]=p
    r['hides'].pop('robe',None); r['hides']['lookback']=['head','crest','earL','tasL','earR','tasR']; json.dump(r,open(O+'rig.json','w'),indent=1); print(len(P),'parts')
def trunk():
    a=np.asarray(Image.open('assets/plates/s02/closing4.png').convert('RGBA')).copy(); k=a.shape[1]/1800.; q=np.array([(0,120),(60,86),(214,86),(222,130),(231,180),(229,260),(216,305),(222,370),(230,420),(231,480),(238,560),(248,612),(246,640),(150,640),(96,667),(0,667)],float)*k
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(q)],255); m=cv2.GaussianBlur(m,(0,0),1.2); Y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]; m=m*np.clip((Y-86*k)/(34*k),0,1); a[...,3]=(a[...,3]*(m/255.)).astype(np.uint8); Image.fromarray(a[:,:int(256*k)]).save('assets/plates/s02/wood_trunk.png'); print(a.shape,int(256*k))
if __name__=='__main__': back(); trunk()
