from hh import *
from hf import Face,stroke,fill,oval
import skia
SP='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/'
def circ(x,y,r,n=40): return [(x+r*np.cos(a),y+r*np.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
INK=(74,52,38); ROSE=(196,92,70)
def aeye(c,x,y,w,k,look=0,ink=INK,white=(246,240,226)):
    """gentle Gothic eye, half width w"""
    if k in('closed','smile'):
        s=1 if k=='closed' else -1; stroke(c,[(x-w,y-s*w*.12),(x,y+s*w*.42),(x+w,y-s*w*.12)],w*.24,ink)
        if k=='closed': [stroke(c,[(x+w*q,y+w*.32),(x+w*q*1.15,y+w*.62)],w*.12,ink,170) for q in(-.5,0,.5)]
        return
    h=w*(.62 if k=='wide' else .44); fill(c,[(x-w,y+w*.05),(x-w*.4,y-h),(x+w*.4,y-h),(x+w,y+w*.05),(x+w*.4,y+h*.72),(x-w*.4,y+h*.72)],white); oval(c,x+look*w*.4,y-w*.02,w*.36,h*.92,ink); oval(c,x+look*w*.4-w*.1,y-h*.35,w*.1,w*.1,white)
    stroke(c,[(x-w*1.08,y+w*.1),(x-w*.4,y-h),(x+w*.4,y-h),(x+w*1.1,y+w*.05)],w*.24,ink); stroke(c,[(x-w*.7,y+h*.6),(x,y+h*.85),(x+w*.7,y+h*.6)],w*.12,ink,150); stroke(c,[(x-w*.8,y-h*1.5),(x,y-h*1.95),(x+w*.9,y-h*1.4)],w*.1,ink,130)
def abrow(c,x,y,w,k,side,ink=INK):
    q=dict(calm=(0,-.3,.1),up=(-.25,-.65,-.1),sad=(-.4,-.25,.3),frown=(.2,-.1,-.2))[k]; stroke(c,[(x-side*w,y+q[0]*w),(x,y+q[1]*w),(x+side*w,y+q[2]*w)],w*.17,ink,215)
def amouth(c,x,y,w,k,ink=INK,rose=ROSE):
    if k=='smile': fill(c,[(x-w*.55,y+w*.02),(x,y+w*.12),(x+w*.55,y+w*.02),(x,y+w*.42)],rose,190); stroke(c,[(x-w,y-w*.2),(x-w*.4,y+w*.12),(x+w*.4,y+w*.12),(x+w,y-w*.2)],w*.2,ink,230)
    elif k=='o': fill(c,[(x-w*.36,y),(x,y-w*.4),(x+w*.36,y),(x,y+w*.48)],rose); fill(c,[(x-w*.2,y),(x,y-w*.24),(x+w*.2,y),(x,y+w*.3)],(90,36,30))
    elif k=='sad': fill(c,[(x-w*.5,y+w*.1),(x,y),(x+w*.5,y+w*.1),(x,y+w*.32)],rose,180); stroke(c,[(x-w*.8,y+w*.22),(x-w*.3,y-w*.02),(x+w*.3,y-w*.02),(x+w*.8,y+w*.22)],w*.18,ink,225)
    elif k=='sing': fill(c,[(x-w*.55,y-w*.05),(x,y-w*.25),(x+w*.55,y-w*.05),(x,y+w*.6)],rose); fill(c,[(x-w*.36,y),(x,y-w*.1),(x+w*.36,y),(x,y+w*.4)],(90,36,30))
    else: fill(c,[(x-w*.5,y),(x,y-w*.12),(x+w*.5,y),(x,y+w*.3)],rose,190); stroke(c,[(x-w*.75,y),(x,y+w*.03),(x+w*.75,y)],w*.16,ink,220)
def rot(c,x,y,a,fn): c.save(); c.translate(x,y); c.rotate(a); fn(c); c.restore()
FA=dict(smile=('open','up','smile'),blink=('closed','calm','calm'),joy=('smile','up','smile'),wonder=('wide','up','o'),sad=('open','sad','sad'),sing=('smile','up','sing'),asleep=('closed','calm','smile'))
def faces(F_,at,eyes,mouth,w,mw,by,names,look=0,part='head'):
    x,y,a=at
    for n in names:
        e,b,m=FA[n]; F_.make(n,lambda c:rot(c,x,y,a,lambda c:(aeye(c,*eyes[0],w,e,look),aeye(c,*eyes[1],w*(eyes[2] if len(eyes)>2 else 1),e,look),abrow(c,eyes[0][0],by,w*1.15,b,-1),abrow(c,eyes[1][0],by,w*1.15,b,1),amouth(c,*mouth,mw,m))),part=part,amt=.15)
def bea(name):
    f=Fig(name,raw='horner',src='bea',out=1.); return f
WL=[(255,250),(265,140),(330,45),(420,35),(485,95),(480,200),(560,330),(560,420),(400,450),(380,650),(375,745),(312,810),(275,910),(240,1025),(165,1100),(95,1090),(100,1040),(185,880),(205,640),(232,440)]
ARM=[(20,330),(170,300),(222,400),(300,440),(430,425),(540,385),(560,470),(530,600),(470,622),(290,690),(205,655),(200,540),(160,450),(30,400)]
def golden():
    """the ring angel: open arm and clean wing used twice"""
    f=bea('golden'); hc=circ(617,217,158)
    f.patch([[(694,296),(770,292),(1040,275),(1060,340),(980,352),(700,336)]],'horn')
    # put the halo's gold back where the horn covered it
    hm=f.poly(hc); f.m=np.clip(np.maximum(f.m,hm)*(1-f.poly([(1000,20),(1440,20),(1440,420),(1000,420)])),0,1)
    z=f.poly([(694,290),(790,285),(790,350),(694,340)])*hm; f.clone([(560,95),(640,95)],[(742,330),(700,345)],z*(1-f.poly([(500,140),(716,140),(716,345),(690,380),(560,380),(500,300)]))); f.inks=None
    f.rgb=f.inkline(f.rgb,[(775,250),(765,290),(742,325),(710,350)],3.2,(40,28,22)); f.rim('paper',5)
    f.part('body',None,(640,640),None,0,over=[(540,370),(690,350),(940,380),(860,640),(560,640),(520,470)],fill=[[(560,330),(700,330),(700,420),(600,430),(550,390)]],plate=None)
    f.part('head',hc+[],(640,395),'body',3,over=[(560,330),(700,330),(690,410),(600,420)])
    f.part('wingL',WL,(470,430),'body',-2,fill=[(228,430),(520,350),(560,440),(480,620),(375,660),(205,655)],plate=['armL','head'],minus=[(480,640),(372,745),(300,900),(220,1050),(140,1250),(480,1250)])
    f.part('armL',ARM,(505,480),'body',2)
    f.part('_armR0',[(860,640),(940,385),(1000,380),(1060,330),(1080,290),(1430,20),(1440,440),(1010,500),(990,640),(930,660)],(860,480),'body',-1); f.part('_wingR0',[(745,30),(1010,30),(1010,390),(1050,600),(1150,980),(1000,980),(920,640),(990,380),(700,370),(775,250)],(840,420),'body',-3)
    f.graft('armR','armL',(838,486),'body',-.5); f.graft('wingR','wingL',(812,430),'body',-2)
    f.bake(); F_=Face(f,[[(628,212),(720,205),(722,262),(630,262)],[(655,290),(705,290),(705,322),(655,320)]])
    faces(F_,(675,262,4),[(-27,-24),(24,-30),.8],(4,40),14,17,-46,['smile','blink','sing'],look=.3)
    for n in('_armR0','_wingR0'): f.P.pop(n); 
    return f.save((560,1515))
def trumpeter():
    f=bea('trumpeter'); hc=circ(617,217,158); f.m=np.maximum(f.m,f.poly(hc)); f.rim('paper',5); 
    horn=[(690,292),(770,292),(980,285),(1130,220),(1240,110),(1320,22),(1440,70),(1430,110),(1330,190),(1215,262),(1235,280),(1175,330),(1160,390),(1060,410),(985,500),(960,470),(985,390),(1040,345),(900,358),(760,350),(690,335)]
    f.part('body',None,(640,640),None,0,over=[(540,370),(690,350),(940,380),(990,400),(980,640),(560,640),(520,470)],fill=[[(560,330),(700,330),(700,420),(600,430),(550,390)]])
    f.part('head',hc,(640,395),'body',3,over=[(560,330),(700,330),(690,410),(600,420)])
    f.part('horn',horn,(975,440),'body',4); f.part('armL',ARM,(505,480),'body',2)
    f.part('wingL',WL,(470,430),'body',-2,fill=[(228,430),(520,350),(560,440),(480,620),(375,660),(205,655)],plate=['armL','head'],minus=[(480,640),(372,745),(300,900),(220,1050),(140,1250),(480,1250)])
    f.part('wingR',[(745,30),(1010,30),(1010,290),(1010,390),(1050,600),(1150,980),(1000,980),(920,640),(930,380),(700,370),(775,250)],(840,420),'body',-2,fill=[[(760,280),(1000,270),(1000,360),(760,350)],[(870,370),(1000,370),(1045,590),(930,650),(860,600)]],plate=['horn'])
    f.bake(); return f.save((560,1515))
OR=[(1085,690),(1100,672),(1150,690),(1172,640),(1180,580),(1228,552),(1275,575),(1275,625),(1205,668),(1160,745),(1112,752),(1078,730)]
def robed(name):
    f=Fig(name,raw='violet',src='vial',out={'little':1.,'violet':.75}[name],add=[]); hc=circ(1553,403,109); f.m=np.maximum(f.m,f.poly(hc)); f.kind='page'
    f.rim('page',14 if name=='little' else 12); AL=[(1462,560),(1525,530),(1560,520),(1600,560),(1598,640),(1572,700),(1566,775),(1520,770),(1460,785)]
    f.part('body',None,(1610,720),None,0,over=[(1500,500),(1720,500),(1750,600),(1740,720),(1500,720)],fill=[[(1482,585),(1530,540),(1600,540),(1604,650),(1584,700),(1572,780),(1527,780),(1520,720),(1500,690)],[(1570,470),(1640,470),(1650,540),(1570,540)]],plate=['armL','head'],ink=[[(1500,560),(1493,640),(1512,712),(1524,770)]],inkw=2.2,inkc=(96,104,128))
    f.part('armL',AL,(1500,590),'body',3); f.part('armR',[(1700,575),(1780,610),(1800,520),(1850,500),(1850,590),(1800,690),(1805,765),(1715,780),(1698,700)],(1712,610),'body',3)
    f.part('head',hc,(1597,512),'body',4,over=[(1560,440),(1640,440),(1645,520),(1610,545),(1565,515)])
    f.part('wingL',[(1105,175),(1335,255),(1440,320),(1440,400),(1475,470),(1540,540),(1490,610),(1455,615),(1290,440),(1160,240)],(1500,530),'body',-2,cap=0,fill=[(1425,395),(1465,460),(1535,520),(1545,570),(1500,600),(1450,520)],plate=['head','armL'])
    f.part('wingR',[(1880,80),(1880,130),(1770,500),(1745,600),(1690,560),(1640,490),(1655,380),(1635,290),(1700,200)],(1680,520),'body',-2,cap=0,fill=[(1655,440),(1665,360),(1690,420),(1720,560),(1660,520)],plate=['head'])
    return f
def aface(f,names):
    F_=Face(f,[[(1486,412),(1545,398),(1578,398),(1582,428),(1532,438),(1492,440)],[(1492,404),(1578,384),(1580,400),(1494,416)],[(1524,448),(1562,440),(1566,466),(1530,474)]])
    faces(F_,(1535,428,-13),[(-24,-4),(23,-2),1.05],(8,31),10.5,10,-21,names,look=-.25)
def violet(): f=robed('violet'); f.bake(); aface(f,['smile','blink','joy','wonder','sad','sing']); return f.save((1590,1500))
def little():
    f=robed('little'); a=Fig('pourer',src='vial'); a.rim('page',14); a.part('sleeve',[(180,480),(260,490),(490,480),(508,500),(505,530),(478,560),(440,552),(300,615),(255,720),(180,740),(135,640)],(212,565),None,0); a.part('x',None,(0,0),'sleeve',0); a.bake()
    b=Fig('orangel',src='vial'); b.rim('page',12); b.part('fore',OR,(1108,715),None,0); b.part('x',None,(0,0),'fore',0); b.bake()
    f.bake(); aface(f,['smile','blink','joy','wonder','sad']); f.P.pop('armL')
    # own sleeve from the angel on the same page, turned to reach out to screen left
    sl=a.al['sleeve']; ys,xs=np.where(sl>.02); w=xs.max()+5-max(0,xs.min()-4); x0,y0=max(0,xs.min()-4),max(0,ys.min()-4); e=a.L((470,528)); at=[w-(e[0]-x0),e[1]-y0]
    f.graft('armL','sleeve',(1528,592),'body',3,flip=True,rest=-16,fig=a); f.graft('foreL','fore',(0,0),'armL',2.5,flip=True,rest=-32,scale=1.12,fig=b,at=at)
    return f.save((1590,1500))
if __name__=='__main__':
    a=sys.argv[1:]; [globals()[n]() for n in a]
    PO=dict(golden=[{},dict(face='smile',armL=20,armR=-20,wingL=12,wingR=-12,head=6),dict(face='sing',armL=-15,armR=15,wingL=-14,wingR=14,head=-6)],trumpeter=[{},dict(horn=-14,head=-6,wingL=14,wingR=-12,armL=20),dict(horn=8,wingL=-12,wingR=12,armL=-20)],violet=[{},dict(face='smile',head=-8,armL=20,armR=-20,wingL=12,wingR=-12),dict(face='wonder',head=8,armL=-20,armR=20,wingL=-15,wingR=15),dict(face='joy'),dict(face='sad')],little=[{},dict(face='smile',head=-8,armL=14,foreL=10,wingL=8,wingR=-8),dict(face='wonder',head=4,armL=-20,foreL=-20),dict(face='blink',armL=40,foreL=20),dict(face='sad',armL=-50,foreL=-30,head=-10)])
    check(a,SP+'chk3.jpg',PO,H=700)
