"""Round 4 drawings: the digger's new head (a pink bald man: the crank turner of the shared cast without his cap), one thin old-paper edge for every figure (assets/cut/s02/cast4),
fine ink on the far planes (plates *_ink.png), brass pins on the Fool's shoulders, the dark wood that closes the scene made of the trees of scene 03.   python bake_r4.py SCRATCH [names]"""
import os,sys,json,math,shutil,numpy as np,cv2,skia; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bakelib import *; from bake_rim import noise; from bake_r3 import sk,lay,big,thin,eye,st,fl,path,INK; cv2.setNumThreads(4)
P='assets/plates/s02/'; K='assets/cut/cast/'; C='assets/cut/s02/'; O=C+'cast4/'; W3='assets/cut/s03/'; V=np.array([198,174,132],np.float32)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
G=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
# ---------------------------------------------------------------- the cut edge
def edgewidth(a):
    """how wide the vellum edge of this picture is, in its own pixels"""
    m=a[...,3]>128; d=cv2.distanceTransform(np.pad(m,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; c=G(a[...,:3],.8); mn,mx=c.min(-1),c.max(-1); pal=(c[...,0]>120)&(c[...,0]-c[...,2]>12)&(c[...,0]-c[...,2]<110)&(c[...,1]>c[...,2])&(np.abs(c[...,0]-c[...,1])<45)
    f=[float(pal[(d>i)&(d<=i+1)].mean()) if ((d>i)&(d<=i+1)).any() else 0 for i in range(30)]; top=max(f[:4]); 
    return next((i for i in range(1,30) if f[i]<max(.30,top*.55)),30),top
def edge(a,scale,want=2.0,w0=None,dark=.90):
    """leave an edge of `want` screen pixels where there is a wider one"""
    w,top=edgewidth(a) if w0 is None else (w0,1.); keep=want/scale
    return thin(a,w,min(1.,keep/max(w,1e-3)),dark) if w>keep*1.1 and top>.35 else a
def addedge(a,px,col=V,seed=3):
    p=int(px*2+4); a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT); m=a[...,3]/255; h,w=m.shape; d=G(cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5),max(.7,px*.4)); al=np.maximum(np.clip(px*(1+.25*noise(h,w,int(px*8+6),seed))-d+.5,0,1),m); pap=col+noise(h,w,2,3)[...,None]*4+noise(h,w,24,4)[...,None]*6
    return np.dstack([a[...,:3]*m[...,None]+pap*(1-m[...,None]),al*255]),p
def edges():
    PX=dict(ploughman=7,builder1=5,builder2=5,sower=4)      # measured width of the old edge in the pixels of the part; pale things (horse, hands, wood) are named here so that nothing is eaten
    for n,s_,sc,want in (('ploughman',K+'ploughman_rig',.375,1.5),('ploughhorse',K+'ploughhorse_rig',.29,1.8),('sower',C+'sower_rig',.42,1.5),('poet',C+'cast3/poet',.22,9),('painter',C+'cast3/painter',.18,9),('builder1',C+'cast3/builder1',.5,9),('builder2',C+'cast3/builder2',.56,9)):
        d=O+n+'/'; os.makedirs(d,exist_ok=True); r=json.load(open(s_+'/rig.json')); 
        for k,v in r['parts'].items():
            for f in {v['img'],*v.get('faces',{}).values()}:
                a=src(s_+'/'+f); q=sc*v.get('scale',1.)
                if n in('ploughman','sower'): a=thin(a,PX[n],min(1.,want/q/PX[n]),.88)
                if n=='ploughhorse': a=thin(a,7,.95,.74)
                save(d+f,a)
        json.dump(r,open(d+'rig.json','w'))
    d=C+'dog4/'; os.makedirs(d,exist_ok=True)
    for f in os.listdir(C+'dog'):
        if f.endswith('.png'): save(d+f,thin(src(C+'dog/'+f),8,.36,.72))
    shutil.copy(C+'dog/poses.json',d+'poses.json')
    a,p=addedge(src(P+'house_half.png'),2.4,V*.92); save(P+'house_half4.png',a); print('house pad',p)
