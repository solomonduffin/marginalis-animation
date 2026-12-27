import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'scenes/s02','scenes/t_villagers']
from kit import *; from kit.puppet import mat
import numpy as np, skia, math, valley
import acting as A_
from moves import *; from crowd import Crowd,TOWN as FOLK
from kit.hands import fists; from kit.acting import beats
import importlib.util as _iu; _sp=_iu.spec_from_file_location('s08_nose',os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'s08','nose.py')); _m=_iu.module_from_spec(_sp); _sp.loader.exec_module(_m); soft_nose=_m.soft_nose      # the softer nose of the possessed king (scenes/s08/NOTES.md); by its path, s08 has files with the same names as this folder
from kit.motion import step   # moves.py must not shadow it
DUR=25.; HOLDS=((13.1,.5),(13.85,.5),(17.25,.75),(20.25,.75)); B=.625; C='assets/cut/s06/'; K2='assets/cut/s02/'; P2='assets/plates/s02/'; P6='assets/plates/s06/'; K='assets/cut/cast/'
YH,H0,TS,TD=-150.,690.,236.,.262; VZ=700
sin=math.sin
def gp(X,k): Z=1+k*TD; return X/Z,YH+H0/Z,1/Z            # a place on the valley floor: stage x, y and size there
# ---- the clock, film seconds (round 2 of repairs: 32 -> 22.5 s). Three gestures, each the same: (raise, strike, the land obeys), and then it lies there
UP0,LEAP0,PAN=.25,1.,(1.25,2.)                # the painted cloth goes up; he jumps down to us; we look over the crooked country
G1,G2,G3=(1.875,2.25,2.375),(3.75,4.125,4.375),(5.75,6.125,6.375)
LIFT,HOR,TOWNS,CASTLE=6.625,6.875,6.875,7.25  # the third stroke runs on: he lifts the Compass from the houses to the horizon, and the towns stand up under it
CB,SQ,POP=7.75,8.125,9.125                    # he takes the crooked house between the legs of the Compass; squeezes; it falls over
FLAT=POP+.25                                  # and lies flat
CC,HATCH,HAT1=9.875,10.375,11.125             # closer: the hatch, the hat
CD,HATS,WALL=11.875,12.625,13.375             # the people: all hats at once, one smile; the wall of portraits
CE,OWN,EYES,SEEN,STROKE,TEAR=14.,14.375,15.,15.25,16.,16.5 # the painter: glad of her poppy; every portrait turns angry; she sees it; she paints it out
CF,COME,GRAB,PULL,SNAP=17.375,17.625,18.125,18.375,19. # the last flower
PETAL,SAD,BLANK,GOLD,OPEN,FREE,LIES=19.25,19.5,20.5,20.875,21.125,21.375,21.625 ; LINE,NIGHT=LIES+.295,LIES+.435
VP=dict(sky2='sky',far3='far',castle='castle',patmos='patmos')
class Folk(Crowd):
    """the same crowd; the pale cut edge of every single limb is inked brown, so that no white seams run through the clothes"""
    def rig(self,n):
        P=Crowd.rig(self,n)
        if n in('vil_orange','vil_green'): P.parts['head']['faces']['order']=f'../../s06/{n}_smile.png'      # the painted smile (bake_r2.py)
        return P
    def _part(self,n,f,H):
        new=(n,f,H) not in self.px; a,s=Crowd._part(self,n,f,H)
        if new:
            import cv2; al=a[...,3:]/255; d=cv2.distanceTransform((np.pad(al[...,0],1)>.5).astype(np.uint8),cv2.DIST_L2,3)[1:-1,1:-1]; c=a[...,:3]/np.maximum(al,1e-3); w=max(1.6,9*s); k=np.clip((w-d)/max(.8,w*.35),0,1)*np.clip((c.min(-1)-105)/50,0,1); a=a.copy(); a[...,:3]=(c*(1-k[...,None])+np.array([104,70,44],np.float32)*k[...,None])*al; self.px[(n,f,H)]=(a.astype(np.float32),s)
        return self.px[(n,f,H)]
def goldline():      # same light as in scene 7
    x=np.arange(64)-31.5; a=np.clip(np.exp(-(x/2.6)**2)+.30*np.exp(-(x/11.)**2),0,1); o=np.zeros((8,64,4),np.uint8); o[...,:3]=(255,196,84); o[...,3]=(a*255).astype(np.uint8)[None]; return o
def setup(S):
    S.goldline=S.tex(goldline(),'s06gold')
    for n in ('ploughman','poet','builder1','builder2','painter'): setattr(S,n,Puppet(S,('assets/cut/s06/' if n=='builder2' else K)+n+'_rig'))      # the beam carrier in his green jacket, as in scenes 2 and 18
    S.comp=Puppet(S,'assets/cut/fool/compass'); S.crowd=Folk(S,FOLK,seed=5)
    S.V={v:S.tex(P6+'v_'+k+'.png') for k,v in VP.items()}; S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=soft_nose(S,fists(S,Puppet(S,'assets/cut/fool/motley')),always=True); paintress(S); S.G={n:S.tex(P6+n+'.png') for n in ('g0','g0a','g1a','g1','g2a','g2','g3a','g3','order')}
def paintress(S):
    """the painter for this scene: a neck that goes down into her dress, a glad face, a finger over the brush (bake_r1.py)"""
    P=S.painter; P.parts['head'].update(img='../../s06/pt_head.png',faces={'glad':'../../s06/pt_glad.png','fear':'../../s06/pt_fear.png'}); S.tex(C+'pt_glad.png'); S.tex(C+'pt_fear.png'); P.parts['torso']['img']='../../s06/pt_torso.png'; P.parts['collar']=dict(img='../../s06/pt_collar.png',pivot=[0,0],at=[0,0],parent='torso',z=5.5,fx=dict(shadow=0))
    P.parts['finger']={**P.parts['foreR'],'img':'../../s06/pt_finger.png','pivot':[0,0],'at':[0,0],'parent':'foreR','z':9}; P.parts['finger'].pop('rest',None)
    for n in('head','torso','collar','finger'): S.tex(os.path.join(P.dir,P.parts[n]['img']))
