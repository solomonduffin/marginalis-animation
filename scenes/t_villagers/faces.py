"""Step 3: swappable faces, drawn in the painter's own black ink. python scenes/t_villagers/faces.py [names]
FACE: near eye (x,y,half width,angle), far eye, mouth, in head.png pixels of the snapshot in head_origin.json. angle = tilt of the eye line."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import *
import skia
SN=json.load(open('scenes/t_villagers/head_origin.json'))
FACE=dict(
 vil_pointer=((187,167,24,-50),(225,110,16,-58),(276,190,20,-55)), vil_orange=((165,123,20,-6),(228,114,9,-8),(213,183,17,-5)), vil_green=((141,127,25,-18),(195,105,12,-24),(200,193,13,-18)), vil_yellow=((171,160,21,-5),None,(214,246,13,-10)),
 vil_redhood=((179,175,22,-58),(211,95,13,-62),None), vil_astronomer=((246,152,22,-38),(272,102,14,-42),(338,204,16,-38)), vil_redlady=((227,179,23,10),(287,189,14,12),(236,270,17,11)), vil_overseer=((136,145,20,-16),(181,101,13,-36),(207,169,11,-36)),
 vil_pilgrim=((142,132,22,-52),(188,77,13,-50),(212,190,12,-50)), vil_pinkrobe=((297,165,22,28),(326,206,14,38),None), wrk_hod=((157,116,19,-18),(206,86,12,-30),(204,155,14,-25)), wrk_mason=((120,114,20,3),(174,122,12,5),(135,196,12,4)),
 wrk_crank=((124,122,22,-8),None,None), trm_pink=((202, 202, 25, -16),(276, 172, 14, -24),None), trm_red=((188,197,24,-40),(248,150,14,-36),None), sol_red=((188,283,18,5),(252,301,14,8),(210,362,18,6)), sol_green=((185,248,23,-12),(256,230,14,-12),(234,306,20,-8)),
 crown_bearer_pink=((115,99,17,-22),(148,69,12,-40),(163,128,10,-34)), crown_bearer_orange=((107,108,16,-24),(143,77,11,-38),(160,147,13,-32)), kneel_blue=((156,127,20,-8),(200,113,12,-14),(188,163,14,-12)), kneel_red=((157,162,17,-8),(201,155,10,-10),(188,207,16,-8)),
 kneel_dark=((154,131,21,-6),(201,108,11,-24),(208,180,14,-12)), kneel_green=((147,101,17,-36),(185,70,11,-40),(205,137,11,-35)), kneel_beard=((160,120,22,-56),(197,82,13,-55),(269,172,13,-40)))
PRE={'happy':('happy','up','laugh'),'shock':('wide','up','o'),'scared':('scared','sad','wobble'),'blink':('closed','calm',None),'sad':('sad','sad','frown'),'angry':('angry','angry','frown'),'order':('order','flat','smile'),'gold':('gold','flat','smile')}
INKC=(38,28,24); RD=(168,62,50); DK=(64,24,20); WH=(238,232,218); LINE=(112,58,44)
def spl(p,n=12):
    p=[np.array(q,float) for q in p]; q=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        for k in range(n): t=k/n; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[p[-1]])
class Pen:
    def __init__(s,c,M): s.c=c; s.M=M; s.k=math.sqrt(abs(np.linalg.det(M[:2,:2])))
    def T(s,p): p=np.asarray(p,float); return p@s.M[:2,:2].T+s.M[:2,2]
    def path(s,q): P_=skia.Path(); P_.moveTo(*map(float,q[0])); [P_.lineTo(*map(float,z)) for z in q[1:]]; return P_
    def line(s,p,w,col=INKC,al=245,taper=.4):
        q=s.T(spl(p)); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-6; n=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,len(q)); W_=w*s.k*.5*(taper+(1-taper)*np.sin(np.pi*np.clip(t,.03,.97))**.6)[:,None]; o=np.concatenate([q+n*W_,(q-n*W_)[::-1]]); s.c.drawPath(s.path(o),skia.Paint(AntiAlias=True,Color=skia.Color(*col,al)))
    def fill(s,p,col,al=255,sm=True): P_=s.path(s.T(spl(list(p)+[p[0]]) if sm else p)); P_.close(); s.c.drawPath(P_,skia.Paint(AntiAlias=True,Color=skia.Color(*col,al))); return P_
    def disc(s,x,y,r,col,al=255): x,y=s.T((x,y)); s.c.drawCircle(float(x),float(y),float(r*s.k),skia.Paint(AntiAlias=True,Color=skia.Color(*col,al)))
def eye(p,k,side):
    """side +1: the nose is at +x"""
    f=lambda q:[(x*side,y) for x,y in q]
    if k=='happy': p.line(f([(-19,7),(-9,-7),(8,-8),(19,4)]),5.4); p.line(f([(-13,15),(0,11),(13,13)]),2.2,LINE,170); return
    if k=='closed': p.line(f([(-20,-3),(-7,6),(8,6),(20,-3)]),5.0); p.line(f([(-16,-9),(0,-6),(15,-9)]),2,LINE,170); return
    if k in('wide','scared','gold'):
        R=15.5 if k!='gold' else 14; P_=p.fill([(-19,1),(-10,-R),(10,-R),(19,0),(10,R*.92),(-10,R*.92)],WH if k!='gold' else (252,204,88)); p.c.save(); p.c.clipPath(P_,skia.ClipOp.kIntersect,True)
        if k=='gold': p.disc(0,0,10.5,(120,62,14)); p.disc(0,0,7.6,(255,222,120)); p.disc(0,0,3.4,(120,62,14))
        else: x=2*side if k=='wide' else 8; p.disc(x,0,5.6 if k=='wide' else 5.2,INKC); p.disc(x-1.6,-1.8,1.4,WH)
        p.c.restore(); p.line([(-21,3),(-10,-R),(10,-R),(21,1)],5.0); p.line([(-18,6),(-9,R),(9,R),(18,4)],2.6,LINE,220); return
    if k=='sad': P_=p.fill(f([(-18,5),(-6,-7),(9,-8),(19,-3),(8,8),(-8,9)]),WH); p.c.save(); p.c.clipPath(P_,skia.ClipOp.kIntersect,True); p.disc(0,4,6.4,INKC); p.c.restore(); p.line(f([(-21,7),(-6,-7),(9,-9),(20,-6)]),5.2); p.line(f([(-15,9),(0,11),(15,3)]),2.4,LINE,210); return
    if k=='angry': P_=p.fill(f([(-18,-3),(-4,-6),(18,3),(8,9),(-8,9)]),WH); p.c.save(); p.c.clipPath(P_,skia.ClipOp.kIntersect,True); p.disc(3*side,2,6.2,INKC); p.c.restore(); p.line(f([(-20,-7),(0,-6),(21,5)]),6.4); p.line(f([(-15,8),(0,11),(15,8)]),2.4,LINE,210); return
    if k=='order': P_=p.fill([(-18,-3),(0,-6),(18,-3),(10,9),(-10,9)],WH); p.c.save(); p.c.clipPath(P_,skia.ClipOp.kIntersect,True); p.disc(0,1.5,6.2,INKC); p.c.restore(); p.line([(-20,-3),(0,-6.5),(20,-3)],5.8,taper=.7); p.line([(-14,8),(0,10.5),(14,8)],2.4,LINE,210)
def brow(p,k,side):
    q=dict(up=[(-20,-27),(-2,-39),(20,-31)],calm=[(-19,-19),(0,-25),(18,-20)],sad=[(-20,-19),(0,-26),(18,-37)],angry=[(-21,-26),(0,-20),(19,-10)],flat=[(-19,-20),(0,-22),(19,-20)])[k]; p.line([(x*side,y) for x,y in q],5.2,taper=.3)
def mouth(p,k):
    if k=='o': p.fill([(-10,0),(-1,-13),(10,0),(0,16)],DK); p.fill([(-5,8),(0,4),(5,8),(0,13)],RD,230); p.line([(-10,1),(-1,-14),(10,0),(0,16),(-10,1)],3.6,taper=.9)
    elif k=='laugh': p.fill([(-20,-6),(0,0),(20,-8),(12,12),(-10,13)],DK); p.fill([(-17,-5),(0,-1),(17,-7),(14,2),(0,5),(-14,2)],WH); p.fill([(-8,11),(0,6),(9,10),(0,14)],RD,230); p.line([(-23,-9),(-8,-1),(8,-2),(23,-11)],4.4); p.line([(-19,-5),(-9,13),(11,12),(19,-7)],3.4)
    elif k=='smile': p.fill([(-15,1),(0,5),(15,0),(0,13)],RD,215); p.line([(-23,-7),(-9,4),(9,4),(23,-8)],4.6); p.line([(-26,-10),(-22,-3)],2.8); p.line([(26,-11),(22,-4)],2.8)
    elif k=='wobble': p.line([(-20,4),(-12,-4),(-4,5),(4,-4),(12,5),(20,-2)],4.4); p.line([(-9,12),(0,13),(9,11)],2.2,LINE,180)
    elif k=='frown': p.fill([(-11,3),(0,-1),(11,2),(0,9)],RD,160); p.line([(-20,9),(-8,-3),(8,-4),(20,7)],4.8); p.line([(-8,14),(8,13)],2.2,LINE,180)
def go(n):
    d='assets/cut/cast/'+n; r=json.load(open(d+'/rig.json')); o=SN[n]['o']; q=r['origin']['head']; dx,dy=o[0]-q[0],o[1]-q[1]; h=Image.open(d+'/head.png').convert('RGBA'); a=np.asarray(h).astype(np.float32); H,W_=a.shape[:2]; rgb=a[...,:3]; al=a[...,3]/255; E1,E2,Mo=[None if e is None else (e[0]+dx,e[1]+dy,e[2],e[3]) for e in FACE[n]]
    ell=lambda x,y,rx,ry,g,c=(0,0):disc((H,W_),(x+math.cos(math.radians(g))*c[0]-math.sin(math.radians(g))*c[1],y+math.sin(math.radians(g))*c[0]+math.cos(math.radians(g))*c[1]),rx,(0,0),ry,g)
    he=np.maximum(ell(E1[0],E1[1],E1[2]*1.35,E1[2]*1.0,E1[3]),ell(E1[0],E1[1],E1[2]*1.15,E1[2]*.7,E1[3],(0,-E1[2]*.95)))
    if E2: he=np.maximum(he,ell(E2[0],E2[1],E2[2]*1.12,E2[2]*1.15,E2[3],(0,-E2[2]*.25)))
    hm=ell(Mo[0],Mo[1],Mo[2]*1.35,Mo[2]*.85,Mo[3],(0,1)) if Mo else he*0; bg=extend(rgb,al); pl=lama(np.clip(bg,0,255).astype(np.uint8),np.maximum(he,hm),'vf_'+n).astype(np.float32); s=3; f={'calm':'head.png'}
    for name,(ke,kb,km) in PRE.items():
        m=he if km is None or not Mo else np.maximum(he,hm); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]; base=rgb*(1-m)+pl*m; b=np.zeros((H*s,W_*s,4),np.uint8); su=skia.Surface(b); c=su.getCanvas(); c.scale(s,s)
        def pen(e,ys=None): g=math.radians(e[3]); kx=e[2]/20; ky=ys or kx; return Pen(c,np.array([[math.cos(g)*kx,-math.sin(g)*ky,e[0]],[math.sin(g)*kx,math.cos(g)*ky,e[1]],[0,0,1.]]))
        p=pen(E1); eye(p,ke,1); brow(p,kb,1)
        if E2: p=pen(E2,(E1[2]*.62+E2[2]*.38)/20*.92); eye(p,ke,-1); brow(p,kb,-1)
        if km and Mo: p=pen(Mo,max(Mo[2],13)/20*1.05); mouth(p,km)
        del c,su
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: b=b[...,[2,1,0,3]].copy()
        rr=np.random.RandomState(3); gx,gy=[cv2.GaussianBlur(rr.normal(0,1,b.shape[:2]).astype(np.float32),(0,0),7) for _ in 'xy']; X,Y=np.meshgrid(np.arange(W_*s,dtype=np.float32),np.arange(H*s,dtype=np.float32)); b=cv2.remap(b,X+gx/gx.std()*1.5,Y+gy/gy.std()*1.5,cv2.INTER_LINEAR); b=cv2.resize(b.astype(np.float32),(W_,H),interpolation=cv2.INTER_AREA); k=b[...,3:]/255; ink=np.clip(1-.13*np.clip(noise((H,W_),1.1,8),0,2.5),0,1)[...,None]; k=k*ink; out=base*(1-k)+(b[...,:3]+noise((H,W_),1.3,4)[...,None]*3)*k; ali=np.maximum(a[...,3],0); Image.fromarray(np.dstack([np.clip(out,0,255),ali]).astype(np.uint8)).save(f'{d}/head_{name}.png',compress_level=3); f[name]=f'head_{name}.png'
    r['parts']['head']['faces']=f; json.dump(r,open(d+'/rig.json','w'),indent=1); print('faces',n)
if __name__=='__main__':
    for n in sys.argv[1:] or FACE:
        try: go(n)
        except Exception as e: print('FAILED',n,repr(e))
