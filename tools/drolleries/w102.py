"""The funeral procession of Renard the Fox, Walters W.102 (about 1300): one hand, one page colour, one scale. Cuts every beast into a jointed puppet.
python tools/drolleries/w102.py [names]"""
from lib import *
INK=(26,17,15); WHITE=(238,231,214)
def load(n,sat=1.14,wb=.4):
    c=np.asarray(Image.open(T+n+'_c.png').convert('RGB')).astype(np.float32); a=np.asarray(Image.open(T+n+'_a.png')).astype(np.float32)/255
    L=c.mean(-1); bg=(a<.02)&(L>np.percentile(L[a<.02],35)); med=np.median(c[bg],0); g=PAGE/med; g=g.mean()*(g/g.mean())**wb; c=c*g; global PC; PC=med*g; l=c@np.array([.3,.59,.11],np.float32); c=l[...,None]+(c-l[...,None])*sat; return np.clip(c,0,255),a
def pagefill(c,a,seed=2):
    """vellum colour everywhere outside the drawing, keeping the real page where it is clean"""
    r=np.random.RandomState(seed); h,w=a.shape; n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2); n/=n.std(); m=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),14); m/=m.std(); syn=PC+(n*3+m*3)[...,None]
    b=cv2.GaussianBlur(c,(0,0),2); d=np.abs(b-PC).max(-1); k=np.clip((d-16)/14,0,1); k=cv2.GaussianBlur(cv2.dilate(k,np.ones((7,7))),(0,0),2)[...,None]; return c*(1-k)+syn*k
def eyeD(c,x,y,w,h,k,ang=0,d=1,inkc=INK,skin=(150,120,100)):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(d,1); S=lambda p,wd,al=240,tp=.5:stroke(c,p,wd,inkc,al,tp); lw=max(4.5,w*.2)
    if k in('blink','asleep'): S([(-w,-h*.1),(0,h*.45),(w,-h*.05)],lw*1.2)
    elif k=='happy': S([(-w,h*.35),(0,-h*.55),(w,h*.3)],lw*1.25)
    elif k=='shock':
        r=max(w,h)*1.12; disc(c,0,0,r,WHITE); disc(c,0,0,r*.24,inkc); S([(r*math.cos(b),r*math.sin(b)) for b in np.linspace(0,6.283,11)],lw,240,.85); S([(-r*.9,-r*1.55),(0,-r*1.95),(r*.9,-r*1.5)],lw*1.1)
    else:
        H=h*1.15; al=[(-w*1.05,H*.1),(-w*.35,-H*.85),(w*.45,-H*.8),(w*1.05,H*.12),(w*.35,H*.75),(-w*.45,H*.75)]; P=fill(c,al,WHITE); c.save(); c.clipPath(P,skia.ClipOp.kIntersect,True); px={'us':0,'angry':w*.3,'smug':w*.42,'sad':w*.05,'back':-w*.5}.get(k,0); disc(c,px,(h*.25 if k=='sad' else 0),min(w,H)*.60,inkc); disc(c,px-w*.12,-h*.2,min(w,H)*.14,WHITE)
        if k=='smug': c.drawRect(skia.Rect.MakeLTRB(-w*1.4,-H*1.4,w*1.4,-H*.12),skia.Paint(AntiAlias=True,Color=skia.Color(*skin)))
        c.restore(); S(al[:4],lw*1.1); S([al[3],al[4],al[5],al[0]],lw*.8,210)
        if k=='smug': S([(-w*1.05,-H*.1),(w*1.05,-H*.14)],lw*1.2)
        if k=='angry': S([(-w*1.2,-H*1.75),(0,-H*1.15),(w*1.2,-H*.55)],lw*1.9,245,.4)
        if k=='sad': S([(-w*1.2,-H*.75),(0,-H*1.35),(w*1.1,-H*1.75)],lw*1.5,235,.4)
        if k=='us': S([(-w*.9,-H*1.4),(0,-H*1.7),(w*.9,-H*1.4)],lw*1.1,220,.4)
    c.restore()
def main(m,op=0,piv=None,keep=1):
    """keep the main piece only; op = also shave off slivers thinner than this"""
    if op: k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*op+1,)*2); o=cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_OPEN,k); m=m*cv2.GaussianBlur(cv2.dilate(o,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),.8)
    n,l,s,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); 
    if n<=2: return m
    o=np.argsort(-s[1:,4])[:keep]+1; return m*cv2.dilate(np.isin(l,o).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32)
