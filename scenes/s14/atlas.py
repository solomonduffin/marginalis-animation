"""Ornament for the gods: real etched and engraved details (Piranesi 1769, Aldegrever, Durer), flattened to ink on white, one texture layer each."""
import numpy as np, os, cv2, sys
R='research/raw/s14/'; N=1024; OUT='assets/cut/s14/atlas.npz'
FR=[('pir_bearers',(67,1532,786,1630)),('pir_a',(1090,923,1500,1004)),('pir_a',(92,683,609,905)),('pir_a',(1071,676,2548,1004)),('pir_steps',(193,1012,1194,1212)),('pir_steps',(2503,1012,3496,1212)),('pir_steps',(1305,1223,2391,1353)),('pir_threes',(80,913,740,993)),('pir_griffins',(959,242,2744,602)),('pir_trophies',(945,115,2650,433)),('pir_trophies',(960,534,1700,606)),('pir_trophies',(1028,664,2524,865)),('pir_key',(495,385,1758,568)),('ald_tendrils',(40,40,3440,800)),('ald_emperor',(40,40,3430,640)),('pir_caffe',(183,862,1403,976))]
PI=[('ald_fish',(90,90,1180,3400)),('ald_centaur',(70,80,690,2700)),('ald_sphinx',(80,80,1400,3700)),('pir_griffins',(595,800,911,2064)),('pir_a',(609,443,1126,2290)),('pir_a',(630,1340,705,2150)),('pir_bearers',(169,59,393,923)),('pir_steps',(204,1223,397,2243)),('pir_trophies',(397,523,847,2001)),('pir_mummy',(293,600,380,1000)),('pir_mummy',(959,509,1526,2388))]
PA=[('pir_a',(1348,74,2345,628)),('pir_threes',(1223,91,2410,730)),('pir_steps',(1305,538,2391,1223)),('pir_steps',(185,74,1150,890)),('pir_bearers',(1532,137,2436,864)),('pir_bearers',(1748,1159,2200,1513)),('pir_bearers',(157,79,805,1513)),('pir_bearers',(118,1630,845,2397)),('aldegrever_bat',(60,60,2130,2750)),('pir_steps',(408,1223,982,2243))]
FACE=[('pir_a',(702,436,1027,868)),('pir_bearers',(340,640,620,1420))]
DI=[('durer_knot1',(1148,1432,1010)),('durer_knot2',(1132,1415,1005)),('durer_knot5',(1111,1428,1028)),('pir_key',(1831,1385,425))]
def load(n): return cv2.imread(R+n+'.jpg',cv2.IMREAD_GRAYSCALE).astype('f4')/255
def flat(g,gm=.62):
    s=max(8,min(g.shape)//3); k=cv2.resize(g,(max(4,g.shape[1]//8),max(4,g.shape[0]//8)),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(cv2.dilate(k,np.ones((9,9))),(0,0),max(3,s/16)); b=cv2.resize(b,(g.shape[1],g.shape[0])); g=g/np.maximum(b,.25); lo,hi=np.percentile(g,[2,88]); return np.clip((g-lo)/(hi-lo),0,1)**gm
def fit(g): h,w=g.shape; return cv2.resize(g,(N,N),interpolation=cv2.INTER_AREA if max(h,w)>N else cv2.INTER_CUBIC)
def win(seed,cols,rows,arch=True):
    r=np.random.default_rng(seed); im=np.ones((N,N),'f4'); cw,ch=N/cols,N/rows
    for j in range(rows):
        cv2.line(im,(0,int(j*ch)+3),(N,int(j*ch)+3),.15,7); cv2.line(im,(0,int(j*ch)+16),(N,int(j*ch)+16),.35,3)
        for i in range(cols):
            x=(i+.5)*cw; w=cw*.27; y0=(j+.36)*ch; y1=(j+.90)*ch
            if r.random()<.12: continue
            cv2.rectangle(im,(int(x-w),int(y0)),(int(x+w),int(y1)),.03,-1)
            if arch: cv2.ellipse(im,(int(x),int(y0)),(int(w),int(w*1.15)),0,180,360,.03,-1); cv2.ellipse(im,(int(x),int(y0)),(int(w*1.45),int(w*1.6)),0,180,360,.2,4)
            cv2.line(im,(int(x-w*1.45),int(y0)),(int(x-w*1.45),int(y1)),.3,3); cv2.line(im,(int(x-w*2.),int(y1)+5),(int(x+w*2.),int(y1)+5),.2,5)
    for _ in range(500): x,y=r.integers(0,N,2); cv2.line(im,(int(x),int(y)),(int(x+r.integers(8,40)),int(y)),.45,2)
    return cv2.GaussianBlur(im,(0,0),1.)
def masonry(seed,rows=10):
    r=np.random.default_rng(seed); im=np.ones((N,N),'f4'); h=N/rows
    for j in range(rows):
        cv2.line(im,(0,int(j*h)),(N,int(j*h)),.12,5); x=int(r.integers(0,90))
        while x<N:
            w=int(r.integers(90,210)); cv2.line(im,(x,int(j*h)),(x,int(j*h+h)),.2,4)
            for q in range(int(r.integers(2,7))): yy=int(j*h+8+q*7); cv2.line(im,(x+8,yy),(x+int(w*r.uniform(.3,.95)),yy),.4,2)
            x+=w
    return cv2.GaussianBlur(im,(0,0),.8)
def build():
    L=[];G=[];A=[]; C={}
    def add(g,im,a): L.append((np.clip(im,0,1)*255).astype('u1')[::-1]); G.append(g); A.append(a)       # v runs upward
    get=lambda n:C.setdefault(n,load(n))
    for n,b in FR: g=flat(get(n)[b[1]:b[3],b[0]:b[2]]); w,h=b[2]-b[0],b[3]-b[1]; m=np.concatenate([g,g[:,::-1]],1); add('frieze',fit(m),2*w/h)
    for n,b in PI: g=flat(get(n)[b[1]:b[3],b[0]:b[2]]); add('pil',fit(g),(b[2]-b[0])/(b[3]-b[1]))
    for i,(n,b) in enumerate(PA):
        g=flat(get(n)[b[1]:b[3],b[0]:b[2]]); h,w=g.shape; box=lambda x0,y0,x1,y1,v:g.__setitem__((slice(int(y0*h),int(y1*h)),slice(int(x0*w),int(x1*w))),v)
        if i==1: box(.105,.815,.305,.90,.92); box(.70,.815,.90,.90,.92)        # captions out: no words in this film
        if i==8: box(0,.925,.135,1.,.12)
        add('panel',fit(g),(b[2]-b[0])/(b[3]-b[1]))
    for n,b in FACE: g=flat(get(n)[b[1]:b[3],b[0]:b[2]]); add('face',fit(g),(b[2]-b[0])/(b[3]-b[1]))
    for n,(x,y,r) in DI: g=flat(get(n)[y-r:y+r,x-r:x+r],1. if 'durer' in n else .6); add('disc',fit(g),1.)
    for i,(c,w) in enumerate([(9,7),(13,9),(6,4)]): add('win',win(i,c,w,i!=1),1.4)
    for i in range(2): add('mason',masonry(i),1.6)
    os.makedirs('assets/cut/s14',exist_ok=True); np.savez(OUT,L=np.stack(L),G=np.array(G),A=np.array(A)); print(len(L),'layers')
def atlas():
    from ink3d import Atlas
    if not os.path.exists(OUT): build()
    z=np.load(OUT); a=Atlas()
    L=list(z['L']); half=lambda l:np.concatenate([cv2.resize(l,(N,N//2),interpolation=cv2.INTER_AREA)]*2); wide=lambda l,n:np.concatenate([cv2.resize(l,(N//n+1,N),interpolation=cv2.INTER_AREA)]*n,1)[:,:N]
    # no writing in this film: walls with Egyptian signs or rows of letters wear leaves, knots and dancers instead (same shapes, so nothing else moves)
    for i,l in {0:L[13],1:L[13],7:L[5],15:L[9],21:half(L[25]),22:L[17],20:L[19],24:L[16],31:wide(L[18],3),32:wide(L[16],4),36:wide(L[17],2)}.items(): L[i]=np.ascontiguousarray(l)
    for l,g,s in zip(L,z['G'],z['A']): a.add(str(g),l,float(s))
    return a
if __name__=='__main__':
    build(); z=np.load(OUT); L=z['L'][:,::-1]; c=9; r=(len(L)+c-1)//c; S=np.full((r*210,c*210),90,'u1')
    for i,l in enumerate(L):
        a=z['A'][i]; w,h=(200,max(20,int(200/a))) if a>1 else (max(20,int(200*a)),200); S[i//c*210:i//c*210+h,i%c*210:i%c*210+w]=cv2.resize(l,(w,h),interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[1],S)
