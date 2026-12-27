"""s32: cleaner pictures of the many-headed one (assets/cut/s12/form stays as it is; deep.py puts these in place of the old ones, same size).
 x_*.png   the arms: the ragged silver of the weapons goes, each weapon is drawn again behind the hand: clean contour, dark ink line, three tones of steel
 hair2/3, body2   the starry breast: smooth outer contour, ink line, darker towards the sides, a little nearer to the slate of the sky
 lid*.png  the closed eyes of the four faces in the middle (one slow blink)
 face_awe.png  the frightened face of the paper devil with its pupils up; glee_up.png the grin"""
import cv2,numpy as np,json,math,skia
cv2.setNumThreads(4); D='assets/cut/s12/form/'; O='assets/cut/s32/form/'; R=np.random.default_rng(5); SS=4
INK=np.array((36,30,34.))
def curve(P,closed=True,n=10):
    P=np.array(P,float); N=len(P); o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i+j)%N] for j in(-1,0,1,2)) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)])
        for u in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    if not closed: o.append(P[-1])
    return np.array(o)
def steel(sz,shapes,col='steel'):
    """shapes: ('poly',points,smooth) | ('line',points,widths) | ('disc',x,y,r) | ('ring',x,y,r,r2). One piece of metal with an ink line"""
    h,w=sz; m=np.zeros((h*SS,w*SS),np.uint8); q=lambda P:[(np.array(P,float)*SS).round().astype(np.int32)]
    for s in shapes:
        if s[0]=='poly': cv2.fillPoly(m,q(curve(s[1]) if s[2] else s[1]),255)
        elif s[0]=='line':
            P=curve(s[1],False); W=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(s[2])),s[2]); [cv2.circle(m,tuple(int(v*SS) for v in p),max(1,int(r*SS/2)),255,-1) for p,r in zip(np.concatenate([P[:-1]+(P[1:]-P[:-1])*u for u in np.linspace(0,1,8)]),np.tile(W[:-1],8))]
        elif s[0]=='disc': cv2.circle(m,(int(s[1]*SS),int(s[2]*SS)),int(s[3]*SS),255,-1)
        elif s[0]=='ring': cv2.circle(m,(int(s[1]*SS),int(s[2]*SS)),int(s[3]*SS),255,-1); cv2.circle(m,(int(s[1]*SS),int(s[2]*SS)),int(s[4]*SS),0,-1)
    d=cv2.distanceTransform(m,cv2.DIST_L2,5)/SS; ds=cv2.GaussianBlur(np.minimum(d,14.),(0,0),SS*1.2); gx,gy=cv2.Sobel(ds,cv2.CV_32F,1,0),cv2.Sobel(ds,cv2.CV_32F,0,1); n=np.sqrt(gx*gx+gy*gy)+1e-3; l=(-gx*.55-gy*.83)/n*np.clip(n*4,0,1)*-1
    f=lambda x,a,b:np.clip((x-a)/(b-a),0,1); T=(np.array((74,72,70.)),np.array((116,122,126.)),np.array((164,176,184.))) if col=='steel' else (np.array((36,44,120.)),np.array((52,62,168.)),np.array((86,98,206.)))
    c=T[0]+(T[1]-T[0])*f(l,-.45,-.25)[...,None]; c=c+(T[2]-c)*(f(l,.35,.55)*.9)[...,None]; g=cv2.resize(R.normal(0,1,(h,w)).astype(np.float32),(w*SS,h*SS),interpolation=cv2.INTER_CUBIC); c=c*(1+.05*g[...,None]); q2=cv2.resize(R.normal(0,1,(h//9+1,w//9+1)).astype(np.float32),(w*SS,h*SS),interpolation=cv2.INTER_CUBIC); c=c*(1+.075*q2[...,None])          # worn pigment, like the arms beside it
    if col=='steel': e=(np.clip(1-np.abs(d-7.2)/.9,0,1)*np.clip(q2*.5+1.05,0,1))[...,None]; c=c*(1-.75*e)+np.array((120,178,205.))*.75*e          # one engraved line of old gold inside the edge
    ln=(np.clip(1-(d-1.25-.35*q2)/.7,0,1))[...,None]; c=c*(1-ln)+INK*ln; a=(m/255.)[...,None]; o=np.concatenate([c*a,a*255],-1).astype(np.float32); o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA); al=o[...,3:]/255; o[...,:3]/=np.maximum(al,1e-3); return o
def under(top,low):
    a,b=top[...,3:]/255.,low[...,3:]/255.; A=a+b*(1-a); c=(top[...,:3]*a+low[...,:3]*b*(1-a))/np.maximum(A,1e-4); return np.concatenate([c,A*255],-1)
# region: ('all',x0,y0,x1,y1) everything goes; ('grey',...) only what has no colour
W=dict(
 L2=([('all',300,320,418,634),('grey',400,560,440,652),('grey',418,690,446,756)],[('steel',[('line',[(378,420),(409,635),(431,744)],[10,10,10]),('disc',373,398,33),('disc',367,356,8),('line',[(367,350),(366,340)],[8,3]),('disc',380,436,10)])]),
 L3=([('all',320,330,528,640)],[('red',[('line',[(397,346),(520,640),(573,764)],[9,10,10])]),('steel',[('poly',[(341,364),(344,402),(354,444),(374,484),(405,518),(408,494),(413,474),(442,466),(438,453),(410,459),(391,446),(376,420),(371,392),(406,391),(403,377),(374,378)],0)])]),
 L5=([('all',330,320,506,424)],[('steel',[('poly',[(342,374),(366,350),(396,341),(432,347),(466,370),(492,402),(512,436),(498,444),(470,426),(440,392),(408,373),(374,368)],1)])]),
 L8=([('grey',330,612,432,716)],[('steel',[('ring',386,662,42,22)])]),
 L6=([('all',330,320,494,480),('grey',480,470,506,496),('grey',552,528,612,576)],[('steel',[('line',[(420,410),(496,492),(588,560)],[9,9,10]),('poly',[(343,348),(385,340),(425,410),(414,419),(345,397)],0),('disc',424,416,10)])]),
 R11=([('grey',640,420,800,592)],[('steel',[('line',[(552,592),(606,572),(690,560)],[13,12,12]),('poly',[(655,552),(690,532),(728,494),(754,462),(775,434),(772,470),(756,508),(728,546),(694,574),(664,576)],1)])]),
 R4=([('all',630,330,797,668)],[('steel',[('line',[(706,440),(656,680),(624,792)],[10,10,9]),('line',[(704,448),(686,430),(680,404),(684,374)],[10,12,11,2]),('line',[(706,448),(712,412),(724,354)],[8,18,2]),('line',[(708,448),(730,434),(740,408),(766,391)],[10,12,11,2]),('disc',703,470,9)])]),
 R5=([('grey',640,330,800,716),('all',650,330,800,700)],[('steel',[('poly',[(658,718),(676,640),(704,500),(729,382),(744,350),(760,346),(772,372),(752,440),(718,600),(692,718)],0)])]),
 R3=([('all',600,330,740,788)],[('red',[('line',[(663,628),(624,800),(586,936)],[8,8,8])]),('steel',[('poly',[(716,340),(704,384),(684,450),(672,494),(678,526),(666,560),(657,634),(669,636),(682,562),(690,530),(702,498),(708,446),(714,392)],1),('disc',677,552,8)])]),
 R6=([('grey',660,330,812,562),('all',690,330,812,540)],[('steel',[('line',[(742,418),(676,562),(622,650)],[10.5,10.5,10]),('poly',[(744,340),(802,378),(750,410),(738,404)],0),('disc',741,419,10)])]),
 R7=([('grey',680,330,812,524)],[('steel',[('line',[(724,462),(692,526)],[10,10]),('line',[(738,452),(756,432),(774,434),(772,458),(756,486)],[14,14,13,11,2]),('poly',[(789,340),(768,372),(744,416),(720,458),(733,470),(754,440),(778,390)],1),('disc',719,467,11)])]),
 R10=([('all',800,340,931,460)],[('red',[('line',[(712,468),(812,402)],[10,9])]),('steel',[('poly',[(801,398),(834,360),(852,378),(880,398),(920,402),(908,424),(882,440),(846,444),(806,434),(818,420),(814,406)],0)])]),
 R8=([('all',690,392,842,566)],[('steel',[('line',[(702,582),(824,390)],[8.5,8.5]),('line',[(716,582),(840,402)],[8.5,8.5])])]))
prev=[]
for n,(rm,dr) in W.items():
    i=cv2.imread(D+f'x_{n}.png',-1).astype(np.float32); h,w=i.shape[:2]; k=np.ones((h,w),np.float32); sat=i[...,:3].max(-1)-i[...,:3].min(-1); sat=cv2.GaussianBlur(sat,(0,0),1.5)
    for kd,x0,y0,x1,y1 in rm:
        z=np.zeros((h,w),bool); z[y0:y1,x0:x1]=1; z&=(sat<52) if kd=='grey' else True; k[z]=0
    k=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3))) if 1 else k,(0,0),.6); i[...,3]*=k
    for col,sh in reversed(dr): i=under(i,steel((h,w),sh,col))
    cv2.imwrite(O+f'x_{n}.png',np.clip(i,0,255).astype(np.uint8)); a=i[...,3:]/255; prev.append((n,i[...,:3]*a+np.array((90,60,40))*(1-a)))
