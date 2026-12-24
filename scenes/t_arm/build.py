"""New forearms for the Fool (both rigs): fitted sleeve, gold cuff, the hand at the end. Made only from his own scanned parts. Writes foreR_v3/foreL_v3.png and rig_v3.json; --use switches rig.json over (old one kept as rig_v2.json)."""
import json,math,sys,os,shutil
import numpy as np
from PIL import Image,ImageFilter
D='assets/cut/fool/'
def rowscale(a,f):                                                     # taper: every row squeezed about its own middle, so the pen lines and the paper edge stay whole
    o=np.zeros_like(a); H,W=a.shape[:2]; X=np.arange(W)
    for y in range(H):
        al=a[y,:,3]>40
        if not al.any(): continue
        xs=np.where(al)[0]; c=(xs[0]+xs[-1])/2; s=f(y); sx=(X-cx(a))/s+c
        for ch in range(4): o[y,:,ch]=np.interp(sx,X,a[y,:,ch],left=0,right=0)
    return o
def cx(a): xs=np.where((a[90,:,3]>40))[0]; return (xs[0]+xs[-1])/2
def sleeve(img,py,L,cuffy,cuffh=30):
    """img: the forearm with the open hand. keep the elbow and L pixels of cloth below the pivot, then the cuff."""
    a=np.asarray(img.convert('RGBA')).astype(np.float32); pm=a.copy(); pm[...,:3]*=a[...,3:]/255; n=int(py+L)
    top=pm[:n]; c0=pm[cuffy:cuffy+cuffh]
    w=lambda r:np.ptp(np.where(r[:,3]>40)[0]) ; w1=w(pm[cuffy+6]); wn=w(pm[n-1]); end=w1/wn*1.10
    t=rowscale(top,lambda y:1+(end-1)*max(0,(y-py)/L)**1.0)
    xs=np.where(c0[8,:,3]>40)[0]; cc=(xs[0]+xs[-1])/2; k=1.16; X=np.arange(pm.shape[1]); m=cx(pm); c=np.stack([np.stack([np.interp((X-m)/k+cc,X,c0[y,:,ch],left=0,right=0) for ch in range(4)],-1) for y in range(cuffh)])
    o=np.concatenate([t,c],0); al=o[...,3:]; o[...,:3]=np.where(al>1,o[...,:3]*255/np.maximum(al,1),0); return Image.fromarray(o.clip(0,255).astype(np.uint8)),m
def turned(img,piv,deg):                                               # deg: counter-clockwise on screen
    q=Image.new('RGBA',(1100,1100)); q.paste(img,(550-int(round(piv[0])),550-int(round(piv[1])))); a=np.asarray(q).astype(np.float32); a[...,:3]*=a[...,3:]/255
    ch=[Image.fromarray(a[...,i]).rotate(deg,Image.BICUBIC,center=(550,550)) for i in range(4)]; b=np.stack([np.asarray(c) for c in ch],-1); al=b[...,3:]; b[...,:3]=np.where(al>1,b[...,:3]*255/np.maximum(al,1),0); q=Image.fromarray(b.clip(0,255).astype(np.uint8)); bb=q.getchannel('A').point(lambda v:255*(v>3)).getbbox(); return q.crop(bb),(550-bb[0],550-bb[1])
def fist(img,line):                                                    # his own fist, cut along its ink line, scraps of the red stick turned into skin, thin paper edge
    a=np.asarray(img.convert('RGBA')).astype(np.float32); H,W=a.shape[:2]; y,x=np.mgrid[0:H,0:W]; e=lambda rx,ry,n=2.7:(np.abs((x-W*.49)/rx)**n+np.abs((y-H*.5)/ry)**n)**(1/n)
    c=a[...,:3]; skin=np.array([238,196,168.]) if not line else np.array([236,226,204.]); lum=c.mean(-1,keepdims=True)
    red=np.clip((c[...,:1]-c[...,1:2]-62)/40,0,1); c=c*(1-red)+(skin*np.clip(lum/150,.55,1.05))*red
    d=e(W*.445,H*.445); ink=np.clip((d-.93)/.03,0,1)*np.clip((1.0-d)/.03+1,0,1); g=np.array([112,82,62.]) if not line else np.array([92,68,56.])
    c=c*(1-ink[...,None]*.85)+g*ink[...,None]*.85; rim=np.clip((d-1.0)/.02,0,1)[...,None]; c=c*(1-rim)+np.array([232,214,184.])*rim
    al=np.clip((1.065-d)/.02,0,1)*255; return Image.fromarray(np.dstack([c,al]).clip(0,255).astype(np.uint8))
