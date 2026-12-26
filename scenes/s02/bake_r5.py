"""Round 5 drawings, made over the plates of round 4 (bake_r4 first): rounder outlines and fine brush strokes on the far rocks, castle, cliff and hill (they were soft beside the sharp figures);
the dark balloon-shaped smear out of the blue distance; the digger's beard softer, his raised hand a painted one.   python bake_r5.py SCRATCH [names]"""
import os,sys,numpy as np,cv2,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bakelib import *; from bake_rim import noise; from bake_r3 import lay,big; import bakelib; import bake_r4 as r4; from bake_r4 import ss,G; cv2.setNumThreads(4)
P='assets/plates/s02/'; B1='assets/cut/s02/cast4/builder1/'; OLD='assets/cut/_inputs/s02/'
def strokes(L,scale,seed=1,length=15,wid=.62):
    """fine brush strokes that follow the painted forms: noise drawn out along the direction in which the picture changes least"""
    h,w=L.shape; g=G(L,2.2/scale); gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); s=9/scale; a,b,c=G(gx*gx,s),G(gy*gy,s),G(gx*gy,s); th=.5*np.arctan2(2*c,a-b)+np.pi/2; dx,dy=np.cos(th).astype(np.float32),np.sin(th).astype(np.float32)
    n=G(np.random.RandomState(seed).normal(0,1,(h,w)),wid/scale); acc=n.copy(); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); R=lambda q,x,y:cv2.remap(q,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); step=1.3/scale
    for sg in(1,-1):
        x,y=xx.copy(),yy.copy(); vx,vy=dx*sg,dy*sg
        for i in range(length): x+=vx*step; y+=vy*step; nx,ny=R(dx,x,y),R(dy,x,y); f=np.where(nx*vx+ny*vy<0,-1,1).astype(np.float32); vx,vy=nx*f,ny*f; acc+=R(n,x,y)*(1-i/length*.6)
    acc-=G(acc,5/scale); return acc/(acc.std()+1e-6)
def round_edge(a,scale,x0=0,x1=9999,y1=9999,s=11):
    """no straight facets: the outline is worn round, with a small tremble of the hand"""
    m=a[...,3]/255; h,w=m.shape; q=s/scale; t=ss(.46,.62,G(np.pad(m,60,mode='edge'),q)[60:-60,60:-60]+.030*noise(h,w,int(16/scale),5)+.018*noise(h,w,int(6/scale),6)); xx=np.arange(w)[None]; yy=np.arange(h)[:,None]; k=G(((xx>x0)&(xx<x1)&(yy<y1)).astype(np.float32),8); a=a.copy(); a[...,3]=255*np.minimum(m,t)*k+a[...,3]*(1-k); return a
def far():
    for n,o,sc,k,hatch,amp,rd in(('patmos3','patmos_ink',.677,.85,.10,1.,dict(y1=1000,x1=1190,s=13)),('castle','castle_ink',.60,1.,.10,.45,None),('cliff2','cliff_ink',.46,.8,.10,.8,None),('hill_c','hill_ink',.66,.8,.10,.8,None)):
        a=src(P+n+'.png')
        if rd: a=round_edge(a,sc,**rd)
        if n=='castle':       # the loose crumbs round the crowns of the trees
            m=(a[...,3]>110).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(m); keep=np.isin(l,[i for i in range(1,c) if st[i,4]>2600]).astype(np.float32); a[...,3]*=G(keep,.8)
        L=a[...,:3]@np.array([.35,.45,.2],np.float32); q=strokes(L,sc*1.25,1,11,.46); d=np.clip(-q-.55,0,1.6)/1.6; e=np.clip(q-.95,0,1.4)/1.4; shade=ss(205,95,G(L,3/sc)); t=P+'_r5_tmp'; save(t+'.png',a); bakelib._C.clear(); r4.inked('_r5_tmp',o+'.png',sc,k,1.,hatch); fin=src(P+o+'.png').copy()
        # the ink filter smooths: lay the strokes over the inked picture once more, thin
        fin[...,:3]=np.clip(fin[...,:3]*(1-(d*(.10+.17*shade)*amp)[...,None])+(np.array([255,240,204],np.float32)-fin[...,:3])*(e*.12*amp)[...,None],0,255); save(P+o+'.png',fin); os.remove(t+'.png'); print(o)
def blue():
    a=src(OLD+'plates/far_ink.png').copy(); f=np.clip(a[...,:3],0,255).astype(np.uint8); h,w=f.shape[:2]; m=np.zeros((h,w),np.uint8); L=f.astype(np.float32)@np.array([.35,.45,.2],np.float32); d=G(L,34)-G(L,1.2)
    for x0,x1,y0,y1 in[(2330,2470,255,400),(2560,2760,250,500)]:      # the tree like a balloon, the dark smear beside it
        z=np.zeros((h,w),np.uint8); z[y0:y1,x0:x1]=((d[y0:y1,x0:x1]>7)*255); m|=z
    for x0,x1,y0,y1 in[(1690,1850,300,450),(3950,4090,300,450)]:      # the white curl beside the little town
        z=np.zeros((h,w),np.uint8); z[y0:y1,x0:x1]=((np.abs(d[y0:y1,x0:x1])>8)*255); m|=z
    m=cv2.dilate(m,np.ones((13,13),np.uint8)); s=cv2.inpaint(cv2.resize(f,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST),np.ones((3,3),np.uint8)),4,cv2.INPAINT_TELEA); s=cv2.resize(s,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32); s=s+(noise(h,w,2,32)*2.2+noise(h,w,7,31)*2.2)[...,None]; k=G(m/255.,5)[...,None]; a[...,:3]=np.clip(a[...,:3]*(1-k)+s*k,0,255); print('blue',int((m>0).sum())); save(P+'far_ink.png',a)