_FT={}
def footx(f):
    """where a cut-out touches the ground, 0 to 1 of its width: its shadow belongs there"""
    if f not in _FT:
        from PIL import Image; a=np.asarray(Image.open(f).convert('RGBA'))[...,3].astype(float); r=a[np.where(a.max(1)>60)[0].max()-max(2,a.shape[0]//40):].sum(0); _FT[f]=float((r*np.arange(len(r))).sum()/max(1,r.sum())/len(r)),a.shape[1]/a.shape[0]
    return _FT[f]
def ground(S,x,y,w,h=22,k=.40,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
def gold(S,a,b,wa,wb,z=VZ,glow=1.5,**k):
    """a ruled gold line from a to b, wa and wb thick"""
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.hypot(*d)
    if L<1: return
    n=np.array([-d[1],d[0]])/L; S.mesh(C+'gold.png',[[a-n*wa/2,b-n*wb/2],[a+n*wa/2,b+n*wb/2]],uv=[[[0,0],[min(1,L/900),0]],[[0,1],[min(1,L/900),1]]],z=z,tint=(glow*1.04,glow*.84,glow*.62),**k)
def hop(u,H=60):
    """u: seconds from the landing. Returns (travel 0..1, lift, squash)"""
    i=int(math.floor(u*8+1e-4))
    if i<-3: return 0.,0.,1.
    if i>=3: return 1.,0.,1.
    return {-3:(0.,0.,.80),-2:(.35,-.8*H,1.14),-1:(.8,-H,1.06),0:(1.,0.,.78),1:(1.,-.10*H,1.08),2:(1.,0.,.97)}[i]
# ---- the valley before ----
WT=[('tree_flora',K2+'tree_flora.png',-236,300,330,0,-5),('may_r',C+'maytree.png',330,176,250,0,3),('round',K2+'tree_round.png',478,214,170,0,-3),('rl',K2+'tree_round.png',-300,66,96,1,4),('b',P6+'v_clump_b.png',-420,130,210,0,0),
    ('pat',C+'maytree.png',150,-26,82,1,5),('r2',K2+'tree_round.png',640,40,92,0,-6),('m2',C+'maytree.png',900,96,170,1,-4),('r3',K2+'tree_round.png',-40,-66,44,0,3)]
PH='abcdefgh'; TPOP=[G2[2]+.125*i for i in (1,2,2,3,4,4,5,6,6)]; AVX=TS/2+26+56
def wild_tree(i): n,f,x,y,h,fl,r=WT[i]; return f,x,y,h,fl,r
def tree_after(X,k,seed): x,y,s=gp(X,k); return C+f'ph_{PH[int(rnd(seed,"tr")*8)]}.png',x,y,344*s,rnd(seed,'fl')<.5
WH=[('barn',K2+'barn_may.png',880,176,118,0,4),('moat',K2+'moathouse.png',560,52,150,0,-4),('cott',C+'cottage.png',300,40,84,0,-5),('cott2',C+'cottage.png',-330,24,74,1,5)]
HX=[2*TS,3*TS,5*TS,6*TS]; HK=[3.5,5.5,7.5,9.5]; HB=[G3[2]+.125*i for i in range(4)]
def houses(S,t,p,L):
    for r,(k,tb) in enumerate(zip(HK,HB)):
        for j,X in enumerate([s*q for q in HX for s in(1,-1)]):
            x1,y1,s=gp(X,k); h=236*s; w=None; d=.0
            if (r==0 and X==HX[1]): w=WH[0]
            if (r==1 and X==HX[1]): w=WH[1]
            if (r==1 and X==HX[0]): w=WH[2]
            if (r==1 and X==-HX[0]): w=WH[3]
            if r==0 and X==HX[1]: pass
            u=p-tb; tr,li,sq=hop(u,70*s+20)
            if w:
                n,f,x0,y0,h0,fl,rot=w
                if tr<.5: L.append((y0,lambda S,f=f,x=lerp(x0,x1,tr),y=lerp(y0,y1,tr)+li,h=h0*sq,fl=fl,rot=rot:(ground(S,x,y-2,h*1.3,12,.3,VZ),S.sprite(f,x,y,h=h,flip=bool(fl),rot=rot,anchor=(.5,1),z=VZ,shadow=.3,shadow_blur=6,shadow_off=(4,5))))); continue
            elif u<-.13: continue
            L.append((y1,lambda S,x=lerp(x1,x1,tr),y=y1+li,h=h*sq,s=s,y1=y1:(ground(S,x,y1-1,250*s,20*s,.4,VZ),S.sprite(C+'house.png',x,y,h=h,anchor=(.5,1),z=VZ,shadow=.35,shadow_blur=8*s,shadow_off=(7*s,6*s)))))
AK=[.55,1.75,2.95,4.15,5.35,6.55]
def trees(S,t,p,L):
    for i,tb in enumerate(TPOP):
        u=p-tb if abs((tb*8)%1)<.01 else p-tb+1/16; tr,li,sq=hop(u,90); f0,x0,y0,h0,fl,rot=wild_tree(i); left=i in (0,3,4)
        if tr<.6:
            k=AK[min(i,5)]; f1,x1,y1,h1,f=tree_after((-1 if left else 1)*AVX,k if i<6 else 9.,(i,1,0)); x,y=lerp(x0,x1,tr),lerp(y0,y1,tr)
            L.append((max(y0,y),lambda S,a=(f0,x,y+li,h0*sq,fl,rot),y=y:(ground(S,a[1],y-1,a[3]*.6,a[3]*.07,.34,VZ),S.sprite(a[0],a[1],a[2],h=a[3],flip=bool(a[4]),rot=a[5],anchor=(.6 if 'flora' in a[0] else .5,1),z=VZ,shadow=.3,shadow_blur=7,shadow_off=(4,6)))))
        if u<-.2: continue
        if i>=6:
            n,k,w=(('row_a',9.2,1500),('row_b',11.8,1240),('row_c',15.,1040))[i-6]; y=gp(0,k)[1]+li*.35
            for sg in (1,-1):
                x=sg*(TS/2+30)/(1+k*TD); L.append((gp(0,k)[1],lambda S,n=n,x=x,y=y,w=w,sg=sg,sq=sq:S.sprite(P6+n+'.png',x,y+12,scale=w/1900,sy=sq,anchor=(0 if sg>0 else 0,1) if sg>0 else (0,1),flip=sg<0,z=VZ,shadow=.3,shadow_blur=7,shadow_off=(0,5),flat=.05*(i-5),flatcol=valley.HAZE)))
            continue
        for sg in (1,-1):
            for q,XX in enumerate((AVX,AVX+3*TS,AVX+6*TS)):
                f1,x1,y1,h1,f=tree_after(sg*XX,AK[i],(i,sg,q)); own=q==0 and (sg<0)==left
                if own and tr<.6: continue
                fo,asp=footx(f1); L.append((y1,lambda S,a=(f1,x1,y1+li,h1*sq,f),y1=y1,w=h1,dx=(fo-.5)*asp*h1*(-1 if f else 1):(ground(S,a[1]+dx,y1-3,w*.26,w*.055,.55,VZ),S.sprite(a[0],a[1],a[2],h=a[3],flip=a[4],anchor=(.5,1),z=VZ,shadow=.25,shadow_blur=5,shadow_off=(2,1)))))
CK0=(560,392,345); CK1=(508,352); CKW=182.
_g=np.linspace(0,1,9)
def ckmesh(x,y,w,h,lean,bow,flatb,squ=0.,wob=0.):
    """the crooked house as a sheet of paper: lean pushes the roof over, bow swells the walls, flatb straightens the bottom edge"""
    V,U=np.meshgrid(_g,_g,indexing='ij'); bot=np.interp(U[0],[0,.05,.32,.47,.78,1.],[.80,.82,.93,1.,.99,.955]); Y=V/bot; Y=V*(1-flatb)+np.clip(Y,0,1.03)*flatb; X=(U-.5)*w*(1-squ*.10*np.sin(V*np.pi))+lean*(1-V)*h+bow*np.sin(V*np.pi*1.05)*(U-.5)*2+wob*np.sin(V*9)
    return np.stack([x+X,y-(1-Y)*h],-1)
def ckstate(p):
    """the crooked house until it is flat: still; then squeezed in seven poses, and held so"""
    x,y,w=CK0; h=w*838/1098
    if p<SQ: return dict(x=x,y=y,w=w,h=h,lean=.16,bow=9,flatb=0.)
    i=int(round((p-SQ)*8)); u=[.16,.32,.50,.66,.82,.94,1.][min(i,6)]
    return dict(x=lerp(x,CK1[0],u),y=lerp(y,CK1[1]+12,u),w=lerp(w,CKW,u),h=h*(1+.30*u),lean=.16*(1-u)+(.04*(-1)**i if i<6 else 0),bow=lerp(9,-3,u)+6*(i in(1,3,5)),flatb=u)
def crooked(S,t,p,L):
    f=P6+'v_house_done.png'; x,y,w=CK0; q=ckstate(p) if p<POP else None
    if q:
        def d(S): ground(S,q['x']-8,q['y']-16,q['w']*1.0,40,.45,VZ); P=ckmesh(**q); S.mesh(f,P+np.array([9,9]),np.full(P.shape[:2],0.),opacity=.26,z=VZ); S.mesh(f,P,z=VZ)
        L.append((y-10 if p<SQ+.2 else CK1[1]+6,d))
    else:      # two poses in which it falls over backwards, then it lies flat
        fi=int(round((p-POP)*8)); i=fi-2; kx=1.10 if i<=0 else .98 if i==1 else 1.; ka,kb=.42,1.96; a,b=1/(1+ka*TD),1/(1+kb*TD); X0,X1=(3-.60*kx)*TS,(3+.60*kx)*TS; y0,y1=YH+H0*a,YH+H0*b; n=9; g=np.linspace(0,1,n)
        P=np.array([[np.array([X0*b,y1])*(1-v)*(1-u)+np.array([X1*b,y1])*(1-v)*u+np.array([X0*a,y0])*v*(1-u)+np.array([X1*a,y0])*v*u for u in g] for v in g]); bot=np.interp(g,[0,.05,.32,.47,.78,1.],[.80,.82,.93,1.,.99,.955]); uv=np.stack(np.meshgrid(g,g),-1); uv[...,1]=.055+uv[...,1]*(bot[None]-.055)
        if i<0:
            z=ckstate(POP-.01); foot=lerp(z['y'],y0,(.45,.85)[fi]); hh=z['h']*(.80,.42)[fi]; ww=lerp(z['w'],(X1-X0)*(a+b)/2,(.30,.72)[fi]); cx_=lerp(z['x'],P[...,0].mean(),(.4,.8)[fi]); Q=np.stack(np.meshgrid(cx_+(g-.5)*ww,foot-(1-g)*hh),-1); Q[...,0]+=(1-g)[:,None]*(P[0,:,0].mean()-P[-1,:,0].mean())*(.35,.8)[fi]; P=Q
        up=(0,0) if i<0 else (0,2)
        def d(S):
            S.mesh(f,P+np.array([(14,26,3)[min(fi,2)],(6,16,5)[min(fi,2)]]),np.zeros((n,n)),uv=uv,opacity=.34,z=VZ); S.mesh(f,P-np.array(up),np.full((n,n),(1.02,1.10,1.16)[min(fi,2)]),uv=uv,z=VZ,tint=(1.06,1.0,.86))
        L.append((CK1[1]-30 if i>=0 else CK1[1]+6,d))
        if i>=0: L.append((CK1[1]+50,lambda S:lodger(S,t,p,(X0*b,X1*b,y1),(X0*a,X1*a,y0))))
        v=p-FLAT
        if 0<=v<.7:       # dust and straw jump out all round
            r=np.random.RandomState(6); n_=90; an=r.uniform(0,2*np.pi,n_); R=lerp(60,190,ease_out(min(1,v/.4)))*r.uniform(.6,1.25,n_); xy=np.stack([CK1[0]+40+np.cos(an)*R,CK1[1]+10+np.sin(an)*R*.42-140*v*r.rand(n_)+260*v*v],1); col=np.array([(.93,.83,.62,1),(.85,.52,.26,1),(.96,.90,.76,1)])[r.randint(0,3,n_)]; col[:,3]=np.clip(1.6-v*2.2,0,1); L.append((900,lambda S:S.points(xy,np.stack([r.uniform(5,15,n_),r.uniform(3,7,n_)],1),col,rot=an*57+v*300,z=VZ)))
def lodger(S,t,p,back,frnt):
    """the door of the flat house opens like a hatch; whoever lives there looks out, and gets the first hat"""
    i=int(round((p-HATCH)*8))
    if i<0: return
    def at(px,py): u=px/1098; bt=float(np.interp(u,[0,.05,.32,.47,.78,1.],[.80,.82,.93,1.,.99,.955])); v=(py/838-.055)/(bt-.055); return np.array([lerp(lerp(back[0],back[1],u),lerp(frnt[0],frnt[1],u),v),lerp(back[2],frnt[2],v)])
    f=P6+'v_house_done.png'; HX0,HX1,HY0,HY1=150,620,330,560; q=np.array([[at(HX0,HY0),at(HX1,HY0)],[at(HX0,HY1),at(HX1,HY1)]]); S.mesh(f,q,np.full((2,2),.10),uv=[[[.5,.3],[.6,.3]],[[.5,.4],[.6,.4]]],z=VZ)
    lift=(.6,1.,.92,1.)[min(i,3)]; h0,h1=q[0,0],q[1,0]; up=np.array([-30.,-60.])*lift; S.mesh(f,np.array([[h0,h0+up],[h1,h1+up]]),np.full((2,2),.72),uv=[[[.178,.50],[.236,.50]],[[.178,.81],[.236,.83]]],z=VZ)
    k=S.crowd; n='vil_green'; H=520; h=228; tb=HAT1; u=p-tb; on=u>=0; fc='blink' if u==0 else 'order' if on else 'shock'; T,ax,ay=k.bake(n,'look_up' if -.4<u<0 else 'stand',(0,2,4,5,6,7)[min(i,5)],fc,on,H); s=h/H; dy=(34,-7,0)[min(i,2)]+((15,-4)[int(u*8)] if 0<=u<.25 else 0); fl=1
    c=q.mean((0,1)); front=q[1,0]*.5+q[1,1]*.5; x,y=front[0]-4,front[1]+10+dy; v=(ay-.58*H-(dy-14)/s)/T.size[1]; S.sprite_m(T,np.array([[s*fl,0,x-s*fl*ax],[0,s,y+.58*h-s*ay],[0,0,1.]]),z=VZ,crop=(0,0,1,v),shadow=.3,shadow_blur=6,shadow_off=(4,5),rim=.25)
    # the front of the flat house lies over his chest: he comes out of the hole
    bot=lambda px:float(np.interp(px/1098,[0,.05,.32,.47,.78,1.],[.80,.82,.93,1.,.99,.955]))*838; m=9; U=np.linspace(60,720,m); W=np.linspace(0,1,7); G_=np.array([[(px,HY1+(bot(px)-HY1)*w) for px in U] for w in W]); S.mesh(f,np.array([[at(*g) for g in r] for r in G_])-np.array([0,2]),np.full((7,m),1.16),uv=G_/np.array([1098.,838.]),z=VZ,tint=(1.06,1.0,.86)); e0,e1=at(HX0,HY1),at(HX1,HY1); S.mesh(f,np.array([[e0-[0,4],e1-[0,4]],[e0,e1]]),np.full((2,2),.45),uv=[[[.3,.62],[.34,.62]],[[.3,.64],[.34,.64]]],z=VZ)
    hp,(kx,ky)=hatpos(u,130)
    if hp is not None and not on: g=mat(x+2,y-.40*h,-4,.21*kx,.21*ky,174,180); g[1,2]+=hp; S.sprite_m(K+'hat_of_order.png',g,edge=.85,z=VZ,shadow=.35,shadow_blur=5,rim=.3)
SHEEP=[('sheep1',560,506,64,(1.7,0)),('sheep2',752,268,48,(5,2)),('lamb1',302,262,36,(2,2)),('sheep3',760,372,56,(4,1)),('sheep1',760,300,46,(3,2)),('sheep2',-60,400,50,(-1,1)),('lamb2',-20,414,34,(-2,0))]
NEIGH=[('vil_orange',352,300,(2,1),True,11),('vil_rosegown',800,452,(5,1),True,12)]
def neighbours(S,t,p,L):
    """two people of the valley: they see it coming, are put on their tiles, and stand there"""
    for n,x0,y0,(c,k),fl,i in NEIGH:
        if CB<=p<CC and i==11: continue      # behind his arm
        x1,y1,s1=gp(c*TS,k+.42); tb=G2[2]+.125*k; u=p-tb; tr,li,sq=hop(u,60); x,y=lerp(x0,x1,tr),lerp(y0,y1,tr); h=172*lerp((y0+150)/690,s1,tr)*sq
        a,fc=('stand','calm') if p<G2[2] else ('stand','scared')
        L.append((y,lambda S,n=n,x=x,y=y,h=h,li=li,a=a,fc=fc,fl=fl,i=i,tr=tr:(ground(S,x,y-1,h*.5,9,.36,VZ),S.crowd.draw([(x,y+li,h,a,fc,fl if tr<.5 else (i==11)==False,0,dict(who=n,id=i))],t if tr<.5 else 0.,z=VZ))))
def flock(S,t,p,L):
    for i,(n,x,y,h,(c,k)) in enumerate(SHEEP):
        x1,y1,s=gp(c*TS,k+.42); tb=G2[2]+.0625*k+.04; u=math.floor((p-tb)*8+.999)/8; tr,li,sq=hop(u,46); x,y=lerp(x,x1,tr),lerp(y,y1,tr); h=lerp(h,84*s*(.7 if 'lamb' in n else 1),tr)
        L.append((y,lambda S,n=n,x=x,y=y,h=h*sq,i=i,li=li,tr=tr:(ground(S,x,y-3,h*1.15,h*.16,.5,VZ),S.sprite(K2+n+'.png',x,y+li+h*.02,h=h,flip=(i%2==0) if tr<.6 else False,anchor=(.5,1),rot=(rnd(i,int(p*.9))-.5)*5 if tr<.6 else 0,tint=(1.14,1.11,1.04),z=VZ,shadow=.25,shadow_blur=4,shadow_off=(1,1)))))
    for i,(n,x,y,h,k) in enumerate((('swan1',24,316,62,2.1),('swan2',205,372,56,3.3))):
        x1,y1,s=gp(0,k); tr,li,sq=hop(p-G1[2],20); x,y=lerp(x+3*p*(1-2*i),x1,tr),lerp(y,y1,tr); L.append((y-60,lambda S,n=n,x=x,y=y+li+1.2*sin(p*2+i)*(tr<1),h=lerp(h,72*s,tr)*sq:(ground(S,x,y-2,h*1.1,9,.25,VZ),S.sprite(K2+n+'.png',x,y,h=h,anchor=(.5,1),flip=False if tr>.5 else i==0,z=VZ,shadow=.25,shadow_blur=5,shadow_off=(0,5)))))
TW2=1865/1645.      # the panel with its two shared edge towers
TOWN=[(TOWNS+.125*i,sg*x) for i,x in enumerate((308,682,1056)) for sg in(1,-1)]      # clear gaps: the same block stamped six times
def hills(S,t,p):
    drop=0 if p<HOR else [60,220,520,900][min(3,int((p-HOR)*8+1e-4))]
    V=S.V
    if drop<900: 
        f,x,y,s,z,h,fl=valley.PLANES['patmos']; S.sprite(V['patmos'],270,-440+drop,scale=s,anchor=(0,0),z=2200,flat=.03,flatcol=valley.HAZE)
        S.sprite(V['castle'],-452,-500+drop,scale=.60,anchor=(0,0),z=2200,flat=.03,flatcol=valley.HAZE)
def skyline(S,t,p):
    for tb,x in TOWN:
        u=p-tb; 
        if u<-.13: continue
        dy={-1:-46,0:0,1:-7}.get(int(math.floor(u*8+1e-4)),0); S.sprite(C+'town3.png',x,-70+dy,w=348,anchor=(.5,1),z=2200,flat=.24,flatcol=valley.HAZE,shadow=.3,shadow_blur=8,shadow_off=(5,5))
    u=p-CASTLE
    if u>=-.26:
        dy=-150 if u<-.13 else -60 if u<0 else 0; S.sprite(C+'castle.png',0,-66+dy,h=(318 if u!=0 else 288),anchor=(.5,1),z=2200,flat=.05,flatcol=valley.HAZE,shadow=.3,shadow_blur=8,shadow_off=(5,5))
def gstate(p):
    p-=G1[2]
    for t0,n in ((.625,'g3'),(.5,'g3a'),(.375,'g2'),(.25,'g2a'),(.125,'g1'),(0.,'g1a'),(-.125,'g0a')):
        if p>=t0-1e-6: return n
    return 'g0'
PB=(-1500,-147,1500,560)
def floor(S,t,p):
    n=gstate(p); w,h=3000,707; S.sprite(S.G[n],PB[0],PB[1],w=w,anchor=(0,0),z=VZ)
    if t<G2[2]-.125: return
    r=(t-G2[2])/.0625; full=int(math.floor(r+1e-4)); O=S.G['order']; yk=lambda k:YH+H0/(1+k*TD)
    def quad(x0,x1,k0,k1,mid=1.,sh=1.):
        a,b=1/(1+k0*TD),1/(1+k1*TD); y0,y1=yk(k0),yk(k1); P=np.array([[[x0*b,y1],[x1*b,y1]],[[x0*a,y0],[x1*a,y0]]]); uv=(P-np.array(PB[:2]))/np.array([w,h]); 
        if mid!=1.: c=(P[0]+P[1])/2; P=np.stack([c+(P[0]-c)*mid,c+(P[1]-c)*mid])
        S.mesh(O,P,np.full((2,2),sh),z=VZ,uv=uv)
    if full>=12:
        S.sprite(O,PB[0],PB[1],w=w,anchor=(0,0),z=VZ)
        if t>=CB: S.sprite(P6+'order2.png',-40,-70,w=1120,anchor=(0,0),z=VZ)
        return
    if full>=1:
        v=(yk(full)-PB[1])/h; S.sprite(O,PB[0],PB[1],w=w,anchor=(0,0),z=VZ,crop=(0,v,1,1))
    for k in range(max(0,full),min(12,full+3)):
        for c in range(-9,10):
            if c==0: continue
            if k==0 and False: continue
            q=(r-k)*.75-((c+k)%2)*.75      # wheat first, then green: tick, tock
            if q<-.5: continue
            m=.72 if q<0 else 1.10 if q<.5 else 1.
            X=c*TS; quad(X-TS/2,X+TS/2,k,k+1,m,.86 if q<0 else 1.10 if q<.5 else 1.)
MARX=(-822,506); FX_,FY_,FH_=-560,512,800      # where he stands on the hill, near to us, and how tall
A=A_
WIDE=[dict(t=0.,pose=A.LAND['pose'],soft=.4),
      dict(t=G1[0],pose=A.RAISE['pose'],mv=3),dict(t=G1[1],pose=A.STRIKE['pose'],mv=2),      # the river
      dict(t=G2[0],pose=A.RAISE['pose'],mv=3),dict(t=G2[1],pose=A.STRIKE['pose'],mv=2),      # trees and fields
      dict(t=G3[0],pose=A.RAISE['pose'],mv=3),dict(t=G3[1],pose=A.STRIKE['pose'],mv=2),dict(t=LIFT,pose=A.LIFTED['pose'],mv=3,ant=False)]      # the houses
def marotte_hill(S,t,p):
    """she is no paint: she stays exactly where scene 5 leaves her, same place, same size, near to us, while the world behind her is changed; and she does not nod back"""
    x,y=MARX; ground(S,x+6,y+3,120,14,.45); S.mar.draw(x,y,375,t=15.95+t,pose=dict(root=(4,0,0),head=-7,earL=-6,earR=6,crest=12),face='sad',flip=True,seed=12,rim=.2,shadow=.40,shadow_blur=9,shadow_off=(5,7))      # one picture, one feeling: forgotten
def cloth(S,p,cap=False):
    """scene 5 was only a painted cloth: after a moment a bar pulls it up, straight and slowly enough to be seen"""
    k=int(math.floor((p-UP0)*8+1e-4))+1
    if k>7 or (cap and k>0): return
    d=0 if k<=0 else (26,110,250,430,650,890,1130)[k-1]; w=1920 if k<=0 else 1990; rot=0 if k<=0 else (0,-.5,.5,-.4,.4,-.3,.2)[k-1]; h=w*9/16; x0=-560; y0=-540-d-(h-1080)*.5
    if cap: S.sprite(P6+'cloth_cap.png',x0,y0,w=w,anchor=(.5,0)); return      # the kneeling man's cap hides the tips of his shoes, as in scene 5
    S.sprite(P6+'cloth.png',x0,y0,w=w,anchor=(.5,0),rot=rot,shadow=.6 if k>0 else 0,shadow_blur=30,shadow_off=(0,16)); a=math.radians(rot); bx,by=x0-math.sin(a)*h,y0+math.cos(a)*h
    if k>0: S.draw2d(lambda c:(c.drawRect(skia.Rect.MakeXYWH(-1010,-15,2020,30),skia.Paint(Color=0xFF8A5A2E)),c.drawRect(skia.Rect.MakeXYWH(-1010,5,2020,10),skia.Paint(Color=0xFF5A3518)),c.drawRect(skia.Rect.MakeXYWH(-1010,-15,2020,3),skia.Paint(Color=0xFFD09A5A))),key='batten',w=2040,h=40,x=bx,y=by,rot=rot,shadow=.5)
def fool_wide(S,t,p):
    """scene 5's last pose, on the crest of the hill; one jump down towards us; then raise, strike, hold, three times"""
    i=int(round((p-LEAP0)*8)); FX=dict(flip=True,seed=4,rim=.15,shadow=.42,shadow_blur=9,shadow_off=(5,8),face='power',swap={'mouth':'smirk','nose':'soft' if i>0 else 'none'},show=('compass','crown'),parts_fx={'eyes':dict(emit=.3)})
    if i<0:         # exactly as scene 5 leaves him (LAST in its scene.py), compass high in his right hand, fist on the hip
        ground(S,-560,182,130,18,.5)
        S.fool.draw(-560,180,520,t=t,pose=add(dict(armL=30,foreL=-88,armR=-112,foreR=-4,h_compass=44,head=5,torso=-6,crest=8,legL=31,shinL=-30,legR=-13,shinR=4),dangle(15.95+p,.7)),**FX); return None
    x,y,h,sq=[(-560,180,520,.86),(-566,196,590,1.06),(-564,344,700,1.03),(FX_,FY_,FH_,.88)][i] if i<4 else (FX_,FY_,FH_,1.); a=dict(beats(t,WIDE,seed=4)['pose'] if i>=3 else A.LEAP['pose'] if i else A.LAND['pose'])
    st=min(abs(a['legL']),abs(a['legR'])); dy=.51*h*(1-math.cos(math.radians(st))) if i>=3 else 0; ck=1.35/a['armR'][3] if isinstance(a['armR'],tuple) else 1.35; ck=1+(ck-1)*(h-520)/(FH_-520); a['h_compass']=(a['h_compass'],0,0,ck,ck)
    if i>=3: ground(S,x+6,y+3,280,26,.5)
    elif i==0: ground(S,x,182,130,18,.5)
    else: ground(S,x+4,(0,300,452)[i],(0,170,230)[i],(0,20,24)[i],.42)      # in the air: his shadow runs down the hill under him
    a['eyes']=(0,0,0,1.24,1.24); FX['parts_fx']={'eyes':dict(emit=.6,contrast=1.35)}      # his gold eyes must be seen
    M=S.fool.draw(x,y+dy,h,t=t,pose=a,squash=sq,**FX)
    tips=[S.fool.point(M,'h_compass',*q) for q in((870,1160),(6,1160))]; return max(tips,key=lambda q:q[0])
PCAM=(556,262,1.6)                                   # the camera on the valley behind him
PHEAD,PROT,PH_=(-440,-120),10,3000; PINL=690      # his head, how far he leans over, how tall; the legs of the Compass
PHOLD=[(CB,(214,-262)),(FLAT+.25,(150,-300)),(FLAT+.375,(24,-322))]      # where his fist is: over the house; when it lies flat he takes the Compass back
def pincer(S,t,p):
    """close: his face, his fist, and the crooked house between the two legs of the Compass, both in front of it"""
    old=S.cam; q=ckstate(min(p,POP-.01)); k=S.cammat(VZ); S.camera(); k=np.linalg.inv(S.cammat(0))@k; S.cam=old
    feet=[k@np.array([q['x']+sg*(q['w']*.5+10),q['y']-q['h']*.12,1.]) for sg in(-1,1)]; S.camera()
    pose=dict(torso=-6,head=-6,armR=8,foreR=10,crest=-6); ox,oy=lens(S.fool,'head',573,900,*PHEAD,PH_,pose=pose,rot=PROT,flip=True,jitter=0); pose=add(pose,dangle(t,.35))
    hx,hy=[v for a,v in PHOLD if p>=a-1e-6][-1]; AX,AY=hx+4,hy-62      # the joint stands above the fist
    a0,a1=[math.degrees(math.atan2(c[0]-AX,c[1]-AY)) for c in feet]
    if p>=FLAT+.25: a0,a1=(4,15) if p<FLAT+.375 else (-6,5)
    tau=-(a0+a1)/2; al=(a1-a0)/2; s=PINL/2652; MA=mat(AX,AY,tau+al-18.9,s,s,871,52); MB=MA@mat(871,52,38.1-2*al,1,1,78,-52)
    AR=dict(sho=(-352.,64.),l1=330.,l2=300.,q=.44,mirror=True,TI=dict(tint=(1.05,1.,.95),edge=.85),CL=dict(tint=(1.06,1.02,.97))); ha=-4
    arm(S,hx,hy,ha,0,'up',**AR)
    S.fool.draw(ox,oy,PH_,pose=pose,show=('crown',),hide=('armL','foreL','foreLo','handL','tasA'),t=t,flip=True,rot=PROT,jitter=0,face='concentrate',swap={'eyes':'gold'},shadow=.55,shadow_blur=34,shadow_off=(26,26),parts_fx={'eyes':dict(emit=.3)})
    arm(S,hx,hy,ha,0,'back',**AR); G=dict(shadow=.5,shadow_blur=14,shadow_off=(14,16),bright=1.12)
    S.sprite_m(PINC+'legA.png',MA,**G); S.sprite_m(PINC+'legB.png',MB,**G); S.sprite_m(PINC+'joint.png',MA@mat(871,52,0,1,1,144,129),**G)
    arm(S,hx,hy,ha,0,'front',**AR)
PINC='assets/cut/fool/compass/'
def front(p,t0,t1): return clamp((p-t0)/(t1-t0))
def rules(S,t,p):
    """the gold lines the compass draws; each runs for one beat and arrives on the snap"""
    k0,k1=-.02,60.; pt=lambda X,k:np.array(gp(X,k)[:2]); out=None
    def run(X,t0,w=9.,fade=.30,far=3,d=.5,lead=True):
        nonlocal out
        if t0<=t<t0+d+fade: u=front(t,t0,t0+d)**.8; a=1-ramp(t,t0+d,t0+d+fade); y=lerp(545,YH+far,u); a0=np.array([X/690*(545-YH),545.]); b0=np.array([X/690*(y-YH),y]); gold(S,a0,b0,w,max(2.2,w*(y-YH)/690),glow=1.7 if u<1 else 2.2,opacity=a); out=b0 if u<1 and lead else out
    run(0,G1[1]+.125,14)                                                        # the first strike: one line, for the river
    for c in range(-7,9): run((c-.5)*TS,G2[1]+.125,6,far=30,lead=c==2)          # the second: the furrows of all the fields
    for c in(-3,-2,2,3): run(c*TS,G3[1]+.125,9,far=30,lead=c==2,d=.375)          # the third: the streets, for the houses
    t0=HOR-.125
    if t0<=t<t0+.9: u=front(t,t0,t0+.5); a=1-ramp(t,t0+.5,t0+.9); gold(S,(-1100,-74),(lerp(-1100,1100,u),-74),7,7,glow=1.8,opacity=a); out=np.array([lerp(-1100,1100,u),-74.]) if u<1 else out      # and then the horizon, for the towns
    return out
def wide(S,t):
    p=step(t); u=smooth((t-PAN[0])/(PAN[1]-PAN[0])); cx=lerp(-560,0,u); zm=1+.0015*max(0,t-PAN[1]); i8=int(round(p*8)); up=0; V=S.V
    med=t>=CB; cy=0
    for g in(G1,G2,G3): cy+={0:-6.,1:3.}.get(i8-int(g[2]*8),0.)      # a small shake when a blow lands
    if t>=CC: u=smooth((t-CC)/2.); cx,cy,zm=lerp(770,774,u),lerp(508,514,u),lerp(3.25,3.4,u)      # closer: only the flat house
    elif med: cx,cy,zm=PCAM; cy+={0:-8,1:4}.get(i8-int(POP*8),0)
    cam=lambda z=0,d=0:S.camera(x=cx,y=cy-d*(1600+z)/1600,zoom=zm); cam()
    S.sprite(V['sky'],-1090,-560,scale=.80,anchor=(0,0),z=9000); S.sprite(V['far'],-1185,-372,scale=.74,anchor=(0,0),z=5200,flat=.05,flatcol=valley.HAZE)
    if t<PAN[1]: S.sprite(V['far'],-1183,-372,scale=.74,anchor=(0,0),z=5200,flip=True,flat=.05,flatcol=valley.HAZE)
    cam(2200,up); hills(S,t,p); cam(VZ,up); floor(S,t,p); cam(2200,up); skyline(S,t,p); cam(VZ,up); L=[]
    trees(S,t,p,L); houses(S,t,p,L); crooked(S,t,p,L); flock(S,t,p,L); neighbours(S,t,p,L)
    tip2=None; done=False
    for y,f in sorted(L,key=lambda q:q[0]):
        if not done and y>-60: tip2=rules(S,t,p); done=True
        f(S)
    if t>=CC: return
    if med: pincer(S,t,p); return
    # the hill he stands on
    cam()
    S.sprite(P6+'hill2.png',330,114,scale=.62,anchor=(1,0),z=0,shadow=.4,shadow_blur=24,shadow_off=(10,-2))
    if t<PAN[1]: S.sprite(P6+'hill2.png',-1094,114,scale=.62,anchor=(0,0),flip=True)
    r=np.random.RandomState(3)
    fl=[]
    for i in range(34): x=-960+r.rand()*820; top=190+max(0,(x+400))*.75; y=top+16+r.rand()*300; fl.append((y,x,valley.FL[int(r.randint(20))],r.rand()<.5,r.uniform(-8,8)))
    def flowers(a,b):
        for y,x,n,m,o in fl:
            if a<=y<b: S.sprite(P2+n+'.png',x,y,scale=.24+.0008*(y-180),anchor=(.5,1),flip=m,rot=o)
    if p>=LEAP0-1e-6: flowers(0,FY_); tip=fool_wide(S,t,p); flowers(FY_,2000); marotte_hill(S,t,p)
    else: flowers(0,2000); cloth(S,p); tip=fool_wide(S,t,p); cloth(S,p,True); marotte_hill(S,t,p)      # the cloth hangs behind the two of them
    if tip2 is not None and tip is not None:
        q=S.cammat(0)[:2]; k=S.cammat(VZ)@np.array([tip2[0],tip2[1],1.]); e=np.linalg.inv(S.cammat(0))@k; gold(S,tip,e[:2],3.2,1.6,z=0,glow=1.8,opacity=.8)
# ---------------------------------------------------------------- the parade
def gq(X,k): Z=1+k*.34; return X/Z,-120+700/Z,1/Z
PT=330.
SEAT=dict(painter=(402,150,1.12,4),poet=(196,86,.98,20))
FRONT=[('poet',-2),('painter',2)]      # one writes, one paints; between them two of the town (NEAR), all sharp, with a clear gap round each
NEAR=[('vil_orange',-196,474,520,False,71),('vil_green',262,480,540,True,72)]
FY=470; FH=520
def hatpos(u,h=300):
    """u seconds from the beat: falls for three poses, lands on it"""
    i=int(math.floor(u*8+1e-4)); return None if i<-3 else {-3:-h*1.5,-2:-h*.75,-1:-h*.22}.get(i,0),(1.05,.82) if i==0 else (1.,1.)
# The painter alone. (seconds after CE, picture on the canvas, head, torso, tip of the brush on the canvas u,v): she gives her poppy the last touch and is glad | sees his face | her brush goes to it and stops | three broad strokes from top to bottom | nothing
PLAY=[(0,'own3',9,1,.222,.430),(OWN-CE,'ownflower',10,1,.205,.440),(OWN-CE+.25,'ownflower',11,2,.262,.560),(SEEN-CE,'ownflower',-9,-3,.300,.610),
    (STROKE-CE-.25,'ownflower',4,1,.215,.345),(STROKE-CE,'out2',8,1,.215,.418),(STROKE-CE+.125,'out4',9,2,.215,.506),(STROKE-CE+.25,'out6',10,2,.235,.612),(STROKE-CE+.5,'out6',6,2,.300,.640)]
def play(p): return [q for q in PLAY if p-CE>=q[0]-1e-6][-1]
def oncanvas(x,u,v): a,b,c,d=(622,146),(1254,150),(56,1030),(652,1362); q=[(a[i]*(1-u)+b[i]*u)*(1-v)+(c[i]*(1-u)+d[i]*u)*v for i in(0,1)]; return np.array([x+4+q[0]*.2436,FY-2096*.2436+q[1]*.2436])
GRIP=np.array([366.,50.]); BL=112.      # where her fingers hold the brush, on her forearm; from there to its tip
def reach(P,x,H,head,torso,T):
    """turns her forearm, and the brush in her fingers, until its tip is at T. Returns the pose and the angle of the brush"""
    pv=np.array(P.parts['foreR']['pivot'],float); pose=dict(head=head,torso=torso,foreR=0); M=P.solve(x,FY,H,pose=pose,jitter=0)['foreR']; M=np.asarray(M)[:2]; c=M@[pv[0],pv[1],1.]; k=math.hypot(M[0,0],M[1,0]); a0=math.degrees(math.atan2(M[1,0],M[0,0])); v=(np.asarray(T)-c)/k; l=math.hypot(*v); g=GRIP-pv
    f=lambda b:g+BL*np.array([math.cos(math.radians(b)),math.sin(math.radians(b))]); b=min(np.linspace(-150,-48,103),key=lambda b:(abs(math.hypot(*f(b))-l),b)); q=f(b); e=l-math.hypot(*q); d=v/l*e*k; r=math.degrees(math.atan2(v[1],v[0])-math.atan2(q[1],q[0]))-a0
    c_,s_=math.cos(math.radians(-a0)),math.sin(math.radians(-a0)); d=d/k; pose['foreR']=(r,d[0]*c_-d[1]*s_,d[0]*s_+d[1]*c_); return pose,b
def person(S,n,x,t,p):
    """the poet and the painter: work, look up, the hat, the painted smile"""
    ba=-62.; P=getattr(S,n); u=p-HATS; on=u>=0; i=int(math.floor(u*8+1e-4)); hop1=(.86,1.05,.985)[i] if 0<=i<3 else 1.; pt=n=='painter'
    H=dict(poet=FH+4,painter=FH+10)[n]; y=FY+dict(poet=26).get(n,0); x+=dict(poet=34).get(n,0); q=sin((p+dict(poet=1.1,painter=.4)[n])*3)
    if not on:
        wake=i>=-3                       # sees something coming
        pose=dict(foreR=-9+13*sin(p*5.2),torso=2*q,head=3*q if not wake else -9,pot=1.5*q) if pt else dict(head=6+3*q if not wake else -12,torso=2*q-3,armL=3*q,legL=-5)
    else:
        pose=dict(foreR=-9,head=0) if pt else dict(torso=-2,head=-9)
        if pt and p>=CE: q_=play(p); pose,ba=reach(P,x,H,q_[2],q_[3],oncanvas(x-6,q_[4],q_[5]))
    face=None if not pt or p<CE else 'glad' if p<SEEN else 'fear' if p<STROKE+.25 else None
    FX=dict(t=t,pose=pose,flip=False,swap={'head':face} if face else None,squash=hop1,seed=3,jitter=0 if on else 1,shadow=.42,shadow_blur=10,shadow_off=(6,9))
    ground(S,x,y+3,210,22,.5); M=P.draw(x,y,H,hide=(('foreR','finger') if pt else ()),**FX)
    if pt:      # her brush lies over the curled fingers and under the first one
        P.draw(x,y,H,hide=tuple(k for k in P.parts if k!='foreR'),**FX); S.sprite_m(C+('brush.png' if p<STROKE-.25 else 'brush2.png'),M['foreR']@mat(GRIP[0]+BL*math.cos(math.radians(ba)),GRIP[1]+BL*math.sin(math.radians(ba)),ba,.80,1.0,696,23),crop=(.50,0,1,1),shadow=.55,shadow_blur=5,shadow_off=(6,10),edge=.5); P.draw(x,y,H,hide=tuple(k for k in P.parts if k!='finger'),**{**FX,'shadow':.3,'shadow_blur':3,'shadow_off':(2,3)})
    if on: S.sprite_m(C+f'{"smile" if u>=.24 else "mouth0"}_{n}_rig.png',M['head']@np.diag([1/3,1/3,1.]))
    if pt and p>=TEAR:      # the smile is painted on. This is not
        v=clamp((p-TEAR-.125)/.5); z_=.31*min(1,.55+2.*(p-TEAR)); ty=lerp(390,438,v**1.2); S.sprite_m(C+'trail.png',M['head']@np.diag([1/3,1/3,1.]),crop=(0,0,1,(ty-2)/600)); S.sprite_m(C+'tear.png',M['head']@mat(float(np.interp(ty,[388,404,424,446,470,492],[437,433,428,425,421,420])),ty,5,z_,z_,92,178),tint=(.66,.86,1.12),shadow=.5,shadow_blur=3,shadow_off=(2,3))
    hp,(kx,ky)=hatpos(u)
    if hp is not None:
        hx,hy,sc,rot=SEAT[n]; g=M['head']@mat(hx,hy,rot,sc*kx,sc*ky,174,180); g=g.copy(); g[1,2]+=hp; S.sprite_m(K+'hat_of_order.png',g,edge=.85,shadow=.4,shadow_blur=8,rim=.3)
    return M
QF=1.12
def easel(S,t,p,x):
    s=.2436; ex,ey=x+10,FY-2096*s; ground(S,x+165,FY+6,220,18,.45); S.sprite(C+'easel.png',ex,ey,edge=.7,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    q=np.array([[[622,146],[1254,150]],[[56,1030],[652,1362]]],float)*s+[ex,ey]; S.mesh(C+('port0_soft.png' if p<EYES else 'portal_soft.png'),q,np.full((2,2),1.02))      # the only picture there is: the king
    if p>=CE:
        on_=lambda f,u0,v0,u1,v1:S.mesh(C+f,np.array([[(q[0,0]*(1-u)+q[0,1]*u)*(1-v)+(q[1,0]*(1-u)+q[1,1]*u)*v for u in np.linspace(u0,u1,5)] for v in np.linspace(v0,v1,5)]),np.full((5,5),1.02)); k=play(p)[1]
        if k and k[:3]=='own' or k in('out1','out2','out3','out4','out5'): on_((k if k[:3]=='own' else 'ownflower')+'.png',.115,.335,.115+.20*QF,.335+.24*QF)
        if k and k[:3]=='out': on_(k+'.png',.06,.30,.38,.64)      # orange gold, laid on where the tip of the brush is
def canvases(S,t,p):
    w=190; h=w*680/528; jolt=(1.10,1.04)[int(round((p-EYES)*8))] if 0<=p-EYES<.24 else 1.; lit=.74 if p<EYES else .92      # when they turn angry they come a step nearer, out of the shade
    for j in range(40):
        col,row=9-j//4,j%4; row=row if col%2 else 3-row; tj=WALL+.125*(j//16); i=int(round((p-tj)*8)); x,y=-868+193*col,-414+248*row; r=rnds(-.7,.7,j,'r')
        if i<-2: continue
        if i<0: x+=(820,330)[i+2]; r=(13,7)[i+2]
        if i==0: r=-3; x-=7
        S.sprite(C+('port0_soft.png' if p<EYES else 'portar_soft.png' if x<540 else 'portal_soft.png'),x,y,w=w*jolt,rot=r,shadow=.5,shadow_blur=9,shadow_off=(5,8),bright=rnds(.93,1.05,j,'b')*(1. if t<CE else lit),sat=rnds(.9,1.05,j,'s')*(1. if t<CE else .80 if p<EYES else .95))      # in her shot the wall steps back
def citizens(S,t,p):
    """the same people in the same places before and after: only the work, the face and the hat change"""
    L=[]; u=p-HATS; i=int(math.floor(u*8+1e-4)); hats=[]
    for r,k in enumerate((3.6,2.1)):
        for c in ((1,2.1,3.3,4.5) if r==0 else (1.7,)):
            for sg in(-1,1):
                x,y,s=gq(sg*(c-.12+(.38 if r else 0))*PT*1.06,k); sd=(c,sg,k)
                if abs(x)>1010: continue
                H=round(FH*1.187*s/10)*10; x+=rnds(-.12,.12,sd,1)*PT*s; y+=rnds(-14,14,sd,2)*s; fl=rnd(sd,5)<.5; d=dict(id=int(k*20+int(c)*2+sg),rate=.8)
                if i<0: L.append((x,y,H,'look_up' if i>=-3 else ('point','stand','cheer','stand')[(int(c)+(sg>0)+2*r)%4],'shock' if i>=-3 else ('calm','happy','calm','happy')[int(rnd(sd,4)*4)],fl,0,d)); hats.append((y,x,H))
                else: L.append((x,y-(10*s if i==1 else 0),H,'stand','order' if u>=.25 else 'blink',fl,0,dict(d,order=True)))
    S.crowd.draw(L,min(p,HATS+.25),shadow=.35,edge=.9,sat=.80,flat=.10,flatcol=(.34,.33,.30))
    if -3<=i<0:
        for y,x,H in sorted(hats): S.sprite(K+'hat_of_order.png',x,y-H*(.98+{-3:.85,-2:.45,-1:.16}[i]),w=.24*H,anchor=(.5,1),edge=.85,shadow=.3,shadow_blur=5,flat=.10,flatcol=(.34,.33,.30))
def near(S,t,p):
    i=int(math.floor((p-HATS)*8+1e-4))
    if t>=CE: return
    for n,x,y,H,fl,k in NEAR:
        ground(S,x,y+2,200,22,.5); S.crowd.draw([(x,y,H*((.95,1.02,1.)[i] if 0<=i<3 else 1.),'look_up' if -3<=i<0 else 'stand' if i>=0 else 'point','shock' if -3<=i<0 else 'calm' if i<0 else 'blink' if i==1 else 'order',fl,0,dict(who=n,id=k,rate=.8,order=i>=0))],min(p,HATS+.25),shadow=.42,shadow_blur=10,shadow_off=(6,9),edge=.9)
        if -3<=i<0: S.sprite(K+'hat_of_order.png',x,y-H*(.98+{-3:.85,-2:.45,-1:.16}[i]),w=.24*H,anchor=(.5,1),edge=.85,shadow=.3,shadow_blur=5)
def bgrow(S,z=700):
    V=S.V; S.sprite(V['sky'],0,-560,w=2900,anchor=(.5,0),z=z,bright=.9); 
    for x in(424,-424,962,-962): S.sprite(C+'town3.png',x,-52,w=505,anchor=(.5,1),z=z,flat=.14,flatcol=valley.HAZE)
    S.sprite(C+'castle.png',0,-46,h=400,anchor=(.5,1),z=z,flat=.08,flatcol=valley.HAZE)
    S.sprite(P6+'parade.png',-1100,-118,w=2200,anchor=(0,0))
    for n,k in(('row_c',13.5),('row_b',9.5),('row_a',6.5)):
        x,y,s=gq(PT/2+42,k); q=344*330/236*s/dict(row_a=210,row_b=180,row_c=150)[n]
        for sg in(1,-1): S.sprite(P6+n+'.png',sg*x,y+12*q,scale=q,anchor=(0,1),flip=sg<0,shadow=.3,shadow_blur=7,shadow_off=(0,5))
def parade(S,t):
    p=step(t)
    if t<CE: S.camera(x=96,y=88,zoom=1.24)      # near enough to see every face; the camera stands still
    else: u=smooth((t-STROKE-.25)/.5); S.camera(x=lerp(648,628,u),y=lerp(92,22,u),zoom=lerp(3.35,5.1,u))      # only her, and him, and him, and him. When the poppy is gone we go to her face, and stay
    bgrow(S); citizens(S,t,p); canvases(S,t,p)
    near(S,t,p)
    for n,c in FRONT:
        x=gq(c*PT,.55)[0]
        if n=='painter': easel(S,t,p,x-6)
        elif t>=CE: continue
        person(S,n,x,t,p)
    for n,x,y,h,tb,hx,hy,hs in(('swan1',4,512,124,HATS,-22,-116,.20),('lamb1',-452,536,104,HATS,-50,-90,.19)):
        u=p-tb; on=u>=0; i=int(math.floor(u*8+1e-4)); sq=(.82,1.06,.98)[i] if 0<=i<3 else 1.; ground(S,x,y,h*1.3,16,.4); S.sprite(K2+n+'.png',x,y,h=h*sq,anchor=(.5,1),flip=(int(p*1.1)%2==1) if not on else False,rot=2.5*sin(p*4) if not on else 0,shadow=.35,shadow_blur=8,shadow_off=(5,7)); hp,(kx,ky)=hatpos(u,200)
        if hp is not None: g=mat(x+hx,y+hy*sq,-4,hs*kx,hs*ky,174,180); g[1,2]+=hp; S.sprite_m(K+'hat_of_order.png',g,edge=.85,shadow=.4,shadow_blur=6,rim=.3)
# ---------------------------------------------------------------- the flower
def lens(P,part,px,py,tx,ty,h,**k):
    """draw position that puts pixel (px,py) of a part at stage (tx,ty)"""
    x,y=P.point(P.solve(0,0,h,**k),part,px,py); return tx-x,ty-y
FB=404
def stem(L,bend,n=26,a0=0.,x=0.,y=FB):
    """points of the stem from the ground up. bend 1: thoroughly crooked, 0: a ruled line"""
    s=np.linspace(0,1,n); th=bend*(1.22*np.sin(6.0*s**.86)+.42*s**3)+a0; d=L/(n-1); xs=x+np.concatenate([[0],np.cumsum(np.sin((th[1:]+th[:-1])/2))])*d; ys=y-np.concatenate([[0],np.cumsum(np.cos((th[1:]+th[:-1])/2))])*d; return np.stack([xs,ys],1),th
def drawstem(S,P,th,w=17,v0=0.,v1=1.,sh=0.):
    n=np.stack([np.cos(th),np.sin(th)],1); q=np.stack([P-n*w/2,P+n*w/2],1)[::-1]; v=np.linspace(v0,v1,len(P)); uv=np.stack([np.stack([np.zeros(len(P)),np.ones(len(P))],1),np.stack([v,v],1)],-1)
    S.mesh(C+'poppy_stem.png',q+np.array([14,10]),np.zeros((len(P),2)),uv=uv,opacity=.28); S.mesh(C+'poppy_stem.png',q,uv=uv)
DUSK=dict(TI=dict(tint=(.97,.90,.84),edge=.85),CL=dict(tint=(.95,.88,.82)))
def arm(S,hx,hy,ha,k,part,sho,l1,l2,q=.5,mirror=False,TI={},CL={}):
    """his arm: upper arm (part 'up', drawn before his body, so that it comes from behind the chest where the shoulder is), hand and forearm ('back'), the fingers in front of what he holds ('front').
    The hand holds what runs through (hx,hy); ha its angle; k fingers are open (0 to 4). mirror: it reaches to the right"""
    F_=np.diag([-1.,1.,1.]) if mirror else np.eye(3); hx,ha=(-hx,-ha) if mirror else (hx,ha); sx,sy=(-sho[0] if mirror else sho[0]),sho[1]; g=mat(hx,hy,ha,q,q,340,360); o=-1 if mirror else 1
    if part=='front':
        if k<4: S.sprite_m(C+f'hf{k}.png',F_@g,shadow=.42,shadow_blur=5,shadow_off=(-3*o,6),**TI)
        return
    c,s=math.cos(math.radians(ha)),math.sin(math.radians(ha)); z=q/.5; wx,wy=hx+(144*c-151*s)*z,hy+(144*s+151*c)*z; vx,vy=wx-sx,wy-sy; d=math.hypot(vx,vy); m=min(1.,(l1+l2-2)/d); D=d*m; u=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(0,l1*l1-u*u)); ux,uy=vx/d,vy/d; ex,ey=sx+ux*u+uy*h,sy+uy*u-ux*h
    if part=='up': S.sprite_m(C+'sl_up2.png',F_@mat(sx,sy,math.degrees(math.atan2(-(ex-sx),ey-sy)),z/1.5,l1/600./1.5,165,150),shadow=.5,shadow_blur=22,shadow_off=(-12*o,20),**CL); return
    S.sprite_m(C+f'hb{k}.png',F_@g,shadow=.5,shadow_blur=14,shadow_off=(-8*o,14),**TI)
    S.sprite_m(C+'sl_fore2.png',F_@mat(ex,ey,math.degrees(math.atan2(-(wx-ex),wy-ey)),z/1.5,math.hypot(wx-ex,wy-ey)/360./1.5,165,150),shadow=.5,shadow_blur=16,shadow_off=(-9*o,16),**CL)
def limb(x0,y0,a0,a1,L,n=12):
    """a cut flower's stem from its end (x0,y0), its angle running from a0 to a1"""
    tr=lerp(a0,a1,np.linspace(0,1,n)); d=L/(n-1); return np.stack([x0+np.concatenate([[0],np.cumsum(np.sin((tr[1:]+tr[:-1])/2))])*d,y0-np.concatenate([[0],np.cumsum(np.cos((tr[1:]+tr[:-1])/2))])*d],1),tr
FINGERS=(2,3,4)
def lastline(S,t,k):
    if t<LINE or k<=0: return
    u=ease_io((t-LINE)/.26,2.); d=ease_io((t-LINE-.08)/.28,2); y0=stem(620,0.)[0][11][1]-10; ya,yb=lerp(y0,600,d),lerp(y0,-600,u); q=smooth((t-LINE-.12)/.24); gold(S,(0,ya),(0,yb),9,9,z=0,glow=1.5,opacity=k*(1-q))
    if ya-yb>2: S.sprite(S.goldline,0,(ya+yb)/2,w=63,sy=(ya-yb)/(8*63/64),anchor=(.5,.5),opacity=k*(.55+.45*q),emit=.8*q,blend='add')      # the line as scene 7 begins with it
def close(S,t):
    p=step(t); S.camera(); V=S.V; dusk=(.62,.56,.62)
    S.sprite(V['sky'],0,-640,w=2600,sy=1.65,anchor=(.5,0),tint=(.50,.46,.60),z=2000)      # stretched down to the trees: it shows in the gaps of the town
    for x in(-1200,-600,0,600,1200): S.sprite(C+'town3.png',x,-6,w=562,anchor=(.5,1),z=1200,tint=dusk,flat=.30,flatcol=(.34,.30,.38))
    S.sprite(P6+'flower.png',-1100,-58,w=2200,anchor=(0,0),tint=(.80,.74,.66)); 
    for sg in(1,-1): S.sprite(P6+'row_a.png',0,42,scale=1.05,anchor=(0,1),flip=sg<0,tint=(.60,.58,.56),flat=.12,flatcol=(.3,.26,.32))
    glowp=np.array([[0,20.],[0,FB]]); S.points(glowp,[[1500,1150],[1100,300]],[(.30,.22,.10,0.),(.34,.26,.12,0.)],blend='add')
    # how crooked
    BEND=[(CF,1.),(PULL,.70),(PULL+.125,.34),(PULL+.25,.06),(PULL+.375,0.)]; g=1.; bend=1.
    for a,b in BEND:
        if p>=a: bend=b
    sway=0 if p>=GRAB else .05*sin((p-CF)*5); snap=p>=SNAP; LEN=620
    fb=min(1,g*1.5); ground(S,8,FB+2,430*fb,36,.55)
    head=lambda x,y,r,k=1.,sy=1.:S.sprite(C+('poppy_head3.png' if p>=PETAL else 'poppy_head2.png'),x,y,h=292*k,rot=r+HR,sy=sy,anchor=(.47,.5),shadow=.45,shadow_blur=16,shadow_off=(14,16),bright=1.06)
    HR=65.; W=22; HK=112     # stem width; distance from the stem's end to the heart of the flower
    leaf=lambda Pt,a,k:S.sprite(C+'leaf2.png',Pt[0]+3,Pt[1],scale=.46*k,rot=math.degrees(a)-6,anchor=(.09,.97),shadow=.3,shadow_blur=8,shadow_off=(8,9))
    top=lambda Pt,a,k=1.,sy=1.:head(Pt[0]+HK*.55*k*math.sin(a),Pt[1]-HK*.55*k*math.cos(a),math.degrees(a),k,sy)
    i=int(round((p-COME)*8)); off=([1150,740,400,170][i] if i<4 else 90 if p<PULL else 45 if p<PULL+.125 else 0) if p>=COME else 0.      # he stoops over it from the right, and leans in when he pulls
    lastline(S,t,1.)      # it rises behind him, behind the hand, out of the cut stem
    # first where everything is, then the pictures from back to front
    AR=dict(DUSK,sho=(424.+off,166.),l1=250.,l2=262.); ha=None
    if not snap:
        P,th=stem(LEN*g,bend+sway); G_=P[-11]; j=int(round((p-GRAB+.25)*8))
        if p>=GRAB-.25: ha=(G_[0]+{0:270,1:70}.get(j,0),G_[1]+{0:300,1:40}.get(j,0),{0:26,1:4}.get(j,math.degrees(th[-11])*.42),4 if j<2 else 0)      # the open hand comes up, then closes round the stem
    else:
        i=int(round((p-SNAP)*8)); P,th=stem(LEN,0.); m=12; bx,by=P[m-1]
        jx,jy,a=[(60,-60,13),(130,-94,17),(132,-84,17),(140,-88,19),(139,-87,18.5)][min(i,4)]; a=math.radians(a); lp=[0,.05,.18,.42,.72,.98,.86,.92][min(i,7)]; n=12; s_=np.linspace(0,1,n); L_=LEN*(26-m)/25; k=0 if p<OPEN else FINGERS[min(2,int(round((p-OPEN)*8)))]; j=int(round((p-FREE)*8))
        tr=a-lp*np.clip((s_-.42)/.45,0,1)**1.2-.05*min(k,3)*s_; d=L_/(n-1); x0,y0=bx+jx,by+jy
        R_=np.stack([x0+np.concatenate([[0],np.cumsum(np.sin((tr[1:]+tr[:-1])/2))])*d,y0-np.concatenate([[0],np.cumsum(np.cos((tr[1:]+tr[:-1])/2))])*d],1); ha=[R_[2][0],R_[2][1],math.degrees(a),k]; flat=1.; hx0,hy0=R_[-1][0]+HK*.55*math.sin(tr[-1]),R_[-1][1]-HK*.55*math.cos(tr[-1])
        ps=math.radians(math.degrees(tr[-1])+HR); px0,py0=hx0-16*math.cos(ps)-91*math.sin(ps),hy0-16*math.sin(ps)+91*math.cos(ps)      # where the lowest petal sits on the flower
        if k>=2 and j<0:      # the fingers let go: it leans over at once, round the place where they held it
            n_=1 if k==2 else 2; tl=(.16,.46)[n_-1]; c_,s_n=math.cos(-tl),math.sin(-tl); g_=R_[2].copy(); v_=R_-g_; R_=np.stack([v_[:,0]*c_-v_[:,1]*s_n,v_[:,0]*s_n+v_[:,1]*c_],1)+g_+np.array([-7.,14.])*n_*n_; tr=tr-tl
        if j>=0:      # it is free: it tips over to the left, falls, and lies still on the tile beside its petals
            R_,tr=limb(*((40,84,-.55,-1.75),(-60,250,-.90,-1.90),(-150,452,-1.12,-1.62),(-150,440,-1.16,-1.70),(-150,452,-1.12,-1.62))[min(j,4)],L_); flat=(1.,.92,.66,.76,.70)[min(j,4)]; e=(.25,.6,1.)[min(j,2)]; ha[0]+=(16,30,26)[min(j,2)]; ha[1]+=(-10,-2,6)[min(j,2)]; ha[2]=(12,4,2)[min(j,2)]; gnd=e
        hc=(R_[-1][0]+HK*.55*math.sin(tr[-1]),R_[-1][1]-HK*.55*math.cos(tr[-1]))
        ha=tuple(ha)
    if p>=COME:       # the Fool, very large. Three feelings, one after the other: annoyed (the Compass has him) | his own eyes, sorry | the gold comes back, nothing
        hh=3750; fc,sw=pick(p,[(0,('angry',{'eyes':'gold'})),(SAD,('sad',{'eyes':'left'})),(GOLD,('blank',{'eyes':'goldwide','brows':'flat','mouth':'flat'}))]); hd,cr,ea=pick(p,[(0,(4,-14,6)),(PULL,(8,-10,6)),(SNAP,(6,-10,0)),(SAD,(-5,-30,-10)),(GOLD,(4,16,0))])
        pose=dict(head=hd,torso=-6,crest=cr,earL=ea,earR=10 if ea==-10 else 0,armR=-30,armL=-20,tasL=0,tasR=0)
        ox,oy=lens(S.fool,'head',573,900,640+off,-28-off*.16,hh,pose=dict(torso=-6),rot=-8,jitter=0); lit=(clamp((p-BLANK)/.125+.5) if p<GOLD+.25 else .4) if p>=BLANK else 0.
        if ha is not None: arm(S,*ha,'up',**AR)      # out from behind the chest, where his shoulder is
        M=S.fool.draw(ox,oy,hh,t=t,pose=pose,rot=-8,jitter=0 if p>=COME+.5 else .5,face=fc,swap=sw,show=('crown',),hide=('armL','foreL','foreLo','handL','tasA'),shadow=.6,shadow_blur=60,shadow_off=(-46,40),tint=(.95,.88,.82),parts_fx={'eyes':dict(emit=0 if SAD<=p<GOLD else .4),'crown':dict(gild=.82*lit,emit=.25*lit,tint=tuple(q*(1-lit)+r*lit for q,r in zip((.95,.88,.82),(1.10,.90,.66))))})
        if BLANK+.125<=p<GOLD: S.sprite_m('assets/cut/fool/motley/eyes_goldwide.png',M['eyes'],crop=(0,0,1,(.46,.64)[min(1,int(round((p-BLANK-.125)*8)))]),emit=.5)      # the crown lights up, and the gold runs down out of it over his own eyes
    if not snap:
        leaf(P[8],th[8],g)      # behind his wrist, before and after it breaks
        if ha: arm(S,*ha,'back',**AR)
        drawstem(S,P,th,W); top(P[-1],th[-1],1.,1.); S.sprite(C+'poppy_foot.png',4,FB+16,scale=.46,anchor=(.462,.965),shadow=.4,shadow_blur=10,shadow_off=(8,8))
        if ha: arm(S,*ha,'front',**AR)
    else:
        if j>=0: ground(S,-470,472,330*gnd,60*gnd,.5*gnd)
        drawstem(S,P[:m],th[:m],W,1-(m/26),1.); leaf(P[8],th[8],1.)
        S.draw2d(lambda c:[c.drawPath(skia.Path.Polygon([skia.Point(a*22-13,2),skia.Point(a*22-7+e,-h_),skia.Point(a*22-1,2)],True),skia.Paint(AntiAlias=True,Color=q)) for a,e,h_,q in((0,2,20,0xFFA9AE62),(.45,-3,30,0xFF7F8A45),(.8,4,15,0xFFC6C98A))],key='frayed',w=80,h=80,x=bx,y=by+7)
        def petals():
            v=p-PETAL      # the lowest petal lets go of the flower, falls and lies still
            if v<0: return
            e=min(1,v/.625); x_,y_=-235.,FB+52; X_=lerp(px0,x_,e)+38*sin(e*2*math.pi)*(1-e); Y_=lerp(py0,y_,e**1.5); ground(S,X_,y_+10,130*e,14,.4*e); S.sprite(C+'petal3.png',X_,Y_,scale=.869,sy=lerp(1.,.55,e**3),rot=math.degrees(ps)-75*e+18*sin(e*6)*(1-e),shadow=.4,shadow_blur=8,shadow_off=(6+10*(1-e),8+30*(1-e)),bright=1.06)
        bloom=lambda:(drawstem(S,R_,tr,W,0.,1-(m/26)),head(hc[0],hc[1],math.degrees(tr[-1]) if j<2 else -24-HR+20,1.,flat))
        if j>=0: petals()
        if j>=2: bloom()      # on the ground: behind the leaves and behind his arm
        S.sprite(C+'poppy_foot.png',4,FB+16,scale=.46,anchor=(.462,.965),shadow=.4,shadow_blur=10,shadow_off=(8,8)); arm(S,*ha,'back',**AR)
        if j<2: bloom()
        if j<0: petals()
        arm(S,*ha,'front',**AR)
    # night comes down on everything but the line
    dk=smooth((t-NIGHT)/.32)
    if dk>0: S.draw2d(lambda c:c.drawRect(skia.Rect.MakeXYWH(-980,-560,1960,1120),skia.Paint(Color=0xFF060407)),key='night',screen=True,opacity=dk); lastline(S,t,dk)
def inner(t):
    """seconds of the scene -> seconds of the action. HOLDS: at this action time everything stands still for so long (director, 15:20: the painter's tear and his own eyes were over too soon)"""
    for a,d in HOLDS:
        if t>a: t=max(a,t-d)
    return t
def draw(S,t):
    t=inner(t); k=smooth((t-2)/5.5); j=smooth((t-.45)/1.2)      # j: from scene 5's print to this one
    S.post.update(paper=lerp(.34,.28,j),vig=lerp(.32,.26,j),sat=lerp(1.06,1.07,j),contrast=lerp(1.11,1.05,j),expo=lerp(1.,1.05,j),bloom=lerp(.35,.55,j),gain=(1+.035*k,1.,1-.10*k))
    if t<CD: wide(S,t)
    elif t<CF: S.post.update(gain=(1.045,1.,.90),vig=.28,expo=1.07); parade(S,t)
    else: n=smooth((t-NIGHT)/.32); S.post.update(gain=(1.04,.98,.90),expo=1.05,vig=.50*(1-n)+.05,paper=.30*(1-.8*n)); close(S,t)
