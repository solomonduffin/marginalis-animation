"""s17, the last round: his REAL forearms (docs/cast/FOOL.md, 01:24) in this scene's two seated rigs, sit_* and emb_*.
Colour = the shared parts of assets/cut/fool/motley, untouched: armL armR (brass pins), foreL handL foreR handR (closed), foreLo foreRo (open hands).
Line = exactly the same shapes, drawn with this scene's own thin pen (the shared outline is blotchy beside his face here). Arrival = same shapes.
One new piece, foreRh: the sleeve of the open right hand as long as it is there, its gold cuff, and no hand: the arm that goes round the stick; the closed hand (handRh) is the shared one.
Rigs: the drawn arms aL_* aR_* are gone. python scenes/s17/build_arms.py"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math,shutil
import build_hug as H
from build_hug import *
F='assets/cut/fool/'; O='assets/cut/s17/'; R3=json.load(open(F+'motley/rig.json'))['parts']; PAD=14; NEAR=.94          # the fist sits a little closer: no paper shows between it and the cuff
rd=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def pad(a,n=PAD): return np.pad(a,((n,n),(n,n),(0,0)))
def clean(a):          # colour under the soft edge
    return a
def lineof(al,strokes,seed,w=7.,soft=None):
    """the same shape in bare ink: contour, the strokes, and (hands) the finger lines of the scan"""
    h,wd=al.shape; m=(al>.5).astype(np.uint8); di=cv2.distanceTransform(m,cv2.DIST_L2,5); g=.75+.25*nz(h,wd,40,seed); q=np.clip((w*.5*g.clip(.5,1.4)-np.abs(di-6.5))/1.6+.5,0,1)*.92
    d=Pen((0,0,wd,h)); d.seed=seed; [d.line(p,ww,aa,.3,seed=i) for i,(p,ww,aa) in enumerate(strokes)]; q=np.maximum(q,d.ink)
    if soft is not None: q=np.maximum(q,soft)
    q=np.clip(q*(.40+.60*pend(h,wd,seed+3)),0,1); return paper(q,wd,h)
def cuffpen(T,hw,v0,v1):
    n=5; z=[]
    for i in range(n): a,b=-hw+2*hw*i/n,-hw+2*hw*(i+1)/n; z+=[([T(a+2,v0+3),T((a+b)/2,v1-4)],4,.8),([T((a+b)/2,v1-4),T(b-2,v0+3)],4,.8)]
    return [([T(-hw,v0),T(0,v0+1),T(hw,v0)],6,.95),([T(-hw,v1),T(0,v1+1),T(hw,v1)],6,.95)]+z
def sleevepen(T,L,w0,w1,s=1):
    """folds of a sleeve from the elbow (0,0) down to the cuff at L; s = side of the elbow's inner bend"""
    w=lambda v:w0+(w1-w0)*max(0,v)/L; k=L/290.
    z=[([T(-s*w(34)*.92,40),T(0,50),T(s*w(20)*.86,22)],6,.85),([T(-s*w(60)*.86,62),T(-s*w(66)*.2,72),T(s*10,64)],4.5,.6),([T(s*18,-34),T(s*36,-16),T(s*30,6),T(s*14,10)],5.5,.8),([T(-s*8,86*k+20),T(0,150*k+10),T(s*5,L*.90)],4.5,.6),([T(s*w(L*.5)*.62,L*.44),T(s*w(L*.7)*.52,L*.72)],4,.5)]
    for i in range(int(L/15)): v=20+i*15; z.append(([T(-s*(w(v)-4),v),T(-s*(w(v)-21),v+5)],3.4,.55)) if v<L-8 else None
    return z
def handsoft(col,al,v0): q=softink(col[...,:3],al,1,9,9,46); q[:v0]=0; return q*.95
def arrival(al,p0,t0,p1,t1):
    h,w=al.shape; Y,X=np.mgrid[0:h,0:w]; d=np.array(p1,float)-p0; u=(((X-p0[0])*d[0]+(Y-p0[1])*d[1])/(d@d)).clip(0,1); v=((t0+(t1-t0)*u+.012*nz(h,w,30,9)).clip(0,1)*255)[...,None]; return np.repeat(v,3,2)
P={}          # name -> col, line, arr, pivot
def put(n,col,line,arr,pv): al=col[...,3]; P[n]=dict(col=col,line=np.dstack([line,al]),arr=np.dstack([arr,al]),pivot=[float(pv[0]),float(pv[1])],wh=col.shape[:2])
def upright(pv): return lambda x,y:(pv[0]+x,pv[1]+y)
def turnedT(pv,dirv):
    a=math.atan2(dirv[0],dirv[1]); c,s=math.cos(a),math.sin(a); return lambda x,y:(pv[0]+x*c+y*s,pv[1]-x*s+y*c)
