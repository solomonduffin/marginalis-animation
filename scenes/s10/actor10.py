"""s10: a copy of scenes/s09/actor.py (24 Dec, 14:50), so that he is the same figure in both scenes. Only the check without the GPU is new.
The king of the wide shots, an actor on two legs. His robe has real sleeves (build_king.py), his feet and hands go where they are told, the skirt and the cape blow. Head, legs, hands and forearms are the shared Fool.
All places are screen units for a figure 372 high, measured from the point (x,y) on the floor under him. L and R are HIS sides: facing right (flip) his left arm and leg are on the right of the screen."""
import numpy as np, math
from kit import *
KD='assets/cut/s09/king'
ALL=('footL','footR','hips','torso','legR','shinR','legL','shinL','head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown','foreLo','foreRo','slUL','slFL','slUR','slFR')
LEG=('legR','shinR','footR','legL','shinL','footL'); AR=dict(L=('foreLo','slFL','slUL'),R=('foreRo','slFR','slUR')); HEAD=('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown')
ANK=(146.,838.); HEEL=(-128.,300.); PALM=(214.,560.); FIST=(214.,452.)
def _two(S,E,W,T,out):
    A,B=np.hypot(*(E-S)),np.hypot(*(W-E)); d=T-S; D=min(max(np.hypot(*d),abs(A-B)+1),A+B-.3); g=math.atan2(d[1],d[0]); k=math.acos(np.clip((A*A+D*D-B*B)/(2*A*D),-1,1)); f1=g+out*k; e=S+A*np.array([math.cos(f1),math.sin(f1)]); w=S+D*np.array([math.cos(g),math.sin(g)]); f2=math.atan2(*(w-e)[::-1]); r1=f1-math.atan2(*(E-S)[::-1]); r2=f2-math.atan2(*(W-E)[::-1]); n=lambda v:(math.degrees(v)+180)%360-180; return n(r1),n(r2-r1)
INK='''uniform sampler2D g; uniform vec2 px,Ld; uniform float w,lit,sh,vio; uniform vec3 hot,cool,inkc,mul;
vec4 image(vec2 p){ vec2 u=vec2(p.x*R.y/R.x,p.y)*.5+.5; vec4 c=texture(g,u); float mx=c.a,mn=c.a; for(int i=0;i<16;i++){ float a=6.2832*float(i)/16.; vec2 d=vec2(cos(a),sin(a))*px; mx=max(mx,texture(g,u+d*w).a); mn=min(mn,texture(g,u+d*w*1.25).a); }
 if(mx<.004) return vec4(0.); vec3 k=c.rgb/max(c.a,1e-3)*mul; float e=0.,s=0.; for(int i=1;i<=6;i++){ float q=float(i); e+=1.-texture(g,u+Ld*px*w*1.5*q).a; s+=1.-texture(g,u-Ld*px*w*3.6*q).a; } e/=6.; s/=6.;
 k*=mix(vec3(1.),cool,sh*(.10+.90*s)); k+=hot*lit*pow(e,1.3)*(.35+k); k=mix(inkc,k,smoothstep(.15,.95,mn)*.86+.14); return vec4(mix(inkc,k,smoothstep(.2,.9,c.a)),mx); }'''