# ---------------------------------------------------------------- the digger
def digger():
    d=O+'builder1/'; r=json.load(open(C+'cast3/builder1/rig.json')); a=big(src(K+'wrk_crank/head.png'),3); h,w=a.shape[:2]; m=a[...,3]/255; c=a[...,:3]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); rr,gg,bb=c[...,0],c[...,1],c[...,2]
    g=(G(gg-rr,2)>-12)&(G(gg-bb,2)>9)&(yy<360); g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)); n,lb,stt,_=cv2.connectedComponentsWithStats(g); g=lb==1+int(np.argmax(stt[1:,4])); capm=poly((h,w),[(0,0),(530,0),(500,150),(462,178),(400,168),(340,158),(262,186),(190,258),(128,340),(104,430),(84,500),(0,500)],7.)*m; cap=np.maximum(G(g,1.5)*(yy<340),0)*m; cap=np.maximum(cap*.0,capm); 
    skin=np.array([238,184,158],np.float32); shade=np.array([176,108,90],np.float32); lite=np.array([255,232,214],np.float32)
    q=np.hypot((xx-270)/265,(yy-190)/235); s=np.clip(1.12-.62*q**1.6-.22*np.clip((xx-330)/170,0,1),0,1); dome=shade+(skin-shade)*np.clip(s*1.25,0,1)[...,None]; hi=np.exp(-(((xx-235)/62)**2+((yy-75)/34)**2)); dome=dome+(lite-dome)*(hi*.75)[...,None]; tex=noise(h,w,3,5)*3.2+noise(h,w,11,6)*3.5; dome=dome+tex[...,None]
    f=c/255; L=f@np.array([.35,.45,.2],np.float32); sat=(f.max(-1)-f.min(-1)); face=np.clip((sat-.10)/.12,0,1)*(f[...,0]>f[...,1])*np.clip((L-.16)/.14,0,1); face=G(face,1.6)*(1-cap)*np.clip((500-yy)/90,0,1); Lp=np.clip(L*1.42+.10,0,1); fc=np.stack([np.interp(Lp,[0,.3,.55,.8,1],[60,166,226,247,255]),np.interp(Lp,[0,.3,.55,.8,1],[34,92,160,208,240]),np.interp(Lp,[0,.3,.55,.8,1],[30,78,136,184,222])],-1); c=c*(1-.88*face[...,None])+fc*.88*face[...,None]; c=c*(1-cap[...,None])+dome*cap[...,None]; a[...,:3]=np.clip(c,0,255); dd=cv2.distanceTransform(np.pad((m>.5).astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1]; pale=((src(K+'wrk_crank/head.png')[...,:3].min(-1)>150).astype(np.uint8)); pale=cv2.resize(pale,(w,h),interpolation=cv2.INTER_NEAREST)*(dd<20); keep=np.where((dd<7)|(pale>0),0.,1.); keep=cv2.morphologyEx(keep.astype(np.float32),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); keep*=1-poly((h,w),[(165,560),(246,575),(280,615),(350,640),(430,655),(530,662),(680,600),(680,740),(100,740),(100,560)],2.); a[...,3]=255*ss(.3,.7,G(keep,3))*m
    
    def lines(k):
        for y,z in((150,1.),(172,.8)): k.drawPath(path([(250,y+8),(330,y-12*z),(420,y-4)]),st(3.6,(168,96,78),190))
        for p in([(262,20),(258,-2),(246,-14)],[(272,20),(276,-4),(292,-14)],[(282,22),(300,4),(318,2)]): k.drawPath(path([(x,y+18) for x,y in p]),st(4.5,(92,84,78)))
    pad=60; a=cv2.copyMakeBorder(a,pad,0,0,0,cv2.BORDER_CONSTANT); H=h+pad
    def contour(a): m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); e=np.clip(1-np.abs(d-3)/2.6,0,1)*(np.mgrid[0:a.shape[0],0:a.shape[1]][0]<330); a=a.copy(); a[...,:3]=a[...,:3]*(1-.72*e[...,None])+np.array([96,48,40])*.72*e[...,None]; return a
    a=contour(a); ex,ey=384,356+pad; EY=lambda k:k.drawOval(skia.Rect.MakeXYWH(ex-64,ey-52,128,100),fl((236,176,150)))
    def feel(k): EY(k); eye(k,ex-2,ey-4,92,66,8,-17,10); k.drawPath(path([(ex+78,ey-34),(ex+96,ey-58),(ex+112,ey-50)]),st(6))
    def see(k): EY(k); eye(k,ex-2,ey-8,108,92,20,14,26); k.drawOval(skia.Rect.MakeXYWH(ex+66,ey-46,44,64),fl((238,230,210))); k.drawOval(skia.Rect.MakeXYWH(ex+66,ey-46,44,64),st(4.2)); k.drawCircle(ex+94,ey-6,12,fl((44,26,20))); k.drawPath(path([(ex+62,ey-80),(ex+88,ey-98),(ex+116,ey-78)]),st(6,(70,44,32)))
    def mouth(k,w_,h_): k.drawOval(skia.Rect.MakeXYWH(552-w_/2,538+pad-h_/2,w_,h_),st(16,(214,138,116))); k.drawOval(skia.Rect.MakeXYWH(552-w_/2,538+pad-h_/2,w_,h_),fl((74,20,18))); k.drawOval(skia.Rect.MakeXYWH(552-w_/2,538+pad-h_/2,w_,h_),st(5))
    F=dict(head=a,head_feel=lay(a,sk(w,H,lambda k:(feel(k),mouth(k,46,26)))),head_see=lay(a,sk(w,H,lambda k:(see(k),mouth(k,70,84)))))
    for n,q in F.items(): q,p=addedge(q,9,V); q=lay(q,sk(q.shape[1],q.shape[0],lambda k:(k.translate(p,pad+p),lines(k)))); save(d+n+'.png',q)
    s=.72/3; r['parts']['head'].update(pivot=[330+p,640+pad+p],scale=s,at=[236.,60.]); r['parts']['cap'].update(at=[262+p,170+pad+p],scale=1/s*1.0); u=src(C+'cast3/builder1/arm_up.png'); hy,hx=np.mgrid[0:u.shape[0],0:u.shape[1]]; ha=(hx<190)&(hy<190)&(u[...,0]-u[...,1]<72)&(u[...,0]>120); ha=G(ha,.8)[...,None]; u[...,:3]=u[...,:3]*(1-ha)+np.clip(u[...,:3]*np.array([1.27,1.20,1.30]),0,255)*ha; save(d+'arm_up.png',u); json.dump(r,open(d+'rig.json','w'))
