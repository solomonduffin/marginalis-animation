"""Round 2: arms for the Fool that END in a hand, and a wing without letter-like signs. Run from the project root.
Same painter as the Fool (Cloisters Playing Cards, CC0): sleeve and gold cuff of the Knave of Tethers, open hand of the King of Nooses. Everything else is linked from assets/cut/fool/motley."""
import sys,os,json,math; sys.path[:0]=['scenes/s13/build','tools']
import numpy as np,cv2
from PIL import Image
from parts import rim,pmask,smooth_
OUT='assets/cut/s13/fool13/'; R='research/raw/fool/cloisters_'; M='../../fool/motley/'
def load(n): return np.asarray(Image.open(R+n+'.jpg').convert('RGB')).astype(np.float32)
def put(n,rgb,a,piv,r=7,col=(200,178,136),seed=1,pts={}):
    rgb,a,p=rim(rgb,a,r,col,seed) if r else (rgb,a,0); ys,xs=np.where(a>.01); y0,x0=max(0,ys.min()-2),max(0,xs.min()-2); o=np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255])[y0:ys.max()+3,x0:xs.max()+3]; Image.fromarray(o.astype(np.uint8),'RGBA').save(OUT+n+'.png')
    f=lambda q:[float(q[0]+p-x0),float(q[1]+p-y0)]; print(n,o.shape,f(piv),{k:f(v) for k,v in pts.items()}); return f(piv),{k:f(v) for k,v in pts.items()}
