"""Is the chaos chaotic, and safe? For the CHAOS shots only (rules: research/pass3/chaos.md, section 3). About 10 to 40 s for a scene of 20 s.
  python tools/chaos.py s26                    the newest of out/scenes/s26.mp4 and out/preview/s26.mp4, and the code of the scene
  python tools/chaos.py s26 --t0 4 --t1 9      only this part
  python tools/chaos.py s26 --v other.mp4      another film file;  --nocode: only the film file;  --scene path/scene.py: other code
From the film file: how much of the picture changes from one pose to the next (aim 40 to 70 %), the rests (under 10 % for at least half a second, one every 8 to 12 s), light-dark changes a second (never more than two), full-frame flashes (never two within 2 s).
From the code (needs a few seconds of graphics card for the setup): every jump of the camera (hits closer than 4 s), copies of one figure closer than a third of the frame, numbers of figures far / middle / near.
A change = a point is more than 5 % brighter or darker than one pose before, camera move included: that is what the eye gets. A steady flight therefore counts as change."""
import argparse,importlib.util,os,subprocess as sp,sys,time
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); os.chdir(R); sys.dont_write_bytecode=True
a=argparse.ArgumentParser(); a.add_argument('sid'); a.add_argument('--t0',type=float,default=0); a.add_argument('--t1',type=float); a.add_argument('--v'); a.add_argument('--scene'); a.add_argument('--nocode',action='store_true'); o=a.parse_args(); T_=time.time()
import numpy as np,cv2
bad=[]; say=lambda ok,s:(print(('  ok    ' if ok else '  LOOK  ')+s),None if ok else bad.append(s))
v=o.v or max((p for p in(f'out/scenes/{o.sid}.mp4',f'out/preview/{o.sid}.mp4') if os.path.exists(p)),key=os.path.getmtime,default=None)
if v:
    w,h=480,270; cut=['-ss',str(o.t0)] if o.t0 else []; end=['-t',str(o.t1-o.t0)] if o.t1 else []
    p=sp.run(['ffmpeg','-loglevel','error','-threads','6',*cut,'-i',v,*end,'-vf',f'fps=24,scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout; F=np.frombuffer(p,np.uint8).reshape(-1,h,w).astype(np.float32)/255; P=np.stack([cv2.GaussianBlur(f,(0,0),1.) for f in F[1::3]]); n=len(P); tm=o.t0+np.arange(n)/8
    c=np.array([(np.abs(P[i]-P[i-1])>.05).mean() for i in range(1,n)]); print(f'{v}: {n/8:.1f} s'); print('  change from pose to pose, each second (%): '+' '.join(f'{100*c[i:i+8].mean():.0f}' for i in range(0,len(c),8)))
    m=100*np.median(c); say(m>=35,f'half of all poses change more than {m:.0f} % of the picture (aim 40 to 70)'); hi=(c>.80); say(hi.mean()<.25,f'{100*hi.mean():.0f} % of the poses change more than 80 %: '+('nothing can be read there' if hi.mean()>=.25 else 'fine'))
    r=[]; i=0
    while i<len(c):
        j=i
        while j<len(c) and c[j]<.10: j+=1
        if j-i>=4: r.append((tm[i],(j-i)/8))
        i=max(j,i+1)
    print('  rests: '+(', '.join(f'{x:.1f} s ({d:.1f} s long)' for x,d in r) or 'none')); g=np.diff([o.t0,*[x for x,_ in r],o.t0+n/8]); say(g.max()<=12.5,f'longest time without a rest {g.max():.1f} s (at most 12, a scene shorter than that needs none)')
    # light and dark: 6 x 4 fields; a change = a field goes up or down by 10 % of full light and turns round. Counted when a quarter of the picture does it (the rule for sensitive viewers)
    L=np.stack([cv2.resize(f,(6,4),interpolation=cv2.INTER_AREA).ravel() for f in F])**2.2; ev=np.zeros(L.shape,int)
    for k in range(L.shape[1]):
        ref=L[0,k]; d=0; ext=ref
        for i in range(1,len(L)):
            x=L[i,k]
            if d>0 and x>ext: ext=x
            elif d<0 and x<ext: ext=x
            if d>=0 and ext-x>=.10: ev[i,k]=-1; d=-1; ext=x
            elif d<=0 and x-ext>=.10: ev[i,k]=1; d=1; ext=x
    up=(np.stack([(ev[max(0,i-3):i+1]==1).any(0) for i in range(len(ev))]).mean(1)>=.25); dn=(np.stack([(ev[max(0,i-3):i+1]==-1).any(0) for i in range(len(ev))]).mean(1)>=.25); q=[]; last=None
    for i in range(len(ev)):
        for z,k in((up,1),(dn,-1)):
            if z[i] and not(i and z[i-1]): q.append((i/24+o.t0,k))
    t=[x for x,_ in q]; mx=max([sum(1 for y in t if x<=y<x+1) for x in t],default=0); at=[f'{x:.1f}' for x in t if sum(1 for y in t if x<=y<x+1)==mx][:4]; say(mx<=2,f'most light-dark changes in one second: {mx}'+(f' (at {", ".join(at)} s)' if mx else '')+', limit 2')
    M=F.mean((1,2)); f_=[i for i in range(3,len(M)) if M[i]-M[i-3]>.22 and M[i]>.5 and not(i>3 and M[i-1]-M[i-4]>.22 and M[i-1]>.5)]; f_=[i/24+o.t0 for i in f_]; say(all(y-x>2 for x,y in zip(f_,f_[1:])),'full-frame flashes: '+(', '.join(f'{x:.2f} s' for x in f_) or 'none')+' (never two within 2 s)')
else: print('no film file yet: only the code is looked at')
src=o.scene or f'scenes/{o.sid}/scene.py'
if not o.nocode and os.path.exists(src):
    import moderngl
    from kit.gpuq import gpu_slot
    from kit.engine import Stage
    import kit.flow as fl
    LOG=[]; CAM=[]; NOW=[0.]; E0=fl._emit
    def emit(S,crew,who,I,L,shadow,mode,fine):
        hh=np.hypot(I[:,2],I[:,3])/S.ss; x,y=I[:,4]/S.ss,(I[:,5]-I[:,3]*.5)/S.ss
        for j in np.where((x>-20)&(x<1940)&(y>-20)&(y<1100)&(I[:,11]>.3))[0]: LOG.append((NOW[0],crew.names[int(who[j])],x[j],y[j],hh[j]))
    with gpu_slot(f'chaos {o.sid} frames'):
        spc=importlib.util.spec_from_file_location(o.sid,src); m=importlib.util.module_from_spec(spc); sys.path.insert(0,os.path.dirname(os.path.abspath(src))); spc.loader.exec_module(m); S=Stage(ss=1); m.setup(S); t1=o.t1 or m.DUR; S.begin(o.t0); m.draw(S,o.t0); S.finish()
    nil=lambda *a_,**k_:None; fl._emit=emit; moderngl.VertexArray.render=nil; moderngl.Framebuffer.clear=nil; moderngl.Texture.build_mipmaps=nil; moderngl.Texture.write=nil
    def quick(self): CAM.append((NOW[0],self.shake[0],self.shake[1],self.cam[4])); self._gl.enable(moderngl.BLEND); self._pool+=self._stack; self._stack=[]
    Stage.finish=quick
    for i in range(round(o.t0*8),round(t1*8)): NOW[0]=i/8+.02; S.begin(NOW[0]); m.draw(S,NOW[0]); S.finish()
    C=np.array(CAM); s=np.hypot(C[:,1],C[:,2]); hits=[C[i,0]-.02 for i in range(len(C)) if s[i]>24 and s[max(0,i-5):i].max(initial=0)<s[i]]; say(all(y-x>=4 for x,y in zip(hits,hits[1:])),'large hits: '+(', '.join(f'{x:.2f} s' for x in hits) or 'none')+' (at least 4 s apart)')
    by={}
    for z in LOG: by.setdefault(z[0],[]).append(z)
    if by:
        A=np.array([[sum(z[4]<60 for z in L),sum(60<=z[4]<600 for z in L),sum(z[4]>=600 for z in L)] for L in by.values()]); say(np.median(A[:,1])>=30,f'figures of kit/flow on screen (middle value): {np.median(A[:,0]):.0f} far, {np.median(A[:,1]):.0f} middle, {np.median(A[:,2]):.0f} near (rule: 300 to 2000, 40 to 120, 3 to 8)')
        N={}; tot=0; bd=0
        for tt,L in by.items():
            Q=[z for z in L if 90<=z[4]<900]; tot+=len(Q); G={}
            for z in Q: G.setdefault(z[1],[]).append(z)
            for k,g in G.items():
                for i in range(len(g)):
                    if any(np.hypot(g[i][2]-g[j][2],g[i][3]-g[j][3])<640 for j in range(len(g)) if j!=i): bd+=1; N.setdefault(k,[]).append(tt)
        w_=sorted(N.items(),key=lambda q:-len(q[1]))[:5]; say(bd/max(1,tot)<.08,f'{100*bd/max(1,tot):.0f} % of the figures over 90 px have a copy closer than a third of the frame (aim under 8)'+('; most often '+', '.join(f'{k} ({x[0]:.1f} s)' for k,x in w_) if w_ else ''))
print(f"{'PASS' if not bad else f'{len(bad)} TO LOOK AT'}   ({time.time()-T_:.0f} s)")
