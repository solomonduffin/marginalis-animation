"""rough pictures of the 3D frames without the graphics card, to stage the figures while Blender waits in the line: python scenes/s15/fake3.py OUTDIR n,n,.."""
import sys,os,math; sys.path[:0]=['scenes/s15','.']
import numpy as np,cv2,skia,geo,geo3
from PIL import Image
T=np.asarray(Image.open('assets/plates/s15/land2.jpg').resize((512,512),Image.BOX)).astype(float)/255; W,H=1920,1080; SUN=np.array([.811,.507,-.292]); IM={}
_FA0=skia.Image.fromarray
im_=lambda p:IM.setdefault(p,_FA0(np.ascontiguousarray(np.asarray(Image.open(p).convert('RGBA'))[...,[2,1,0,3]] if 0 else np.asarray(Image.open(p).convert('RGBA'))),skia.kRGBA_8888_ColorType).withDefaultMipmaps())
col=lambda uv:T[np.clip(((1-uv[...,1])*511).astype(int),0,511),np.clip((uv[...,0]*511).astype(int),0,511)]
def frame(n):
    q=geo3.state(n); CF=q['cam']; s=skia.Surface(W,H); c=s.getCanvas(); d=float(geo.ss(q['t'],15.2,18.9)); K=lambda x:skia.Color4f(*[float(min(max(v,0),1)) for v in x],1.); p,r,u,f,F=geo.viewc(CF); hy=540+F*f[2]/math.hypot(f[0],f[1]); k=1-d
    c.clear(K((.40*k+.02,.50*k+.02,.56*k+.03)).toColor()); c.drawRect(skia.Rect(0,float(hy),W,H+5000),skia.Paint(Color4f=K((.80*k,.74*k,.62*k))))
    for y in np.arange(geo3.YE-.6-1.25*12,120,1.25):
        L=geo.pxc(np.array([[x,y,0.] for x in np.linspace(-80,80,41)]),CF); L=L[L[:,2]>.5]
        for a,b in zip(L,L[1:]): c.drawLine(*map(float,(a[0]+960,a[1]+540,b[0]+960,b[1]+540)),skia.Paint(AntiAlias=True,StrokeWidth=1.5,Color4f=skia.Color4f(.4,.26,.2,float(.5*k*math.exp(-a[2]/60)))))
    A=[]
    if q['kind']=='B': X=geo3.sheetB(q['k']).reshape(-1,3); TR,UV=geo3.BT,geo3.BUV.reshape(-1,2)
    else: X=geo.ap(q['M'],q['V'].reshape(-1,3)); TR,UV=geo.TR,geo.UV
    Q=geo.pxc(X,CF); N=np.cross(X[TR[:,1]]-X[TR[:,0]],X[TR[:,2]]-X[TR[:,0]]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; C=col(UV[TR].mean(1)); ce=X[TR].mean(1)
    if q.get('k')!=geo.KE:
        for t,nn,cc,m in zip(TR,N,C,ce):
            if Q[t,2].min()<.3: continue
            if q['kind']=='N' and math.hypot(*(m[:2]-geo.ARC[:2]))>geo.ringN(q['k']): continue
            if nn@(p-m)<0: nn=-nn; cc=np.array([.86,.80,.68])
            A.append((float(Q[t,2].mean()),0,(Q[t,:2]+[960,540],cc*(.35+.9*max(-(nn@SUN),0)*2.2 if abs(nn[2])<.99 else .95))))
    if 1:
        for w,M,k_ in geo.place(q['t'],q['tp'],q['V'],CF[0]):
            if M is None or w.get('name')=='marotte' or q['kind'] in 'BF' and 'path' in w: continue
            M=geo3.carry(q)@M; t=w['tex']%k_ if 'path' in w else w['tex']; u0,v0,u1,v1=w.get('crop',(0,0,1,1)); P=np.array([(-w['w']/2,0,0),(w['w']/2,0,0),(w['w']/2,0,w['h']),(-w['w']/2,0,w['h'])])@M[:3,:3].T+M[:3,3]; e=geo.pxc(P,CF)
            if e[:,2].min()>.3: A.append((float(e[:,2].mean())-.2,1,(t,(u0,v0,u1,v1),e[:,:2]+[960,540])))
    for z,kd,a in sorted(A,key=lambda a:-a[0]):
        if kd==0: pa=skia.Path(); pa.addPoly([skia.Point(float(x),float(y)) for x,y in a[0]],True); c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.,Color4f=K(a[1]*(1-.4*d))))
        else:
            i=im_(a[0]); w_,h_=i.width(),i.height(); (u0,v0,u1,v1)=a[1]; m=skia.Matrix()
            if m.setPolyToPoly([skia.Point(float(x),float(y)) for x,y in ((u0*w_,h_),(u1*w_,h_),(u1*w_,0),(u0*w_,0))],[skia.Point(float(x),float(y)) for x,y in a[2]]): c.save(); c.concat(m); c.clipRect(skia.Rect(min(u0,u1)*w_,0,max(u0,u1)*w_,h_)); c.drawImage(i,0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]
if __name__=='__main__':
    o=sys.argv[1]; os.makedirs(o,exist_ok=True)
    for x in sys.argv[2].split(','):
        u=x.split('-')
        for n in range(int(u[0]),int(u[-1])+1): Image.fromarray(frame(n)).save(f'{o}/{n:05d}.jpg',quality=88)
