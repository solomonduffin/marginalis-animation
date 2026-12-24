import json,os,sys,urllib.request,numpy as np,cv2
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
OUT=os.environ.get('FOOL_OUT','assets/cut/fool')
T='assets/cut/_tmp/fool'; os.makedirs(T,exist_ok=True)
def post(op,j): return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/'+op,json.dumps(j).encode()),timeout=250).read())
def polym(sh,p,off=(0,0)):
    z=np.zeros(sh[:2],np.uint8); cv2.fillPoly(z,[np.round((np.array(p,float)-off)*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4); return z.astype(np.float32)/255
def lama(rgb,m,tag):
    """fill mask m (0..1) in rgb uint8"""
    Image.fromarray(rgb).save(f'{T}/{tag}.png'); Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).save(f'{T}/{tag}_m.png'); post('patch',dict(src=f'{T}/{tag}.png',mask=f'{T}/{tag}_m.png',out=f'{T}/{tag}_o.png')); return np.asarray(Image.open(f'{T}/{tag}_o.png').convert('RGB')).copy()
def figure_mask(img,bg_sigma=60,thr=17,close=7,grow=9,seeds=((5,5),)):
    """everything inside the ink outlines, plus a rim of the original card"""
    a=cv2.cvtColor(img,cv2.COLOR_RGB2LAB).astype(np.float32); return a
class Rig:
    def __init__(s,out): s.out=out; os.makedirs(out,exist_ok=True); s.p={}; s.o={}; s.sc={}
    def add(s,name,rgb,mask,pivot,parent=None,z=0,up=1,off=(0,0),**k):
        """mask/rgb in card pixels (off = where rgb starts); up = how many times enlarged rgb already is"""
        m=cv2.GaussianBlur(mask.astype(np.float32),(0,0),.8); ys,xs=np.where(m>.02); x0,x1,y0,y1=max(0,xs.min()-4),xs.max()+5,max(0,ys.min()-4),ys.max()+5; a=np.dstack([rgb[y0:y1,x0:x1].astype(np.float32),m[y0:y1,x0:x1]*255]); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'{s.out}/{name}.png',compress_level=3)
        s.o[name]=(off[0]+x0/up,off[1]+y0/up); s.sc[name]=up; s.p[name]=dict(img=name+'.png',pivot=[(pivot[0]-s.o[name][0])*up,(pivot[1]-s.o[name][1])*up],z=z,_piv=pivot,**k)
        if parent: s.p[name]['parent']=parent
    def save(s,foot,height,**meta):
        for n,d in s.p.items():
            q=d.get('parent')
            if q: d['at']=[(d['_piv'][0]-s.o[q][0])*s.sc[q],(d['_piv'][1]-s.o[q][1])*s.sc[q]]; k=s.sc[q]/s.sc[n]; d['scale']=d.get('scale',1)*k
        root=next(n for n,d in s.p.items() if not d.get('parent')); r=dict(parts={n:{k:v for k,v in d.items() if k[0]!='_'} for n,d in s.p.items()},foot=[(foot[0]-s.o[root][0])*s.sc[root],(foot[1]-s.o[root][1])*s.sc[root]],height=height*s.sc[root],**meta); json.dump(r,open(f'{s.out}/rig.json','w'),indent=1)

def grade(a,gain=1.13,sat=1.22,con=1.06):
    """lift the dim museum exposure so the card sits with the brighter book pages"""
    f=a.astype(np.float32)/255; l=(f@np.array([.299,.587,.114],np.float32))[...,None]; f=l+(f-l)*sat; f=(f*gain-.5)*con+.5; return np.clip(f*255,0,255).astype(np.uint8)
def card(n): return grade(np.asarray(Image.open(f'research/raw/cards/{n}.jpg').convert('RGB')))