def recolour(c,a,f): return c*(1-a[...,None])+f(c)*a[...,None]
def build(name,sp):
    c,a=load(sp.get('src',name),wb=sp.get('wb',.4)); u=sp.get('up',1); L_,T_,R_,B_=sp.get('pad',(0,0,0,0))
    if u!=1: c=cv2.resize(c,None,fx=u,fy=u,interpolation=cv2.INTER_CUBIC); c=np.clip(c+(c-cv2.GaussianBlur(c,(0,0),u*.8))*.7,0,255); a=np.clip((cv2.GaussianBlur(cv2.resize(a,None,fx=u,fy=u,interpolation=cv2.INTER_CUBIC),(0,0),u*.6)-.5)*3+.5,0,1)
    if u!=1 or L_ or T_ or R_ or B_:
        c=np.dstack([np.pad(c[...,i],((T_,B_),(L_,R_)),constant_values=float(PC[i])) for i in range(3)]); a=np.pad(a,((T_,B_),(L_,R_))); tr=lambda q:(q[0]*u+L_,q[1]*u+T_); tl=lambda P_:[tr(q) for q in P_]
        for k in('add','sub','heal','fill'): sp[k]=[tl(q) for q in sp.get(k,[])]
        for q in sp['parts'].values(): q['poly']=tl(q['poly']); q['piv']=tr(q['piv']); q['more']=[tl(z) for z in q.get('more',[])]; q.update({'r':q['r']*u} if q.get('r') else {})
        sp['body']['piv']=tr(sp['body']['piv']); sp.update({'foot':tr(sp['foot'])} if sp.get('foot') else {})
        if sp.get('eye'): sp['eye'].update(c=tl(sp['eye']['c']),w=sp['eye']['w']*u,h=sp['eye']['h']*u)
    h,w=a.shape; sh=(h,w); a=a.astype(np.float32); c=c.astype(np.float32)
    for p in sp.get('add',[]): a=np.maximum(a,polym(sh,p))
    for p in sp.get('sub',[]): a=a*(1-polym(sh,p))
    for p in sp.get('heal',[]): c=lama(np.clip(c,0,255).astype(np.uint8),polym(sh,p)*(1 if sp.get('healout') else 1),name+'h').astype(np.float32)
    c0=c.copy()
    if sp.get('re'): c=np.clip(recolour(c,a,sp['re']),0,255)
    pg=pagefill(c,a); base=c*a[...,None]+pg*(1-a[...,None])
    for l in sp.get('ink',[]): rg,al=vector(w,h,lambda q:stroke(q,l,sp.get('lw',9),INK,235,.6)); base=over(base,rg,al)
    if sp.get('paint'): rg,al=vector(w,h,sp['paint']); base=over(base,rg,al); a=np.maximum(a,(al>.4)*al)
    bfr=base
    if sp.get('re'):   # a repainted beast gets its ink back: the outline, then the darkest strokes of the original
        di=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); wn=cv2.GaussianBlur(np.random.RandomState(5).normal(0,1,sh).astype(np.float32),(0,0),5); wn/=wn.std(); rk=cv2.GaussianBlur(((di>0)&(di<6.5*(1+.28*wn))).astype(np.float32),(0,0),1.1)
        L0=cv2.GaussianBlur(c0@np.array([.3,.59,.11],np.float32),(0,0),1.2); bg=cv2.GaussianBlur(L0,(0,0),14); dk=np.clip((bg-L0-9)/16,0,1)*(a>.5)*.75; q_=np.maximum(rk*.9,dk)[...,None]; base=base*(1-q_)+np.array(INK,np.float32)*q_
    a1=a; M=dil(a1,sp.get('rim',8)); dt=cv2.distanceTransform((a1>.5).astype(np.uint8),cv2.DIST_L2,5); P=sp['parts']; rig=Rig(name)
    for n,p in P.items():
        p['m']=np.maximum.reduce([polym(sh,q) for q in [p['poly']]+p.get('more',[])]); p['r']=p.get('r') or float(dt[int(p['piv'][1]),int(p['piv'][0])])
        if not p.get('over') and not p.get('raw'):   # square the joint: everything behind the pivot goes back to the body, the limb keeps a round end as wide as itself
            px,py=p['piv']; ys,xs=np.where(p['m']*a1>.5); d=np.array([xs.mean()-px,ys.mean()-py]); d/=np.linalg.norm(d); e=np.array([-d[1],d[0]]); lim=[]
            for sg in(1,-1):
                k=0
                while k<400:
                    X,Y=int(px+e[0]*sg*k),int(py+e[1]*sg*k)
                    if not(0<=X<w and 0<=Y<h) or p['m'][Y,X]*a1[Y,X]<.5: break
                    k+=1
                lim.append(k)
            r=(lim[0]+lim[1])/2; px+=e[0]*(lim[0]-lim[1])/2; py+=e[1]*(lim[0]-lim[1])/2; p['piv']=(float(px),float(py)); p['r']=float(max(8,r)); Y,X=np.mgrid[0:h,0:w]; hp=np.clip((X-px)*d[0]+(Y-py)*d[1]+.5,0,1).astype(np.float32); p['m']=p['m']*hp
    # body
    ov=[n for n,p in P.items() if p.get('over')]; bfig=a1.copy(); bimg=base
    for n in ov: bfig=bfig*(1-P[n]['m'])
    fp=[polym(sh,smoothpoly(q)) for q in sp.get('fill',[])]
    if fp:
        F=np.maximum.reduce(fp); bfig=np.maximum(bfig,F*np.maximum.reduce([a1*0]+[dil(P[n]['m'],6) for n in ov])); solid=(bfig>.5); known=solid&(np.maximum.reduce([a1*0]+[P[n]['m'] for n in ov])<.5); col=np.median(base[known&(cv2.dilate(F,np.ones((61,61)))>.3)],0); ctx=np.where(known[...,None],base,col); hole=((~known)&(cv2.dilate(F,np.ones((41,41)))>.3)).astype(np.float32); f=lama(np.clip(ctx,0,255).astype(np.uint8),cv2.dilate(hole,np.ones((9,9))),name+'f').astype(np.float32); k=cv2.GaussianBlur(np.clip(cv2.dilate((~known).astype(np.float32),np.ones((7,7))),0,1),(0,0),1.5)[...,None]*(cv2.GaussianBlur(bfig,(0,0),.7)>.02)[...,None]; bimg=base*(1-k)+f*k; b3=np.clip(bfig,0,1)[...,None]; bimg=bimg*b3+pagefill(c,a,5)*(1-b3)
        di=cv2.distanceTransform((bfig>.5).astype(np.uint8),cv2.DIST_L2,5); ovm=np.maximum.reduce([dil(P[n]['m'],4) for n in ov]); lw=sp.get('lw',10); rg=np.random.RandomState(8); wn=cv2.GaussianBlur(rg.normal(0,1,sh).astype(np.float32),(0,0),6); wn=wn/wn.std(); ring=(di>0)&(di<lw*(1+.22*wn))&(ovm>.5)&(~((a1>.5)&(cv2.erode(a1,np.ones((3,3)))>.5)&(ovm<.5))); ring=cv2.GaussianBlur(ring.astype(np.float32),(0,0),1.3); bimg=bimg*(1-ring[...,None]*.92)+np.array(INK,np.float32)*ring[...,None]*.92
    MB=dil(bfig,sp.get('rim',8)); un=np.maximum.reduce([a1*0]+[p['m'] for n,p in P.items() if not p.get('over')]); bm=MB*(1-un)
    for n,p in P.items():
        if p.get('par','body')=='body' and not p.get('over'): bm=np.maximum(bm,circ(sh,p['piv'],p['r'])*MB)
    hbase=base
    if sp.get('healover'): hm=np.maximum.reduce([dil(P[n]['m']*a1,5) for n in ov])*np.maximum.reduce([P[n]['m']*M for n in sp['healover']]); hbase=lama(np.clip(base,0,255).astype(np.uint8),hm,name+'o').astype(np.float32)
    bm=main(bm,7,sp['body']['piv']); b=sp['body']; rig.add('body',bimg,bm,b['piv'],z=b.get('z',2))
    for n,p in P.items():
        m=np.maximum(p['m']*M,circ(sh,p['piv'],p['r'])*M*(0 if p.get('nodisc') else 1))
        for q in [q for q in P.values() if q.get('par')==n]: m=np.maximum(m*(1-(q['m'] if not q.get('over') else 0)),circ(sh,q['piv'],q['r'])*M)
        m=main(m,4 if p.get('over') and not p.get('thin') else 0,p['piv'],p.get('keep',1))
        if p.get('key') is not None: m=m*p['key'](base)
        if sp.get('front') and n in('head','earL','earR'): rig.add(n,base,m,p['piv'],p.get('par','body'),z=p['z'],faces=sp['front'](bfr,a1,sh,n,(sp.get('pad') or (0,0))[:2])); continue
        rig.add(n,hbase if n in sp.get('healover',[]) else base,m,p['piv'],p.get('par','body'),z=p['z'],**({'rest':p['rest']} if p.get('rest') else {}))
    e=sp.get('eye')
    if e:
        cs=e['c']; W,Hh=e['w'],e['h']; hole=np.zeros(sh,np.float32)
        for x,y in cs: q=np.zeros(sh,np.float32); cv2.ellipse(q,((x,y),(W*2.9,Hh*3.6),e.get('ang',0)),1.,-1); hole=np.maximum(hole,q)
        ln=lama(np.clip(base,0,255).astype(np.uint8),hole*a1,name+'e').astype(np.float32); soft=cv2.GaussianBlur(hole,(0,0),3)*a1; sk=tuple(int(v) for v in np.median(ln[(hole>.5)&(a1>.5)],0)); fs={}
        for i,k in enumerate(('shock','blink','happy','angry','smug','sad','us')): rg,al=vector(w,h,lambda q:[eyeD(q,x,y,W,Hh,k,e.get('ang',0),e.get('d',1),INK,sk) for x,y in cs],1,i+3,.2); m=np.maximum(soft,al); fs[k]=(ln*(1-al[...,None])+rg*al[...,None],m)
        fs['asleep']=fs['blink']; fs.update({k:(base,soft*0) for k in sp.get('fronts',())}); rig.add('eye',base,soft*.0+(cv2.GaussianBlur(hole,(0,0),3)>.9)*a1*.02,cs[0],e.get('par','head'),z=e.get('z',P.get(e.get('par','head'),{'z':9})['z']+.2),faces=fs,fx=dict(shadow=0,rim=0))
    ys,xs=np.where(a1>.5); rig.save(sp.get('foot',(b['piv'][0],ys.max())),ys.max()-ys.min()); return rig
