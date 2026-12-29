"""The king's red arm at the mirror (21.375 to 25.4), last order of 29 December: shoulder, elbow, white fur cuff, in one drawing for every pose of the hand.
The cloth is his own robe, laid along the bent arm with the brush of the throne (scenes/s07/bake_r2.py: samp, brush, inkline, ermine_tex are used from there; arm() is written again here for any elbow).
Writes assets/cut/s08/karm/a_NN.png and karm.json. All pictures have the same size and lie on the same place of the screen (CX, CY, KA in scene.py, king_arm). Run again after any change of king_arm's points or of compass().
.venv/Scripts/python.exe scenes/s08/bake_kingarm.py [NN ...]"""
import sys,os,json,math; R_=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R_); sys.path[:0]=[R_,'scenes/s07']
import bake_r2 as b; from bake_r2 import *
import importlib.util as iu; sp=iu.spec_from_file_location('sc8','scenes/s08/scene.py'); m8=iu.module_from_spec(sp); sp.loader.exec_module(m8)
O='assets/cut/s08/karm/'; os.makedirs(O,exist_ok=True); K=m8.KA; X0,Y0=m8.CX,m8.CY; W,H=int(900/K),int(710/K)
def paint(S,E,C,name,seed=3):
    """S top of the shoulder, E elbow, C end of the cuff, in stage units"""
    S,E,C0=[(np.array(v,float)-[X0,Y0])/K for v in(S,E,C)]; U=(E-S)/np.hypot(*(E-S)); D=(C0-E)/np.hypot(*(C0-E)); LU,LF=np.hypot(*(E-S)),np.hypot(*(C0-E)); rad=min(100.,LF*.5,LU*.6)
    a=E-U*rad; e=E+D*rad; P=np.array([S+(a-S)*u for u in np.linspace(0,1,300,endpoint=False)]+[(1-u)**2*a+2*u*(1-u)*E+u*u*e for u in np.linspace(0,1,260,endpoint=False)]+[e+(C0-e)*u for u in np.linspace(0,1,300)])
    sl=np.concatenate([[0],np.cumsum(np.hypot(*(P[1:]-P[:-1]).T))]); L=sl[-1]; st=.2; s=np.linspace(0,L,int(L/st)); px=np.interp(s,sl,P[:,0]); py=np.interp(s,sl,P[:,1]); tx=blur(np.gradient(px)[None].astype(np.float32),58)[0]; ty=blur(np.gradient(py)[None].astype(np.float32),58)[0]; tl=np.hypot(tx,ty); nx,ny=-ty/tl,tx/tl
    se=(sl[300]+sl[560])/2; cu=112.; sc=L-cu; cr=U[0]*D[1]-U[1]*D[0]; bend=min(1.,abs(math.degrees(math.asin(min(1,abs(cr)))) if U@D>0 else 120)/100.); inn=1. if cr>0 else -1.
    hw=np.interp(s,[0,20,60,110,max(130,se-70),se,se+90,sc,L],[40,76,98,106,104,126,106,96,108]); hw=blur(hw[None].astype(np.float32),27)[0]*(1+.03*np.sin((L-s)/47.+seed)+.02*np.sin((L-s)/19.+seed*2))
    u=np.linspace(-1,1,620); X=px[:,None]+nx[:,None]*u[None]*hw[:,None]; Y=py[:,None]+ny[:,None]*u[None]*hw[:,None]; mS=np.full((H,W),-1,np.float32); mU=np.zeros((H,W),np.float32); xi=np.round(X).astype(int); yi=np.round(Y).astype(int); ok=(xi>=0)&(xi<W)&(yi>=0)&(yi<H)
    SS=np.broadcast_to(s[:,None],X.shape); UU=np.broadcast_to(u[None],X.shape); mS[yi[ok],xi[ok]]=SS[ok]; mU[yi[ok],xi[ok]]=UU[ok]; hole=(mS<0).astype(np.uint8); cl=cv2.morphologyEx(1-hole,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); mD=cv2.dilate(mS,np.ones((3,3),np.uint8)); mS=np.where((mS<0)&(cl>0),mD,mS); mS=cv2.medianBlur(mS,3); mU=cv2.medianBlur(mU,3); al=blur((mS>=0).astype(np.float32),.9)
    c=samp(262+(mU*.5+.5)*245+9*np.sin(mS/70.+seed),430+mS*1.03+seed*13)
    path=lambda q,v:np.stack([np.interp(q,s,px)+np.interp(q,s,nx)*v*np.interp(q,s,hw),np.interp(q,s,py)+np.interp(q,s,ny)*v*np.interp(q,s,hw)],1)
    lam=(np.interp(mS,s,nx)*-.62+np.interp(mS,s,ny)*-.78)*mU; nz=(fbm(H,W,26,seed,3,1.6)-.5); sh=ss(.36,.52,-lam+nz*.55); sh2=ss(.70,.82,-lam+nz*.4); li=ss(.40,.58,lam+nz*.9)*(1-ss(.86,.98,np.abs(mU)))
    c=c*(1-sh[...,None]*np.array([.38,.52,.42],np.float32)); c=c*(1-sh2[...,None]*np.array([.34,.4,.3],np.float32)); c=c*(1-li[...,None]*.42)+HI*(.78+.44*fbm(H,W,7,seed+8,2)[...,None])*li[...,None]*.42
    dk=np.zeros((H,W),np.float32); lt=np.zeros((H,W),np.float32); pn=np.zeros((H,W),np.float32); R=np.random.RandomState(seed*7+3)
    def crease(s0,s1,u0,u1,w,line=True,light=True,bow=0.):
        t=np.linspace(0,1,26); q=path(s0+(s1-s0)*t**1.25+bow*np.sin(t*np.pi),u0+(u1-u0)*t); wd=w*np.interp(t,[0,.12,.45,1],[.75,1.,.62,.02]); brush(dk,q,wd)
        if light: brush(lt,q+np.array([w*.55,w*.62])*-1.,wd*.8)
        if line: brush(pn,q[:20]+np.array([w*.1,w*.34]),np.maximum(.3,wd[:20]*.17+.6))
    if bend>.12:                                                             # the elbow: the cloth bunches on the inside and pulls over the outside
        for k,(ds,e_,w) in enumerate(((-84,.02,17),(-26,.30,24),(30,.16,24),(92,-.08,17))): crease(se+ds*.6,se+ds*1.5,inn*.74,inn*e_*.8,w*(.5+.5*bend),line=k in(1,2),bow=-14*math.copysign(1,ds))
        crease(se+10,se+150,-inn*.60,-inn*.95,13*bend,line=False); crease(se-20,se-130,-inn*.62,-inn*.95,12*bend,line=False)
    for a0,a1,u0,u1,w in((40,min(230,se-60),.85,.1,22),(60,min(180,se-70),-.55,-.15,14)): crease(a0,a1,-u0,-u1,w,bow=8)          # from the shoulder
    for k in range(3): u0=(-.55,.05,.6)[k]+R.uniform(-.08,.08); crease(sc+4,sc-R.uniform(110,170),u0,u0*.7+R.uniform(-.12,.12),17,bow=5)                       # gathered into the cuff
    e_=blur(dk,1.6); e_=ss(.25,.7,e_+nz*.35); l_=ss(.3,.7,blur(lt,2.)+nz*.4)[...,None]*.55; c=c*(1-l_)+HI*l_; over(c,DK,e_*.66); hat=np.zeros((H,W),np.float32)
    for q_ in np.arange(40,sc-14,8.5): ds=1. if np.interp(q_,s,nx)*-.62+np.interp(q_,s,ny)*-.78<0 else -1.; u0=.97*ds; ln=R.uniform(.20,.46); t=np.linspace(0,1,9); brush(hat,path(q_+R.uniform(-2,2)+7*t,u0-ds*ln*t),1.9*(1-t*.75))
    over(c,INK,hat*.42); over(c,INK,blur(pn,.6)*.62)
    CW,CH_=290,150; et=ermine_tex(CW,CH_,False); lw=sc+4*np.sin(mU*5+seed)-9*(1-mU*mU); m=ss(-1.,1.,mS-lw); er=cv2.remap(et,((mU*.5+.5)*(CW-2)).astype(np.float32),np.clip((mS-lw)/cu*(CH_-3)+1,0,CH_-1).astype(np.float32),cv2.INTER_LINEAR); er=er*(1-ss(.2,.75,-lam+nz*.5)[...,None]*np.array([.24,.28,.30],np.float32)); c=c*(1-m[...,None])+er*m[...,None]
    over(c,INK,(1-ss(1.2,2.9,np.abs(mS-lw+3)))*(.5+.5*ss(.3,.5,fbm(H,W,30,seed+2,2)))*(al>.5)); over(c,INK,(1-ss(0,20,mS-lw))*(mS>lw)*.22)
    jump=(cv2.dilate(mS,np.ones((3,3),np.uint8))-cv2.erode(np.where(mS<0,1e6,mS),np.ones((3,3),np.uint8))>60)&(cv2.erode((mS>=0).astype(np.uint8),np.ones((5,5),np.uint8))>0); jl=blur(jump.astype(np.float32),1.1); over(c,INK,np.clip(jl*1.5,0,1)*.9); low=blur(jump.astype(np.float32),9)*(mS<se); over(c,DK*.7,np.clip(low*5,0,1)*.6)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); A_,B_=(np.array([530.,685.])+[18-960,-4-540]-[X0,Y0])/K,(np.array([645.,790.])+[18-960,-4-540]-[X0,Y0])/K; n_=np.array([B_[1]-A_[1],A_[0]-B_[0]]); n_/=np.hypot(*n_); sd=(xx-A_[0])*n_[0]+(yy-A_[1])*n_[1]; off=ss(-14,0,sd)      # off: beyond the edge of the robe (its shoulder line on the screen)
    top=np.maximum(ss(8,80,mS+nz*50),off); over(c,INK,inkline(al,seed)*top); al=al*np.where((mS>=0)&(mS<120),np.maximum(ss(4,60,mS+nz*30),off),1)      # over the robe the shoulder grows out of the cloth: no line, no edge; beyond it the edge is sharp
    wr(O+name+'.png',c,al)
done={}; J={}
for i in range(round(m8.SET*8),round((m8.MAD+.375)*8)):
    g=m8.king_arm(i/8); k=tuple(int(round(v)) for q in g for v in q)
    if k not in done: done[k]=f'a_{len(done):02d}'; print(done[k],i/8,k,flush=True); (not sys.argv[1:] or done[k][2:] in sys.argv[1:]) and paint(*g,done[k])
    J[i]=done[k]
json.dump(J,open(O+'karm.json','w')); print(len(done),'arms')