def actor(S,t,x,y,q,h=372.,face='wonder',swap=None,flip=True,wind=.4,dim=(1,1,1),capes=((60,.95,.86),),wave=.7,front='L',gripL=False,gripR=False,hs=1.25,es=1.34,ms=1.35,seed=2,eyes=.2,light=(1.,.2),lit=0.,shade=0.,hot=(1.5,.75,1.3),cool=(.42,.34,.62),hold=None,after=None):
    """q: hx,hy (hip moved right, down) lean head crest fL fR (feet) hL hR (hands) sk (skirt angle) fw (flare) ls (length of the skirt). hold(fists): paints what the hands hold, between arms and fists. Returns {'L':(x,y),'R':(x,y)}"""
    if not hasattr(S,'kingP'): S.kingP=Puppet(S,KD); S.kingP.parts['mouth']['faces']['grit']='../../s10/mouth_grit.png'; S.gown=S.tex(KD+'/gown.png'); S.cape=S.tex('assets/cut/s09/cape.png')
    P=S.kingP; p=step(t); s=h/3130.; k=h/372.; fx=-1 if flip else 1; o=np.array([x,y]); G=lambda v:o+np.array(v,float)*k
    ps=dict(add(dangle(t,.8+.9*wind,1.5),dict(crest=q.get('crest',0)))); ps={a:b for a,b in ps.items() if a in ALL}; ps['hips']=(0,q.get('hx',0)*k/s*fx,q.get('hy',0)*k/s); ps['torso']=q.get('lean',0)*fx; ps['head']=((q.get('head',0)-q.get('lean',0)*.55)*fx,0,0,hs,hs); ps['eyes']=(0,0,0,es,es); ps['brows']=(0,0,-14*(es-1)*5,es,es); ps['mouth']=(0,0,0,ms,ms)
    zero={**ps,**{n:0 for n in ('legL','shinL','legR','shinR','footL','footR','slUL','slFL','slUR','slFR','foreLo','foreRo')}}; sh_=lambda d,a: (a,*q.get('s'+d,(0,0))); zero['slUL']=sh_('L',0); zero['slUR']=sh_('R',0); M=P.solve(x,y,h,zero,flip,0,1.,0.); pt=lambda n,v: np.array(P.point(M,n,*v)); pv=lambda n:P.parts[n]['pivot']
    def foot(a): r=math.radians(a); c,q_=math.cos(r),math.sin(r); return np.array([(HEEL[0]*c-HEEL[1]*q_)*s*fx,(HEEL[0]*q_+HEEL[1]*c)*s])      # from the ankle to the middle of the sole
    for d in 'LR':
        kn=q.get('k'+d,1.); r1,r2=_two(pt('leg'+d,pv('leg'+d)),pt('shin'+d,pv('shin'+d)),pt('shin'+d,ANK),G(q['f'+d])-foot(q.get('t'+d,0.)),fx*kn); ps['leg'+d],ps['shin'+d]=r1*fx,r2*fx; ps['foot'+d]=(24.+q.get('t'+d,0.))-(r1+r2)*fx
        gr=dict(L=gripL,R=gripR)[d]; r1,r2=_two(pt('slU'+d,pv('slU'+d)),pt('slF'+d,pv('slF'+d)),pt(f'fore{d}o',FIST if gr else PALM),G(q['h'+d]),q.get('e'+d,(1. if (d=='L')==flip else -1.))); ps['slU'+d]=sh_(d,r1*fx); ps['slF'+d]=ps[f'fore{d}o']=r2*fx
    M=P.solve(x,y,h,ps,flip,0,1.,1.,seed,t); at=lambda n,v: np.array(P.point(M,n,*v))
    # the gown as a sheet of cloth: stiff to the belt, then it hangs, blows and swings
    rows=np.concatenate([np.linspace(0,860,8),np.linspace(910,1950,22)]); cols=np.linspace(0,1256,15); T=M['torso']; m2=lambda u,v:(T@np.stack([(u-587)*1.03+328,(v-51)*1.03+97,np.ones_like(u)]))[:2].T
    ca=np.interp(rows,[0,860,1950],[520,500,560]); c0=m2(ca,rows); ax=(m2(ca+1,rows)-c0); ax0=ax[0]; dn=(c0[7]-c0[6])/(rows[7]-rows[6]); a0=math.atan2(dn[1],dn[0]); a1=math.radians(90-q.get('sk',0)); pts=[]; c=c0[7].copy(); fw=q.get('fw',.12); ls=q.get('ls',1.); L0=np.hypot(*dn)
    for i,r in enumerate(rows):
        if i<=7: C=c0[i]; X=ax0
        else:
            u=(r-860)/1090; an=a0+(a1-a0)*min(1,u*1.7)**.8+math.radians(9*wave*u*math.sin(p*9-u*4.2)); c=c+(r-rows[i-1])*L0*ls*np.array([math.cos(an),math.sin(an)]); C=c; X=np.array([math.sin(an),-math.cos(an)])*L0*(1+fw*u*2)*(fx)
        w=(cols-ca[i]); pts.append(C[None]+w[:,None]*X[None])
    pts=np.array(pts); u=np.clip((rows-860)/1090,0,1)[:,None]; w=np.linspace(-1,1,15)[None]; pts=pts+np.stack([0*u*w,k*(7*wave+2)*u**2*np.sin(w*5+p*7)],-1); shd=1+.16*np.sin(w*7.5+p*3*wave)*u-.10*u
    n=at('torso',(318,110)); fx_=dict(face=face,swap=swap,flip=flip,seed=seed,parts_fx=dict(eyes=dict(emit=eyes),crown=dict(glint=.4)))
    draw=lambda names,**kk: P.draw(x,y,h,t=t,pose=ps,hide=[n for n in ALL if n not in names],shadow=.34,shadow_off=(2.5*k,4*k),shadow_blur=5*k,rim=0.,edge=.9,**{**fx_,**kk})
    f={'L':at('foreLo',FIST),'R':at('foreRo',FIST)}; crop=lambda b:dict(crop=(0,0,1,.60)) if b else {}
    fx_['parts_fx'].update(foreLo=crop(gripL),foreRo=crop(gripR))
    with S.group(keep=True) as g:
        for i,(a,b,l) in enumerate(capes): S.sprite(S.cape,n[0],n[1],h=2568*1.03*s*l,rot=-a+6*wave*math.sin(p*5.2+i*1.7),flip=(i%2==1)!=(not flip),anchor=(.47 if (i%2==0)==flip else .53,.03),tint=(.84*b,.72*b,.74*b),wave=(60*wave,900,-p*11+i*2,1),wave_pin='top',contrast=1.1,edge=.9)
        back=[d for d in 'LR' if d not in front]
        draw(('footL','footR') if q.get('feet') else LEG,bright=.92)          # feet: he crouches, the closed robe hides his legs
        for d in back: draw(AR[d][1:] if False else AR[d],bright=.86)
        S.mesh(S.gown,pts+np.array([3.,5.])*k,shade=np.zeros(pts.shape[:2]),opacity=.35); S.mesh(S.gown,pts,shade=shd)
        if hold and hold[0]=='body': hold[1](f)
        draw([n for n in HEAD],bright=1.10)
        if hold and hold[0]=='front': hold[1](f)
        for d in front: draw(AR[d])
        if hold and hold[0]=='top': hold[1](f)
        for d,gr in (('L',gripL),('R',gripR)):
            if gr: S.sprite('assets/cut/fool/motley/handR_v3.png',*f[d],scale=s*1.28,rot=q.get('g'+d,0.),flip=(d=='L')==flip,shadow=.45,shadow_off=(2*k,3*k),shadow_blur=3*k,edge=.9)
        if after: after(f)
    if getattr(S,'cpu',0): S.layer(g); return f,g
    S.shader(INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(light[0],light[1]),w=float(np.clip(1.15*S.cam[3]*k,.9,1.9)*S.ss),lit=lit,sh=shade,hot=hot,cool=cool,inkc=(.075,.035,.05),mul=tuple(dim)),opacity=1.)
    return f,g
