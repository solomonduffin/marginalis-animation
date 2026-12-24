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
    w2=cv2.GaussianBlur(cv2.erode(ok.astype(np.uint8),E(41)).astype(np.float32),(0,0),4); hp=a-cv2.GaussianBlur(a,(0,0),6); g=np.roll(hp*w2[...,None],(37,211),(0,1)); o[~ok]+=g[~ok]*.8; return o
def clouds():
    for n,green,cl,fb,fl,fr in (('cloud1',0,41,200,160,160),('band',0,41,0,100,100),('cloud3',1,61,230,240,60),('cloud4',0,131,230,200,240)):
        i=keep0(O+n+'.png'); im,a=i[...,:3],i[...,3]; L=cv2.cvtColor((im/255).astype(np.float32),cv2.COLOR_BGR2LAB); gold=(L[...,0]>56)&(L[...,1]>-6)&(L[...,2]>8); ok=cv2.erode(((a>100)&gold).astype(np.uint8),E(11))>0; H,W=a.shape; P=90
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
    i=keep0(O+'grove.png'); H,W=i.shape[:2]; m=np.ones((H,W),np.float32); cv2.fillPoly(m,[np.array([(1345,0),(1330,240),(1330,300),(1285,330),(1268,380),(1282,455),(1420,470),(1480,540),(1640,560),(1640,0)],np.int32)],0); cv2.fillPoly(m,[np.array([(1640,440),(1640,1185),(960,1185),(1060,1020),(1130,900),(1190,760),(1262,640),(1330,560),(1420,560),(1500,560)],np.int32)],0); m=cv2.GaussianBlur(m,(0,0),2.); y=np.arange(H)[:,None]; i[...,3]=(i[...,3]*m).astype(np.uint8); cv2.imwrite(O+'grove.png',i)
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
        if n!='hair': # little white losses of paint above his head
            for x0,y0,x1,y1 in ((2985,2606,3110,2720),(3240,2606,3420,2798)):
                b_=np.s_[f(y0,bx[1]):f(y1,bx[1]),f(x0,bx[0]):f(x1,bx[0])]; z=o[b_].clip(0,255).astype(np.uint8); hs=cv2.cvtColor(z[...,:3],cv2.COLOR_BGR2HSV); w_=((hs[...,1]<92)&(hs[...,2]>118)).astype(np.uint8); w_=cv2.dilate(w_,E(5)); z[...,:3]=cv2.inpaint(z[...,:3].copy(),w_,4,cv2.INPAINT_TELEA); o[b_]=z; print(n,'flecks',int(w_.sum()))
        if n=='hair': # little losses of paint become night too
            br=cv2.imread(D+'breast_1.png',-1)
            for bX0,bY0,bX1,bY1 in ((3085,2520,3185,2602),(2786,2396,2890,2508)): # hair and breast have the same box and scale
                bz=np.s_[f(bY0,bx[1]):f(bY1,bx[1]),f(bX0,bx[0]):f(bX1,bx[0])]; bq=br[bz][...,:3]; hs=cv2.cvtColor(bq,cv2.COLOR_BGR2HSV); bead=cv2.morphologyEx((hs[...,2]>150).astype(np.uint8),cv2.MORPH_CLOSE,E(9)); bead=cv2.GaussianBlur(cv2.morphologyEx(bead,cv2.MORPH_OPEN,E(5)).astype(np.float32),(0,0),1.); o[bz][...,3]*=1-bead; print('beads',float(bead.mean()))
            a=(o[...,3]>140).astype(np.uint8); k,l,st,_=cv2.connectedComponentsWithStats(1-a); h_=np.isin(l,[j for j in range(1,k) if st[j,4]<1500]); d=cv2.dilate(h_.astype(np.uint8),E(5)); rgb=cv2.inpaint(o[...,:3].clip(0,255).astype(np.uint8),d,5,cv2.INPAINT_TELEA); o[...,:3]=np.where(d[...,None]>0,rgb,o[...,:3]); o[...,3]=np.where(d>0,255,o[...,3]); print('losses',int(h_.sum()))
            # the breast is calm night behind the Fool: the two small faces beside him and the leaf give way to strands
            ok=(o[...,3]>250).astype(np.float32); I=cv2.integral(ok)
            for Q in (((2515,2700),(2680,2700),(2682,2853),(2640,2856),(2600,2876),(2574,2903),(2568,2928),(2515,2928)),((2560,2835),(2700,2835),(2700,2950),(2560,2950)),((2818,2745),(2975,2735),(2978,3000),(2825,3003)),((3275,2985),(3300,2770),(3420,2770),(3500,2880),(3520,3020),(3565,3043),(3535,3130),(3490,3140),(3400,3205),(3300,3222),(3205,3215),(3215,2950))):
                q_=np.array([(f(x,bx[0]),f(y,bx[1])) for x,y in Q],np.int32); X0,Y0=q_.min(0)-6; X1,Y1=q_.max(0)+6; w,h=X1-X0,Y1-Y0; S_=(I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w])/(w*h); yy,xx=np.mgrid[0:S_.shape[0],0:S_.shape[1]]; far=np.maximum(np.abs(xx-X0)/w,np.abs(yy-Y0)/h)>=1.; c=np.hypot(xx-X0,1.4*(yy-Y0))/500+(1-S_)*40+(~far)*99; j=np.unravel_index(np.argmin(c),c.shape); print('calm',Q[0],'strands',round(float(S_[j]),3),'offset',j[1]-X0,j[0]-Y0)
                m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[q_-np.array([X0,Y0])],1); m*=1 if Q[0]!=(2560,2835) else cv2.dilate((br[Y0:Y1,X0:X1,2].astype(int)-br[Y0:Y1,X0:X1,1]>62).astype(np.uint8),E(9)); m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]; q=o[j[0]:j[0]+h,j[1]:j[1]+w].copy(); o[Y0:Y1,X0:X1]=o[Y0:Y1,X0:X1]*(1-m)+q*m
        else: # the letters on the leaf
            o=paint_out(o.clip(0,255).astype(np.uint8),[(f(x,bx[0]),f(y,bx[1])) for x,y in ((3296,2956),(3602,3063),(3565,3085),(3535,3141),(3262,3060))],138,4,5 if K>.6 else 3)
        cv2.imwrite(D+n+'.png',np.asarray(o).clip(0,255).astype(np.uint8))
        if n=='breast': cv2.imwrite('out/t12/br2.jpg',np.asarray(o)[250:950,650:1400,:3])
if __name__=='__main__':
    for n in (sys.argv[1:] or ['clouds','grove','words','breast']): globals()[n]()
