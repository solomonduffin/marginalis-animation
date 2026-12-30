"""the man in blue when he gives his daisy away: his own three drawings of scene 8 (assets/cut/s08/bk/poet_*.png) with the red book of scene 2 shut in his other hand (_b), with a small smile and softer brows (_s), and with his head bent to the Fool (_t, and _n: a little more, he nods). Only mouth and brows are drawn anew, with the same dark line. -> assets/cut/s18/poet/, with poet.json: how far the picture grew to the left"""
import os,math,json; import numpy as np,cv2
from PIL import Image,ImageDraw
O='assets/cut/s18/poet/'; os.makedirs(O,exist_ok=True); PAD=150; Z=4
#          left corner of the mouth, right corner; brows: left, middle, right of each; neck (where the head turns), all in pixels of the old pictures; the hand that hangs down
F=dict(hold=((542.3,222.),(583.5,233.),(532.5,128.),(586.,137.5),(609.,153.),(638.5,164.5),(545.,290.)),
       lift2=((561.5,222.),(602.,235.),(555.5,128.),(608.,139.),(631.,156.),(660.,168.),(565.,290.)),
       hear=((540.,231.),(576.,251.),(556.,138.),(604.5,160.),(623.,183.),(648.,199.),(535.,290.)))
def curve(d,a,b,h,w,col):
    """from a to b, bent by h pixels (down = +) at a right angle to the line, thick in the middle"""
    a,b=np.array(a),np.array(b); t=b-a; n=np.array([-t[1],t[0]])/np.hypot(*t); u=np.linspace(0,1,60); q=a+t*u[:,None]+n*(4*u*(1-u)*h)[:,None]
    for (x,y),v in zip(q,u): r=w*(.55+.45*math.sin(math.pi*v))*Z/2; d.ellipse((x*Z-r,y*Z-r,x*Z+r,y*Z+r),fill=col)
def smile(a,n):
    m0,m1,b0,b1,c0,c1,_=F[n]; h,w=a.shape[:2]; m=np.zeros((h*2,w*2),np.uint8); D=lambda p:tuple(int(round(v*2)) for v in p); up=lambda p,k:(p[0],p[1]+k)
    mid=lambda p,q,k:((p[0]+q[0])/2+k*.3,(p[1]+q[1])/2-k)
    for p,q,k in((m0,m1,7.),(b0,b1,7.),(c0,c1,4.)): g=mid(p,q,k); cv2.polylines(m,[np.array([D(p),D(g),D(q)])],False,255,11)
    mm=mid(m0,m1,0.); cv2.line(m,D((mm[0]-9,mm[1]-3)),D((mm[0]+16,mm[1]+6)),255,13)          # the red line of the old lip
    m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA); m=(m>60).astype(np.uint8)*255; rgb=cv2.inpaint(a[...,:3].copy(),m,5,cv2.INPAINT_TELEA); g=np.random.default_rng(2).normal(0,3,(h,w,1)); k=cv2.GaussianBlur(m,(0,0),1.)[...,None]/255.; rgb=np.clip(rgb+g*k,0,255)
    yy,xx=np.mgrid[:h,:w]
    for (x,y),s in(((m0[0]-14,m0[1]-20),15.),((m1[0]+7,m1[1]-14),9.)): k=np.exp(-((xx-x)**2+(yy-y)**2)/(2*s*s))[...,None]*.30; rgb=rgb*(1-k)+np.array([226,120,104])*k          # warmer cheeks
    L=Image.new('RGBA',(w*Z,h*Z),(0,0,0,0)); d=ImageDraw.Draw(L); INK=(38,22,20,255); RED=(196,84,76,235)
    a0,a1=(m0[0]-3,m0[1]-5),(m1[0]+2,m1[1]-6); curve(d,a0,a1,-0+11.5,2.6,INK); p,q=np.array(a0),np.array(a1); t=(q-p)/np.hypot(*(q-p)); nn=np.array([-t[1],t[0]])
    curve(d,p+t*11+nn*13,q-t*11+nn*13,3.5,2.6,RED)          # the lower lip
    curve(d,p+t*-1.5-nn*3.5,p+t*1.5+nn*3,-1.,1.6,INK); curve(d,q+t*1.5-nn*3.,q-t*1+nn*3,1.,1.5,INK)          # the corners go up
    curve(d,up(b0,1),up(b1,-3.5),-10.,2.3,INK); curve(d,up(c0,-3.5),up(c1,1),-6.,2.2,INK)
    L=np.asarray(L.resize((w,h),Image.LANCZOS)).astype(float); k=L[...,3:]/255; out=a.copy(); out[...,:3]=np.clip(rgb*(1-k)+L[...,:3]*k,0,255).astype(np.uint8); return out
def tilt(a,n,deg):
    """the head turned about the neck, the collar gives a little"""
    x0,y0=F[n][-1]; x0+=PAD; h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32); k=np.clip((y0+16-yy)/80.,0,1); k=k*k*(3-2*k); r=-np.radians(deg)*k; dx,dy=xx-x0,yy-y0; p=a.astype(np.float32); p[...,:3]*=p[...,3:]/255.
    q=cv2.remap(p,(x0+dx*np.cos(r)-dy*np.sin(r)).astype(np.float32),(y0+dx*np.sin(r)+dy*np.cos(r)).astype(np.float32),cv2.INTER_CUBIC,borderValue=(0,0,0,0)); q=np.clip(q,0,255); q[...,:3]=np.where(q[...,3:]>0,q[...,:3]*255./np.maximum(q[...,3:],1),0); return np.clip(q,0,255).astype(np.uint8)
def shutbook():
    """one cover of the open red book, with its back, and the edge of the pages beside it"""
    b=Image.open('assets/cut/s02/cast6/poet/openbook.png').convert('RGBA'); W,H=230,300; o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle((20,10,W-4,H-8),6,fill=(232,216,176,255),outline=(44,20,16,255),width=4); [d.line((W-20+4*i,16,W-20+4*i,H-14),fill=(170,146,104,255),width=1) for i in range(4)]
    c=b.crop((330,70,610,392)).resize((W-46,H-6),3); m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.size[0]-1,c.size[1]-1),8,fill=255); bg=Image.new('RGBA',c.size,(150,30,26,255)); bg.alpha_composite(c); o.paste(bg,(24,3),m); s=b.crop((306,50,346,420)).resize((36,H),3); bg=Image.new('RGBA',s.size,(150,30,26,255)); bg.alpha_composite(s); o.paste(bg,(2,0)); d=ImageDraw.Draw(o); d.rounded_rectangle((1,1,W-22,H-2),8,outline=(44,14,12,255),width=4); return o
if __name__=='__main__':
    B=shutbook(); J={}
    for n in F:
        a=np.asarray(Image.open(f'assets/cut/s08/bk/poet_{n}.png').convert('RGBA')); h,w=a.shape[:2]; hand=np.where(a[480:760,:60,3]>200); hy=480+hand[0].max()
        def book(x):
            o=Image.new('RGBA',(w+PAD,h),(0,0,0,0)); b=B.rotate(9,expand=True,resample=3); o.alpha_composite(b,(PAD+52-b.size[0]//2,int(hy)-52)); o.alpha_composite(Image.fromarray(x),(PAD,0)); return np.asarray(o)
        s=book(smile(a,n))
        for k,v in((n+'_b',book(a)),(n+'_s',s),(n+'_t',tilt(s,n,5.)),(n+'_n',tilt(s,n,9.))): Image.fromarray(v).save(O+k+'.png'); print(k,v.shape,hy)
    json.dump(dict(pad=PAD),open(O+'poet.json','w'))
