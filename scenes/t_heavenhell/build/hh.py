"""Rig builder for the heavenhell family: masks -> rim -> parts with filled joints -> rig.json. Coordinates are those of seg.SRC (display units)."""
import os,sys,json,urllib.request
import numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from seg import R,SRC,F,T
CAST='assets/cut/cast/'
def post(op,j):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/'+op,json.dumps(j).encode()),timeout=200).read())
    except urllib.error.HTTPError as e: raise RuntimeError(e.read()[:300])
def el(n): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(n)+1,2*int(n)+1))
def lama(rgb,m,tag):
    ys,xs=np.where(m>.02)
    if not len(ys): return rgb
    p=int(max(120,.6*max(xs.max()-xs.min(),ys.max()-ys.min()))); y0,y1,x0,x1=max(0,ys.min()-p),ys.max()+p,max(0,xs.min()-p),xs.max()+p; c=rgb[y0:y1,x0:x1]; k=m[y0:y1,x0:x1]
    f=f'{T}{tag}'; Image.fromarray(c.astype(np.uint8)).save(f+'_i.png'); Image.fromarray((np.clip(k,0,1)>.02).astype(np.uint8)*255).save(f+'_im.png'); r=post('patch',dict(src=f+'_i.png',mask=f+'_im.png',out=f+'_io.png'))
    o=np.asarray(Image.open(f+'_io.png').convert('RGB')).astype(np.float32); a=cv2.GaussianBlur((k>.02).astype(np.float32),(0,0),1.5)[...,None]; out=rgb.copy(); out[y0:y1,x0:x1]=c*(1-a)+o*a; return out
