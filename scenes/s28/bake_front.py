"""s28, 3e: the sow from in front, whole (body, forelegs in the gallop, the head of bake_fig.py) -> assets/cut/s28/front_0,1.png; her rider from BEHIND, because he sits the wrong way round -> rider_0,1.png. python scenes/s28/bake_front.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paint import *
C='assets/cut/s28/'; PS=[(9,10,50,.45,3,.07,0),(8,4,38,.45,2,.06,0),(8,2.2,32,.55,2,.03,.36)]; W,H=1500,1650
def shade(d,P,k,off=(-.12,-.16)): return [(sum(x for x,_ in P)/len(P)*(1-k)+x*k+off[0]*120,sum(y for _,y in P)/len(P)*(1-k)+y*k+off[1]*200) for x,y in P]
for fr in(0,1):
    b=np.zeros((H,W,3),np.float32)+np.array([.42,.27,.15],np.float32); A=np.zeros((H,W),np.float32)
    def part(P,col,hi,lo,seed,hoof=None):
        global b,A
        K=mask(W,H,P,1.4); d=np.zeros((H,W,3),np.float32)+np.array(col,np.float32); a,c,s=canvas(W,H); poly(c,P,col); q=np.array(P); m=q.mean(0); poly(c,[tuple(m+(p-m)*.62+np.array([-.16,-.12])*np.ptp(q,axis=0)) for p in q],hi,.8,True,40); poly(c,[tuple(m+(p-m)*.6+np.array([.24,.22])*np.ptp(q,axis=0)) for p in q],lo,.7,True,46); d=on(d,a,s); d=strokes(d.astype(np.float32),cv2.dilate(K,np.ones((9,9))),field(d,4.,30.),PS,seed); a,c,s=canvas(W,H)
        if hoof: h=hoof; poly(c,h,(.17,.11,.09),1.); poly(c,[(np.mean([x for x,_ in h])*.5+x*.5-10,np.mean([y for _,y in h])*.5+y*.5-12) for x,y in h],(.40,.30,.24),.7,True,8); ink(c,h+[h[0]],7,ends=(.02,.02)); cx=np.mean([x for x,_ in h]); ink(c,[(cx,min(y for _,y in h)+30),(cx+2,max(y for _,y in h))],8)
        ink(c,P+[P[0]],9,ends=(.02,.02)); d=on(d,a,s); K=np.maximum(K,get(a,s)[1][...,0]); b=b*(1-K[...,None])+d*K[...,None]; A=np.maximum(A,K)
    cx=750; u=1 if fr==0 else -1
    for sd in(-1,1):      # hind feet, small, under the belly
        x=cx+sd*250; y=1330-(60 if sd==u else 0); part([(x-50,y-260),(x+50,y-260),(x+44,y),(x-44,y)],(.40,.25,.15),(.52,.34,.2),(.24,.13,.09),3,[(x-50,y-16),(x,y-34),(x+50,y-16),(x+54,y+50),(x,y+58),(x-54,y+50)])
    part([(750,330),(1010,380),(1230,560),(1310,830),(1240,1100),(1040,1260),(750,1310),(460,1260),(260,1100),(190,830),(270,560),(490,380)],(.60,.40,.22),(.86,.62,.36),(.28,.15,.10),fr+7)
    a,c,s=canvas(W,H)      # bristles of the back, a patch of mud
    for k in range(34): x=350+k*24; z=math.sin(k/33*3.14); ink(c,[(x,450-130*z),(x+(k-17)*3,370-140*z),(x+(k-17)*8,300-150*z+12*(k%3))],8,(.20,.11,.07),.95,k)
    b=on(b,a,s); A=np.maximum(A,get(a,s)[1][...,0])
    for sd in(-1,1):      # forelegs: one flies up at us, the other stands
        x=cx+sd*235
        if sd==u: part([(x-105,980),(x+105,980),(x+116,1180),(x+92,1290),(x-92,1290),(x-116,1180)],(.62,.42,.24),(.88,.66,.40),(.30,.17,.11),5,[(x-104,1225),(x,1185),(x+104,1225),(x+116,1330),(x,1356),(x-116,1330)])
        else: part([(x-100,980),(x+100,980),(x+72,1220),(x+58,1530),(x-58,1530),(x-72,1220)],(.58,.38,.22),(.82,.60,.36),(.27,.15,.10),6,[(x-70,1510),(x,1484),(x+70,1510),(x+82,1604),(x,1622),(x-82,1604)])
    print(save(C+f'front_{fr}.png',b,A,(5,(.62,.48,.32))))
# the rider seen from behind: hairy back, horns, a donkey's ears, hands thrown up, tail hanging down over her brow
W,H=1000,1300
for fr in(0,1):
    b=np.zeros((H,W,3),np.float32)+np.array([.3,.1,.08],np.float32); A=np.zeros((H,W),np.float32); y_=0 if fr==0 else 36
    ARM=lambda sd:[(500+sd*170,470),(500+sd*(300+20*fr),380-60*fr),(500+sd*(330+70*fr),250-70*fr),(500+sd*(300+80*fr),130-60*fr+20),(500+sd*(370+80*fr),120-60*fr+20),(500+sd*(420+60*fr),260-70*fr),(500+sd*(380+20*fr),450-50*fr),(500+sd*180,600)]
    R=(.62,.17,.10); RH=(.92,.42,.20); RL=(.26,.05,.07)
    for sd in(-1,1): part(ARM(sd),R,RH,RL,2); part([(500+sd*x,y) for x,y in((120,860),(300,800),(410,900),(420,1050),(330,1110),(150,1080))],R,RH,RL,4)
    a,c,s=canvas(W,H)
    for sd in(-1,1):
        hx,hy=500+sd*(335+80*fr),95-60*fr+20
        for k in range(4): e=-.9+k*.6; q=[(hx,hy+10),(hx+math.sin(e)*60,hy-math.cos(e)*55+10),(hx+math.sin(e)*86,hy-math.cos(e)*88+14)]; ink(c,q,34,(.14,.05,.04),1,ends=(.02,.1)); ink(c,q,24,(.80,.32,.17),1,ends=(.02,.1))
    b=on(b,a,s); A=np.maximum(A,get(a,s)[1][...,0])
    part([(500,390),(660,430),(720,560),(690,760),(700,960),(610,1080),(500,1100),(390,1080),(300,960),(310,760),(280,560),(340,430)],R,RH,RL,8)
    for sd in(-1,1): part([(500+sd*x,y+y_*.4) for x,y in((110,250),(210,150),(330,130),(260,230),(150,320))],R,RH,RL,9)
    part([(500,170+y_*.4),(610,200+y_*.4),(660,300+y_*.4),(630,410+y_*.4),(500,450+y_*.4),(370,410+y_*.4),(340,300+y_*.4),(390,200+y_*.4)],R,RH,RL,10); a,c,s=canvas(W,H)
    for sd in(-1,1):
        h=[(500+sd*60,205+y_*.4),(500+sd*115,120+y_*.4),(500+sd*90,30+y_*.4),(500+sd*40,-0+y_*.4+20),(500+sd*70,80+y_*.4),(500+sd*62,140+y_*.4),(500+sd*10,190+y_*.4)]; poly(c,h,(.74,.62,.42)); ink(c,h+[h[0]],7,ends=(.02,.02)); [ink(c,[(500+sd*(30+k*4),180-k*24+y_*.4),(500+sd*(75+k*3),186-k*28+y_*.4)],4,al=.7) for k in range(5)]
        ink(c,[(500+sd*70,520),(500+sd*110,600),(500+sd*80,690)],9,(.28,.06,.05),.8); pass
    for k in range(9): ink(c,[(478,500+k*56),(500,488+k*56),(522,500+k*56)],9,(.30,.07,.05),.85)
    r=np.random.RandomState(5)
    for k in range(420): x,y=500+r.uniform(-165,165),r.uniform(260,860); l=r.uniform(16,36); ink(c,[(x,y),(x+(x-500)*.05,y+l*.6),(x+(x-500)*.10,y+l)],3.2,(.98,.55,.26) if k%3==0 else (.22,.05,.05),.75,k)
    b=on(b,a,s); A=np.maximum(A,get(a,s)[1][...,0]); part([(318,850),(500,880),(682,850),(712,960),(640,1085),(500,1108),(360,1085),(288,960)],(.80,.74,.60),(.97,.93,.80),(.46,.38,.32),12); a,c,s=canvas(W,H); [ink(c,[(330+k*34,866),(336+k*33,930),(350+k*30,1000+20*(k%3))],5,(.40,.32,.26),.75,k) for k in range(11)]; ink(c,[(312,862),(500,892),(688,862)],15,(.24,.12,.09),1,ends=(.02,.02))
    b=on(b,a,s); m=A[...,None]>.5; b=np.where(m,b,b); print(save(C+f'rider_{fr}.png',b,A,(4,(.62,.48,.32))))
