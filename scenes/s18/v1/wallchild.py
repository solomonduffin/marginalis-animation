"""s18: the wall child of scene 4 as a small cut-out for the page. Same paint (assets/cut/s04/figD_*, pk_D_*, headD_*, pk_hD_*), now on paper with a cream edge, once grey (what the ring left of it) and once red; the smile is painted here. Run once -> assets/cut/s18/wall_*.png"""
import cv2,numpy as np
cv2.setNumThreads(4); I='assets/cut/s04/'; O='assets/cut/s18/wall_'; PAPER=np.array([188,222,240],np.float32)
def rd(n): return cv2.imread(I+n,-1).astype(np.float32)
def pad(a,w=1400): d=(w-a.shape[1])//2; return cv2.copyMakeBorder(a,0,0,d,d,cv2.BORDER_CONSTANT,value=0) if d>0 else a
def el(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def cut(a,name,rim,close,fat=0,own=False):
    """fill the flaked places, put it on paper, write grey and red"""
    b=40; a=cv2.copyMakeBorder(a,b,b,b,b,cv2.BORDER_CONSTANT,value=0); al=a[...,3]/255.; c=a[...,:3]; k=al[...,None]; blur=lambda q,s:cv2.GaussianBlur(q,(0,0),s); near=blur(c*k,7)/np.maximum(blur(al,7),1e-3)[...,None]
    c=np.where(k>.02,c,near); sil=cv2.morphologyEx(al,cv2.MORPH_CLOSE,el(close))
    if fat: al=np.maximum(al,cv2.dilate(al,el(fat))*.96); c=c*(k>.5)+near*(k<=.5); k=al[...,None]
    sil=np.maximum(sil,al); under=near*.62+PAPER*.38; pic=under*(1-k)+c*k; edge=blur(cv2.dilate(sil,el(rim)),1.1); s=blur(sil,.8)[...,None]
    def grey(q): l=(q@np.array([.114,.587,.299],np.float32))[...,None]; return np.clip(l*.80+34,0,255)*np.array([.93,.985,1.0],np.float32)
    red=lambda q:q
    if own: base=lambda f:f(pic)*s+PAPER*(1-s)          # heads bring a cream edge of their own
    else: base=lambda f:f(pic)*s+PAPER*(1-s)
    sat=(pic.max(2)-pic.min(2))[...,None]/np.maximum(pic.max(2),1)[...,None]; w=np.clip((sat-.35)/.2,0,1)
    for t,f in(('r',red),('g',lambda q:q*(1-w)+grey(q)*w)): cv2.imwrite(f'{O}{name}_{t}.png',np.dstack([base(f),np.clip(edge,0,1)*255])[b:-b,b:-b].clip(0,255).astype(np.uint8))
half=lambda n:cv2.resize(rd(n),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
st,aw=pad(rd('figD_still.png')),pad(rd('figD_awe.png')); hang=st.copy(); hang[:,700:]=aw[:,700:]
for n,a in dict(still=st,awe=aw,hang=hang,reach=half('pk_D_reach.png'),drop=half('pk_D_drop.png'),grab=pad(rd('figD_grab.png')),hide=pad(rd('figD_hide.png'))).items(): cut(a,n,15,9,3)
def mouth(a,cx,cy,rx,ry,sm,w=11):
    """takes the old mouth (dark paint inside the box round cx,cy) away and paints a smile: sm = half width, drop of the middle, rise"""
    q=a.copy(); y0,y1,x0,x1=cy-ry,cy+ry,cx-rx,cx+rx; r=q[y0:y1,x0:x1]; ok=r[...,3]>250; dark=(r[...,2]<165)&ok; m=cv2.dilate(dark.astype(np.uint8),el(6))>0; col=np.median(r[ok&~m],0); g=cv2.GaussianBlur(np.random.default_rng(3).normal(0,16,m.shape).astype(np.float32),(0,0),5)*4; r[m]=col; r[m,:3]=np.clip(r[m,:3]+g[m][:,None]*.5,0,255); q[y0:y1,x0:x1]=r
    h,d,up=sm; L=q.copy(); u=np.linspace(0,1,60)[:,None]; p=(1-u)**2*np.array([cx-h,cy-up])+2*u*(1-u)*np.array([cx,cy+d])+u*u*np.array([cx+h,cy-up])
    for i,v in enumerate(p): cv2.circle(L,(int(v[0]*8),int(v[1]*8)),int(8*(w*.5*(.55+.45*np.sin(np.pi*i/59)))),(26,24,30,255),-1,cv2.LINE_AA,3)
    return L
if __name__=='__main__':
    big=lambda n:cv2.resize(rd(n),(600,600),interpolation=cv2.INTER_CUBIC).clip(0,255)
    H=dict(see=rd('pk_hD_see.png'),fear=rd('pk_hD_fear.png'),o=rd('pk_hD_still.png'),hit=rd('pk_hD_hit.png'),u=big('headD_u.png'),shut=big('headD_shut.png'))
    H['smile']=mouth(H['see'],350,434,64,30,(50,38,16)); H['front']=mouth(H['o'],300,426,40,46,(58,40,16)); H['up']=mouth(H['u'],296,346,66,30,(56,42,12)); H['wink']=mouth(H['shut'],300,412,50,26,(54,44,12))
    for n,a in H.items(): cut(a,'h'+n,7,9,0,True)