def digger():
    for n in('head','head_feel','head_see'):
        a=src(OLD+'builder1/'+n+'.png').copy(); h,w=a.shape[:2]; c=a[...,:3]; yy,xx=np.mgrid[0:h,0:w]; g=G(c,1.4); sat=g.max(-1)-g.min(-1); m=a[...,3]/255; d=cv2.distanceTransform((np.pad(m,1)>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]
        hair=ss(60,34,sat)*ss(290,400,yy+.35*(260-xx))*ss(8,16,d); hair=G(hair,3.); hair*=1-np.clip(np.exp(-((xx-440)/135.)**6-((yy-425)/88.)**6)*1.5,0,1); mouth=np.exp(-((xx-575)/62.)**4-((yy-620)/72.)**4) if n!='head' else 0; hair*=1-np.clip(mouth*1.6,0,1) if n!='head' else 1; L=g@np.array([.35,.45,.2],np.float32); st=strokes(L,1.,7,18)*4.5
        t=np.clip(104+(L-104)*.60+st,46,214)[...,None]*np.array([1.05,1.,.93]); a[...,:3]=np.clip(c*(1-hair[...,None])+t*hair[...,None],0,255); save(B1+n+'.png',a)
    u=src(OLD+'builder1/arm_up.png').copy(); hy,hx=np.mgrid[0:u.shape[0],0:u.shape[1]]; c=G(u[...,:3],1.); red=(c[...,0]-c[...,1]>70)&(c[...,1]<130); z=((hx<262)&(hy<222)&~red).astype(np.float32); z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((5,5))); sleeve=u.copy(); sleeve[...,3]*=1-np.clip(G(z,.8)*1.4,0,1); mm=(sleeve[...,3]>90).astype(np.uint8); k,l,s_,_=cv2.connectedComponentsWithStats(mm); cut=ss(-4,2,(hx-280)*(192-91)-(hy-91)*(245-280)+0.)if 0 else np.clip(((hx-(280-(hy-91)*.347))+7)/2,0,1); near=(hx<330)&(hy<235); sleeve[...,3]*=np.where(near,cut,1.)
    o=src('assets/cut/fool/motley/foreL_open.png'); hand=o[372:668,110:312].copy(); hand[...,:3]=np.clip(hand[...,:3]*np.array([1.03,.93,.93]),0,255); hand=hand[:,::-1]; k=.70; M=cv2.getRotationMatrix2D((101,0),0,1); a=np.deg2rad(102); R=k*np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); T=np.array([262,146])-R@np.array([101,16]); M=np.hstack([R,T[:,None]]).astype(np.float32); hp=hand.copy(); hp[...,:3]*=hp[...,3:]/255; hw=cv2.warpAffine(hp,M,(u.shape[1],u.shape[0]),flags=cv2.INTER_AREA); hw[...,:3]=np.where(hw[...,3:]>1,hw[...,:3]*255/np.maximum(hw[...,3:],1),0); u2=lay(hw,sleeve); save(B1+'arm_up.png',u2)
def leaf():
    """one painted leaf (texture of the tree itself), pale, so that the scene can tint it"""
    import skia; from bake_r3 import sk,path
    h,w=96,168; t=src('assets/cut/s02/tree_flora3.png'); H,W=t.shape[:2]; b=t[int(H*.18):int(H*.18)+h,int(W*.45):int(W*.45)+w,:3]; L=(b@np.array([.35,.45,.2],np.float32)); L=(L-L.mean())/(L.std()+1e-3)
    q=skia.Path(); q.moveTo(8,50); q.cubicTo(40,4,108,2,160,44); q.cubicTo(112,88,44,96,8,50); m=sk(w,h,lambda k:k.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)))[...,3]/255
    v=sk(w,h,lambda k:([k.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4.5,Color=0xFF000000)),k.drawLine(0,51,156,45,skia.Paint(AntiAlias=True,StrokeWidth=3,Color=0xFF000000))]+[k.drawLine(30+i*24,49-i*.8,48+i*24,49+s*22,skia.Paint(AntiAlias=True,StrokeWidth=2.4,Color=0xFF000000)) for i in range(4) for s in(-1,1)]))[...,3]/255
    c=np.clip(226+L*16-24*(np.mgrid[0:h,0:w][0]>50),0,255)*(1-.5*v); save('assets/cut/s02/leaf.png',np.dstack([c,c,c*.96,np.maximum(m,v)*255]))
if __name__=='__main__':
    w=sys.argv[2:] or ['far','blue','digger','leaf']; [globals()[n]() for n in w]
