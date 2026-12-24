"""Step 2: build the villagers' rigs from the masks.  python scenes/t_villagers/build.py [names] ; specs in specs.py (all numbers are pixels in the source scan)"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from masks import *
sys.path.insert(0,R+'/tools/fool'); from common import lama
from specs import SPEC,HAT
import hashlib
_lama=lama
def lama(rgb,m,tag):
    """same fill twice = read it from disk"""
    m8=(np.clip(m,0,1)*255).astype(np.uint8); ys,xs=np.where(m8>0)
    if not len(ys): return rgb
    y0,y1,x0,x1=max(0,ys.min()-120),ys.max()+120,max(0,xs.min()-120),xs.max()+120; c=rgb[y0:y1,x0:x1].copy(); k=m8[y0:y1,x0:x1]; h=hashlib.md5(c.tobytes()+k.tobytes()).hexdigest()[:16]; f=T+'lama_'+h+'.png'
    if not os.path.exists(f): Image.fromarray(_lama(c,k/255.,tag)).save(f)
    o=rgb.copy(); o[y0:y1,x0:x1]=np.asarray(Image.open(f).convert('RGB')); return o
INK=np.array([40,29,25],np.float32); PAPER=np.array([238,227,203],np.float32)
def P(s): return np.array([[float(v) for v in q.split(',')] for q in s.split()]) if isinstance(s,str) else np.array(s,float)
def pm(sh,p,o):
    z=np.zeros(sh,np.uint8); cv2.fillPoly(z,[np.round((P(p)-o)*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4); return z.astype(np.float32)/255
def disc(sh,c,r,o,ry=None,ang=0): z=np.zeros(sh,np.uint8); cv2.ellipse(z,(int((c[0]-o[0])*16),int((c[1]-o[1])*16)),(int(r*16),int((ry or r)*16)),ang,0,360,255,-1,cv2.LINE_AA,4); return z.astype(np.float32)/255
def grade(a):
    f=a.astype(np.float32)/255; l=(f@np.array([.299,.587,.114],np.float32))[...,None]; f=l+(f-l)*1.1; f=(f*1.07-.5)*1.03+.5; return np.clip(f*255,0,255)
def noise(sh,s,seed): n=cv2.GaussianBlur(np.random.RandomState(seed).normal(0,1,sh).astype(np.float32),(0,0),s); return n/n.std()
def extend(rgb,m):
    """copy the nearest colour of the piece outwards"""
    k=(m<.6).astype(np.uint8); d,l=cv2.distanceTransformWithLabels(k,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(k==0); lut=np.zeros((l.max()+1,2),np.int32); lut[l[ys,xs]]=np.stack([ys,xs],1); q=lut[l]; return rgb[q[...,0],q[...,1]]
class B:
    def __init__(s,n,out=None):
        s.n=n; sp=s.sp=SPEC[n]; f=sp.get('mask',n); fl,b=F[f][:2]; im=Image.open(W+fl+'.jpg').convert('RGB'); pts=[P(p['poly']) for p in sp['parts'].values() if 'poly' in p]+[P(q) for q in sp.get('add',[])]; al=np.asarray(Image.open(T+f+'_m.png'))[...,3]; ox,oy=json.load(open(T+f+'_m.json'))['origin']; a=np.concatenate(pts+[np.array([[ox,oy],[ox+al.shape[1],oy+al.shape[0]]])]); x0,y0=np.floor(a.min(0)-40).astype(int); x1,y1=np.ceil(a.max(0)+40).astype(int)
        A=np.asarray(im); pad=60; A=cv2.copyMakeBorder(A,pad,pad,pad,pad,cv2.BORDER_REPLICATE); x0=max(x0,-pad); y0=max(y0,-pad); s.o=np.array([x0,y0]); s.rgb=grade(A[y0+pad:y1+pad,x0+pad:x1+pad]); s.sh=s.rgb.shape[:2]; m=np.zeros(s.sh,np.float32); h,w=al.shape; m[oy-y0:oy-y0+h,ox-x0:ox-x0+w]=(al/255.)[:s.sh[0]-(oy-y0),:s.sh[1]-(ox-x0)]
        for q in sp.get('add',[]): m=np.maximum(m,pm(s.sh,q,s.o))
        if sp.get('holes'):
            c,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); z=np.zeros(s.sh,np.uint8); cv2.drawContours(z,c,-1,255,-1); m=np.maximum(m,z/255.)
        for q in sp.get('sub',[]): m=np.minimum(m,1-pm(s.sh,q,s.o))
        s.m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),1.); s.H=sp['foot'][1]-min(P(p['poly'])[:,1].min() for p in sp['parts'].values() if 'poly' in p); s.rim=max(5.,.0058*s.H); s.out=out or f'assets/cut/cast/{sp.get("name",n)}'; os.makedirs(s.out,exist_ok=True); s.img={}; s.d={}; s.og={}
    def fill(s,m,fp,tag,free=False,fr=()):
        """m: piece as seen. fp: polygons to invent behind other limbs"""
        F_=np.zeros(s.sh,np.float32)
        for q in fp: F_=np.maximum(F_,cv2.GaussianBlur(pm(s.sh,q,s.o),(0,0),1))
        F_=F_*(cv2.dilate(s.m,np.ones((3,3))) if not free else 1)
        for q in fr: F_=np.maximum(F_,pm(s.sh,q,s.o))
        F_=F_*(1-m); src=cv2.erode(m,np.ones((5,5))); lum=s.rgb@np.array([.3,.59,.11],np.float32); g=((cv2.erode(m,np.ones((9,9)))>.5)&(lum>max(75,.62*np.median(lum[m>.9])))).astype(np.float32); blur=lambda a,r:cv2.GaussianBlur(a,(0,0),r); c1=blur(s.rgb*g[...,None],14)/(blur(g,14)[...,None]+1e-4); c2=blur(s.rgb*g[...,None],70)/(blur(g,70)[...,None]+1e-5); kk=np.clip(blur(g,14)*30,0,1)[...,None]; cloth=c1*kk+c2*(1-kk); bg=np.where((src>.5)[...,None],s.rgb,cloth); hole=(cv2.dilate((F_>.02).astype(np.uint8),np.ones((25,25)))>0)&(src<.6); o=lama(np.clip(bg,0,255).astype(np.uint8),hole.astype(np.float32),'vil_'+s.n+tag).astype(np.float32); k=cv2.GaussianBlur((src>.5).astype(np.float32),(0,0),1.)[...,None]; rgb=s.rgb*k+o*(1-k); U=np.maximum(m,F_)
        d=cv2.distanceTransform((U>.5).astype(np.uint8),cv2.DIST_L2,5); w=.0042*s.H*(1+.25*noise(s.sh,9,3)); band=np.clip(w-d+.5,0,1)*(cv2.GaussianBlur((F_>.3).astype(np.float32),(0,0),1.2)>.3)*np.clip(.86+.1*noise(s.sh,2,4),0,1); return rgb*(1-band[...,None])+INK*band[...,None],U
    def put(s,name,rgb,m,piv,par=None,z=0,rim=True,o=None,inner=True,**k):
        o=s.o if o is None else o; h,w=m.shape; pad=int(s.rim+6); rgb=cv2.copyMakeBorder(rgb.astype(np.float32),pad,pad,pad,pad,cv2.BORDER_REPLICATE); m=np.pad(m,pad); al=m
        if rim:
            d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),1.6); out=np.ones(m.shape,np.float32)
            if inner and m.shape==(s.sh[0]+2*pad,s.sh[1]+2*pad): out=1-cv2.GaussianBlur(np.pad(cv2.erode(s.m,np.ones((3,3))),pad),(0,0),3)
            thin=min(2.4,s.rim*.35); e=(thin+(s.rim-thin)*out)*(1+.16*noise(m.shape,s.rim*4,len(name)+7)); al=np.maximum(np.clip(e-d+.5,0,1),m); pap=PAPER+(noise(m.shape,1.2,5)*5+noise(m.shape,14,6)*4)[...,None]; mm=np.clip(m,0,1)[...,None]; rgb=rgb*mm+pap*(1-mm)
        ys,xs=np.where(al>.02); y0,y1,x0,x1=max(0,ys.min()-3),ys.max()+4,max(0,xs.min()-3),xs.max()+4; s.img[name]=np.dstack([np.clip(rgb,0,255),al*255]).astype(np.uint8)[y0:y1,x0:x1]; s.og[name]=(o[0]-pad+x0,o[1]-pad+y0); s.d[name]=dict(img=name+'.png',z=z,piv=piv,par=par,**k)
    def leg(s,n,l):
        """thigh = the top strip of the leg drawn upwards behind the tunic; shin = leg as painted"""
        m=pm(s.sh,l['poly'],s.o)*s.m; k0,hip,kn=[np.array(l[q],float)-s.o for q in('k0','hip','knee')]; u=k0-hip; L=np.linalg.norm(u); u/=L; v=np.array([-u[1],u[0]]); Y,X=np.mgrid[0:s.sh[0],0:s.sh[1]].astype(np.float32); sx=(X-k0[0])*u[0]+(Y-k0[1])*u[1]; sy=(X-k0[0])*v[0]+(Y-k0[1])*v[1]; q=34.; t=np.abs(((-sx+q)%(2*q))-q); a=np.where(sx<0,t+1,sx); taper=np.where(sx<0,1-.10*np.clip(-sx/L,0,1),1.)
        mx,my=(k0[0]+a*u[0]+sy*taper*v[0]).astype(np.float32),(k0[1]+a*u[1]+sy*taper*v[1]).astype(np.float32); G=cv2.remap(s.rgb,mx,my,cv2.INTER_LINEAR); M=cv2.remap(m,mx,my,cv2.INTER_LINEAR); wid=lambda c:0
        row=M[int(np.clip(k0[1],0,s.sh[0]-1))]; r=max(18.,.5*(np.abs(sy[(M>.5)&(np.abs(sx)<3)]).max()+8) if ((M>.5)&(np.abs(sx)<3)).any() else 30.); r=r*1.1; sk=(np.array(kn)-k0)@u; top=M*(sx<0)+0; kd=np.hypot(X-kn[0],Y-kn[1]); hd=np.hypot(X-hip[0],Y-hip[1])
        shin=np.where(sx<0,M*((sx>sk)|(kd<r*1.25)),m); thigh=M*((sx<=sk)|(kd<r*1.15))*((sx>=-L)|(hd<r*1.3))*(sx<max(sk+r*1.2,1)); s.put(n,G,thigh,l['hip'],l.get('par','hips'),l.get('z',-2)); s.put(n.replace('leg','shin'),G,shin,l['knee'],n,l.get('z',-2)+.5)
    def go(s):
        sp=s.sp; ps=sp['parts']; allm={n:pm(s.sh,p['poly'],s.o)*(s.m if not p.get('raw') else 1) for n,p in ps.items() if 'poly' in p}; Y,X=np.mgrid[0:s.sh[0],0:s.sh[1]].astype(np.float32); body=s.m.copy()
        for n,q in allm.items(): body=body*(1-cv2.dilate(q,np.ones((3,3))))
        for n,l in sp.get('legs',{}).items():
            if 'poly' in l: body=body*(1-pm(s.sh,l['poly'],s.o))
        lp=[P(l['poly'])[:,1].min() for l in sp.get('legs',{}).values() if 'poly' in l]
        if lp: op=cv2.morphologyEx((body>.5).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23))); op=cv2.dilate(op,np.ones((3,3))); body=np.where(Y+s.o[1]>min(lp)-30,body*op,body)
        nb,lb,st,_=cv2.connectedComponentsWithStats((body>.5).astype(np.uint8)); keep=np.isin(lb,[i for i in range(1,nb) if st[i,4]>max(1500,.02*st[1:,4].max())]); body=body*cv2.dilate(keep.astype(np.uint8),np.ones((3,3))); root='torso'
        for q,mx in sp.get('clone',[]):   # a hidden corner made from the mirrored cloth next to it
            c=pm(s.sh,q,s.o)*(1-body); x=2*(mx-s.o[0]); fl=cv2.warpAffine(s.rgb,np.float32([[-1,0,x],[0,1,0]]),s.sh[::-1]); k=c[...,None]; s.rgb=s.rgb*(1-k)+fl*k; U=np.maximum(body,c); d=cv2.distanceTransform((U>.5).astype(np.uint8),cv2.DIST_L2,5); b=(np.clip(.0042*s.H-d+.5,0,1)*(cv2.GaussianBlur(c,(0,0),1)>.3))[...,None]*.9; s.rgb=s.rgb*(1-b)+INK*b; body=U
        if 'belt' in sp:
            root='hips'; b=P(sp['belt']); yb=np.interp(X[0]+s.o[0],b[:,0],b[:,1])-s.o[1]; dy=Y-yb[None]; c=sp.get('waist') or tuple(b.mean(0)); wd=np.ptp(b[:,0])*.5; ov=.028*s.H
            rgb,U=s.fill(body,sp.get('fillhips',[])+sp.get('filltorso',[]),'b',fr=sp.get('free',[])); cap=lambda sg:np.clip(ov*np.sqrt(np.clip(1-((X+s.o[0]-c[0])/(wd*1.02+1))**2,0,1))-sg*dy+.5,0,1)
            hip=U*np.maximum((dy>0)*1.,cap(-1)); s.put('hips',rgb,hip,c,None,0); tor=U*np.maximum((dy<=0)*1.,cap(1)*.999); s.put('torso',rgb,tor,c,'hips',2)
        else: rgb,U=s.fill(body,sp.get('filltorso',[])+sp.get('fillhips',[]),'b',fr=sp.get('free',[])); s.put('torso',rgb,U,sp.get('waist',sp['foot']),None,0)
        for n,l in sp.get('legs',{}).items():
            if 'poly' in l: s.leg(n,{**l,'par':root})
        for n,l in sp.get('legs',{}).items():
            if 'copy' in l:   # far leg hidden in the scan: the near leg again, a shade darker
                c=sp['legs'][l['copy']]; d=np.array(l['knee'])-np.array(c['knee'])
                for a,b_ in((n,l['copy']),(n.replace('leg','shin'),l['copy'].replace('leg','shin'))):
                    g=s.img[b_].copy(); g[...,:3]=(g[...,:3]*np.array([.80,.80,.84])).astype(np.uint8); s.img[a]=g; q=s.d[b_]; s.d[a]={**q,'img':a+'.png','piv':tuple(np.array(q['piv'])+d),'par':root if a==n else n,'z':q['z']-1,'rest':l.get('rest',0) if a==n else l.get('rest2',0)}; s.og[a]=tuple(np.array(s.og[b_])+d)
        for n,p in ps.items():
            m=allm[n]
            for o in p.get('under',[]): m=m*(1-allm[o])
            for c in p.get('cap',[]): m=np.maximum(m,disc(s.sh,c[:2],c[2],s.o)*s.m)
            rgb=s.rgb
            if p.get('fill'):
                rgb,m2=s.fill(m,p['fill'],n,free=True)
                if p.get('hair'):   # invented hair under a hat: the painter's own hair colour, combed with ink strands
                    hx,hy,hr=p['hair']; k=disc(s.sh,(hx,hy),hr,s.o)>.5; c=np.median(s.rgb[k],0)*1.18; lt=np.percentile(s.rgb[k],85,axis=0); F_=np.clip(m2-m,0,1); q=P(p['fill'][0])-s.o; cx,cy=q.mean(0)[0],q[:,1].max(); Yy,Xx=np.mgrid[0:s.sh[0],0:s.sh[1]].astype(np.float32); th=np.arctan2(Yy-cy,Xx-cx)*np.hypot(Xx-cx,Yy-cy)[F_>.5].max()*.045+noise(s.sh,14,4)*.55+np.hypot(Xx-cx,Yy-cy)*.012; w1=np.clip(np.sin(th*2.1)*3-1.7,0,1)[...,None]; w2=np.clip(np.sin(th*2.1+2.4)*3-1.6,0,1)[...,None]; H_=c*(1-w1*.6)+INK*w1*.6; H_=H_*(1-w2*.6)+lt*w2*.6; H_+=noise(s.sh,1.2,9)[...,None]*5; d=cv2.distanceTransform((m2>.5).astype(np.uint8),cv2.DIST_L2,5); b=np.clip(.0046*s.H-d+.5,0,1)[...,None]; H_=H_*(1-b)+INK*b; k=cv2.GaussianBlur((F_>.4).astype(np.float32),(0,0),1.5)[...,None]; rgb=rgb*(1-k)+H_*k
                m=m2
            if p.get('mirror'): x=p['mirror']-s.o[0]; M=np.float32([[-1,0,2*x],[0,1,0]]); rgb=cv2.warpAffine(rgb,M,s.sh[::-1]); m=cv2.warpAffine(m,M,s.sh[::-1])
            s.put(n,rgb,m,p['piv'],p.get('par','torso'),p.get('z',5),**p.get('kw',{}))
        s.save(root)
    def save(s,root):
        sp=s.sp; parts={}
        if sp.get('faces')=='left':   # everybody ends up facing RIGHT: mirror the pictures, swap L and R
            sw=lambda n:n[:-1]+{'L':'R','R':'L'}[n[-1]] if n and n[-1] in 'LR' else n; X=2000.; sp={**sp,'foot':(X-sp['foot'][0],sp['foot'][1])}; ext={}
            if 'hat' in sp: h=sp['hat']; sp['hat']=(X-h[0],h[1],h[2],-h[3])
            for n,e in sp.get('extra',{}).items(): ext[sw(n)]={**e,'at':(X-e['at'][0],e['at'][1]),'rot':-e.get('rot',0),'par':sw(e['par']),'flip':True}
            sp['extra']=ext; og={sw(n):(X-(v[0]+s.img[n].shape[1]),v[1]) for n,v in s.og.items()}; s.d={sw(n):{**d,'img':sw(n)+'.png','piv':(X-d['piv'][0],d['piv'][1]),'par':sw(d['par']),'rest':-d.get('rest',0)} for n,d in s.d.items()}; s.img={sw(n):i[:,::-1] for n,i in s.img.items()}; s.og=og
        for n,d in s.d.items():
            Image.fromarray(s.img[n]).save(f'{s.out}/{n}.png',compress_level=3); q=dict(img=d['img'],pivot=[float(d['piv'][0]-s.og[n][0]),float(d['piv'][1]-s.og[n][1])],z=d['z'])
            if d['par']: q['parent']=d['par']; q['at']=[float(d['piv'][0]-s.og[d['par']][0]),float(d['piv'][1]-s.og[d['par']][1])]
            for k in('rest','grp','scale'):
                if d.get(k): q[k]=d[k]
            parts[n]=q
        kn={}; H0=float(s.H)
        for n in('shinL','shinR'):
            if n in s.d and not n.startswith('x'):
                a=s.img[n][...,3]; ys,xs=np.where(a>128); c=ys>np.percentile(ys,62); v=np.array([xs[c].mean(),np.percentile(ys,85)])-parts[n]['pivot']; kn[n]=float(170-math.degrees(math.atan2(v[1],v[0]))-(s.d['leg'+n[-1]].get('rest',0))*0)
        if kn: ky=np.mean([s.d[n]['piv'][1] for n in kn]); kn['drop']=float((sp['foot'][1]-ky)/H0-.032)
        r=dict(kneel=kn,kneeler=sp.get('kneeler'),parts=parts,foot=[float(sp['foot'][0]-s.og[root][0]),float(sp['foot'][1]-s.og[root][1])],height=float(s.H),src=W+F[sp.get('mask',s.n)][0]+'.jpg',origin={k:[float(v[0]),float(v[1])] for k,v in s.og.items()},faces_side='right',mirrored=sp.get('faces')=='left',hides={})
        for n,e in sp.get('extra',{}).items():   # e: img, piv (in its own px), par, at (source px), w (source px wide), rot, z, grp
            i=Image.open(e['img']).convert('RGBA'); i=i.transpose(Image.FLIP_LEFT_RIGHT) if e.get('flip') else i; pv={'l':(10,i.height/2),'t':(i.width/2,14),'s':(i.width/2,i.height*e.get('pf',.44))}.get(e.get('piv')) if isinstance(e.get('piv'),str) else e.get('piv'); e['w']=e['w'] or i.width; e={**e,**({'piv':pv} if pv else {})}; e['piv']=((i.width-e['piv'][0],e['piv'][1]) if e.get('flip') and 'piv' in e else e.get('piv',(i.width/2,i.height))); i.save(f'{s.out}/{n}.png'); rel=e.get('rel'); ph=Image.open(f"{s.out}/{e['par']}.png").size if rel else 0; sc=e['w']/i.width/(parts[e['par']].get('scale',1) if rel else 1); at=[e['at'][0]*ph[0],e['at'][1]*ph[1]] if rel else [float(e['at'][0]-s.og[e['par']][0]),float(e['at'][1]-s.og[e['par']][1])]; parts[n]=dict(img=n+'.png',pivot=list(e.get('piv',(i.width/2,i.height))),parent=e['par'],at=at,scale=sc,rest=e.get('rot',0),z=e['z'],**({'grp':e['grp']} if e.get('grp') else {}))
        if 'hat' in sp and os.path.exists(HAT):
            x,y,w,rot=sp['hat']; i=Image.open(HAT); parts['order_hat']=dict(img='order_hat.png',pivot=[i.width*.5,i.height*.86],parent='head',at=[float(x-s.og['head'][0]),float(y-s.og['head'][1])],scale=w/i.width,rest=rot,z=12,grp='order'); i.save(s.out+'/order_hat.png'); r['hat']=dict(x=float(x-s.og['head'][0]),y=float(y-s.og['head'][1]),scale=w/i.width,rot=rot,note='seat of the hat of Order in head.png pixels; the hat pivot is (.5,.86) of its picture'); r['hides']['order']=[k for k in('hat','hat2') if k in parts]
        json.dump(r,open(s.out+'/rig.json','w'),indent=1); print('built',s.out,list(parts),'h',round(s.H))
if __name__=='__main__':
    names=sys.argv[1:] or list(SPEC)
    if len(names)>3:   # a few at a time
        import subprocess; ps=[subprocess.Popen([sys.executable,__file__]+names[i::4]) for i in range(4)]; [q.wait() for q in ps]; sys.exit()
    for n in names:
        try: B(n).go()
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAILED',n,e)
