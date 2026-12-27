"""The far geese and the crow of s24, drawn after the way of scenes/s23/birds.py (its class Draw is used, that file is not changed). Facing right, 480 x 480, origin = centre. -> assets/cut/s24/birds/  goose_{up,mid,down,low}.png, crow_{up,mid,down,flare,half,sit}.png
  .venv/Scripts/python.exe scenes/s24/birds24.py        (a few seconds, no graphics card; check sheet in out/tmp_s24/birds.png)"""
import importlib.util,os,numpy as np,skia,cv2
from PIL import Image
q=importlib.util.spec_from_file_location('birds23','scenes/s23/birds.py'); B=importlib.util.module_from_spec(q); q.loader.exec_module(B)
OUT='assets/cut/s24/birds/'; N=480; C=B.C; smooth=B.smooth
GOOSE=dict(body=(104,90,80),wing=(92,79,71),tip=(58,50,48),hi=(150,134,118),neck=(78,66,60),line=(50,43,42))
CROW=dict(body=(33,32,38),wing=(38,38,46),tip=(20,19,24),hi=(82,88,106),neck=(28,27,33),line=(12,11,15))
P_=lambda col,a=1.,w=0:skia.Paint(AntiAlias=True,Color4f=C(col,a),**(dict(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap) if w else {}))
def fingers(d,wrist,tip,n=4,spread=26,ln=34):
    """the open hand feathers of a crow, at the end of the wing"""
    w,t=np.array(wrist,float),np.array(tip,float); v=(t-w)/np.linalg.norm(t-w); s=np.array([-v[1],v[0]])
    for i in range(n): a=t-v*46+s*(i-1.)*7; b=t+v*(ln-9*i)*.55+s*(i-1.)*spread*.62; d.c.drawPath(smooth([a,(a+b)/2+s*2,b],False),P_(d.k['tip'],1.,9.5-.9*i))
def goose(d,n):
    k=d.k; body=[(64,-10),(40,16),(-8,24),(-58,14),(-84,0),(-50,-16),(0,-24),(44,-22)]; neck=[(44,-19),(88,-21),(130,-22),(150,-29),(163,-25),(164,-16),(150,-11),(128,-10),(88,-5),(50,6)]
    w={'up':((26,-14),(30,-92),(-46,-170),(-34,-12)),'mid':((28,-14),(28,-66),(-74,-104),(-36,-8)),'down':((28,-4),(20,58),(-66,122),(-34,6)),'low':((28,-8),(32,30),(-78,54),(-36,2))}[n]; f=[(a+(20 if i in(0,3) else 34),b*(.92 if i in(1,2) else 1)) for i,(a,b) in enumerate(w)]
    d.wing(*f,True,6,10); d.tail((-60,0),(-112,-2),12); p=smooth(neck); d.fill(p,k['neck'],4); q=skia.Path(); q.moveTo(160,-26); q.lineTo(188,-15); q.lineTo(160,-13); q.close(); d.c.drawPath(q,P_((108,74,52)))
    p=smooth(body); d.fill(p,k['body'],4.5); d.strokes(p,[[(50,-4),(0,4),(-60,4)],[(40,8),(0,14),(-40,12)],[(-40,14),(-70,6)]],[k['hi'],k['wing']],(5,9),(.4,.6)); d.strokes(p,[[(-50,16),(-84,4)]],[(190,178,160)],(9,10),(.8,.85)); d.wing(*w,False,6,11)