def hw(al,pv,v): r=np.where(al[int(pv[1]+v)]>.5)[0]; return (r[-1]-r[0])/2
def heavier(a,to):
    """the turned view is drawn with a broader pen: the sleeves take it over, down to row `to`; the fingers keep the thin one"""
    pa,ik=float(np.mean(PAPER)),float(np.mean(INK)); q=((pa-a[...,:3].mean(-1)-6)/(pa-ik)).clip(0,1); q2=(G(cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4))),.6)*1.22).clip(0,.95); u=(np.maximum(q2-q,0)/np.maximum(1-q,.05)).clip(0,1)*np.clip((to-np.arange(a.shape[0]))/6.,0,1)[:,None]; u=u[...,None]; return np.dstack([a[...,:3]*(1-u)+np.array(INK,np.float32)*u,a[...,3]])
def build():
    for n,s in(('foreLo',1),('foreRo',-1)):
        a=pad(rd(F+'motley/'+R3[n]['img'])); pv=[R3[n]['pivot'][0]+PAD,R3[n]['pivot'][1]+PAD]; al=a[...,3]/255; xs=np.where(al[int(pv[1])]>.5)[0]; mx=(xs[0]+xs[-1])/2; T=upright((mx,pv[1])); w0,w1=hw(al,pv,0),hw(al,pv,280); v0=int(pv[1]+322)
        st=sleevepen(T,290,w0,w1,s)+cuffpen(T,hw(al,pv,305),291,320); put(n,a,lineof(al,st,41 if s>0 else 47,soft=handsoft(a,al,v0)),arrival(al,(mx,pv[1]),.19,(mx,pv[1]+470),.0),pv)
        if n=='foreRo':          # the arm that goes round the stick: the same sleeve and cuff, no hand
            b=a.copy(); Y=np.arange(b.shape[0])[:,None]; b[...,3]*=np.clip((pv[1]+322-Y)/2.,0,1); d=Pen((0,0,b.shape[1],b.shape[0])); d.seed=93; bl=b[...,3]/255
            for p,ww,aa in sleevepen(T,290,w0,w1,1)[:3]+[([T(w0*.86,-14),T(w0*.30,2),T(-w0*.10,30)],6,.85),([T(w0*.92,16),T(w0*.42,30),T(w0*.05,62)],5,.7)]: d.line(p,ww*1.05,aa,.25)          # the cloth is pressed together where the elbow bends
            k=(np.clip(d.ink*pend(b.shape[0],b.shape[1],95),0,1)*(bl>.5))[...,None]*.80; X=np.mgrid[0:b.shape[0],0:b.shape[1]][1]; sh=(np.clip((X-mx)/w0*-1+.10,0,1)**1.6*.30)[...,None]*np.array([.75,1.,1.1])          # its lower side lies in shade
            Yv=np.arange(b.shape[0])[:,None,None]<pv[1]+291; c=b[...,:3]*(1-sh*Yv); c=c*(1-k)+INKC*.85*k; b[...,:3]=c; put('foreRh',b,lineof(bl,sleevepen(T,290,w0,w1,-1)+cuffpen(T,hw(al,pv,305),291,320),93),arrival(bl,(mx,pv[1]),.19,(mx,pv[1]+330),.02),pv)
    for n,dirv,s in(('foreL',(123.,376.),1),('foreR',(107.,103.),-1)):
        a=pad(rd(F+'motley/'+R3[n]['img'])); pv=[v+PAD for v in R3[n]['pivot']]; al=a[...,3]/255; T=turnedT(pv,dirv); w0=60.; put(n,a,lineof(al,sleevepen(T,132,62,50,s)+cuffpen(T,46,133,160),51 if s>0 else 57),arrival(al,pv,.19,T(0,200),.03),pv)
    for n,ar in(('handL',.012),('handR',.012)):
        a=pad(rd(F+'motley/'+R3[n]['img'])); pv=[v+PAD for v in R3[n]['pivot']]; al=a[...,3]/255; put(n,a,lineof(al,[],61,w=1.,soft=softink(a[...,:3],al,1,10,10,52)*.95),arrival(al,(0,0),ar,(10,10),ar),pv)
    for n,tip in(('armL',(104,436)),('armR',(189,373))):
        a=pad(rd(F+'motley/'+R3[n]['img'])); pv=[v+PAD for v in R3[n]['pivot']]; al=a[...,3]/255; e=[tip[0]+PAD,tip[1]+PAD]; T=lambda x,y:(x+PAD,y+PAD); pin=[(pv[0]+23*np.cos(t),pv[1]+23*np.sin(t)) for t in np.linspace(0,6.6,14)]
        st=[(pin,5,.9),([(pv[0]-3,pv[1]-9),(pv[0]+4,pv[1]),(pv[0]-2,pv[1]+9)],4.5,.9)]+([([T(236,140),T(196,236),T(172,300)],5,.7),([T(214,214),T(168,300),T(150,372)],4.5,.6),([T(70,330),T(56,400),T(66,470)],4.5,.6),([T(120,372),T(104,430),T(112,488)],4.5,.6)] if n=='armL' else [([T(126,64),T(150,116),T(196,216),T(240,318)],6,.8),([T(102,184),T(104,164),T(124,162),T(164,216),T(226,284)],6.5,.9),([T(172,252),T(146,262),T(130,322),T(116,412)],6.5,.9),([T(80,268),T(64,314),T(80,302)],5,.7),([T(30,102),T(32,162),T(40,214)],5,.7)])
        put(n,a,lineof(al,st,71 if n=='armL' else 77),arrival(al,pv,.38,e,.19),pv)
    fit=lambda n:dict(img=n+'.png',pivot=P[n]['pivot'],scale=1.)
    for v,names in(('sit',('armL','foreL','handL','armR','foreR','handR')),('emb',('armL','foreL','handL','foreLo','armR','foreR','handR','foreRo','foreRh','handRh'))):
        for k in('line','col','arr'):
            d=f'{O}{v}_{k}/'; r=json.load(open(d+'rig.json')); Q=r['parts']; [Q.pop(n) for n in list(Q) if n[:3] in('aL_','aR_') or n in('handL','foreLo','foreRo','foreRh','handRh')]
            for n in names:
                src='handR' if n=='handRh' else n; Image.fromarray(P[src][k].clip(0,255).astype(np.uint8)).save(d+n+'.png'); q=dict(Q.get(n,{})); q.update(fit(src)); q['img']=n+'.png'; Q[n]=q
            e=lambda p,x,y:[P[p]['pivot'][0]-R3[p]['pivot'][0]+x,P[p]['pivot'][1]-R3[p]['pivot'][1]+y]; h=lambda n:(lambda pv,a:[pv[0]+(a[0]-pv[0])*NEAR,pv[1]+(a[1]-pv[1])*NEAR])(P[n]['pivot'],e(n,*R3['hand'+n[-1]]['at']))
            Q['foreL'].update(parent='armL',at=e('armL',104,436),z=9.6); Q['handL'].update(parent='foreL',at=h('foreL'),z=9.65,scale=.9,rest=62); Q['foreR'].update(parent='armR',at=e('armR',189,373),z=9.2); Q['handR'].update(parent='foreR',at=h('foreR'),z=9.4,scale=.9)
            if v=='emb': Q['foreLo'].update(parent='armL',at=e('armL',104,436),z=9.6); Q['foreRo'].update(parent='armR',at=e('armR',189,373),z=9.2); Q['foreRh'].update(parent='armR',at=e('armR',189,373),z=9.2); Q['handRh'].update(parent='foreRh',at=[P['foreRh']['pivot'][0],P['foreRh']['pivot'][1]+384.],z=9.4,scale=.9)
            if v=='sit': shutil.copy(f'{O}emb_{k}/flank.png',d+'flank.png'); Q['flank']=json.load(open(f'{O}emb_{k}/rig.json'))['parts']['flank']          # the side of the jacket behind the arm: no torn edge when he lifts it
            json.dump(r,open(d+'rig.json','w'))
        print(v,'ok')
    d=O+'turn_line/'; r=json.load(open(d+'rig.json')); Q=r['parts']; [Q.pop(n) for n in list(Q) if n[:3] in('arm','for','han')]          # the turned view: the same arms, near = armL, far = armR
    for n,par,at,z in(('armL','torso',[251.,145.],9),('foreLo','armL',e('armL',104,436),9.1),('foreL','armL',e('armL',104,436),9.1),('handL','foreL',h('foreL'),9.2),('armR','torso',[66.,165.],5.4),('foreRo','armR',e('armR',189,373),5.5)):
        Image.fromarray(heavier(P[n]['line'],P[n]['pivot'][1]+322 if n[-1]=='o' else 0 if n=='handL' else 9999).clip(0,255).astype(np.uint8)).save(d+n+'.png'); Q[n]=dict(fit(n),parent=par,at=at,z=z)
    Q['handL'].update(scale=.9,rest=62); json.dump(r,open(d+'rig.json','w')); print('turn ok')
if __name__=='__main__': build()