# ---------------------------------------------------------------- distance: pale, but drawn
def inked(n,out,scale,k=1.,sil=1.,hatch=.16,us=1.,col=(74,56,50)):
    """fine ink on the colour edges, a broken outline, thin hatching in the shade; line width about 1.7 px on screen"""
    a=src(P+n+'.png'); m=np.clip((a[...,3]/255-.5)*2.6+.5,0,1) if sil else (a[...,3]>2).astype(np.float32); h,w=m.shape; f=a[...,:3].copy(); hole=m<.5; bg=cv2.blur(f*m[...,None],(15,15))/np.maximum(cv2.blur(m,(15,15)),1e-2)[...,None]; f=np.where(hole[...,None],bg,f); f=np.clip(f,0,255)
    q8=np.clip(f,0,255).astype(np.uint8); q8=cv2.medianBlur(q8,5); b=q8.astype(np.float32)
    for _ in range(3): b=cv2.bilateralFilter(b,9,30,2.2/scale)
    f=b+(f-b)*.30; f=f+us*(.95*(b-G(b,1.4/scale))+.40*(b-G(b,5/scale))); L=b@np.array([.35,.45,.2],np.float32); s0=.72/scale; D=G(L,s0)-G(L,s0*2.4); ln=ss(1.6,6.5,-D); Cb=cv2.cvtColor(np.clip(b,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); D2=np.abs(G(Cb[...,1],s0)-G(Cb[...,1],s0*2.4))+np.abs(G(Cb[...,2],s0)-G(Cb[...,2],s0*2.4)); ln=np.maximum(ln,.5*ss(1.8,5.,D2)*(D<0))
    n,lb,stt,_=cv2.connectedComponentsWithStats((ln>.30).astype(np.uint8)); big_=(stt[:,4]>90/scale)&(np.maximum(stt[:,2],stt[:,3])>17/scale); big_[0]=False; ln*=np.clip(G(cv2.dilate(big_[lb].astype(np.float32),np.ones((3,3))),1.),0,1)
    br=np.clip(.80+.38*noise(h,w,int(26/scale),7),.25,1.); ln=ln*br*k; d=cv2.distanceTransform((np.pad(m,1)>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; wd=.95/scale*np.clip(1+.55*noise(h,w,int(18/scale),9),.2,1.8); e=np.clip(wd-np.abs(d-1.0/scale*.7)+.5,0,1)*sil*np.clip(.86+.5*noise(h,w,int(40/scale),11),.15,1.)*(np.arange(h)[:,None]<h-6)*((np.arange(w)[None]>5)&(np.arange(w)[None]<w-6))
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); Ls=G(L,3/scale); per=4.6/scale; hz=np.clip(1-np.abs(((xx*.72+yy*.70+4*noise(h,w,int(30/scale),13))%per)-per/2)/(.42/scale)*.8,0,1)*ss(118,70,Ls)*hatch*2.2
    q=np.clip(np.maximum(np.maximum(ln*.72,e*.80),hz),0,.9)[...,None]; f=np.clip(f,0,255)*(1-q)+np.array(col,np.float32)*q; save(P+out,np.dstack([np.clip(f,0,255),m*255]))
def towns():
    """sharp little cities for the far bank (the same painters, cut at their own size): they stand where the blue distance had only smears of gold"""
    a=src(C+'city.png'); h,w=a.shape[:2]; a=a[:int(h*.72)]; a[...,3]*=ss(0,60,a.shape[0]-np.arange(a.shape[0]))[:,None]; save(P+'town0.png',a)
    a=src(C+'castle_hill.png'); h,w=a.shape[:2]; a=a[:int(h*.42),:int(w*.69)]; yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32); print('castle',a.shape); a[...,3]*=ss(0,70,a.shape[0]-yy); save(P+'town1.png',a)
    a=src(C+'church_cliff.png'); h,w=a.shape[:2]; a=a[int(h*.02):int(h*.47),int(w*.60):]; a[...,3]*=ss(0,50,a.shape[0]-np.arange(a.shape[0]))[:,None]; save(P+'town2.png',a)
def far(): 
    inked('castle','castle_ink.png',.60); inked('patmos3','patmos_ink.png',.677,.85); inked('cliff2','cliff_ink.png',.46,.8); inked('hill_c','hill_ink.png',.66,.8); inked('far3','far_ink.png',.74,1.,0.,.0,1.25,(66,74,92)); a=np.asarray(Image.open(P+'far_ink.png')).astype(np.float32); a[...,3]=src(P+'far3.png')[...,3]; o=src(P+'far3.png')[...,:3]; yy=np.arange(a.shape[0])[:,None]; g=((G(o[...,0]-o[...,2],1.5)>-14)&(yy<620)&(np.arange(a.shape[1])[None]>140)).astype(np.uint8); g=G(cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),2.5); inv=1-g; c=a[...,:3]*inv[...,None]; f=G(c,26)/np.maximum(G(inv,26),.02)[...,None]; tex=np.stack([noise(a.shape[0],a.shape[1],7,31)*2.2+noise(a.shape[0],a.shape[1],2,32)*2.]*3,-1); a[...,:3]=np.clip(a[...,:3]*(1-g[...,None])+(f+tex)*g[...,None],0,255); save(P+'far_ink.png',a)
