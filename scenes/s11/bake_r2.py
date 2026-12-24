"""critic round 1: the two plaques with hooked strokes on the yellow castle painted out (town.png, pcity.png; the eyes sit there now); the devil's portrait of the lady without crown, ring and rays, in her own striped head-dress. Starts from the pictures kept in out/versions/s11_r1/assets."""
import os,sys; sys.path[:0]=['.','scenes/s11']; import numpy as np,cv2; from PIL import Image; cv2.setNumThreads(4)
SRC='out/versions/s11_r1/assets/'
def wall(n,dst,discs,r,sy):
    a=np.asarray(Image.open(SRC+n).convert('RGBA')).copy(); m=np.zeros(a.shape[:2],np.uint8); [cv2.circle(m,(int(x),int(y)),int(r),255,-1) for x,y in discs]
    c=cv2.inpaint(a[...,:3].copy(),m,5,cv2.INPAINT_TELEA).astype(np.float32); g=lambda q,s:cv2.GaussianBlur(q,(0,0),s); y,x=int(discs[0][1])+5,int(discs[0][0]+discs[1][0])//2; ref=np.median(a[y-34:y+34,x-6:x+6,:3].reshape(-1,3),0); r_=np.random.RandomState(3); t=(g(r_.normal(0,1,m.shape).astype(np.float32),1.1)*16+g(r_.normal(0,1,m.shape).astype(np.float32),5)*22)[...,None]     # the colour of the bare wall between the two, with a paper grain
    k=g((m>0).astype(np.float32),1.8)[...,None]; a[...,:3]=np.clip(a[...,:3]*(1-k)+(c*.15+ref*.85+t)*k,0,255); Image.fromarray(a).save(dst+n,compress_level=3)
if 'posters' not in sys.argv: wall('pcity.png','assets/cut/s11/',[(237,249),(331,249)],39,0)
if 'posters' not in sys.argv: wall('town.png','assets/plates/s11/',[(835,769),(921,770)],35,0)
s=open('scenes/s11/bake.py',encoding='utf-8').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
rep("g*=np.where(np.abs(R-iw*.47)<4,.35,1)[...,None]; g*=np.where((R>iw*.49)&(np.abs(np.sin(th*22))<.10),.55,1)[...,None]","g=GROUND(g,xx,yy)")
rep("mx,my=int(iw*.5-c2.width/2)+int((1690","TURBAN(bg); mx,my=int(iw*.5-c2.width/2)+int((1690")
def GROUND(g,xx,yy):
    """a plain painted cloth: dull green, a net of thin lozenges with a dot in each"""
    v=g.mean(-1,keepdims=True)/g.mean(); b=v*np.array([58,88,74.]); u,w=(xx+yy)/62.,(xx-yy)/62.; d=np.minimum(np.abs(u-np.round(u)),np.abs(w-np.round(w)))*62; b=np.where((d<2.2)[...,None],v*np.array([150,122,56.]),b); q=np.hypot(u-np.floor(u)-.5,w-np.floor(w)-.5)*62; return np.where((q<4.5)[...,None],v*np.array([176,140,62.]),b)
def TURBAN(bg):
    h=Image.open('assets/cut/cast/painter_rig/head.png').convert('RGBA'); K=3; m=Image.new('L',(h.width*K,h.height*K),0); from PIL import ImageDraw,ImageFilter
    P=[(268,108),(292,72),(345,40),(385,24),(416,10),(440,28),(478,44),(504,76),(514,112),(508,160),(498,206),(470,230),(440,230),(405,240),(376,262),(352,300),(336,336),(322,384),(306,404),(284,392),(262,416),(230,404),(200,372),(208,326),(226,268),(252,190),(262,140)]
    ImageDraw.Draw(m).polygon([(x*K,y*K) for x,y in P],fill=255); m=m.resize(h.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6)); a=np.asarray(h).copy(); a[...,3]=np.minimum(a[...,3],np.asarray(m)); q=Image.fromarray(a).crop((195,5,520,420)).transpose(Image.FLIP_LEFT_RIGHT); globals()['Q_']=q
    q=q.resize((int(q.width*TK[0]),int(q.height*TK[1])),Image.LANCZOS).rotate(TK[2],expand=True,resample=Image.BICUBIC); y=TK[4]; bg.alpha_composite(q.crop((0,max(0,-y),q.width,q.height)),(TK[3],max(0,y)))
TK=(1.20,.98,24,72,-34)
if __name__=='__main__' and 'posters' not in sys.argv: ns={'__name__':'bk','__file__':'scenes/s11/bake.py','GROUND':GROUND,'TURBAN':TURBAN}; exec(compile(s,'scenes/s11/bake.py','exec'),ns); ns['easel']()
def posters():
    """two more of his portraits, so that no two on the wall are alike: one that somebody has drawn on (moustache, spectacles, horns, in ink), one torn across"""
    import skia; a=np.asarray(Image.open('assets/cut/s11/port_w1.png').convert('RGBA')).copy(); b=a.copy(); s_=np.zeros((680,528,4),np.uint8); sf=skia.Surface(s_); c=sf.getCanvas()
    def ln(w,*p):
        q=skia.Path(); q.moveTo(*p[0]); [q.cubicTo(*u) for u in p[1:]]; c.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFF1E120C,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    for sg,x0 in((-1,208),(1,222)): ln(15,(x0,290),(x0+sg*30,272,x0+sg*62,300,x0+sg*92,284)); ln(9,(x0+sg*92,284),(x0+sg*124,264,x0+sg*112,226,x0+sg*88,240))
    [c.drawCircle(x,243,31,skia.Paint(AntiAlias=True,Color=0xFF1E120C,Style=skia.Paint.kStroke_Style,StrokeWidth=9)) for x in(188,252)]; ln(8,(283,240),(310,232,330,226,350,214))
    ln(17,(168,96),(140,70,120,40,136,8)); ln(17,(330,96),(362,70,384,40,366,8)); ln(12,(196,346),(190,392,214,420,236,404)); ln(12,(246,346),(262,392,244,420,236,404)); del c
    if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: s_=s_[...,[2,1,0,3]].copy()
    r=np.random.RandomState(4); G=lambda q,s:cv2.GaussianBlur(q,(0,0),s); k=(s_[...,3:]/255.)*(.80+.6*G(r.normal(0,1,(680,528)).astype(np.float32),2)[...,None]).clip(.6,1); b[...,:3]=b[...,:3]*(1-k)+np.array([34,20,14])*k; Image.fromarray(b).save('assets/cut/s11/port_w3.png')
    yy,xx=np.mgrid[:680,:528].astype(np.float32); n=G(r.normal(0,1,(680,528)).astype(np.float32),14)*230+G(r.normal(0,1,(680,528)).astype(np.float32),3)*26; d=(yy-430+.42*(xx-264))+n; e=a.astype(np.float32); rim=np.clip(1-np.abs(d+7)/7,0,1)[...,None]; e[...,:3]=e[...,:3]*(1-rim)+np.array([226,206,160])*rim; e[...,3]*=np.clip(.5-d,0,1); Image.fromarray(e.clip(0,255).astype(np.uint8)).save('assets/cut/s11/port_w4.png')
posters()