def paper(h,w,seed=1):
    r=np.random.RandomState(seed); n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2)*9+cv2.resize(r.normal(0,1,(h//24+2,w//24+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*5; return np.clip(np.array([238,226,200],np.float32)+n[...,None]*np.array([1,1,1.1]),0,255).astype(np.float32)
def smoothline(P,n=12):
    P=[np.array(q,float) for q in P]
    if len(P)<3: return np.array(P)
    q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(q)-2):
        for k in range(n): t=k/n; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[P[-1]])
class Fig:
    def __init__(s,name,src=None,raw=None,add=(),sub=(),pad=70,out=1.,box=None):
        """raw: name of a mask in seg.F (default: name). box: display box to work in (default: mask bounds)"""
        s.name=name; raw=raw or name; k=src or F[raw][0]; f,s.K,s.O=SRC[k]; im=Image.open(f).convert('RGB'); W,H=im.size
        if raw and os.path.exists(T+raw+'_raw.png'): r=np.asarray(Image.open(T+raw+'_raw.png'))[...,3].astype(np.float32)/255; ox,oy=json.load(open(T+raw+'_raw.json'))['origin']
        else: r=np.zeros((2,2),np.float32); ox,oy=[int(v) for v in s.full(box[:2])]
        b=[ox,oy,ox+r.shape[1],oy+r.shape[0]]
        for q in add: Q=np.array([s.full(p) for p in q]); b=[min(b[0],Q[:,0].min()),min(b[1],Q[:,1].min()),max(b[2],Q[:,0].max()),max(b[3],Q[:,1].max())]
        if box: a,c=s.full(box[:2]),s.full(box[2:]); b=[min(b[0],a[0]),min(b[1],a[1]),max(b[2],c[0]),max(b[3],c[1])]
        s.x0,s.y0=int(b[0]-pad),int(b[1]-pad); s.h,s.w=int(b[3]+pad-s.y0),int(b[2]+pad-s.x0); im=np.asarray(im); X=np.clip(np.arange(s.x0,s.x0+s.w),0,W-1); Y=np.clip(np.arange(s.y0,s.y0+s.h),0,H-1); s.rgb=im[Y][:,X].astype(np.float32).copy()
        s.m=np.zeros((s.h,s.w),np.float32); s.m[oy-s.y0:oy-s.y0+r.shape[0],ox-s.x0:ox-s.x0+r.shape[1]]=r
        for q in add: s.m=np.maximum(s.m,s.poly(q))
        for q in sub: s.m=np.minimum(s.m,1-s.poly(q))
        s.out=out; s.P={}; s.org={}; s.faces={}
    def full(s,p): return (p[0]*s.K+s.O[0],p[1]*s.K+s.O[1])
    def L(s,p): f=s.full(p); return (f[0]-s.x0,f[1]-s.y0)
    def poly(s,q,soft=0):
        z=np.zeros((s.h,s.w),np.uint8); cv2.fillPoly(z,[np.round(np.array([s.L(p) for p in q])*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4); z=z.astype(np.float32)/255; return cv2.GaussianBlur(z,(0,0),soft) if soft else z
    def polys(s,q): return np.maximum.reduce([s.poly(a) for a in (q if isinstance(q[0][0],(list,tuple)) else [q])])
    def disc(s,p,r): z=np.zeros((s.h,s.w),np.uint8); cv2.circle(z,tuple(int(round(v)) for v in s.L(p)),int(r*s.K),255,-1,cv2.LINE_AA); return z.astype(np.float32)/255
    def sam(s,tag,pos,neg=(),box=None,src=None):
        f,K,O=SRC[src or [k for k,v in SRC.items() if v[1]==s.K and v[2]==s.O][0]]; c=T+f'{s.name}_{tag}.png'; j=dict(src=f,pos=[s.full(p) for p in pos],neg=[s.full(p) for p in neg],out=c,border=0,keep=1)
        if box: j['box']=[*s.full(box[:2]),*s.full(box[2:])]
        k=json.dumps(j); kk=c[:-4]+'.key'
        if not(os.path.exists(kk) and open(kk).read()==k): post('cut',j); open(kk,'w').write(k)
        r=np.asarray(Image.open(c))[...,3].astype(np.float32)/255; ox,oy=json.load(open(c[:-4]+'.json'))['origin']; z=np.zeros((s.h+2000,s.w+2000),np.float32); y,x=oy-s.y0+1000,ox-s.x0+1000; z[y:y+r.shape[0],x:x+r.shape[1]]=r; return z[1000:1000+s.h,1000:1000+s.w]
    def patch(s,q,tag='p',mask=None): m=mask if mask is not None else s.polys(q); s.rgb=lama(s.rgb,m,s.name+tag); return s
    def clone(s,src,dst,mask,w=None):
        """copy pixels: two src points land on two dst points (similarity), inside mask"""
        a,b=[np.array(s.L(p)) for p in src]; c,d=[np.array(s.L(p)) for p in dst]; u,v=b-a,d-c; k=np.hypot(*v)/np.hypot(*u); t=np.arctan2(v[1],v[0])-np.arctan2(u[1],u[0]); wx=(w or 1)*k; R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])*k; M=np.hstack([R,(c-R@a)[:,None]]); g=cv2.warpAffine(s.rgb,M,(s.w,s.h),flags=cv2.INTER_LANCZOS4); m=cv2.warpAffine(s.m,M,(s.w,s.h)); z=cv2.GaussianBlur(mask.astype(np.float32),(0,0),1.5)[...,None]; s.rgb=s.rgb*(1-z)+np.clip(g,0,255)*z; return m*mask
    def rim(s,kind='paper',r=8,seed=1,smooth=3.,tint=None):
        """kind page: keep the page round the figure; paper: cream paper"""
        m=cv2.GaussianBlur(s.m,(0,0),1.); s.mm=m; g=(cv2.GaussianBlur(m,(0,0),smooth*2)>.5).astype(np.uint8); g=np.maximum(g,(m>.5).astype(np.uint8)); d=cv2.distanceTransform(1-g,cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),smooth); q=np.random.RandomState(seed); nz=cv2.resize(q.normal(0,1,(s.h//70+2,s.w//70+2)).astype(np.float32),(s.w,s.h),interpolation=cv2.INTER_CUBIC); s.A=np.maximum(np.clip(r*(1+.2*nz)-d+.5,0,1),m)
        if kind=='paper': pa=paper(s.h,s.w,seed); k=cv2.GaussianBlur(s.m,(0,0),.9)[...,None]; s.rgb=s.rgb*k+pa*(1-k)
        s.kind=kind; return s
    def inkline(s,rgb,ln,w=3.2,col=(44,30,22),al=.85):
        z=np.zeros((s.h,s.w),np.uint8); P=np.array([s.L(p) for p in ln],np.float32); P=smoothline(P); cv2.polylines(z,[np.round(P*16).astype(np.int32)],False,255,max(1,int(round(w*s.K))),cv2.LINE_AA,shift=4); a=cv2.GaussianBlur(z.astype(np.float32)/255,(0,0),.9)*al; r=np.random.RandomState(3); g=cv2.GaussianBlur(r.normal(0,1,(s.h,s.w)).astype(np.float32),(0,0),2.); a=np.clip(a*(1-.12*np.clip(g/g.std(),-1,2)),0,1)[...,None]; return rgb*(1-a)+np.array(col,np.float32)*a
    def part(s,name,q=None,pivot=(0,0),parent=None,z=0,cap=0,over=None,fill=None,fillpoly=None,cut=None,mask=None,minus=None,grow=2,plate=None,ink=None,inkw=3.2,inkc=(44,30,22)):
        """q polygon(s) (None = everything not claimed). mask: a SAM mask instead of/with q. over: extra polygons also kept. fill: polygon(s) to invent with lama (hidden area); plate: names whose pixels must be painted away there"""
        s.P[name]=dict(q=q,pivot=pivot,parent=parent,z=z,cap=cap,over=over,fill=fill,mask=mask,minus=minus,grow=grow,plate=plate,ink=ink,inkw=inkw,inkc=inkc); return s
    def graft(s,name,part,pivot,parent,z=0,flip=True,rest=0,scale=1.,fig=None,at=None):
        """a copy of a part (mirrored) or a part of another figure, hung somewhere else"""
        s.grafts=getattr(s,'grafts',[])+[(name,dict(part=part,pivot=pivot,parent=parent,z=z,flip=flip,rest=rest,scale=scale,fig=fig,at=at))]; return s
    def bake(s):
        """work out each part's alpha and pixels"""
        s.al={}; s.px={}; U=np.zeros((s.h,s.w),np.float32)
        for n,p in s.P.items():
            if p['q'] is None and p['mask'] is None: continue
            if p['mask'] is not None:
                m=cv2.dilate(p['mask'],el(p['grow'])); near=cv2.dilate(m,el(14*s.K**.5)); a=np.maximum(m*s.A,near*s.A*(1-s.mm)); a=a*s.polys(p['q']) if p['q'] is not None else a
            else: a=s.polys(p['q'])*s.A
            if p['minus'] is not None: a=a*(1-(p['minus'] if isinstance(p['minus'],np.ndarray) else s.polys(p['minus'])))
            s.al[n]=a; U=np.maximum(U,a)
        rest=[n for n in s.P if n not in s.al]
        for n in rest:
            r=s.A*(1-U); b=(r>.3).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(b); big=1+int(st[1:,4].argmax()); keepm=cv2.dilate((l==big).astype(np.uint8),el(2))
            for i in range(1,c):
                if i==big: continue
                q=cv2.dilate((l==i).astype(np.uint8),el(5))>0; best=max(s.al,key=lambda k:float((s.al[k]*q).sum())); s.al[best]=np.maximum(s.al[best],s.A*q*(cv2.dilate((l==i).astype(np.uint8),el(1))>0)) if (s.al[best]*q).sum()>0 else s.al[best]
            s.al[n]=r*keepm
        for n,p in s.P.items():
            a=s.al[n]
            if p['over'] is not None: a=np.maximum(a,s.polys(p['over'])*s.A)
            if p['cap']: a=np.maximum(a,s.disc(p['pivot'],p['cap'])*s.A)
            rgb=s.rgb
            if p['fill'] is not None:
                f=s.polys(p['fill']); kill=np.clip(f*(1-(a>.9)),0,1)
                if p['plate']: kill=np.maximum(kill,f*np.maximum.reduce([cv2.dilate(s.al[k],el(5)) if isinstance(k,str) else k for k in p['plate']]))
                bg=s.rgb.copy(); src=(a>.5)&(kill<.02)&(s.mm>.9); ctx=cv2.dilate(kill,el(90))*(1-(kill>.02)); out=(a<.5)&(kill<.02)
                if out.any() and src.any():   # give lama only the part's own colours around the hole
                    q=np.where(out[...,None],0,bg*src[...,None]).astype(np.float32); w=src.astype(np.float32); B=cv2.GaussianBlur(q,(0,0),30); Wt=cv2.GaussianBlur(w,(0,0),30)[...,None]; mean=s.rgb[src].mean(0); bg=np.where(out[...,None],np.where(Wt>1e-3,B/np.maximum(Wt,1e-3),mean),bg)
                rgb=lama(bg.astype(np.float32),kill,s.name+n); a=np.maximum(a,cv2.GaussianBlur(f,(0,0),1.))
            for ln in (p['ink'] or []): rgb=s.inkline(rgb,ln,p['inkw'],p['inkc'])
            b=(a>.35).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(b)
            if c>2: big=1+int(st[1:,4].argmax()); a=a*(cv2.dilate((l==big).astype(np.uint8),el(3))>0)
            b=(a>.35).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(b); ok=[i for i in range(1,c) if st[i,4]>.04*st[1:,4].max()]; a=a*(cv2.dilate(np.isin(l,ok).astype(np.uint8),el(3))>0)
            s.al[n]=cv2.GaussianBlur(a,(0,0),.7); s.px[n]=rgb
        return s
    def save(s,foot,height=None,out=None,**meta):
        d=CAST+s.name; os.makedirs(d,exist_ok=True); [os.remove(os.path.join(d,f)) for f in os.listdir(d)]; o=s.out; rig={}
        for n in s.P:
            a=s.al[n]; ys,xs=np.where(a>.02); x0,x1,y0,y1=max(0,xs.min()-4),min(s.w,xs.max()+5),max(0,ys.min()-4),min(s.h,ys.max()+5); s.org[n]=(x0,y0); im=np.dstack([s.px[n],a*255])[y0:y1,x0:x1]; s.write(im,n+'.png'); p=s.P[n]; q=s.L(p['pivot']); e=dict(img=n+'.png',pivot=[(q[0]-x0)*o,(q[1]-y0)*o],z=p['z'])
            if p['parent']: e['parent']=p['parent']; u=s.org[p['parent']]; e['at']=[(q[0]-u[0])*o,(q[1]-u[1])*o]
            if n in s.faces:
                e['faces']={'calm':n+'.png'}
                for k,v in s.faces[n].items(): s.write(np.dstack([v,a*255])[y0:y1,x0:x1],f'{n}_{k}.png'); e['faces'][k]=f'{n}_{k}.png'
            rig[n]=e
        for n,g in getattr(s,'grafts',[]):
            q=s.L(g['pivot']); u=s.org[g['parent']]
            if g.get('fig') is None: im=Image.open(f"{d}/{rig[g['part']]['img']}"); pv=list(rig[g['part']]['pivot']); sc=1.
            else:
                o2=g['fig']; a=o2.al[g['part']]; ys,xs=np.where(a>.02); x0,x1,y0,y1=max(0,xs.min()-4),xs.max()+5,max(0,ys.min()-4),ys.max()+5; im=Image.fromarray(np.clip(np.dstack([o2.px[g['part']],a*255])[y0:y1,x0:x1],0,255).astype(np.uint8)); r0=o2.L(o2.P[g['part']]['pivot']); pv=[r0[0]-x0,r0[1]-y0]; sc=o
            if g['flip']: im=im.transpose(Image.FLIP_LEFT_RIGHT); pv[0]=im.width-pv[0]
            im.save(f'{d}/{n}.png',compress_level=3); s.org[n]=(0,0); rig[n]=dict(img=n+'.png',pivot=pv,z=g['z'],parent=g['parent'],at=[(q[0]-u[0])*o,(q[1]-u[1])*o] if g.get('at') is None else g['at'],scale=sc*g['scale'],rest=g['rest'])
            if g.get('parent') in dict(s.grafts): e=dict(s.grafts)[g['parent']]; rig[n]['at']=list(g['at'])
        root=next(n for n in rig if not rig[n].get('parent')); f=s.L(foot); u=s.org[root]; ys=np.where(s.A.max(1)>.05)[0]; r=dict(parts=rig,foot=[(f[0]-u[0])*o,(f[1]-u[1])*o],height=(height*s.K if height else ys.max()-ys.min())*o,src=SRC[F[s.name][0]][0] if s.name in F else '',**meta); s.rig=r; json.dump(r,open(d+'/rig.json','w'),indent=1); print('rig',s.name,list(rig),'h',round(r['height'])); return s
    def write(s,im,f):
        im=np.clip(im,0,255).astype(np.float32); o=s.out
        if o!=1: al=im[...,3:4]/255; pm=np.dstack([im[...,:3]*al,al]); pm=cv2.resize(pm,None,fx=o,fy=o,interpolation=cv2.INTER_AREA if o<1 else cv2.INTER_CUBIC); al=np.clip(pm[...,3:4],0,1); lo=cv2.resize(im[...,:3],(pm.shape[1],pm.shape[0]),interpolation=cv2.INTER_AREA if o<1 else cv2.INTER_CUBIC); im=np.dstack([np.where(al>.004,pm[...,:3]/np.maximum(al,.004),lo),al*255])
        Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(f'{CAST}{s.name}/{f}',compress_level=3)
def check(names,path,poses=None,H=560,bg=(214,198,164)):
    """quick look on the CPU"""
    import types,importlib,math; pk=types.ModuleType('kit'); pk.__path__=[os.path.join(R,'kit')]; sys.modules.setdefault('kit',pk); from kit.puppet import Puppet
    class D: tex=staticmethod(lambda *a:None)
    rows=[]
    for n in names:
        p=Puppet(D,CAST+n); ps=(poses or {}).get(n,[{}]); S=Image.new('RGB',(len(ps)*H,H+40),bg)
        for i,q in enumerate(ps):
            q=dict(q); face=q.pop('face',None); hide=q.pop('hide',()); M=p.solve(i*H+H/2,H+20,H*.8,q,jitter=0)
            for k in sorted(p.parts,key=lambda k:p.parts[k].get('z',0)):
                if k in hide: continue
                g=p.parts[k]; a=np.asarray(Image.open(os.path.join(CAST+n,(g.get('faces') or {}).get(face,g['img']))).convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255; m=M[k]; sc=math.sqrt(abs(np.linalg.det(m[:2,:2])))
                if sc<.6: f=max(.05,sc*1.5); a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); m=m@np.diag([1/f,1/f,1])
                b=cv2.warpAffine(a,m[:2],S.size,flags=cv2.INTER_LINEAR); bb=np.asarray(S).astype(np.float32)*(1-b[...,3:]/255)+b[...,:3]; S=Image.fromarray(np.clip(bb,0,255).astype(np.uint8))
        rows.append(S)
    W=max(r.width for r in rows); I=Image.new('RGB',(W,sum(r.height for r in rows)),bg); y=0
    for r in rows: I.paste(r,(0,y)); y+=r.height
    I.save(path,quality=90); print(path,I.size)