# ---------------------------------------------------------------- the Fool's shoulders
def pins():
    F=C+'fool2/'; M='assets/cut/fool/motley/'; r=json.load(open(F+'rig.json')); mr=json.load(open(M+'rig.json')); old=C+'fool2/_before4/'; os.makedirs(old,exist_ok=True)
    for f in('armL.png','armR.png','foreLs.png','foreR.png','rig.json'):
        if not os.path.exists(old+f): shutil.copy(F+f,old+f)
    r=json.load(open(old+'rig.json')); save(F+'armL.png',src(M+'armL.png')); a=src(old+'armR.png'); x,y=r['parts']['armR']['pivot']; j=src('assets/cut/fool/compass/joint.png'); ys,xs=np.where(j[...,3]>128); j=j[ys.min():ys.max()+1,xs.min():xs.max()+1]; s=46/max(j.shape[:2]); j=cv2.resize(j,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); l=np.zeros_like(a); y0,x0=int(y-j.shape[0]/2),int(x-j.shape[1]/2); l[y0:y0+j.shape[0],x0:x0+j.shape[1]]=j; sh=np.zeros_like(a); sh[...,:3]=(28,20,18); sh[...,3]=G(np.roll(l[...,3],(3,2),(0,1)),3)*.6*(a[...,3]/255); save(F+'armR.png',lay(lay(a,sh),l))
    for k in('foreLo',): v=dict(mr['parts'][k]); v['img']='../../fool/motley/'+v['img']; r['parts'][k]=v
    r['hides']['openL']=mr['hides']['openL']; o=src(M+'foreL_open.png'); print('open hand',o.shape,src(old+'foreLs.png').shape,mr['parts']['armL']['pivot'],r['parts']['armL']['pivot']); r['parts']['foreLs']['img']='../../fool/motley/foreL_open.png'; r['parts']['foreLs']['pivot']=mr['parts']['foreLo']['pivot']; a=src(old+'foreR.png'); save(F+'foreR.png',thin(a,9,.45,.9)); json.dump(r,open(F+'rig.json','w'),indent=1)
