"""Test scene of the villagers. t 0-1 rest, 1-2 and 2-3 acting, 3-4 workers, soldiers, trumpets, 4-5 kneelers and crown, 5-7 crowd of 60, 7-8 hats of Order"""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *; from kit.puppet import Puppet
from moves import *; from crowd import Crowd,CITIZENS,WORKERS,GUARDS,TOWN
DUR=10.; BG='research/raw/book/vellum_ljs225_endleaf.jpg'; A='assets/cut/cast/'
def setup(S):
    S.V={n:Puppet(S,A+n) for n in CITIZENS+WORKERS+GUARDS+['trm_pink','trm_red','crown_bearer_pink','crown_bearer_orange','kneel_blue','kneel_red','kneel_dark','kneel_green','kneel_beard']}; S.crowd=Crowd(S,TOWN,seed=5)
def bg(S): S.sprite(BG,-30,520,w=2500,sat=.9,bright=1.02)
def row(S,L,t,y,h,x0=150,x1=1740,**k):   # stage 0,0 is the middle of the screen
    x0-=960; x1-=960; y-=540
    for i,(n,p,f,*fl) in enumerate(L):
        P=S.V[n]; x=x0+(x1-x0)*i/max(1,len(L)-1); q=dict(fl[0]) if fl else {}; hh=q.pop('h',h); q={**k,**q}; P.draw(x,y,hh,t=t,pose=p(P,hh) if callable(p) else p,face=f,seed=i,shadow=.4,rim=.4,**q)
def draw(S,t):
    bg(S); p=step(t); I=lambda P,h:IDLE(P,p,1.); up=lambda P,h:CHEER(P,p,h,rate=0,ph=1.); O=dict(show=('order',)); L5,R5=CITIZENS[:5],CITIZENS[5:]
    if t<1: row(S,[(n,None,None) for n in L5],t,520,440); row(S,[(n,None,None) for n in R5],t,1030,440)
    elif t<2: row(S,[('vil_green',up,'happy'),('vil_redlady',up,'happy'),('vil_yellow',up,'shock'),('vil_pointer',up,'happy'),('vil_orange',up,'happy')],t,540,440); row(S,[('vil_overseer',up,'angry'),('vil_redhood',up,'scared'),('vil_pilgrim',up,'happy'),('vil_pinkrobe',up,'shock'),('vil_astronomer',up,'shock')],t,1040,440)
    elif t<3: W=lambda P,h:VWALK(P,.1+p,h); K=lambda P,h:KNEEL(P,h); row(S,[('vil_green',W,None),('vil_yellow',lambda P,h:TIP_HAT(P,.5),'happy'),('vil_pointer',W,None,dict(flip=True)),('vil_redhood',W,'scared'),('vil_overseer',lambda P,h:POINT(P,p),'angry',dict(flip=True))],t,520,440); row(S,[('vil_green',K,None),('vil_yellow',K,'scared'),('vil_redlady',K,'blink'),('vil_orange',K,'sad'),('vil_pilgrim',K,None),('vil_overseer',K,'blink')],t,1030,440)
    elif t<4: row(S,[('wrk_hod',lambda P,h:VWALK(P,.1+p,h,arms=0),None),('wrk_mason',lambda P,h:WORK(P,p,'mason'),None),('wrk_crank',lambda P,h:WORK(P,p,'crank'),None),('sol_red',I,None),('sol_green',I,None)],t,540,440); row(S,[('trm_pink',up,None),('trm_red',None,None),('sol_red',lambda P,h:MARCH(P,p,h),'angry'),('sol_green',lambda P,h:MARCH(P,p,h),'order')],t,1040,440,x1=1600)
    elif t<5: row(S,[('crown_bearer_pink',None,None),('crown_bearer_orange',None,'happy')],t,520,400,x0=330,x1=1300); row(S,[(n,None,None) for n in('kneel_blue','kneel_red','kneel_dark','kneel_green','kneel_beard')],t,1030,350)
    elif t<8:
        c=pick(t,[(0,'mix'),(6,'march'),(6.5,'kneel'),(7.25,'hats')]); L=[]
        for i in range(60):
            r,k=divmod(i,15); y=330+r*215+18*rnd(i,'y'); x=90+k*124+rnd(i,'x')*46+(r%2)*40; h=90+r*4; a=dict(mix=pick(rnd(i,'a'),[(0,'walk'),(.3,'cheer'),(.55,'stand'),(.68,'look_up'),(.8,'point'),(.9,'tremble')]),march='march',kneel='kneel',hats='stand')[c]
            if c in('march','hats'): y=330+r*215; x=110+k*122
            f=dict(walk=None,cheer='happy',stand='calm',look_up='shock',point='shock',tremble='scared',march='order',kneel='sad')[a] if c!='hats' else 'order'
            L.append((x-960,y-540,h,a,f,c in('mix',) and rnd(i,'f')<.45,6.5+x*.0004 if c=='kneel' else 0))
        q=time.perf_counter(); S.crowd.draw(L,t,order=c=='hats'); S._gl.finish(); S.crowd_ms=(time.perf_counter()-q)*1000
        if os.environ.get('CROWD_MS'): print('crowd %.1f ms for %d at t=%.2f'%(S.crowd_ms,len(L),t),flush=True)
    elif t<9: row(S,[(n,None,'order',O) for n in L5],t,520,420); row(S,[(n,None,'order',O) for n in R5],t,1030,420)
    else:   # one close look, 900 px high
        n,f=[('vil_green','happy'),('vil_yellow','shock'),('vil_redhood','scared'),('sol_red','angry')][int((t-9)*4)%4]; m=['vil_bluelady','vil_rosegown','vil_overseer','trm_pink'][int((t-9)*4)%4]; S.V.setdefault(m,None) or S.V.__setitem__(m,Puppet(S,A+m)); row(S,[(n,I,f),(m,I,'order')],t,1040,880,x0=480,x1=1400)