# ------------------------------------------------ the breast
P=json.load(open(D+'form.json'))['parts']; bx=P['body']['box']; hx=P['hair']['box']
body=cv2.imread(D+'body2.png',-1).astype(np.float32); b8=cv2.resize(body,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC)          # .5 -> .8 of the scan
hair=cv2.imread(D+'hair2.png',-1).astype(np.float32); H,Wd=hair.shape[:2]; ox,oy=(bx[0]-hx[0])*.8,(bx[1]-hx[1])*.8
M=np.float32([[1,0,ox],[0,1,oy]]); ba=cv2.warpAffine(b8[...,3],M,(Wd,H)); U=((ba>110)|(hair[...,3]>110)).astype(np.uint8)
U=cv2.morphologyEx(U,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))); U=cv2.morphologyEx(U,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); s=cv2.GaussianBlur(U.astype(np.float32),(0,0),17); s=np.clip((s-.5)*26+.5,0,1); low=int((3560-hx[1])*.8); s[low:]=np.maximum(s[low:],U[low:])          # below the elbows the hands of the next rank lie on it: left alone
d=cv2.distanceTransform((s>.5).astype(np.uint8),cv2.DIST_L2,5); yy=np.mgrid[0:H,0:Wd][0]; upper=np.clip((low-yy)/60.,0,1)
for f in('hair2','hair3'):
    a=cv2.imread(D+f+'.png',-1).astype(np.float32); al=a[...,3]; solid=al>200; _,lab=cv2.distanceTransformWithLabels((~solid).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); idx=np.zeros(lab.max()+1,np.int64); idx[lab[solid]]=np.flatnonzero(solid); fill=a[...,:3].reshape(-1,3)[idx[lab]]
    a[...,:3]=np.where((al<250)[...,None],fill,a[...,:3]); rim=((d<16)&(ba<255*2)).astype(np.float32); edge=((cv2.GaussianBlur(ba,(0,0),2)<250)|(d<14))*1.; whip=None
    collar=cv2.warpAffine(b8,M,(Wd,H)); warm=((collar[...,2]>collar[...,0]+18)|((collar[...,:3].min(-1)>120)))&(collar[...,3]>120); warm=cv2.dilate(cv2.morphologyEx(warm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9))),np.ones((5,5)))>0; warm|=np.mgrid[0:H,0:Wd][1]>9e9
    brown=(collar[...,2]>collar[...,0]+18)&(collar[...,:3].max(-1)<170); na=np.where((d<15)&(~(warm&~brown)),255.,al)*s; a[...,3]=al*(1-upper)+na*upper
    c=a[...,:3]; g=c.mean(-1,keepdims=True); c=c*.80+g*np.array((1.25,1.0,.80))*.26; sh=(1-.42*np.exp(-d/95.))[...,None]; ln=np.clip(1-(d-3.)/2.,0,1)[...,None]*.75*upper[...,None]; a[...,:3]=np.clip((c*sh)*(1-ln)+INK*.6*ln,0,255); cv2.imwrite(O+f+'.png',a.astype(np.uint8))