def build(k):
    d=D+k+'/'; r=json.load(open(d+('rig_v2.json' if os.path.exists(d+'rig_v2.json') else 'rig.json'))); P=r['parts']; LEN=240.; new={}
    for side,op,dirv in(('R','foreRo',(107.,103.)),('L','foreLo',(123.,376.))):
        im=Image.open(d+P[op]['img']); py=P[op]['pivot'][1]; a=np.asarray(im.convert('RGBA')); b=a[...,:3].astype(int); 
        s,m=sleeve(im,py,132,361); ang=math.degrees(math.atan2(dirv[0],dirv[1])); q,pv=turned(s,(m,py),ang); u=np.array(dirv)/math.hypot(*dirv); hand=(pv[0]+u[0]*LEN,pv[1]+u[1]*LEN)
        q.save(f'{d}fore{side}_v3.png'); new[side]=(pv,hand,u,ang)
    pv,h,u,ang=new['R']; P['foreR'].update(img='foreR_v3.png',pivot=list(map(float,pv)))
    for n in('handR','m_stick','h_compass'): P[n]['at']=[float(h[0]),float(h[1])]
    P['tasB'].update(at=[pv[0]+34.,pv[1]+46.],z=5.9,scale=.62)
    pv,h,u,ang=new['L']; P['foreL'].update(img='foreL_v3.png',pivot=list(map(float,pv))); P['tasA'].update(at=[pv[0]-30.,pv[1]+44.],scale=.62)
    # the closed left hand: his own right fist, mirrored, knuckles across the arm
    fs=fist(Image.open(d+'handR.png'),k=='outline'); fs.save(d+'handR_v3.png'); P['handR']['img']='handR_v3.png'; f=fs.transpose(Image.FLIP_LEFT_RIGHT); f.save(d+'handL_v3.png'); P['handL']=dict(img='handL_v3.png',pivot=[165-78.,106.],z=9.1,zr=7.2,parent='foreL',at=[float(h[0]),float(h[1])],scale=.9,rest=62)
    if k=='motley':                                                    # the red scrap of the old stick on the upper arm becomes cloth
        a=np.asarray(Image.open(d+'armR.png').convert('RGBA')).astype(np.float32); c=a[...,:3]; m=np.clip((c[...,0]-c[...,1]-85)/25,0,1)*np.clip((c[...,0]-c[...,2]-85)/25,0,1); m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)[...,None]/255
        l=c.mean(-1,keepdims=True); c=c*(1-m)+np.array([206,156,98.])*np.clip(l/118,.6,1.12)*m; Image.fromarray(np.dstack([c,a[...,3]]).clip(0,255).astype(np.uint8)).save(d+'armR_v3.png'); P['armR']['img']='armR_v3.png'
    r['hides']['openL']=['foreL','tasA','handL']; json.dump(r,open(d+'rig_v3.json','w'),indent=1); print(k,'ok',{s:[round(float(x)) for x in new[s][1]] for s in new})
for k in('motley','outline'): build(k)
if '--use' in sys.argv:
    for k in('motley','outline'):
        d=D+k+'/'
        if not os.path.exists(d+'rig_v2.json'): shutil.copy(d+'rig.json',d+'rig_v2.json')
        shutil.copy(d+'rig_v3.json',d+'rig.json.tmp'); os.replace(d+'rig.json.tmp',d+'rig.json'); print(k,'in use')
