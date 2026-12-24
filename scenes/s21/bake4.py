"""the empty picture painted shut with the painter's own strokes: full.png (land and bridge), water.png"""
from lib21 import *
from bake2 import ss
E=np.asarray(Image.open(F+'E.png').convert('RGB')).astype(np.float32); K=np.asarray(Image.open(F+'clean.png').convert('RGB')).astype(np.float32)
mm=lambda n: np.asarray(Image.open(F+'m_'+n+'.png')).astype(np.float32)/255
B=lambda a,s,t=None: cv2.GaussianBlur(a,(0,0),s,sigmaY=t or s)
def strokes(src,box,mask,size,sig=9,seed=1,n=None,flip=True,gain=1.):
    """dead leaves: ragged patches of the painter's own brush detail (detail only, no colour) laid over each other inside mask"""
    x0,y0,x1,y1=box; s=src[y0:y1,x0:x1]; hf=(s-B(s,sig))*gain; r=np.random.RandomState(seed); w,h=size; ys,xs=np.where(mask>.02); X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; out=np.zeros((Y1-Y0,X1-X0,3),np.float32); w=min(w,x1-x0-2); h=min(h,y1-y0-2); n=n or int(5*(Y1-Y0)*(X1-X0)/(w*h))+6
    for i in range(n):
        a,b=r.randint(0,x1-x0-w+1),r.randint(0,y1-y0-h+1); p=hf[b:b+h,a:a+w]; p=p[:,::-1] if flip and r.rand()<.5 else p
        nz=cv2.resize(r.normal(0,1,(max(3,h//14),max(3,w//14))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j]; k=np.clip((1-(np.abs(xx)**4+np.abs(yy)**4)+.22*nz-.18)*7,0,1)[...,None].astype(np.float32)
        cx,cy=r.randint(-w//2,X1-X0-w//2+1),r.randint(-h//2,Y1-Y0-h//2+1); u0,v0=max(0,cx),max(0,cy); u1,v1=min(X1-X0,cx+w),min(Y1-Y0,cy+h)
        if u1<=u0 or v1<=v0: continue
        q=slice(v0-cy,v1-cy),slice(u0-cx,u1-cx); out[v0:v1,u0:u1]=out[v0:v1,u0:u1]*(1-k[q])+p[q]*k[q]
    o=np.zeros_like(src); o[Y0:Y1,X0:X1]=out; return o
def lay(a,mask,src,box,size,sig=9,lf=8,**k): return over(a,B(a,lf)+strokes(src,box,mask,size,sig,**k),mask)
A=K.copy()
rid=np.maximum.reduce([grow(np.maximum.reduce([mm(n) for n in('P1','P2','FO','falcon')]),7),poly([(275,325),(392,318),(392,400),(280,400)]),poly([(520,370),(610,370),(610,410),(520,400)]),poly([(845,540),(895,520),(895,560),(850,570)]),poly([(330,600),(870,560),(870,632),(700,618),(650,648),(560,640),(330,650)])]); rid=B(rid,1.5)
# 1 the ground behind the riders: earth strokes from the open road
gr=poly([(225,440),(1100,430),(1100,640),(225,640)],1)*rid; A=lay(A,gr,E,(1255,622,1682,692),(130,56),8,10,seed=2)
# 2 the far parapet: its top edge as painted on the left and on the right, masonry strokes from the bridge
top=[(222,569),(300,563),(420,558),(560,556),(700,556),(830,557),(905,559),(950,578),(960,600)]; par=poly(top+[(960,640),(222,660)],.8); st=E[590:680,60:215].reshape(-1,3).mean(0); pm=par*rid
A=over(A,np.broadcast_to(st*np.array([1.,1.,1.02]),A.shape)+strokes(E,(60,600,215,700),pm,(110,56),14,seed=4,n=160)+strokes(E,(140,690,500,760),pm,(110,40),6,seed=5)*.5,pm)
z=np.zeros((PH,PW),np.uint8); cv2.polylines(z,[np.array(np.array(top)*8,np.int32)],False,255,3,cv2.LINE_AA,3); e=B(z.astype(np.float32)/255,.8)*rid; A=over(A,np.broadcast_to(np.array([72,66,66.]),A.shape),np.clip(e*.75,0,1))
# 3 the crown: leaves from higher up in the same trees, with a ragged lower edge
r=np.random.RandomState(7); xs=np.arange(222,792,9); low=[(x,455+9*np.sin(x*.031)+10*np.sin(x*.083+1)+r.uniform(-7,7)) for x in xs]; cr=np.zeros((PH,PW),np.float32)
for x,y in low: cv2.circle(cr,(int(x),int(y)),int(r.uniform(7,13)),1.,-1,cv2.LINE_AA)
cr=np.maximum(cr,poly([(222,300)]+[(x,y) for x,y in low]+[(792,300)])); cr=cr*rid*(poly([(222,290),(772,290),(780,420),(770,470),(222,480)],2)); lf=B(np.where((A[...,1]-A[...,0]>4)[...,None],A,np.array([62,92,72.],np.float32)),16); dy=(np.arange(PH)[:,None,None]-330)/130; lfc=lf*np.clip(1.03-.10*np.clip(dy,0,1),.8,1.1)
A=over(A,lfc+strokes(E,(190,75,700,300),cr,(130,100),16,seed=9),cr)
# 4 trunks: the painter's, each used once and never the same size
def trunk(box,x,y,s,fl):
    x0,y0,x1,y1=box; c=E[y0:y1,x0:x1]; l=B(c,1.)@np.array([.3,.59,.11],np.float32); m=ss(108-l,0,22)*poly([(4,0),(x1-x0-4,0),(x1-x0-2,y1-y0),(2,y1-y0)],1,(y1-y0,x1-x0)); 
    if fl: c,m=c[:,::-1],m[:,::-1]
    c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); m=cv2.resize(m,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA); h,w=m.shape; X,Y=int(x-w/2),int(y-h); q=slice(Y,Y+h),slice(X,X+w); k=m*rid[q]*(1-cr[q]*.0); A[q]=A[q]*(1-k[...,None])+c*k[...,None]
trunk((58,450,108,572),300,556,.92,True); trunk((150,455,196,530),352,546,1.22,False); trunk((58,450,108,572),655,552,.80,False); trunk((150,455,196,530),716,540,1.12,True); A=over(A,lfc+strokes(E,(190,75,700,300),cr,(130,100),16,seed=9),cr*poly([(222,300),(792,300),(792,448),(222,452)],3))
SC=np.maximum.reduce([poly([(1418,58),(1480,58),(1480,104),(1418,104)]),poly([(1598,196),(1650,196),(1650,236),(1598,236)]),poly([(1428,552),(1506,552),(1506,622),(1428,622)])]); A=lama(A,SC)      # three hairs and scratches on the parchment
Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(F+'A.png'); show('clean_r.png',A,(40,200,1140,760),1.6)