# ---------------------------------------------------------------- the wood
LEAD=1160
def wood():
    """the trees of scene 03, warmed a little towards the valley; then the trunk of the hand-over, whose near edge gets the engraved bark of the same trees"""
    H=1290; a=big(src(P+'closing.png'),.86)[:H]; F=np.zeros((H,LEAD+a.shape[1],4),np.float32)
    def put(b,x,y,mul=(1,1,1),lift=0):
        nonlocal F; b=b.copy(); b[...,:3]=np.clip(b[...,:3]*np.array(mul)+lift,0,255); h,w=b.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(F.shape[1],x+w),min(H,y+h)
        if x1>x0 and y1>y0: F[y0:y1,x0:x1]=lay(F[y0:y1,x0:x1],b[y0-y:y1-y,x0-x:x1-x])
    def tree(n,x,k,foot,mul,flip=False,bot=None):
        """stand a tree of scene 03 with its trunk foot at (x,foot)"""
        b=big(src(W3+n+'.png'),k); b=b[:, ::-1] if flip else b; h,w=b.shape[:2]; m=b[...,3]>128; row=np.where(m[int(h*.80)])[0]; cx=int(row.mean()); put(b,x-cx,foot-h,mul)
    dark=np.zeros((H,LEAD+260,4),np.float32); dark[...,:3]=(7,17,15); X=np.arange(LEAD+260,dtype=np.float32)[None]; Yv=np.arange(H)[:,None]; dark[...,3]=255*np.clip((X-330-30*np.sin(Yv*.013)-18*np.sin(Yv*.041))/70,0,1); put(dark,0,0)
    put(big(src(W3+'f_wallB.png'),.8),470,-140,(.62,.70,.60)); put(big(src(W3+'f_wallC.png'),.8),560,420,(.45,.55,.48))
    tree('t_main',600,.86,H-90,(1.5,1.5,1.3)); tree('t_spin',905,.66,H+10,(.80,.86,.70)); tree('t_left',735,1.0,H-60,(1.1,1.15,.95))
    # the trunk of the hand-over: its left strip in the engraved bark of t_spin
    b=src(W3+'t_spin.png')[1250:2700,178:330,:3]; bw=b.shape[1]; Yq,Xq=np.mgrid[0:H,0:760].astype(np.float32); al=a[:H,:760,3]/255; el=np.array([np.argmax(al[y]>.5) for y in range(H)],np.float32)[:,None]; e0=el; el=G(np.pad(el,((300,300),(0,0)),mode='edge'),46)[300:-300]; u=(Xq-el); per=bw*1.; tri=np.abs((u*.92+8*np.sin(Yq*.012))%(2*per)-per); my=(Yq*1.0+97*np.floor((u*.92)/per))%(2*b.shape[0]-2); my=np.abs(my-(b.shape[0]-1)); t=cv2.remap(b,np.clip(tri,0,bw-1).astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR); rnd=np.sqrt(np.clip((Xq-e0+6)/210,0,1))*np.clip(1.2-u/620,.35,1.2); t=t*(np.array([.66,.70,.52])*(.20+.80*rnd[...,None])); old=G(a[:H,:760,:3],18); kf=(1-ss(420,740,u))[...,None]; B=np.dstack([np.clip(t+old*.22,0,255),kf[...,0]*al*255]); save(P+'closing4_bark.png',B); put(a,LEAD,0)
    put(big(src(W3+'g_tuss1.png'),.9),700,H-190,(.9,.95,.8)); b=big(src(W3+'t_giant.png'),.72); hh,ww=b.shape[:2]; Yw,Xw=np.mgrid[0:hh,0:ww].astype(np.float32); pm=b.copy(); pm[...,:3]*=pm[...,3:]/255; pm=cv2.remap(pm,Xw+5*noise(hh,ww,34,21)+3*noise(hh,ww,9,22),Yw+3*noise(hh,ww,16,23),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); pm[...,:3]=np.where(pm[...,3:]>1,pm[...,:3]*255/np.maximum(pm[...,3:],1),0); put(pm,-50,H+110-hh,(1.7,1.9,1.4))
    g=big(src(P+'near_grass.png'),.62); g[...,3]*=1-np.clip((np.arange(g.shape[1])-900)/160,0,1)[None]; put(g,60,H-128,(.40,.50,.42)); save(P+'closing4.png',F)
if __name__=='__main__':
    w=sys.argv[2:] or ['edges','digger','far','towns','pins','wood']; [globals()[n]() for n in w]