grey=lambda c:(lambda l:np.clip(np.stack([l*1.0,l*.97,l*.90],-1)*1.9+22,0,255))(c@np.array([.3,.59,.11],np.float32))
def tintmap(dark,mid,light,g=1.,l0=30):
    d,m,l=[np.array(v,np.float32) for v in(dark,mid,light)]
    def f(c):
        L=cv2.GaussianBlur(c@np.array([.3,.59,.11],np.float32),(0,0),.7); t=np.clip((L-l0)/78*g,0,1)[...,None]; return np.where(t<.4,d+(m-d)*t/.4,m+(l-m)*(t-.4)/.6)
    return f
RAB=dict(
 head=dict(poly=[(250,150),(330,115),(430,100),(470,180),(435,232),(424,285),(300,300),(265,285),(288,240),(268,195)],piv=(352,275),z=6),
 earL=dict(poly=[(90,95),(180,100),(292,138),(292,200),(230,185),(95,145)],piv=(278,168),r=24,par='head',z=5.8),
 earR=dict(poly=[(115,295),(190,208),(290,197),(310,228),(286,258),(190,285)],piv=(292,222),r=22,par='head',z=5.9),
 armR=dict(poly=[(318,332),(396,336),(414,338),(456,290),(486,262),(486,208),(560,205),(582,280),(548,325),(512,365),(516,430),(445,440),(405,448),(330,436),(306,385)],piv=(362,392),r=50,z=5,over=1),
 legR=dict(poly=[(345,640),(420,640),(415,760),(435,870),(478,896),(592,900),(592,1016),(470,1016),(425,925),(376,840),(335,800)],piv=(378,725),r=36,z=0),
 legL=dict(poly=[(262,690),(345,665),(347,770),(326,835),(318,955),(400,972),(405,1045),(330,1060),(250,1005),(246,940),(222,850),(246,770)],piv=(298,745),r=50,z=3),
 tail=dict(poly=[(200,650),(236,665),(238,735),(180,770),(165,700)],piv=(222,688),r=14,z=1))