def arc(P,n): P=smooth_(P,12); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],n); return np.stack([np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])],1)
# ---- sleeve, straightened: the bent bishop sleeve is unrolled along its two outlines
K=load('knave_tethers'); L=[(760,1262),(745,1340),(728,1440),(715,1500),(692,1560),(660,1620),(625,1680),(600,1722),(580,1762),(567,1808),(554,1822)]; Q=[(817,1262),(820,1400),(828,1490),(860,1575),(892,1620),(896,1700),(890,1760),(868,1815),(862,1860),(820,1912),(760,1942),(700,1950),(645,1936),(610,1912),(590,1926)]
N=440; l,q=arc(L,N),arc(Q,N); w=np.interp(np.arange(N),(0,60,130,220,300,350,390,414,440),(45,49,61,79,88,86,72,53,47)).astype(np.float32); w=cv2.GaussianBlur(w.reshape(-1,1),(1,0),1,sigmaY=12,borderType=cv2.BORDER_REPLICATE).ravel()
W=300; X=(np.arange(W)-W/2)[None].repeat(N,0); v=X/w[:,None]; vv=(np.clip(v,-1.03,1.03)+1)/2; mx=(l[:,0:1]+(q-l)[:,0:1]*vv).astype(np.float32); my=(l[:,1:2]+(q-l)[:,1:2]*vv).astype(np.float32); s=cv2.remap(K,mx,my,cv2.INTER_CUBIC); a=np.clip((1-np.abs(v))*w[:,None]+.5,0,1).astype(np.float32)
top=np.zeros((60,W),np.float32); cv2.circle(top,(W//2,60),46,1,-1,cv2.LINE_AA); s=np.vstack([s[:60][::-1],s]); s[:75,:]=np.where((np.abs(np.arange(W)-W/2)>40)[None,:,None],s[:75,W//2-40:W//2+40].mean(1,keepdims=True)*.9,s[:75]); a=np.vstack([top,a]); a[60:110]=np.maximum(a[60:110],top[::-1][:50]) # round shoulder of the joint
edge=np.clip(np.abs(np.vstack([np.zeros((60,W)),v])),0,1)[...,None]; ink=np.clip((edge-.955)/.03,0,1)*np.vstack([np.zeros((60,W,1)),np.ones((N,W,1))]); s=s*(1-.16*edge**4)*(1-.6*ink)
pvL,ptL=put('foreL',s,a,(W/2,60),pts=dict(wrist=(W/2,60+N-6),bell=(W/2-70,60+N*.86)))
lum=s@np.array([.3,.59,.11]); iscuff=np.zeros(len(s),bool); iscuff[60+N-30:]=True; T=np.stack([np.interp(lum,(20,60,100,140,190,225),c) for c in((58,112,176,206,226,238),(38,82,132,162,190,210),(26,52,82,108,142,168))],-1); hue=(s[...,0]-s[...,2])>25; tan=np.where((iscuff[:,None]&hue)[...,None],s,T); tan[:,:]*=1-.10*np.clip((np.arange(W)-W/2)/90,0,1)[None,:,None]
pvR,ptR=put('foreR',tan,a,(W/2,60),seed=3,pts=dict(wrist=(W/2,60+N-6),bell=(W/2-70,60+N*.86)))
# ---- the open hand
H=load('king_nooses')[1130:1400,840:1140]; o=np.array([840,1130]); P=[(884,1316),(884,1290),(888,1268),(896,1250),(906,1236),(917,1230),(926,1219),(938,1200),(945,1184),(950,1171),(956,1166),(965,1164),(973,1168),(979,1178),(980,1187),(976,1195),(975,1203),(985,1200),(1000,1198),(1030,1192),(1060,1186),(1090,1182),(1106,1183),(1112,1189),(1111,1198),(1104,1205),(1099,1213),(1090,1223),(1076,1234),(1060,1245),(1045,1254),(1030,1266),(1015,1278),(1000,1291),(985,1304),(970,1318),(955,1333),(944,1343),(938,1352),(912,1386),(850,1344)]
P=[(x-o[0],y-o[1]) for x,y in P]; k=1.15; hm=pmask(H.shape,[P]); fl=pmask(H.shape,[[(884-o[0],1322-o[1]),(905,1318)-o,(925,1334)-o,(940,1350)-o,(912-o[0],1386-o[1]),(850-o[0],1344-o[1])]]) ; fl=cv2.GaussianBlur(fl,(0,0),1.5)[...,None]; H=H*(1-fl)+np.array([222,188,158],np.float32)*fl
H=np.clip((H-20)*np.array([1.17,1.08,1.05])+14,0,255); H=cv2.resize(H,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); hm=cv2.resize(hm,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); S=lambda x,y:((x-o[0])*k,(y-o[1])*k)
pvH,ptH=put('hand_open',H,hm,S(912,1334),r=6,pts=dict(tip=S(1110,1190)))
# ---- the fist, turned so that the wrist is at the left
f=Image.open('assets/cut/fool/motley/handR.png').transpose(Image.FLIP_LEFT_RIGHT); f.save(OUT+'fist.png'); fw=f.width
# ---- rig
r=json.load(open('assets/cut/fool/motley/rig.json',encoding='utf-8')); p=r['parts']
for n,d in p.items():
    d['img']=M+d['img']
    if 'faces' in d: d['faces']={a:M+b for a,b in d['faces'].items()}
E_=[104.,436.]; p['foreL'].update(img='foreL.png',pivot=pvL,at=E_); p['foreR'].update(img='foreR.png',pivot=pvR); p['handL']=dict(img='hand_open.png',pivot=pvH,parent='foreL',at=ptL['wrist'],z=8.9,scale=1.)
p['handR'].update(img='fist.png',pivot=[fw-78.-62.,106.],at=ptR['wrist'],parent='foreR',z=12); p['h_compass'].update(parent='handR',at=[fw-78.,106.],z=11)
for t,q,f in(('tasA',ptL,'foreL'),('tasB',ptR,'foreR')): p[t].update(parent=f,at=q['bell'],scale=.8,z=6.5 if t=='tasB' else 8.5)
r['aim']=dict(armL=[p['foreL']['at'][0]-p['armL']['pivot'][0],p['foreL']['at'][1]-p['armL']['pivot'][1]],armR=[p['foreR']['at'][0]-p['armR']['pivot'][0],p['foreR']['at'][1]-p['armR']['pivot'][1]],foreL=[ptL['wrist'][0]-pvL[0],ptL['wrist'][1]-pvL[1]],foreR=[ptR['wrist'][0]-pvR[0],ptR['wrist'][1]-pvR[1]],handL=[ptH['tip'][0]-pvH[0],ptH['tip'][1]-pvH[1]],handR=[1,0]); json.dump(r,open(OUT+'rig.json','w'),indent=0)
# ---- the pointed wing: gold signs on the blue border become a row of gold beads
src='assets/cut/_inputs/s13/arms/wing_m.png'
if not os.path.exists(src): Image.open('assets/cut/s13/parts/wing_m.png').save(src)
w_=np.asarray(Image.open(src)).astype(np.float32); c,al=w_[...,:3],w_[...,3]/255; blue=((c[...,2]>c[...,0]+18)&(al>.9)).astype(np.uint8); band=cv2.morphologyEx(np.pad(blue,60),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))[60:-60,60:-60]; band=cv2.erode(band,np.ones((5,5),np.uint8)); marks=cv2.dilate((band&(1-blue)).astype(np.uint8),np.ones((7,7),np.uint8))&band
u=cv2.inpaint(c.astype(np.uint8),marks,6,cv2.INPAINT_TELEA).astype(np.float32); m=cv2.GaussianBlur(marks.astype(np.float32),(0,0),1.5)[...,None]; g=np.random.RandomState(3); med=np.median(c[blue>0],0); tex=med*(1+.16*cv2.GaussianBlur(g.normal(0,1,al.shape).astype(np.float32),(0,0),1.6)[...,None]*2); u=u*(1-m)+(.45*u+.55*tex)*m
ys=[]; 
for y in range(0,band.shape[0]):
    xs=np.flatnonzero(blue[y]); ys.append((xs.min()+xs.max())/2 if len(xs)>8 else np.nan)
ys=np.array(ys); ok=~np.isnan(ys); ys=np.interp(np.arange(len(ys)),np.flatnonzero(ok),ys[ok]); ys=cv2.GaussianBlur(ys.astype(np.float32).reshape(-1,1),(1,0),1,sigmaY=25).ravel(); y0,y1=np.flatnonzero(ok)[[0,-1]]; y=y0+44; i=0
def bead(x,y,rr):
    X,Y=np.meshgrid(np.arange(-24,25),np.arange(-24,25)); xi,yi=int(round(x)),int(round(y)); d=np.hypot(X*(1+g.uniform(-.1,.1)),Y); s=np.clip(1.15-.5*np.hypot(X+rr*.35,Y+rr*.4)/rr,.45,1.25)[...,None]; col=np.array([214,170,82],np.float32)*s; A=np.clip(rr-d+.5,0,1)[...,None]; Ao=np.clip(rr+3-d+.5,0,1)[...,None]*.55; yy,xx=slice(yi-24,yi+25),slice(xi-24,xi+25); z=u[yy,xx]
    if z.shape==(49,49,3): z=z*(1-Ao)+np.array([12,16,48],np.float32)*Ao; u[yy,xx]=z*(1-A)+col*A
while y<y1-30: rr=(9,5)[i%2]*(1-.35*(y-y0)/(y1-y0)); bead(ys[int(y)],y,rr); y+=32; i+=1
Image.fromarray(np.dstack([np.clip(u,0,255),w_[...,3]]).astype(np.uint8),'RGBA').save('assets/cut/s13/parts/wing_m.png')
# ---- skirts h and r: the swirling gilt looked like varnished wood; hang real drawn folds (the green robe's) on the same shapes, softer, with the dotted cloth's gold flowers on one of them
D='assets/cut/s13/parts/'; B='assets/cut/_inputs/s13/arms/'
for n in('skirt_h','skirt_r','skirt_g','skirt_d'):
    if not os.path.exists(B+n+'.png'): Image.open(D+n+'.png').save(B+n+'.png')
def op(n): q=np.asarray(Image.open(B+n+'.png')).astype(np.float32); return q[...,:3],q[...,3]/255
g_,ga=op('skirt_g'); d_,da=op('skirt_d'); gl=g_@np.array([.3,.59,.11],np.float32); dl_=d_@np.array([.3,.59,.11],np.float32); dh=dl_-cv2.GaussianBlur(dl_,(0,0),9)
def ext_(al): e=[]; [e.append((x[0],x[-1]) if len(x:=np.flatnonzero(r>.5))>4 else (np.nan,np.nan)) for r in al]; e=np.array(e); i=np.arange(len(e)); ok=~np.isnan(e[:,0]); e[ok,0]=np.minimum.accumulate(e[ok,0]); e[ok,1]=np.maximum.accumulate(e[ok,1]); return np.stack([np.interp(i,i[ok],e[ok,k]) for k in(0,1)],1)
ge,de=ext_(ga),ext_(da)
def sample(src,e,H_,W_,te,flip,inn=.06):
    X,Y=np.meshgrid(np.arange(W_,dtype=np.float32),np.arange(H_,dtype=np.float32)); u=(X-te[:,0:1])/(te[:,1:2]-te[:,0:1]+1e-3); u=np.clip(u,0,1); u=1-u if flip else u; u=inn+u*(1-2*inn); sy=np.clip(Y/H_*len(src)*.66,0,len(src)-1); a0,a1=np.interp(sy,np.arange(len(e)),e[:,0]),np.interp(sy,np.arange(len(e)),e[:,1]); return cv2.remap(src,(a0+(a1-a0)*u).astype(np.float32),sy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
RP=np.array([[0,74,36,10],[60,128,70,16],[115,184,116,30],[165,220,156,58],[210,240,192,96],[255,250,220,140]],np.float32)
for n,fl,dots,k,off in(('skirt_h',True,0.,.62,8),('skirt_r',False,1.1,.55,0),('skirt_g',False,.0,.70,0)):
    c,al=op(n); te=ext_(cv2.GaussianBlur(al,(0,0),3)); l=sample(gl,ge,*al.shape,te,fl) if n!='skirt_g' else gl; l=126+(l-np.median(l[al>.9]))*k+off
    if dots: l=l+dots*sample(dh,de,*al.shape,te,not fl)
    q=np.clip(l,0,255); o=np.stack([np.interp(q,RP[:,0],RP[:,i]) for i in(1,2,3)],-1); e=cv2.erode((al>.6).astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32); e=cv2.GaussianBlur(e,(0,0),1.2)[...,None]; Image.fromarray(np.dstack([np.clip(o*e+c*(1-e),0,255),al*255]).astype(np.uint8),'RGBA').save(D+n+'.png')
# ---- joints without pale cut lines, warm dark inside the cuffs, no dark notch at the waist, a girdle over the waist seam
def seam(rgb,al,zone,k=11): # the paper edge inside `zone` takes the colour of the cloth beside it
    core=cv2.erode((np.pad(al,20)>.6).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,)*2))[20:-20,20:-20]; _,lb=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); yy,xx=np.nonzero(core); lu=np.zeros((lb.max()+1,2),np.int64); lu[lb[yy,xx]]=np.stack([yy,xx],1); f=rgb[lu[lb][...,0],lu[lb][...,1]].astype(np.float32); f=cv2.GaussianBlur(f,(0,0),1.2)*(1-core[...,None])+rgb*core[...,None]; f*=(1+.05*np.random.RandomState(5).normal(0,1,al.shape))[...,None]; z=zone[...,None]; return rgb*(1-z)+f*z