# the body under it: what sticks out over the smooth contour goes (not the whip)
S_=cv2.warpAffine(s,cv2.invertAffineTransform(np.float32([[1.6,0,ox],[0,1.6,oy]])),(body.shape[1],body.shape[0]),flags=cv2.INTER_AREA); inside=np.mgrid[0:body.shape[0],0:body.shape[1]][0]<(low-oy)/1.6-20
col=body[...,2]>body[...,0]+25; whip=cv2.dilate((col&(body[...,2]>110)).astype(np.uint8),np.ones((3,3)))>0; blue=(body[...,0]>body[...,2]+25); out=(S_<.5)&inside&(blue|~whip); body[...,3]=np.where(out,0,body[...,3]); cv2.imwrite(O+'body2.png',body.astype(np.uint8))
# ------------------------------------------------ closed eyes
E=dict(h0C=(3.196,[(222,268),(445,262)]),h1C=(2.834,[(187,226),(432,216)]),h2C=(3.084,[(266,244),(490,238)]),h3C=(2.564,[(216,226),(432,221)]))
for n,(k,ey) in E.items():
    i=cv2.imread(D+n+'.png',-1); h,w=i.shape[:2]; o=np.zeros((h*3,w*3,4),np.float32)
    for x,y in ey:
        x,y=x/k*3,y/k*3; r=72/k*3; ht=30/k*3; sk=np.median(i[int(y/3-38/k):int(y/3-26/k),int(x/3-30/k):int(x/3+30/k),:3].reshape(-1,3),0); u=np.linspace(-1,1,30); up=np.stack([x+r*u,y-ht*(1-u**2)-2],1); dn=np.stack([x+r*u,y+ht*.86*(1-u**2)],1); m=np.zeros((h*3,w*3),np.uint8); cv2.fillPoly(m,[np.concatenate([up,dn[::-1]]).round().astype(np.int32)],255,cv2.LINE_AA); a=(cv2.GaussianBlur(m,(0,0),1.6)/255.)[...,None]
        yy_,_=np.mgrid[0:h*3,0:w*3]; t=np.clip((yy_-(y-ht))/(2*ht),0,1)[...,None]; c=sk*(1.10-.30*t); o[...,:3]=o[...,:3]*(1-a)+c*a; o[...,3:]=np.maximum(o[...,3:],a*255); q=np.zeros((h*3,w*3),np.uint8); cv2.polylines(q,[dn.round().astype(np.int32)],False,255,int(max(3,15/k)),cv2.LINE_AA); q=(q/255.)[...,None]; o[...,:3]=o[...,:3]*(1-q)+np.array((28,24,28.))*q; o[...,3:]=np.maximum(o[...,3:],q*255)
    o[...,:3]*=o[...,3:]/255; o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); cv2.imwrite(O+'lid_'+n+'.png',np.clip(o,0,255).astype(np.uint8)); a=o[...,3:]/255; z=i[...,:3]*(1-a)+o[...,:3]*a; prev.append((n,z))