def crow(d,n):
    k=d.k; body=[(74,-26),(70,6),(34,30),(-18,28),(-64,10),(-74,-4),(-32,-20),(20,-28),(52,-36)]; hairs=[[(60,-10),(10,-14),(-55,-2)],[(50,14),(0,20),(-40,14)],[(56,0),(20,2),(-20,4)]]
    def head(x,y,dn=4):
        d.c.drawPath(smooth([(x-26,y+2),(x-12,y-19),(x+10,y-18),(x+22,y-6),(x+18,y+11),(x-4,y+21),(x-28,y+22)]),P_(k['neck'])); q=skia.Path(); q.moveTo(x+12,y-13); q.quadTo(x+42,y-10,x+58,y+dn+3); q.quadTo(x+34,y+dn+4,x+12,y+10); q.close(); d.c.drawPath(q,P_((24,22,26))); d.c.drawPath(smooth([(x+16,y-9),(x+34,y-7),(x+50,y+dn-2)],False),P_(k['hi'],.7,3)); d.c.drawCircle(x+8,y-5,3.2,P_((150,150,160),.9)); d.c.drawPath(smooth([(x-18,y-6),(x-6,y-14),(x+6,y-14)],False),P_(k['hi'],.55,4))
    if n in('up','mid','down'):
        w={'up':((46,-18),(58,-104),(-14,-206),(-34,-10)),'mid':((46,-14),(66,-70),(-40,-138),(-36,-8)),'down':((44,-6),(60,70),(-22,170),(-32,8))}[n]; f=[(a+18,b*(.94 if i in(1,2) else 1)) for i,(a,b) in enumerate(w)]
        fingers(d,f[1],f[2]); d.wing(*f,True,7,15); d.tail((-58,2),(-134,2),21); p=smooth(body); d.fill(p,k['body'],4); d.strokes(p,hairs,[k['hi'],k['wing']],(4,7),(.25,.45)); head(84,-32); fingers(d,w[1],w[2]); d.wing(*w,False,7,16)
    elif n=='flare':      # he brakes: body upright, wings high and wide, tail spread, feet to the twig
        d.c.save(); d.c.rotate(-40); f=((44,-20),(56,-112),(6,-206),(-2,-20)); fingers(d,f[1],f[2]); d.wing(*f,True,7,15); d.tail((-54,4),(-122,16),40); p=smooth(body); d.fill(p,k['body'],4); d.strokes(p,hairs,[k['hi'],k['wing']],(4,7),(.25,.45)); d.c.restore(); head(48,-66,14)
        w=((18,-22),(-22,-112),(-126,-176),(-38,2)); fingers(d,w[1],w[2]); d.wing(*w,False,7,16); feet(d,2,74,44)
    else:      # 'half': sits, bent forward, wings not yet in; 'sit': wings folded
        up=0 if n=='sit' else 10; d.tail((-46,34),(-122,78 if n=='sit' else 58),14 if n=='sit' else 24); feet(d,14,74,30); b=[(48,-40+up),(62,-8),(50,32),(14,54),(-30,52),(-64,40),(-50,8),(-16,-18),(14,-46+up)]
        p=smooth(b); d.fill(p,k['body'],4); d.strokes(p,[[(40,-20),(50,8),(28,42)],[(28,-20),(36,10),(10,44)]],[k['hi'],k['wing']],(4,7),(.3,.5)); head(38,-58+up)
        if n=='sit': p=smooth([(24,-24),(18,20),(-28,46),(-104,70),(-80,36),(-42,2),(-4,-26)]); d.fill(p,k['wing'],4); d.strokes(p,[[(16,-10+q*9),(-24,6+q*10),(-84,42+q*7)] for q in range(5)],[k['hi'],k['body'],k['tip']],(4,7),(.45,.75))
        else: w=((24,-22),(-14,-88),(-104,-104),(-36,16)); fingers(d,w[1],w[2],4,18,22); d.wing(*w,False,6,12)
def feet(d,x,y,l):
    for dx in(-8,9): d.c.drawLine(x+dx-4,y-l,x+dx,y,P_((24,22,26),1.,6)); d.c.drawLine(x+dx-8,y,x+dx+10,y,P_((24,22,26),1.,5))
def make():
    os.makedirs(OUT,exist_ok=True); os.makedirs('out/tmp_s24',exist_ok=True); S=2; L=[('goose',GOOSE,goose,n) for n in('up','mid','down','low')]+[('crow',CROW,crow,n) for n in('up','mid','down','flare','half','sit')]; sheet=Image.new('RGB',(5*300,2*300+90),(176,186,196))
    for j,(who,k,f,n) in enumerate(L):
        a=np.zeros((N*S,N*S,4),np.uint8); su=skia.Surface(a); cv=su.getCanvas(); cv.scale(S,S); cv.translate(N/2,N/2); f(B.Draw(cv,k,40+j),n); su.flushAndSubmit(); b=a.astype(np.float32).reshape(N,S,N,S,4).mean((1,3))
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: b=b[...,[2,1,0,3]]
        r=np.random.RandomState(70+j); wob=cv2.GaussianBlur(r.normal(0,1,(N,N,2)).astype(np.float32),(0,0),6); wob=wob/wob.std()*2.4; Y,X=np.mgrid[0:N,0:N].astype(np.float32); b=cv2.remap(b,X+wob[...,0],Y+wob[...,1],cv2.INTER_LINEAR); g=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype(np.float32),(0,0),1.6); g/=g.std(); al=b[...,3:]; rgb=np.where(al>1,b[...,:3]*255/np.maximum(al,1),np.array(k['tip'],np.float32))*(1+.09*g[...,None])
        im=Image.fromarray(np.dstack([rgb,al]).clip(0,255).astype(np.uint8)); im.save(OUT+f'{who}_{n}.png'); t=im.resize((300,300),Image.LANCZOS); sheet.paste(t,(j%5*300,j//5*300),t); s=60 if who=='crow' else 44; t=im.resize((s*2,s*2),Image.LANCZOS); sheet.paste(t,(j*140+10,600-15),t)
    sheet.save('out/tmp_s24/birds.png')
if __name__=='__main__': make()