RABS=dict(body=dict(piv=(320,720),z=2),parts=RAB,fill=[[(320,320),(405,328),(420,380),(421,434),(330,440),(300,400)]],edge=[[(412,300),(422,370),(424,440)]],eye=dict(c=[(345,158)],w=19,h=15,d=1),foot=(380,1030))
import copy
BSH=[(1196,428),(1150,466),(1106,514),(1064,568),(1022,622),(978,672)]   # the boar's mattock shaft, as it bends behind the paws
SPEC=dict(
 dog=dict(add=[[(905,440),(985,430),(1075,700),(1122,905),(1048,925),(1010,760),(955,560)]],body=dict(piv=(530,950),z=2),foot=(640,1640),
  parts=dict(head=dict(poly=[(430,90),(620,85),(800,130),(812,230),(796,310),(690,336),(652,392),(560,420),(440,400),(425,250)],piv=(548,385),z=6),
   armR=dict(poly=[(655,470),(700,410),(770,350),(800,330),(796,232),(862,228),(866,320),(960,320),(1035,325),(1030,385),(992,430),(1005,520),(1080,600),(1100,700),(1125,900),(1130,985),(1030,985),(1030,850),(1000,770),(935,745),(900,700),(800,705),(775,790),(690,850),(610,850),(552,800),(550,700),(505,650),(480,590),(500,520),(560,480)],piv=(570,585),r=70,z=5,over=1),
   legL=dict(poly=[(392,940),(500,930),(566,940),(580,1080),(568,1200),(556,1400),(552,1500),(640,1575),(640,1690),(560,1690),(425,1610),(422,1520),(462,1350),(446,1200),(405,1085)],piv=(478,1010),r=78,z=3),
   legR=dict(poly=[(560,870),(640,850),(645,1000),(650,1195),(760,1290),(880,1415),(960,1470),(940,1565),(870,1565),(780,1450),(640,1318),(556,1318),(545,1100)],piv=(592,960),r=46,z=0),
   tail=dict(poly=[(355,985),(410,985),(420,1080),(404,1180),(250,1305),(175,1400),(160,1550),(100,1550),(105,1400),(175,1285),(325,1195),(365,1080)],piv=(396,1030),r=20,z=.5)),
  fill=[[(560,440),(650,400),(668,470),(700,560),(700,650),(672,760),(640,850),(590,900),(540,800),(480,640)]],edge=[[(646,385),(662,460),(698,555),(702,650),(676,755),(640,850),(628,900)]],eye=dict(c=[(638,172)],w=24,h=13,ang=-14)),
 cat=dict(add=[[(975,158),(1012,262),(1106,406),(985,480),(858,592),(812,430),(702,320),(850,262)]],paint=lambda q:[stroke(q,l,5.5,INK,235,.5) for l in([(722,190),(780,160),(842,146)],[(728,204),(790,182),(856,176)],[(730,220),(795,208),(860,208)],[(728,236),(790,234),(852,242)])],body=dict(piv=(590,1050),z=2),foot=(750,1640),
  parts=dict(head=dict(poly=[(420,90),(730,95),(860,125),(860,240),(745,268),(735,345),(640,360),(655,400),(470,412),(396,355),(396,280),(440,250)],piv=(565,395),r=80,z=6),
   drum=dict(poly=[(690,470),(780,415),(700,325),(850,262),(975,145),(1015,258),(1120,406),(985,490),(858,605),(820,520),(740,590),(700,592)],piv=(722,528),r=36,z=4,over=1),
   armR=dict(poly=[(690,585),(790,580),(880,560),(902,490),(960,455),(1020,480),(1040,520),(1010,630),(950,632),(850,685),(780,725),(690,745),(665,690),(672,620)],piv=(712,650),r=52,z=5,over=1),
   legL=dict(poly=[(500,1050),(560,1020),(645,1040),(646,1250),(636,1350),(625,1465),(690,1530),(780,1600),(760,1670),(680,1685),(595,1600),(540,1565),(552,1400),(525,1230)],piv=(576,1095),r=66,z=3),
   legR=dict(poly=[(640,1010),(735,1000),(742,1150),(718,1285),(800,1380),(990,1380),(1010,1450),(960,1535),(890,1535),(800,1485),(645,1385),(640,1200)],piv=(676,1080),r=46,z=0),
   tail=dict(poly=[(390,1060),(500,1060),(505,1180),(478,1320),(385,1430),(250,1465),(140,1400),(95,1245),(140,1200),(195,1350),(290,1398),(385,1330),(402,1200)],piv=(450,1110),r=42,z=1)),
  fill=[[(650,500),(712,470),(722,560),(728,660),(690,770),(640,760),(630,600)]],edge=[[(690,400),(712,480),(724,560),(730,650),(700,730),(676,790)]],eye=dict(c=[(608,192),(592,300)],w=17,h=17,ang=-96)),
 wolf=dict(healover=['legR'],add=[[(935,420),(990,420),(988,1435),(932,1435)],[(1058+112*math.cos(t),288+108*math.sin(t)) for t in np.linspace(0,6.2,30)],[(935,440),(935,290),(985,240),(1000,440)]],body=dict(piv=(690,1040),z=2),foot=(800,1700),
  parts=dict(head=dict(poly=[(565,100),(860,100),(858,235),(940,260),(948,395),(850,425),(800,445),(735,520),(655,480),(612,420),(626,330),(596,250)],piv=(722,440),r=80,z=6),
   earL=dict(poly=[(612,262),(650,300),(640,345),(606,430),(590,575),(480,575),(470,515),(395,515),(395,410),(545,310)],piv=(618,300),r=18,z=5.5,par='head'),
   staff=dict(poly=[(885,455),(935,450),(935,290),(960,190),(1060,165),(1180,190),(1185,390),(1060,412),(996,400),(1000,460),(1030,500),(1000,560),(992,640),(994,1430),(926,1430),(925,600),(890,560)],piv=(950,520),r=50,thin=1,z=4,over=1),
   armR=dict(poly=[(1005,560),(1030,515),(1105,482),(1200,430),(1330,465),(1330,550),(1240,605),(1125,620),(1100,650),(960,690),(890,700),(876,640),(890,580),(945,592)],piv=(940,640),r=46,z=5,over=1),
   legL=dict(poly=[(600,1080),(690,1040),(760,1060),(752,1150),(700,1300),(690,1495),(790,1555),(870,1570),(850,1715),(740,1730),(620,1625),(555,1635),(608,1400),(576,1250),(618,1160)],piv=(684,1110),r=62,z=1),
   legR=dict(poly=[(745,1000),(835,930),(842,1200),(872,1395),(970,1425),(1080,1520),(1060,1620),(990,1655),(890,1570),(820,1500),(752,1330),(712,1230),(742,1100)],piv=(782,1070),r=48,z=0),
   tail=dict(poly=[(520,1130),(600,1110),(612,1200),(500,1290),(400,1325),(310,1245),(290,1140),(200,1135),(95,1115),(165,970),(320,955),(380,1080),(380,1180),(430,1232),(490,1200)],piv=(568,1160),r=30,z=.5)),
  fill=[[(820,560),(900,560),(1060,640),(1055,800),(960,850),(840,880),(800,760)]],edge=[],eye=dict(c=[(757,305)],w=22,h=13,ang=-12)),
 bull=dict(sub=[[(640,826),(735,820),(745,900),(650,945),(618,1000),(600,960),(612,880)]],body=dict(piv=(500,1020),z=2),foot=(690,1790),
  parts=dict(head=dict(poly=[(100,100),(390,95),(490,165),(548,230),(570,290),(552,350),(520,395),(470,430),(400,420),(370,480),(90,490)],piv=(440,415),r=80,z=6),
   horn=dict(poly=[(540,232),(700,272),(900,272),(1100,180),(1185,60),(1265,265),(1100,340),(900,395),(640,360),(552,335)],piv=(566,290),r=22,z=7,raw=1,par='head',over=0),
   armR=dict(poly=[(530,540),(585,570),(640,640),(672,500),(630,385),(690,345),(806,352),(845,440),(800,560),(760,755),(690,772),(640,750),(560,735),(478,690),(476,600)],piv=(560,645),r=78,z=5,over=1),
   legL=dict(poly=[(395,1040),(500,985),(606,1000),(606,1250),(622,1500),(650,1685),(810,1735),(800,1810),(690,1825),(560,1730),(556,1500),(514,1300),(395,1150)],piv=(502,1085),r=92,z=3),
   legR=dict(poly=[(600,980),(650,1000),(710,1150),(770,1380),(825,1490),(995,1525),(985,1630),(880,1645),(790,1590),(710,1440),(612,1345),(600,1150)],piv=(622,1100),r=30,z=0),
   tail=dict(poly=[(335,1060),(395,1085),(415,1250),(408,1400),(382,1530),(392,1720),(255,1720),(280,1550),(362,1420),(362,1250)],piv=(372,1100),r=24,z=.5)),
  fill=[[(480,480),(580,470),(620,560),(660,660),(655,760),(620,860),(560,860),(480,740)]],edge=[[(552,420),(590,520),(640,620),(664,700),(650,780),(618,870),(606,990)]],eye=dict(c=[(468,218),(466,306)],w=20,h=15,ang=-78)),
 cock=dict(body=dict(piv=(660,560),z=2),foot=(700,1040),
  parts=dict(head=dict(poly=[(560,50),(800,45),(870,115),(945,125),(945,225),(915,310),(850,310),(835,345),(690,335),(695,215),(570,225)],piv=(770,325),r=82,z=6),
   lamp=dict(poly=[(940,118),(985,130),(1015,220),(1040,350),(1100,480),(1130,650),(1080,710),(915,710),(870,600),(880,480),(960,430),(945,250)],piv=(945,190),r=20,z=5.9,raw=1,par='head'),
   tail=dict(poly=[(90,240),(440,235),(436,470),(392,492),(392,650),(180,620),(90,560)],piv=(400,560),r=82,z=1,raw=1),
   wing=dict(poly=[(395,500),(600,345),(760,300),(800,400),(780,460),(700,520),(560,540),(400,532)],piv=(735,395),r=62,z=4,over=1),
   legL=dict(poly=[(570,640),(690,640),(680,705),(640,765),(605,905),(720,1045),(650,1095),(560,975),(430,980),(430,850),(560,840),(606,710)],piv=(632,660),r=38,z=1),
   legR=dict(poly=[(725,610),(790,600),(812,740),(860,860),(1050,905),(1035,960),(940,1035),(850,960),(720,1000),(735,910),(815,885),(790,840),(690,880),(700,800),(785,785),(745,665)],piv=(760,632),r=30,z=0)),
  fill=[[(395,505),(560,400),(700,330),(800,320),(800,470),(700,540),(420,545)]],edge=[[(405,480),(520,430),(620,372),(710,318)]],eye=dict(c=[(772,165)],w=19,h=17)),
 elephant=dict(healover=['legR'],add=[[(662,168),(690,152),(735,148),(765,165),(766,196),(745,214),(778,700),(804,1376),(764,1376),(738,700),(700,216),(668,204)]],body=dict(piv=(420,1050),z=2),foot=(560,1670),
  parts=dict(head=dict(poly=[(228,335),(330,300),(395,262),(480,258),(560,335),(604,300),(604,350),(515,430),(525,585),(420,612),(232,590)],piv=(385,520),r=120,z=6),
   trunk=dict(poly=[(50,410),(60,240),(180,120),(360,110),(520,150),(580,270),(565,330),(520,345),(480,262),(395,262),(330,300),(232,332),(230,410)],piv=(505,330),r=46,z=5.8,raw=1,par='head'),
   staff=dict(poly=[(640,130),(790,130),(790,225),(765,240),(790,700),(812,1362),(752,1362),(726,700),(700,240),(640,225)],piv=(738,370),r=22,thin=1,z=4,par='armR',over=1),
   armR=dict(poly=[(420,640),(478,602),(536,536),(588,470),(634,410),(640,290),(715,275),(728,375),(780,335),(822,420),(800,510),(700,600),(620,680),(560,735),(450,785),(385,720)],piv=(470,672),r=78,z=5,over=1),
   legL=dict(poly=[(330,1080),(420,1040),(505,1070),(505,1250),(495,1480),(605,1550),(595,1695),(470,1705),(370,1610),(382,1400),(345,1230)],piv=(425,1130),r=76,z=3),
   legR=dict(poly=[(500,990),(565,980),(630,1180),(705,1330),(885,1385),(875,1525),(750,1535),(630,1430),(505,1240)],piv=(530,1090),r=30,z=0),
   tail=dict(poly=[(232,1085),(300,1130),(308,1290),(210,1400),(250,1500),(190,1595),(110,1500),(120,1390),(235,1280),(246,1190)],piv=(272,1130),r=24,z=.5)),
  fill=[[(400,560),(515,560),(548,640),(548,800),(400,800)]],edge=[[(505,520),(536,600),(548,680),(546,800)]],eye=dict(c=[(393,400)],w=17,h=26,ang=8)),
 centaur=dict(add=[[(778,552),(822,560),(792,640),(758,630)],[(498,462),(515,458),(664,622),(648,632)]],body=dict(piv=(620,760),z=2),foot=(640,1110),
  parts=dict(torso=dict(poly=[(85,355),(225,315),(225,205),(345,185),(290,85),(500,75),(670,105),(790,165),(965,125),(980,175),(850,255),(870,400),(860,560),(832,562),(775,540),(505,452),(440,465),(405,515),(402,650),(398,705),(368,788),(320,802),(278,785),(240,700),(236,620),(226,520),(85,495)],more=[[(494,456),(518,450),(754,684),(736,702)],[(772,535),(836,560),(778,708),(734,702)]],thin=1,key=lambda b:1-np.clip((np.mgrid[0:b.shape[0],0:b.shape[1]][0]>612)*(np.mgrid[0:b.shape[0],0:b.shape[1]][1]>420)*((b[...,2]-b[...,0]>-6)&(b.mean(-1)>70)),0,1),piv=(318,715),r=62,z=4,over=1),
   legF=dict(poly=[(140,835),(290,865),(460,888),(545,895),(565,925),(520,970),(340,995),(270,1010),(190,1000),(140,900)],piv=(505,925),r=38,z=1),
   legB=dict(poly=[(690,815),(880,800),(965,845),(1140,970),(1155,1090),(1000,1125),(935,1090),(1000,1040),(990,1012),(850,955),(740,905)],piv=(850,835),r=62,z=1),
   tail=dict(poly=[(870,640),(960,645),(1120,632),(1215,740),(1250,780),(1180,840),(1060,820),(940,740),(870,692)],piv=(880,665),r=26,z=.5)),
  fill=[[(630,634),(700,624),(790,622),(850,640),(800,730),(690,730)],[(240,600),(400,600),(402,705),(370,790),(320,804),(276,786),(238,700)]],edge=[[(636,628),(720,616),(830,628)]],eye=None),
 boar=dict(healover=['armR','armL'],add=[[(320,200),(440,120),(620,100),(850,117),(1012,186),(1000,215),(850,160),(620,135),(440,155)]],body=dict(piv=(620,480),z=2),foot=(560,775),
  parts=dict(head=dict(poly=[(1030,255),(1052,165),(1110,155),(1150,225),(1230,215),(1310,262),(1362,285),(1420,310),(1455,340),(1455,395),(1335,410),(1290,425),(1165,425),(1050,455),(1010,400)],piv=(1085,345),r=95,z=6),
   tool=dict(poly=[(1325,320),(1345,235),(1450,130),(1510,130),(1640,320),(1650,560),(1530,610),(1500,580),(1580,420),(1490,305),(1390,310),(1360,345),(1290,395),(1170,535),(1125,560),(1040,660),(940,755),(895,730),(956,662),(1002,610),(1044,554),(1086,498),(1134,446),(1182,405),(1240,368)],piv=(1330,360),thin=1,r=16,z=5.5,par='head',over=1),
   armR=dict(poly=[(735,470),(800,440),(862,480),(872,545),(1000,590),(1110,585),(1110,700),(1040,722),(890,668),(690,612),(685,550)],piv=(798,505),r=52,z=7),
   armL=dict(poly=[(850,520),(960,482),(1060,480),(1150,448),(1192,540),(1130,592),(1010,582),(880,590)],piv=(885,540),r=28,z=1),
   legL=dict(poly=[(290,500),(380,445),(480,440),(450,520),(405,580),(480,680),(640,712),(630,795),(470,805),(380,720),(285,590)],piv=(378,505),r=60,z=3),
   legR=dict(poly=[(195,480),(290,430),(300,540),(248,640),(240,672),(370,730),(360,785),(230,800),(120,705),(170,580)],piv=(258,500),r=38,z=0),
   tail=dict(poly=[(105,230),(200,230),(330,240),(325,312),(215,350),(200,420),(195,520),(130,440),(105,330)],piv=(306,285),r=28,z=1)),
  fill=[[(1080,400),(1160,400),(1150,480),(1060,500),(1000,490)]],edge=[],lw=9,
  paint=lambda q:(stroke(q,BSH,37,INK,245,.35),stroke(q,BSH,17,(192,64,44),255,.35),stroke(q,[(x+7,y+7) for x,y in BSH],3.5,(196,178,184),200,.35)),eye=dict(c=[(1200,312)],w=26,h=13,ang=-10)),
 sheep=dict(add=[[(735,458),(898,456),(908,520),(872,595),(740,585)],[(690,855),(795,880),(785,1015),(645,1005),(690,930)]],body=dict(piv=(330,900),z=2),foot=(450,1530),
  parts=dict(head=dict(poly=[(150,130),(330,95),(490,80),(565,180),(510,265),(445,318),(250,318),(235,272),(160,268)],piv=(342,315),r=82,z=6),
   armR=dict(poly=[(270,440),(350,400),(455,500),(500,600),(560,650),(700,690),(850,705),(875,880),(790,905),(690,850),(620,790),(470,725),(400,650),(320,600),(275,530)],piv=(358,508),r=78,z=5,over=1),
   bellR=dict(poly=[(690,838),(800,880),(810,1030),(635,1030),(680,930)],piv=(752,850),r=26,z=4.9,raw=1,par='armR'),
   armL=dict(poly=[(452,400),(500,300),(560,262),(705,360),(745,440),(910,445),(920,610),(735,610),(630,615),(630,530),(565,500),(590,420),(558,372),(505,600),(470,500)],piv=(480,432),r=30,z=0),
   legL=dict(poly=[(215,930),(300,890),(392,930),(400,1000),(385,1100),(366,1350),(465,1470),(450,1575),(330,1585),(255,1430),(262,1200),(230,1050)],piv=(312,970),r=76,z=3),
   legR=dict(poly=[(400,880),(462,855),(540,1000),(630,1150),(750,1310),(895,1380),(840,1475),(720,1440),(630,1310),(492,1205),(395,1050)],piv=(432,960),r=34,z=0),
   tail=dict(poly=[(150,860),(215,890),(232,1000),(178,1120),(160,1225),(90,1210),(100,1080),(145,960)],piv=(196,910),r=24,z=.5)),
  fill=[[(270,400),(440,395),(478,500),(484,640),(470,740),(300,740),(260,560)]],edge=[[(446,395),(482,490),(490,600),(480,700)]],eye=dict(c=[(385,185)],w=22,h=16,ang=-30)),
 rabbit=dict(src='rabbit',**copy.deepcopy(RABS)))
