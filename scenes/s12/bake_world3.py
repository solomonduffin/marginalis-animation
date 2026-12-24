"""third pass: gold clouds with clean scalloped edges, the pine grove without its cut edge, no writing on the two demons and on the leaf in the breast, a clean place under the necklace. After bake_world.py and bake_world2.py.
.venv/Scripts/python.exe scenes/s12/bake_world3.py [clouds grove words breast]"""
import cv2,sys,os,json,shutil,glob; import numpy as np; cv2.setNumThreads(4)
O='assets/cut/s12/w/'; D='assets/cut/s12/form/'; E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); ss=lambda x,a,b:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def keep0(p):
    q=p[:-4]+'_0.png'
    if not os.path.exists(q): shutil.copy(p,q)
    return cv2.imread(q,-1)
def fill(im,ok,seed=1):
    """colour for pixels that are not gold: the nearest gold, with the grain of the gold"""
    w=ok.astype(np.float32); a=im.astype(np.float32); o=a.copy(); done=w.copy()
    for s in (3,9,27,81):
        b=cv2.GaussianBlur(a*w[...,None],(0,0),s); c=cv2.GaussianBlur(w,(0,0),s); m=(done<.5)&(c>.02); o[m]=(b/np.maximum(c,1e-4)[...,None])[m]; done[m]=1
    hp=a-cv2.GaussianBlur(a,(0,0),6); y,x=np.where(ok); r=np.random.default_rng(seed); g=np.roll(hp*w[...,None],(37,211),(0,1)); o[~ok]+=g[~ok]*.8; return o
def clouds():
    for n,green,cl,fb,fl,fr in (('cloud1',0,41,200,160,160),('band',0,41,0,100,100),('cloud3',1,61,230,240,60),('cloud4',0,71,230,200,240)):
        i=keep0(O+n+'.png'); im,a=i[...,:3],i[...,3]; L=cv2.cvtColor((im/255).astype(np.float32),cv2.COLOR_BGR2LAB); gold=(L[...,0]>56)&(L[...,1]>-6)&(L[...,2]>8); ok=cv2.erode(((a>100)&gold).astype(np.uint8),E(5))>0; H,W=a.shape; P=90
        m=np.pad(ok.astype(np.uint8),P); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,E(cl)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,E(51)); k,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
        k,l,s,_=cv2.connectedComponentsWithStats(1-m)
        for j in range(1,k):
            if s[j,4]<90000 and s[j,0]>0 and s[j,1]>0: m[l==j]=1
        # below its scalloped top edge the cloud is whole
        top=np.where(m.any(0),m.argmax(0),m.shape[0]); y=np.arange(m.shape[0])[:,None]; 
        if n!='band': m=((y>=top[None])&(y<P+H-4)).astype(np.uint8)
        s_=cv2.GaussianBlur(m.astype(np.float32),(0,0),9); s_=np.clip((s_-.5)*7+.5,0,1); s_=cv2.GaussianBlur(s_,(0,0),1.)[P:-P,P:-P]
        rgb=fill(im,ok); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); nz=cv2.resize(cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H//16+1,W//16+1)).astype(np.float32),(0,0),6),(W,H)); nz=nz/nz.std()*26; f=np.ones((H,W),np.float32)
        if fb: f*=ss(H-yy+nz,0,fb)
        f*=ss(xx+nz,0,fl)*ss(W-xx+nz,0,fr)
        # a thin darker contour inside the edge, as the painters draw it
        e=np.clip(cv2.GaussianBlur(s_,(0,0),5)-.62,0,1); lin=np.exp(-((cv2.GaussianBlur(s_,(0,0),7)-.80)/.07)**2)*s_*.16; rgb=rgb*(1-lin[...,None]*np.array([1.2,.95,.75]))
        cv2.imwrite(O+n+'.png',np.dstack([rgb,s_*f*255]).clip(0,255).astype(np.uint8),[16,3]); print(n,H,W)
def grove():
    i=keep0(O+'grove.png'); H,W=i.shape[:2]; m=np.ones((H,W),np.float32); cv2.fillPoly(m,[np.array([(1345,0),(1330,240),(1352,300),(1318,360),(1300,455),(1420,470),(1640,470),(1640,0)],np.int32)],0); cv2.fillPoly(m,[np.array([(1640,440),(1640,1185),(960,1185),(1060,1020),(1130,900),(1190,760),(1262,640),(1330,560),(1420,560),(1500,560)],np.int32)],0); m=cv2.GaussianBlur(m,(0,0),2.); y=np.arange(H)[:,None]; i[...,3]=(i[...,3]*m).astype(np.uint8); cv2.imwrite(O+'grove.png',i)
def paint_out(i,poly,thr=120,r=7,dil=7):
    im=i[...,:3].copy(); m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],1); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); d=cv2.dilate(((g<thr)&(m>0)).astype(np.uint8),E(dil)); d=(d>0)&(i[...,3]>200); j=cv2.inpaint(im,d.astype(np.uint8),r,cv2.INPAINT_TELEA).astype(np.float32); n=np.random.default_rng(1).normal(0,3.5,im.shape[:2])[...,None]; j[d]=(j+n)[d]; o=i.copy(); o[...,:3]=j.clip(0,255).astype(np.uint8); return o
