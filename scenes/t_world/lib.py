"""World family puppet builder: every coordinate below is in SOURCE scan pixels."""
import json,os,sys,math,urllib.request
import numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path.insert(0,R); sys.path.insert(0,os.path.join(R,'tools','fool'))
import skia
T='assets/cut/_tmp/world'; os.makedirs(T,exist_ok=True); CAST='assets/cut/cast'
def post(op,j):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/'+op,json.dumps(j).encode()),timeout=290).read())
    except urllib.error.HTTPError as e: return json.loads(e.read())
_c={}
def src(p):
    if p not in _c: _c[p]=np.asarray(Image.open(p).convert('RGB'))
    return _c[p]
def spl(p,n=12,close=False):
    p=[np.array(q,float) for q in p]; q=[p[-1]]+p+p[:2] if close else [2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        for k in range(n): t=k/n; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+([] if close else [p[-1]]))
class W:
    """a crop of a scan at working scale k"""
    def __init__(s,name,path,box,k=1.,pad=60,rot=0,sat=1.,gain=1.,con=1.,pre=None):
        s.name=name; s.path=path; a=src(path); x0,y0,x1,y1=box; x0=max(0,x0-pad); y0=max(0,y0-pad); x1=min(a.shape[1],x1+pad); y1=min(a.shape[0],y1+pad); s.o=np.array([x0,y0],float); s.k=k; s.box=box; c=a[y0:y1,x0:x1]; s.h,s.w=int(round((y1-y0)*k)),int(round((x1-x0)*k)); c=cv2.resize(c,(s.w,s.h),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).astype(np.float32)/255
        l=(c@np.array([.299,.587,.114],np.float32))[...,None]; c=l+(c-l)*sat; c=(c*gain-.5)*con+.5; s.rgb=np.clip(c*255,0,255).astype(np.uint8); s.A=None; s.parts={}
    def C(s,p): return (np.array(p,float)-s.o)*s.k
    def poly(s,p,smooth=False):
        q=s.C(p); q=spl(q,8,True) if smooth else q; z=np.zeros((s.h,s.w),np.uint8); cv2.fillPoly(z,[np.round(q*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4); return z.astype(np.float32)/255
    def lama(s,rgb,m,tag='x'):
        f=f'{T}/{s.name}_{tag}'; Image.fromarray(rgb).save(f+'.png'); Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).save(f+'_m.png'); r=post('patch',dict(src=f+'.png',mask=f+'_m.png',out=f+'_o.png'))
        if 'error' in r: print(r); return rgb
        o=np.asarray(Image.open(f+'_o.png').convert('RGB')).copy(); [os.remove(f+e) for e in('.png','_m.png','_o.png')]; return o
    def patch(s,*polys): m=np.maximum.reduce([s.poly(p) for p in polys]); s.rgb=s.lama(s.rgb,m,'p')
    def cut(s,sam=True,pos=(),neg=(),add=(),sub=(),only=None,rim=7,keep=1,holes=.002,cream=0.,box=None,wob=1.,noholes=True):
        """rim in WORK pixels. only=[polys] pure scissors. cream 0..1 mixes the rim towards clean paper"""
        if only: m=np.maximum.reduce([s.poly(p) for p in only])
        else:
            m=np.zeros((s.h,s.w),np.float32)
            if sam:
                f=f'{T}/{s.name}_cut.png'; r=post('cut',dict(src=s.path,box=list(box or s.box),pos=[list(p) for p in pos],neg=[list(p) for p in neg],out=f,border=0,keep=keep,holes=holes))
                if 'error' in r: print(s.name,r['error'],r['trace'][-300:])
                else:
                    a=np.asarray(Image.open(f))[...,3]; ox,oy=(np.array(r['origin'])-s.o)*s.k; M=np.array([[s.k,0,ox],[0,s.k,oy]]); a=cv2.GaussianBlur(a,(0,0),max(.01,.4/s.k)) if s.k<1 else a; m=cv2.warpAffine(a,M,(s.w,s.h),flags=cv2.INTER_LINEAR).astype(np.float32)/255; print(s.name,'sam',r['score'])
        for p in add: m=np.maximum(m,s.poly(p))
        for p in sub: m=np.minimum(m,1-s.poly(p))
        if noholes:
            b=(m<=.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b)
            for i in range(1,n):
                if st[i][4]<holes*m.size: m[l==i]=1
        s.fig=m
        if rim>0:
            d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),rim*.7); r=np.random.RandomState(len(s.name)); g=int(rim*9+4); nz=cv2.resize(r.normal(0,1,(max(2,s.h//g),max(2,s.w//g))).astype(np.float32),(s.w,s.h),interpolation=cv2.INTER_CUBIC); e=rim*(1+.2*wob*nz); al=np.maximum(np.clip(e-d+.5,0,1),m)
            if cream>0:
                n=cv2.GaussianBlur(r.normal(0,1,(s.h,s.w)).astype(np.float32),(0,0),1.2)*7; pp=np.array([236,224,198],np.float32)+n[...,None]; q=(cv2.GaussianBlur(1-m,(0,0),1.)*cream)[...,None]; s.rgb=np.clip(s.rgb*(1-q)+pp*q,0,255).astype(np.uint8)
            for p in s.nr if hasattr(s,'nr') else []: al=np.minimum(al,1-s.poly(p))
            m=al
        s.A=m; return s
    def part(s,n,poly=None,pivot=None,parent=None,z=0,cap=0,fill=(),fillpoly=(),over=(),grow=None,polys=None,smooth=False,limit=(),minus=(),**k): s.parts[n]=dict(limit=limit,minus=minus,poly=[poly] if poly else (polys or []),pivot=pivot,parent=parent,z=z,cap=cap,fill=fill,fillpoly=fillpoly,over=over,grow=grow,smooth=smooth,k=k); return s
    def build(s,foot,height=None,view=None):
        P=s.parts; out=f'{CAST}/{s.name}'; os.makedirs(out,exist_ok=True); pm={n:np.maximum.reduce([s.poly(q,p['smooth']) for q in p['poly']]) for n,p in P.items() if p['poly']}; s.out=out; rig={}; s.im={}; s.off={}; A=s.A
        for n,p in P.items():
            rgb=s.rgb.astype(np.float32)
            if n in pm: m=pm[n]*A
            else:
                u=np.zeros_like(A)
                for v in pm.values(): u=np.maximum(u,v)
                m=A*(1-u)
            for q in p['minus']: m=np.minimum(m,1-pm[q])
            for q in p['over']: m=np.maximum(m,s.poly(q)*A)
            for q in p['k'].get('drop',[]): m=np.minimum(m,1-s.poly(q))
            F=np.zeros_like(A)
            if p['fill']:
                u=np.zeros_like(A)
                for q in p['fill']: u=np.maximum(u,pm[q])
                b=(m>.5).astype(np.uint8); r=int(p['grow'] or .10*s.h); el=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*(r//4)+1,)*2); sm=cv2.resize(np.pad(b,r),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); hu=cv2.erode(cv2.dilate(sm,el),el); hu=cv2.resize(hu,(s.w+2*r,s.h+2*r),interpolation=cv2.INTER_LINEAR)[r:-r,r:-r]; F=np.minimum(u*A,(hu>0).astype(np.float32)); F=np.where(F>.02,F,0)
                if p['limit']: L=np.maximum.reduce([s.poly(q,True) for q in p['limit']]); G=L*(1-s.fig)*cv2.dilate((u>.3).astype(np.float32),np.ones((25,25),np.uint8)); F=np.maximum(u*L,G*(1-u)); m=np.minimum(m,1-G); F=np.where(F>.02,F,0)
            for q in p['fillpoly']: F=np.maximum(F,s.poly(q,True)*(1-m))
            if F.max()>0:
                keep=(m>.9)&(s.fig>.5); keep=keep if keep.sum()>50 else (m>.9); bg=np.where((np.minimum(A,s.fig)>.5)[...,None],rgb,np.median(rgb[keep],0)); kill=cv2.dilate(np.where((m>.5)&(s.fig>.3),0,255).astype(np.uint8),np.ones((5,5),np.uint8)); near=cv2.dilate((np.maximum(m,F)>.02).astype(np.uint8),np.ones((31,31),np.uint8)); o=s.lama(bg.astype(np.uint8),np.where(near>0,kill,0)/255.,n).astype(np.float32); o=s.tex(o,p['k'].get('tex')); q=np.clip(F*1.0*(1-(m>.5)),0,1); q=cv2.GaussianBlur(cv2.dilate(q,np.ones((3,3),np.uint8)),(0,0),1.)[...,None]; rgb=rgb*(1-q)+o*q; m=np.maximum(m,cv2.GaussianBlur(F,(0,0),1.)*(F>.02))
            if p['cap']: z=np.zeros_like(A); cv2.circle(z,tuple(int(round(v)) for v in s.C(p['pivot'])),int(p['cap']*s.k),1.,-1,cv2.LINE_AA); m=np.maximum(m,z*A)
            b=(m>.3).astype(np.uint8); nn,l,st,_=cv2.connectedComponentsWithStats(b)
            if nn>2:   # drop crumbs
                big=st[1:,4].max()
                for i in range(1,nn):
                    if st[i][4]<max(60,big*p['k'].get('crumb',.12)): m[cv2.dilate((l==i).astype(np.uint8),np.ones((5,5),np.uint8))>0]=0
            ys,xs=np.where(m>.02)
            if not len(ys): print('EMPTY',n); continue
            x0,x1,y0,y1=max(0,xs.min()-3),min(s.w,xs.max()+4),max(0,ys.min()-3),min(s.h,ys.max()+4); m=cv2.GaussianBlur(m,(0,0),.7); a=np.dstack([np.clip(rgb,0,255),m*255]).astype(np.uint8)[y0:y1,x0:x1]; Image.fromarray(a).save(f'{out}/{n}.png',compress_level=3); s.im[n]=a; s.off[n]=(x0,y0); q=s.C(p['pivot']); d=dict(img=n+'.png',pivot=[float(q[0]-x0),float(q[1]-y0)],z=p['z'],**{k:v for k,v in p['k'].items() if k not in('crumb','tex','drop')})
            if p['parent']: d['parent']=p['parent']
            rig[n]=d
        for n,d in rig.items():
            if d.get('parent'): o=s.off[d['parent']]; q=s.C(P[n]['pivot']); d['at']=[float(q[0]-o[0]),float(q[1]-o[1])]
        root=next(n for n,d in rig.items() if not d.get('parent')); f=s.C(foot); al=s.A>.3; ys=np.where(al.any(1))[0]; s.rig=dict(parts=rig,src=s.path,foot=[float(f[0]-s.off[root][0]),float(f[1]-s.off[root][1])],height=float((height or 0)*s.k or f[1]-ys[0])); s.save(); return s
    def tex(s,o,box):
        """fill with a mirrored piece of the scan itself instead of the inpainted guess"""
        if not box: return o
        (x0,y0),(x1,y1)=s.C(box).astype(int); t=s.rgb[y0:y1,x0:x1].astype(np.float32); t=np.concatenate([t,t[:,::-1]],1); t=np.concatenate([t,t[::-1]],0); return np.tile(t,(s.h//t.shape[0]+1,s.w//t.shape[1]+1,1))[:s.h,:s.w]
    def save(s): json.dump(s.rig,open(s.out+'/rig.json','w'),indent=1)
    def mirror(s,names,cx,k={}):
        """copy left parts to the right: 'wingL' -> 'wingR', mirrored about source x=cx"""
        P=s.rig['parts']; X=(cx-s.o[0])*s.k
        for n in names:
            r=n[:-1]+'R'; a=s.im[n][:,::-1]; s.im[r]=a; Image.fromarray(a).save(f'{s.out}/{r}.png',compress_level=3); d=json.loads(json.dumps(P[n])); w_=a.shape[1]; d['img']=r+'.png'; d['pivot'][0]=w_-d['pivot'][0]; d['rest']=-d.get('rest',0)
            if d['parent'] in names: d['parent']=d['parent'][:-1]+'R'; d['at'][0]=s.im[d['parent']].shape[1]-d['at'][0]
            else: d['at'][0]=2*(X-s.off[d['parent']][0])-d['at'][0]
            P[r]=d
        s.save()
    def face(s,part,name,fn=None,patch=(),seed=1,amt=.35,base=None):
        """variant of a part: lama away `patch` polygons, then fn(pen) draws in source coordinates"""
        a=s.im[part].copy() if base is None else base.copy(); ox,oy=s.off[part]; h,w=a.shape[:2]
        if patch:
            key=(part,repr(patch)); s.pc=getattr(s,'pc',{}); fresh=key not in s.pc
            full=np.zeros((s.h,s.w,3),np.uint8); full[:]=np.median(a[a[...,3]>200][:,:3],0).astype(np.uint8); k=a[...,3:4]>60; full[oy:oy+h,ox:ox+w]=np.where(k,a[...,:3],full[oy:oy+h,ox:ox+w]); m=np.maximum.reduce([s.poly(p,True) for p in patch]); full=s.pc.setdefault(key,s.lama(full,m,part+name) if fresh else None); mm=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(0,0),1.5)[oy:oy+h,ox:ox+w,None]; a[...,:3]=np.clip(a[...,:3]*(1-mm)+full[oy:oy+h,ox:ox+w]*mm,0,255).astype(np.uint8)
        if fn:
            from faces import rough
            z=np.zeros((h*2,w*2,4),np.uint8); sf=skia.Surface(z); c=sf.getCanvas(); c.scale(2*s.k,2*s.k); c.translate(-s.o[0]-ox/s.k,-s.o[1]-oy/s.k); fn(Pen(c)); del c,sf
            if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: z=z[...,[2,1,0,3]].copy()
            rgb,al=rough(z,seed,amt); al=al.astype(np.float32); pr=np.dstack([rgb*al[...,None],al*255]).astype(np.float32); pr=cv2.resize(pr,(w,h),interpolation=cv2.INTER_AREA); q=pr[...,3:]/255*(a[...,3:]>40); a[...,:3]=np.clip(a[...,:3]*(1-q)+pr[...,:3]*(a[...,3:]>40),0,255).astype(np.uint8)
        f=f'{part}_{name}.png'; Image.fromarray(a).save(f'{s.out}/{f}',compress_level=3); p=s.rig['parts'][part]; p.setdefault('faces',{'calm':part+'.png'})[name]=f; s.save(); return a
class Pen:
    def __init__(s,c): s.c=c
    def line(s,p,w,col=(30,26,24),al=235,taper=.45):
        q=spl(p) if len(p)>2 else np.linspace(p[0],p[1],14); n=len(q); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-6; nn=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,n); ww=w*.5*(taper+(1-taper)*np.sin(np.pi*np.clip(t,.02,.98))**.6)[:,None]; o=np.concatenate([q+nn*ww,(q-nn*ww)[::-1]]); s._f(o,col,al)
    def _f(s,o,col,al):
        P=skia.Path(); P.moveTo(*map(float,o[0])); [P.lineTo(*map(float,z)) for z in o[1:]]; P.close(); s.c.drawPath(P,skia.Paint(AntiAlias=True,Color=skia.Color(*col,al))); return P
    def fill(s,p,col,al=255): return s._f(spl(p,10,True),col,al)
    def flat(s,p,col,al=255): return s._f(np.array(p,float),col,al)
    def disc(s,x,y,r,col,al=255,ry=None): s.c.drawOval(skia.Rect.MakeLTRB(x-r,y-(ry or r),x+r,y+(ry or r)),skia.Paint(AntiAlias=True,Color=skia.Color(*col,al)))
    def ring(s,x,y,r,w,col,al=255,ry=None): s.c.drawOval(skia.Rect.MakeLTRB(x-r,y-(ry or r),x+r,y+(ry or r)),skia.Paint(AntiAlias=True,Color=skia.Color(*col,al),Style=skia.Paint.kStroke_Style,StrokeWidth=w))
def mesh_draw(cv,png,M):
    a=np.asarray(Image.open(png).convert('RGBA')).astype(np.float32); sc=math.sqrt(abs(np.linalg.det(M[:2,:2]))); 
    if sc<.6: k=max(.05,sc*1.5); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); M=M@np.diag([1/k,1/k,1])
    a[...,:3]*=a[...,3:]/255; b=cv2.warpAffine(a,M[:2],(cv.shape[1],cv.shape[0]),flags=cv2.INTER_LINEAR); al=b[...,3:]/255; sh=cv2.GaussianBlur(np.roll(al[...,0],(5,3),(0,1)),(0,0),5)[...,None]*.22; cv[:]=(cv*(1-sh))*(1-al)+b[...,:3]
def check(rows,path,H=430,cols=5,size={}):
    """rows: [(name,[(pose,face,flip,swap)...])] : quick CPU look, no GPU queue"""
    from kit.puppet import Puppet
    class D: tex=staticmethod(lambda *a:None)
    bg=cv2.resize(src('research/raw/book/vellum_ljs225_endleaf.jpg')[600:2600,600:2600],(cols*H,len(rows)*(H+50))).astype(np.float32)
    for j,(n,ps) in enumerate(rows):
        p=Puppet(D,f'{CAST}/{n}')
        for i,q in enumerate(ps):
            q=tuple(q)+(None,False,None)[len(q)-1:]; pose,face,flip,sw=q[:4]; M=p.solve(H/2+i*H,(j+1)*(H+50)-14-(60 if n in size else 0),H*.9*size.get(n,1),pose,flip=flip,jitter=0); sw=sw or {}
            for k in sorted(p.parts,key=lambda k:p.parts[k].get('z',0)):
                d=p.parts[k]; f=d.get('faces',{}); mesh_draw(bg,f"{CAST}/{n}/{f.get(sw.get(k,face),d['img'])}",M[k])
    Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).save(path,quality=90); print('check',path,bg.shape)

def fade(name,part,piv,k,line,width):
    """Melt a cut that runs through the middle of a figure into the filled part below: alpha falls to 0 along `line` (source px) over `width` source px. Faces too."""
    d=f'{CAST}/{name}'; q=json.load(open(d+'/rig.json'))['parts'][part]; L=((np.array(line,float)-piv)*k+q['pivot']); fs={q['img'],*q.get('faces',{}).values()}
    for f in fs:
        a=np.array(Image.open(f'{d}/{f}').convert('RGBA')); m=np.full(a.shape[:2],255,np.uint8); cv2.polylines(m,[np.round(L).astype(np.int32)],False,0,1); r=np.clip(cv2.distanceTransform(m,cv2.DIST_L2,5)/(width*k),0,1); r=r*r*(3-2*r)
        a[...,3]=(a[...,3]*r).astype(np.uint8); Image.fromarray(a).save(f'{d}/{f}',compress_level=3)

def strip_red(name,part,ymax=1.):
    """Remove slivers of a red neighbour (and the rim round them) from a blue part; ymax = only the upper fraction of the part"""
    d=f'{CAST}/{name}'; q=json.load(open(d+'/rig.json'))['parts'][part]; f=f"{d}/{q['img']}"; a=np.array(Image.open(f).convert('RGBA')); r,g,b,al=[a[...,i].astype(int) for i in range(4)]; H=int(len(a)*ymax)
    red=((r-b>45)&(r-g>45)&(al>60)).astype(np.uint8); red[H:]=0; red=cv2.morphologyEx(red,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); keep=((b>=r)&(al>60)).astype(np.uint8); keep=cv2.morphologyEx(keep,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); keep=cv2.dilate(keep,np.ones((13,13),np.uint8))
    z=cv2.dilate(red,np.ones((17,17),np.uint8)); z[H:]=0; m=((z>0)&(keep==0)|(red>0)); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.); a[...,3]=(al*(1-m)).astype(np.uint8); Image.fromarray(a).save(f,compress_level=3); return int(red.sum())

def biggest(name,part,er=9):
    """Keep only the main shape of a part: scraps joined by a thin neck or lying loose are dropped"""
    d=f'{CAST}/{name}'; q=json.load(open(d+'/rig.json'))['parts'][part]; f=f"{d}/{q['img']}"; a=np.array(Image.open(f).convert('RGBA')); al=a[...,3]; sat=a[...,:3].max(2).astype(int)-a[...,:3].min(2)
    m=((al>120)&((sat>50)|(a[...,:3].max(2)<90))).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); e=cv2.erode(m,np.ones((er,er),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(e)
    if n<3: return 0
    b=1+int(np.argmax(st[1:,4])); k=cv2.dilate((l==b).astype(np.uint8),np.ones((er+16,er+16),np.uint8)); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.); lost=int(((al>120)&(k<.5)).sum()); a[...,3]=(al*k).astype(np.uint8); Image.fromarray(a).save(f,compress_level=3); return lost