for n in('up_d','up_g','fo_d','fo_g','bodice_d','bodice_g'):
    if not os.path.exists(B+n+'.png'): Image.open(D+n+'.png').save(B+n+'.png')
    c,al=op(n); h_,w__=al.shape; X,Y=np.meshgrid(np.arange(w__,dtype=np.float32),np.arange(h_,dtype=np.float32))
    if n[0]!='b':
        c=seam(c,al,np.clip((118-X)/30,0,1))
        if n[:2]=='fo': sat=c.max(-1)-c.min(-1); g=cv2.GaussianBlur(((sat<46)&(X>w__-75)&(X<w__-9)&(c.max(-1)<150)).astype(np.float32),(0,0),1.2)[...,None]; c=c*(1-g)+(np.array([74,40,18],np.float32)*(.6+c.mean(-1,keepdims=True)/160))*g
    else: dk=((c.mean(-1)<42)&(Y>h_*.72)&(al>.5)).astype(np.uint8); dk=cv2.dilate(dk,np.ones((9,9),np.uint8)); c=np.where((dk>0)[...,None],cv2.inpaint(c.astype(np.uint8),dk,7,cv2.INPAINT_TELEA).astype(np.float32),c)
    Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8),'RGBA').save(D+n+'.png')
g=np.random.RandomState(11); gw,gh=216,64; X,Y=np.meshgrid(np.arange(gw)-gw/2+.5,np.arange(gh)-26.); v=(Y-14*(1-(X/108)**2))/14.; a=np.clip((1-np.abs(v))*14+.5,0,1)*np.clip(102-np.abs(X)+.5,0,1); q=(.62+.5*(1-v**2)-.35*(np.abs(X)/108)**2.5)[...,None]*(1+.10*cv2.GaussianBlur(g.normal(0,1,(gh,gw)).astype(np.float32),(0,0),1.1)[...,None]*2); u=np.array([204,146,58],np.float32)*q*np.where(np.abs(v)>.80,.42,1.)[...,None]
for i,x in enumerate(range(-88,89,22)): yc=int(26+14*(1-(x/108)**2)); band_u=u; bead_r=(6,4)[i%2]; dd=np.hypot(X-x,np.arange(gh)[:,None]-yc); A=np.clip(bead_r-dd+.5,0,1)[...,None]; Ao=np.clip(bead_r+2.5-dd+.5,0,1)[...,None]*.6; s_=np.clip(1.2-.5*np.hypot(X-x+2,np.arange(gh)[:,None]-yc+2)/bead_r,.5,1.3)[...,None]; u=u*(1-Ao)+np.array([70,34,10],np.float32)*Ao; u=u*(1-A)+np.array([238,204,128],np.float32)*s_*A
Image.fromarray(np.dstack([np.clip(u,0,255),a*255]).astype(np.uint8),'RGBA').save(D+'girdle.png'); J=json.load(open(D+'parts.json')); J['girdle']=dict(piv=[gw/2,26.+7],size=[gw,gh]); json.dump(J,open(D+'parts.json','w'),indent=0)
for n in('foreL','foreR'):
    q=np.asarray(Image.open(OUT+n+'.png')).astype(np.float32); c,al=q[...,:3],q[...,3]/255; Y=np.arange(al.shape[0],dtype=np.float32)[:,None].repeat(al.shape[1],1); c=seam(c,al,np.clip((120-Y)/35,0,1),k=12); Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8),'RGBA').save(OUT+n+'.png')