# ------------------------------------------------ faces of the paper devil
for src,dst,ey,r,to in(('fear','face_awe',[(208,115),(366,115)],15,(-7,-27)),('glee','face_leer',[(213,125),(361,125)],17,(0,-13))):
    f=cv2.imread(f'assets/cut/paperdevil/face_{src}.png',-1); 
    for x,y in ey:
        for rr in(1,):
            m=np.zeros(f.shape[:2],np.uint8); cv2.circle(m,(x,y),r+3,255,-1); m[f[...,3]<200]=0
            f[...,:3]=cv2.inpaint(f[...,:3],m,4,cv2.INPAINT_TELEA)
    for i,(x,y) in enumerate(ey):
        X=x+to[0]*(1 if i==0 else -1); Y=y+to[1]; cv2.circle(f,(X,Y),r,(18,22,26,255),-1,cv2.LINE_AA); cv2.circle(f,(X+4,Y-5),4,(225,235,235,255),-1,cv2.LINE_AA)
    cv2.imwrite(O+dst+'.png',f); a=f[...,3:]/255.; prev.append((dst,f[...,:3]*a+90*(1-a)))
o=[]
for n,q in prev:
    if q.shape[0]>800: ys=slice(300,960); xs=slice(260,960); q=q[ys,xs]
    k=min(480/q.shape[0],480/q.shape[1]); q=cv2.resize(q.astype(np.uint8),None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); c=np.zeros((480,480,3),'u1'); c[:q.shape[0],:q.shape[1]]=q; o.append(c)
o+=[np.zeros((480,480,3),'u1')]*(20-len(o)); import sys
if len(sys.argv)>1:
    cv2.imwrite(sys.argv[1]+'/F1.png',np.vstack([np.hstack(o[i:i+4]) for i in(0,4,8)])); cv2.imwrite(sys.argv[1]+'/F2.png',np.vstack([np.hstack(o[i:i+4]) for i in(12,16)]))
    z=[]
    for f in('body2','hair2'): q=cv2.imread(O+f+'.png',-1); a=q[...,3:]/255.; q=(q[...,:3]*a+200*(1-a)).astype('u1'); k=900/q.shape[0]; z.append(cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1]+'/F3.png',np.hstack(z))
