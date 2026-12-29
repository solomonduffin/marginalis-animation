"""The hidden events of the flight (research/pass3/chaos_plan.md, H5) as real figures of kit/gags.py at their own place in the 3D land.
TABLE: (number, from second, to second, way s, sideways u, height above the ground, function(S,x,y,h,t,look), h in men). The function gets stage units; look = tint and haze of the place."""
import math,numpy as np
from kit import step,keys,rnd,Puppet,pick
from kit import gags as G
import flight as F
N='knitter official queue umbrella goose door cloth washerman painter fish sow nest rabbits'
sm=lambda a,b,x:float(F.sm(a,b,x))
def setup(S):
    G.setup(S,N); S.wred3=Puppet(S,'assets/cut/s24/red3_rig')
def mice(S,x,y,h,t,L):
    """R7: out of the burning hay in a line, each with a lit straw, like a procession at Candlemas"""
    p=step(t)
    for i in range(8):
        X=x+i*h*.92-(t-5.2)*h*1.3; Y=y+4*math.sin(i*1.1)*h/60-abs(math.sin(p*9+i))*h*.07; S.sprite('assets/cut/demons3/kk_rat_robe.png',X,Y,h=h,anchor=(.5,1),flip=False,rot=3*math.sin(p*9+i),**{**L,'edge':.9}); S.sprite('assets/plates/s30/flame%d.png'%(i%4),X-h*.30,Y-h*.72,h=h*.62,anchor=(.5,1),tint=(1.3,1.05,.7),emit=.5)
def eye(S,W,t):
    """R15: what looked like the moon in the ice shuts, and opens: an eye. It lies in the ice (drawn on the ground)"""
    s,u,r=91.2,-1.2,1.35; v=t-6.75; n='shut' if .30<v%1.1<.55 else 'half' if .2<v%1.1<.65 else 'us'; c=[]
    for ds in(1,-1):
        q=[]
        for du in(-1,1): X,Z=F.at(s+ds*r*1.0,u+du*r); a=W.project((X,float(F.height(np.array(s+ds*r),np.array(u+du*r)))+.03,Z)); q.append(a)
        c.append(q)
    if min(a[2] for q in c for a in q)<1.: return
    P=np.array([[[a[0],a[1]] for a in q] for q in c]); g=np.linspace(0,1,9); M=np.array([[ (P[0,0]*(1-i)+P[0,1]*i)*(1-j)+(P[1,0]*(1-i)+P[1,1]*i)*j for i in g] for j in g]); S.mesh(f'assets/cut/s10/six_eye_{n}.png',M,tint=(.42,.60,.95),opacity=.62)
def ash(S,x,y,h,t,L):
    """R12: the older man of winter with his open hand; a flake of ash comes down into it"""
    k=sm(6.5,7.2,t); q=dict(torso=-3,armN=ARM_,head=-6 if k>=1 else 6); M=S.wred3.draw(x,y,h,t=t,pose=q,hide=('bundle','armO','beltk','armU','hook','armD'),seed=4,**{a:v for a,v in L.items() if a!='edge'}); hx,hy=S.wred3.point(M,'armN',92,76)
    S.points([(hx+h*.12*math.sin(k*9)*(1-k),hy-h*.75*(1-k))],[h*.10],(1.5,1.55,1.7,1.))
ARM_=(-14,8,2,.95,1)
def L_door(t): return 'run' if t<9.6 else 'hang'
def TABLE(S,t):
    import places as P
    g=lambda f,*a,**k:(lambda S,x,y,h,t,L:f(S,x,y,h,t,*a,**{**k,**L}))
    return [
     ('R4',4.3,6.0,F.CS(t)+1.8+3.2*(t-4.6),F.CU(t)+1.9,0,g(G.sow,'run',riders=2,flip=True),.95),
     ('R5',2.2,4.1,44.6,-4.3,.05,lambda S,x,y,h,t,L:G.fish(S,x,y,h,t,'toe' if t<2.85 else 'pour' if t<3.2 else 'sit',u=min(1.,max(0.,(t-2.85)/.35)) if 2.85<=t<3.2 else None,**L),1.0),
     ('R7',4.2,6.0,63.5,-2.2,0,mice,.34),
     ('R12',5.9,7.7,87.4,2.3,0,ash,1.55),
     ('R13a',6.2,8.2,92.6,3.3,0,lambda S,x,y,h,t,L:G.longneck(S,x,y,h,t,'shiver',scarf=.33,flip=True,**L),2.2),
     ('R13b',6.2,8.2,92.7,2.0,0,g(G.knitter,'hold',rows=22),1.45),
     ('R14',6.0,7.6,85.6,5.2,0,g(G.umbrella,'under'),1.25),
     ('R16',8.1,10.4,P.house(t)[0]-1.3+2.2*sm(8.8,9.2,t),P.house(t)[1]-2.05+1.8*sm(8.8,9.3,t),0,lambda S,x,y,h,t,L:G.door(S,x,y,h,t,L_door(t),flip=False,**L),1.3),
     ('R17',7.6,9.6,108.4,-4.6,0,lambda S,x,y,h,t,L:G.painter(S,x,y,h,t,'chin' if t>8.6 else 'paint',canvas='sitter',sitter=1.05,flip=True,**L),1.6),
     ('R18',8.4,11.6,128.5+.6*(t-9),8.6-.5*(t-9),1.4+.25*math.sin(t*2),g(G.nest,'ark'),4.2),
     ('R22',9.7,11.,F.CS(t)+7*(t-10.)*1.25-2.4,2.9,.05,g(G.goose,'run'),1.05),
     ('R23',8.4,13.6,F.CS(min(t,10.6))+13.+1.1*max(0,t-10.6),-6.2-1.2*max(0,t-10.6),0,g(G.cloth,'walk'),1.7),
    ]