def _spear(q):   # a boar spear in the page's own ink, for the grey hare
    for w_,c_ in((17,INK),(9,(178,60,42))): stroke(q,[(560,20),(536,230),(512,440),(486,700),(462,985)],w_,c_,255,.95)
    fill(q,[(563,-118),(590,-40),(574,24),(552,24),(538,-36)],(150,152,150)); stroke(q,[(563,-122),(592,-40),(575,26),(551,26),(536,-38),(563,-122)],7,INK,245,.8); stroke(q,[(563,-104),(562,14)],4,INK,200)
    stroke(q,[(530,36),(561,44),(594,40)],11,INK,250,.8)
FR=('front','front_blink','front_shock','front_happy','front_angry')
def front(base,a,sh,n,off):
    """the rabbit turns its head and looks straight at us"""
    if n!='head': return {k:(base,a*0) for k in FR}
    h,w=sh; ox,oy=off; fur=base[int(oy+470):int(oy+640),int(ox+215):int(ox+300)]; f=np.concatenate([fur,fur[:,::-1]],1); f=np.concatenate([f,f[::-1]],0); med=np.median(fur.reshape(-1,3),0); f=np.tile(f,(h//f.shape[0]+1,w//f.shape[1]+1,1))[:h,:w]; f=med+(f-cv2.GaussianBlur(f,(0,0),25)); lt=np.clip(med*1.28+22,0,255); dk=np.clip(med*.62,0,255); cx=358; X=lambda x,y:(x+ox,y+oy)
    FACE=[(cx-24,112),(cx-58,132),(cx-80,170),(cx-84,206),(cx-66,244),(cx-30,276),(cx,284),(cx+30,276),(cx+66,244),(cx+84,206),(cx+80,170),(cx+58,132),(cx+24,112),(cx,108)]
    EL=[(cx-18,122),(cx-34,60),(cx-52,-10),(cx-84,-66),(cx-108,-78),(cx-116,-40),(cx-106,30),(cx-84,96),(cx-60,138)]; ER=[(2*cx-x+4,y+10) for x,y in EL]
    IL=[(cx-44,100),(cx-62,40),(cx-84,-26),(cx-98,-50),(cx-98,-10),(cx-84,50),(cx-62,106)]; IR=[(2*cx-x+4,y+10) for x,y in IL]; out={}
    for i,k in enumerate(FR):
        def paint(q):
            ps=[tuple(X(*v)) for v in FACE]
            for e_ in(EL,ER): fill(q,[X(*v) for v in e_],tuple(int(v) for v in med))
            fill(q,ps,tuple(int(v) for v in med))
        flat,al=vector(w,h,paint,1,3,.0); al=(al>.5).astype(np.float32); al=cv2.GaussianBlur(al,(0,0),1); rgb=f.copy()
        sh_=np.clip(1-cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5)/26,0,1)[...,None]; rgb=rgb*(1-.30*sh_)
        def ink(q):
            for e_ in(IL,IR): fill(q,[X(*v) for v in e_],tuple(int(v) for v in lt),190); stroke(q,[X(*v) for v in e_],4.5,INK,170)
            for e_ in(EL,ER): stroke(q,[X(*v) for v in e_],9,INK,245,.7)
            stroke(q,[X(*v) for v in FACE]+[X(*FACE[0])],9.5,INK,245,.85); stroke(q,[X(cx-22,114),X(cx,106),X(cx+22,114)],0.1,INK,0)
            fill(q,[X(cx-34,226),X(cx,206),X(cx+34,226),X(cx+30,262),X(cx,272),X(cx-30,262)],tuple(int(v) for v in lt),150)
            for sx in(-1,1):
                e0={'front':'us','front_blink':'blink','front_shock':'shock','front_happy':'happy','front_angry':'angry'}[k]; x,y=X(cx+sx*44,178); eyeD(q,x,y,19,16,e0,0,-sx if k=='front_angry' else 1,INK,tuple(int(v) for v in med))
                if k=='front': stroke(q,[(x-24,y-23),(x,y-28),(x+24,y-23)],5,INK,220)
                for j in range(3): stroke(q,[X(cx+sx*30,238+j*7),X(cx+sx*66,230+j*13),X(cx+sx*104,232+j*18)],3.4,INK,215,.3)
            fill(q,[X(cx-15,212),X(cx+15,212),X(cx,229)],(196,110,92)); stroke(q,[X(cx-16,211),X(cx,208),X(cx+16,211),X(cx,230),X(cx-16,211)],5,INK,240)
            if k=='front_shock': fill(q,[X(cx-10,246),X(cx,238),X(cx+10,246),X(cx,264)],(70,28,24)); stroke(q,[X(cx-10,246),X(cx,237),X(cx+10,246),X(cx,265),X(cx-10,246)],5,INK,240)
            else:
                stroke(q,[X(cx,228),X(cx,243)],4.5,INK,235); d_=8 if k=='front_happy' else -4 if k=='front_angry' else 1; stroke(q,[X(cx-26,248-d_),X(cx-11,250),X(cx,243),X(cx+11,250),X(cx+26,248-d_)],5.5,INK,240)
                fill(q,[X(cx-8,250),X(cx+8,250),X(cx+7,265),X(cx-7,265)],WHITE); stroke(q,[X(cx-8,250),X(cx-7,265),X(cx+7,265),X(cx+8,250)],3.6,INK,235); stroke(q,[X(cx,251),X(cx,264)],3,INK,220)
        ir,ia=vector(w,h,ink,1,11+i,.35); rgb=over(rgb,ir,ia); u_=np.maximum(al,(ia>.35)*ia); M_=dil((u_>.45).astype(np.float32),7); k_=al[...,None]; k_=np.maximum(k_,ia[...,None]); pg=PC+np.zeros_like(rgb); neck=circ(sh,X(352,275),58)*cv2.dilate(a,np.ones((3,3))); rgb=np.where(((neck>.5)&(u_<.4))[...,None],base,rgb*k_+pg*(1-k_)); out[k]=(rgb,np.maximum(M_,neck))
    return out
RABS.update(pad=(20,100,20,0),front=front,fronts=FR)
SPEC['rabbit']=dict(src='rabbit',**copy.deepcopy(RABS))
SPEC['neck']=dict(wb=1.,body=dict(piv=(300,540),z=2),foot=(295,915),parts=dict(
  neckB=dict(poly=[(80,352),(155,352),(156,405),(182,445),(120,490),(85,430)],piv=(140,432),z=3),
  neckA=dict(poly=[(80,362),(155,362),(152,300),(192,232),(262,182),(225,140),(178,180),(105,260),(80,320)],piv=(117,350),z=4,par='neckB'),
  head=dict(poly=[(60,75),(190,75),(240,55),(290,70),(360,68),(362,135),(305,152),(330,212),(270,216),(232,182),(205,176),(70,170)],piv=(228,172),r=20,z=6,par='neckA',raw=1),
  legL=dict(poly=[(170,530),(240,555),(295,590),(292,800),(312,880),(240,925),(160,930),(165,870),(228,805),(222,690),(188,600)],piv=(245,620),z=1),
  legR=dict(poly=[(288,590),(350,535),(392,610),(404,740),(422,880),(390,892),(300,912),(292,845),(346,808),(342,700)],piv=(352,625),z=1),
  tail=dict(poly=[(352,530),(420,556),(492,574),(545,665),(500,645),(430,630),(352,592)],piv=(372,568),z=1)),eye=dict(c=[(212,120)],w=15,h=12,d=-1))
SPEC['hood']=dict(wb=1.,body=dict(piv=(440,430),z=3),foot=(290,850),parts=dict(
  head=dict(poly=[(60,45),(590,45),(590,120),(515,145),(505,215),(565,222),(585,275),(530,310),(425,318),(395,222),(335,180),(250,150),(135,268),(60,268)],piv=(468,300),z=5),
  horn=dict(poly=[(60,45),(330,45),(345,185),(250,150),(135,268),(60,268)],piv=(320,122),z=4.8,par='head'),
  legL=dict(poly=[(285,345),(395,335),(418,420),(375,485),(300,530),(255,570),(242,750),(290,870),(195,868),(150,770),(185,700),(182,508),(240,485)],piv=(345,410),z=4),
  legR=dict(poly=[(365,480),(445,460),(410,505),(358,560),(348,690),(418,755),(418,838),(335,838),(270,770),(282,560),(286,528),(310,500)],piv=(372,498),z=1)),eye=dict(c=[(428,142),(462,146)],w=11,h=9,d=-1))
SPEC['knight']=dict(wb=1.,add=[],body=dict(piv=(1110,450),z=2),foot=(1080,690),parts=dict(
  lance=dict(poly=[(50,150),(300,130),(400,150),(500,205),(800,240),(890,240),(892,340),(800,322),(500,290),(320,325),(50,220)],piv=(872,290),r=34,z=2.5,raw=1),
  shield=dict(poly=[(864,238),(1010,248),(1085,240),(1074,330),(1042,402),(978,472),(925,445),(882,350)],piv=(1000,300),r=30,z=6,over=1),
  head=dict(poly=[(850,45),(1130,45),(1130,170),(1068,170),(1062,248),(1000,262),(940,245),(912,168),(850,165)],piv=(1015,240),r=44,z=7,raw=1),
  legL=dict(poly=[(960,455),(1068,455),(1066,590),(1005,655),(1005,705),(840,715),(945,600),(968,540)],piv=(1020,505),z=1),
  legR=dict(poly=[(1092,465),(1208,485),(1220,540),(1315,565),(1310,680),(1255,680),(1225,612),(1180,575),(1090,552)],piv=(1145,515),z=1)),
  fill=[[(1000,245),(1090,240),(1090,470),(980,470),(985,360)]],eye=dict(c=[(950,190),(980,192)],w=10,h=8,d=-1))
SPEC['snailman']=dict(wb=.6,up=3,rim=7,lw=7,body=dict(piv=(300,180),z=2),foot=(230,300),parts=dict(
  head=dict(poly=[(30,108),(60,96),(88,92),(98,72),(100,42),(150,36),(204,70),(202,108),(172,130),(132,150),(110,160),(88,156),(40,156)],piv=(168,116),r=24,z=5,raw=1),
  armL=dict(poly=[(108,160),(182,172),(196,206),(172,216),(112,252),(97,284),(80,288),(26,248),(48,208),(105,232),(138,206),(108,192)],piv=(176,192),r=13,z=1,raw=1),
  armR=dict(poly=[(222,172),(272,168),(280,200),(207,266),(209,288),(185,310),(140,310),(110,276),(128,238),(192,244),(222,214)],piv=(248,186),r=20,z=4,raw=1)))
SPEC['rabbit_spear']=dict(copy.deepcopy(RABS),src='rabbit',re=tintmap((38,32,28),(172,164,148),(244,238,222),1.15,41))
SPEC['rabbit_horn']=dict(copy.deepcopy(RABS),src='rabbit',re=tintmap((44,28,16),(198,138,70),(248,220,166),1.15,41))
SPEC['pigparts']=dict(copy.deepcopy(SPEC['boar']),src='boar',healover=['head','armR','armL'],re=tintmap((34,20,18),(214,150,132),(246,206,182),1.75,33)); SPEC['pigparts'].pop('paint'); SPEC['pigparts']['add']=[]
SPEC['boar_new']=dict(copy.deepcopy({k:v for k,v in SPEC['boar'].items() if k!='paint'}),paint=SPEC['boar']['paint'],src='boar')
if __name__=='__main__':
    for n in (sys.argv[1:] or SPEC): build(n,copy.deepcopy(SPEC[n]))