def words():
    for n in ('oni','lantern'):
        s,d=f'assets/cut/cast/{n}',f'assets/cut/s12/{n}_rig'
        os.makedirs(d,exist_ok=True); [shutil.copy(f,d) for f in glob.glob(s+'/*') if os.path.isfile(f)]
    p='assets/cut/s12/oni_rig/robe.png'; i=cv2.imread(p,-1); k=i.shape[0]/800; o=paint_out(i,[(int(x*k),int(y*k)) for x,y in ((377,535),(452,535),(449,676),(372,672))],165,7,7); cv2.imwrite(p,o)
    for p in glob.glob('assets/cut/s12/lantern_rig/body*.png'):
        i=cv2.imread(p,-1); k=i.shape[0]/800; q=lambda P:[(int((x-691)*k),int(y*k)) for x,y in P]
        o=paint_out(i,q([(700,355),(784,330),(790,440),(796,640),(700,560)]),125); o=paint_out(o,q([(752,290),(792,190),(818,130),(862,90),(888,108),(880,165),(846,215),(812,262),(800,330),(764,335)]),105,7,7); o=paint_out(o,q([(1140,228),(1240,228),(1240,300),(1140,300)]),125); cv2.imwrite(p,o)
    v=[cv2.imread(f'assets/cut/s12/{f}.png',-1) for f in ('oni_rig/robe','lantern_rig/body')]; v=[cv2.resize((a[...,:3]*(a[...,3:]/255.)+np.array((200,60,200))*(1-a[...,3:]/255.)).astype(np.uint8),None,fx=700/a.shape[0],fy=700/a.shape[0]) for a in v]; cv2.imwrite('out/t12/words.jpg',np.hstack(v))
def breast():
    P=json.load(open(D+'form.json'))['parts']
    for n,K in (('body',.5),('breast',.8),('hair',.8)):
        if not os.path.exists(D+n+'_1.png'): shutil.copy(D+n+'.png',D+n+'_1.png')
        i=cv2.imread(D+n+'_1.png',-1).astype(np.float32); bx=P[n]['box']; f=lambda v,b:int(round((v-b)*K)); o=i.copy(); X0,X1,Y0,Y1=f(2995,bx[0]),f(3290,bx[0]),f(2598,bx[1]),f(2664,bx[1]); s=Y1-Y0; q=i[Y0+s:Y1+s,X0:X1]; h,w=q.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m=(np.clip(yy/(7*K),0,1)*np.clip((h-1-yy)/(20*K),0,1)*np.clip(np.minimum(xx,w-1-xx)/(20*K),0,1))[...,None]; o[Y0:Y1,X0:X1]=o[Y0:Y1,X0:X1]*(1-m)+q*m
        if n=='hair': # little losses of paint become night too
            a=(o[...,3]>140).astype(np.uint8); k,l,st,_=cv2.connectedComponentsWithStats(1-a); h_=np.isin(l,[j for j in range(1,k) if st[j,4]<1500]); d=cv2.dilate(h_.astype(np.uint8),E(5)); rgb=cv2.inpaint(o[...,:3].clip(0,255).astype(np.uint8),d,5,cv2.INPAINT_TELEA); o[...,:3]=np.where(d[...,None]>0,rgb,o[...,:3]); o[...,3]=np.where(d>0,255,o[...,3]); print('losses',int(h_.sum()))
        else: # the letters on the leaf
            o=paint_out(o.clip(0,255).astype(np.uint8),[(f(x,bx[0]),f(y,bx[1])) for x,y in ((3275,2960),(3600,3062),(3578,3150),(3258,3050))],112 if K>.6 else 135,4,5 if K>.6 else 3)
        cv2.imwrite(D+n+'.png',np.asarray(o).clip(0,255).astype(np.uint8))
        if n=='breast': cv2.imwrite('out/t12/br2.jpg',np.asarray(o)[250:950,650:1400,:3])
if __name__=='__main__':
    for n in (sys.argv[1:] or ['clouds','grove','words','breast']): globals()[n]()