def near(S,W,t):
    """R19, R20, R21: what hangs on the hollow giant"""
    return []
def look(t,z,cold):
    f=(1-math.exp(-(z/(21. if cold else 60.))**1.4))*.8; return dict(tint=(.74,.80,.98) if cold else (1.02,.88,.82),flat=f,flatcol=(.10,.13,.25) if cold else (.16,.06,.05),shadow=.3)
def actors(S,W,t,scr,go):
    M=[]
    for n,a,b,s,u,y,fn,h in TABLE(S,t):
        if not a<=t<b: continue
        x,yy,z=scr(s,u,float(F.height(np.array(float(s)),np.array(float(u))))+y)
        if z<.75 or z>70 or abs(x)>1250+h*W.foc/z: continue
        k=W.foc/z; L=look(t,z,77<s<95.5); o=min(1.,(z-.75)/.08); L=dict(L,opacity=o) if o<1 else L; M.append((z,go(lambda fn=fn,x=x,yy=yy,h=h,k=k,L=L:fn(S,x,yy,h*k,t,L))))
    if 6.0<t<7.9:
        z=W.project((*[F.at(91.2,-1.2)[0]],0,F.at(91.2,-1.2)[1]))[2]
        if z>1.2: M.append((z+1.4,go(lambda:0))); M.append((z-.2,lambda:(S.camera(0,0,0),eye(S,W,t))))
    # the hollow giant: his plane in the world is s=GIANT, u from -13.4
    if t>10.2:
        def pl(u,y,ds=-.15): return scr(F.GIANT+ds,u,y)
        def gi():
            a,b=pl(-9.3,9.6),pl(-2.2,5.4); k=W.foc/a[2]; L=look(t,a[2]*.55,False); G.washing(S,(a[0],a[1]),(b[0],b[1]),1.7*k,t,'shirt cap imp robe sheet cap',**L)
            c=pl(-19.55,1.55); kk=W.foc/c[2]; st='play' if t<11.15 else 'look' if t<11.85 else 'curtain'; G.rabbits(S,c[0],c[1],2.3*kk,t,st,u=min(1.,max(0.,(t-11.85)/.6)) if st=='curtain' else None)
        z=W.project((float(F.at(F.GIANT,-13.4)[0]),2.,float(F.at(F.GIANT,-13.4)[1])))[2]
        if z>2: M.append((z-.3,go(gi)))
    if t>10.3:      # R19: the same queue as everywhere, in good order, between its ropes, before the mouth of hell; every head follows the statue
        H=lambda s,u:float(F.height(np.array(float(s)),np.array(float(u)))); L_=[(145.6,-6.6),(144.6,-10.5),(144.2,-14.5),(143.4,-19.5)]
        q=[scr(s,u,H(s,u)) for s,u in L_]; z=q[1][2]
        if min(a[2] for a in q)>2.5:
            def que():
                k=W.foc/z; L=look(t,z*.4,False); L={**L,'tint':(1.25,1.12,1.05)}; ss,su,sy=F.statue(t); X=scr(ss,su,sy)[0]; G.queue(S,[a[:2] for a in q],1.75*k,t,'stand',look=X,**L); G.official(S,q[0][0]+1.1*k,q[0][1]+.1*k,1.9*k,t,'let' if t>11.05 else 'stop',flip=True,**L)
            M.append((z,go(que)))
    return M
