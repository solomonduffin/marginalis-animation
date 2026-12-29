"""s27, repair of the abduction: python scenes/s27/bake_bat.py
  assets/cut/s27/bat_body, bat_wingL, bat_wingR, bat_eyes, bat_armL, bat_armR .png   the winged demon that takes the ploughman: the bat-winged jaw of Bruegel's Envy (hell3/fish_bat, Rijksmuseum, public domain) in pieces, red, its mouth freed of its own hand and given teeth, its two forearms straightened and lengthened
  assets/cut/s27/ploughman_near/   the ploughman for the near view: twice as fine, no pale rim, no scrap at the hem, legs with knees"""
import os,json,math,numpy as np,cv2
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); D='assets/cut/s27/'
def poly(sh,P,b=0.): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255,cv2.LINE_AA); m=m.astype('f4')/255; return cv2.GaussianBlur(m,(0,0),b) if b else m
def save(c,al,n): cv2.imwrite(D+n,np.dstack([np.clip(c,0,255),np.clip(al,0,1)*255]).astype(np.uint8)); print(n,c.shape)
def ramp(l,K): return np.stack([np.interp(l,[k[0] for k in K],[k[1][2-i] for k in K]) for i in range(3)],-1).astype('f4')          # colours given as r,g,b
SKIN=[(0,(16,5,9)),(.25,(70,12,16)),(.55,(168,36,26)),(.82,(224,82,48)),(1,(250,150,98))]; WING=[(0,(12,5,12)),(.3,(56,14,26)),(.6,(118,30,34)),(.85,(176,58,42)),(1,(214,92,56))]
# ---------------------------------------------------------------- the demon
a=cv2.imread('assets/cut/hell3/fish_bat.png',-1).astype('f4'); H,W=a.shape[:2]; sh=(H,W); al=np.clip((cv2.GaussianBlur(cv2.erode(a[...,3],np.ones((3,3))),(0,0),.8)/255-.3)*1.7,0,1); l=a[...,:3].mean(2)/255; l=np.clip((l-.20)/(.86-.20),0,1); yy,xx=np.mgrid[0:H,0:W].astype('f4')
arrow=np.maximum(poly(sh,[(742,352),(765,322),(945,232),(972,212),(980,232),(1035,212),(1045,228),(985,256),(900,292),(768,358)]),poly(sh,[(520,470),(548,438),(690,372),(712,384),(700,402),(575,462),(530,480)]))
# the far upper arm stays with the body; the wing under it and under the shaft gets the hatching of the wing above it
farm=poly(sh,[(835,420),(850,345),(880,318),(915,288),(950,292),(1010,340),(1060,400),(1090,440),(1106,466),(1085,494),(1020,460),(985,430),(925,376),(880,384)])
src=np.where((poly(sh,[(835,300),(1110,300),(1110,500),(835,500)])>.5),np.roll(l,(118,40),(0,1)),np.roll(l,(58,22),(0,1))); under=np.clip(cv2.dilate(np.maximum(farm,arrow),np.ones((9,9))),0,1)
lw=l*(1-under)+src*.72*under
wr=poly(sh,[(740,146),(765,96),(796,60),(780,0),(W,0),(W,450),(1112,446),(1040,400),(960,330),(905,330),(850,350),(820,300),(800,240),(790,180)],.8); fillr=poly(sh,[(850,350),(905,280),(1000,300),(1090,400),(1112,446),(1040,420),(960,372),(900,372)]); ar=np.maximum(al*wr,0)*1.; ar=np.maximum(ar,fillr*wr)
wl=poly(sh,[(0,H),(0,480),(230,140),(330,140),(405,165),(455,200),(462,262),(400,276),(368,300),(362,420),(356,575),(345,600),(240,640)],.8)
def tone(l_,K,m,dark=.62):          # painted, not flat: the middle of a form is light, its edge sinks; warm light from the burning land on the left and below
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); r=dark+(1-dark)*np.clip(d/70,0,1)**.7; c=ramp(np.clip(l_*(.70+.34*r),0,1),K); return c*(r*(.86+.26*np.clip(1-xx/W,0,1)))[...,None]
save(tone(lw,WING,ar)[:460,720:],ar[:460,720:],'bat_wingR.png'); save(tone(l,WING,al*wl)[130:660,:480],(al*wl)[130:660,:480],'bat_wingL.png')
fore=poly(sh,[(338,585),(352,570),(402,592),(436,600),(462,614),(530,656),(600,702),(660,700),(735,692),(735,735),(705,745),(715,797),(600,797),(588,742),(462,702),(400,660),(338,618)])
far=poly(sh,[(1022,452),(1060,458),(1108,474),(1086,500),(940,560),(850,575),(835,560),(850,520),(905,520)])
MOUTH=[(600,600),(655,535),(700,470),(740,436),(778,428),(822,452),(862,470),(922,484),(904,520),(870,526),(858,562),(815,596),(760,612),(690,614),(640,612)]; mo=poly(sh,MOUTH,.8)
b=al*(1-poly(sh,[(338,606),(352,600),(402,612),(470,612),(735,690),(735,797),(560,797),(338,640)]))*(1-far*(1-mo)); b=b*(1-np.clip(wr-farm-arrow-poly(sh,[(700,150),(790,176),(830,290),(850,350),(820,420),(700,420)]),0,1))*(1-wl); b=np.maximum(b,mo)
n_,lb,st,_=cv2.connectedComponentsWithStats((b>.4).astype(np.uint8)); b*=cv2.dilate((lb==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((3,3)))
c=tone(l,SKIN,b,.58); ink=l; c=c*(1-arrow[...,None])+ramp(l,[(0,(26,14,12)),(.6,(196,160,112)),(1,(244,222,176))])*arrow[...,None]          # the shaft through his nose, as Bruegel drew it: bone
th=np.exp(-(((xx-745)/120)**2+((yy-560)/60)**2)); c=c*(1-mo[...,None])+(np.array([10,6,26.])+th[...,None]*np.array([14,34,120.]))*mo[...,None]          # the throat glows
c=c.astype('f4').copy(); k=4; big=cv2.resize(c.clip(0,255).astype(np.uint8),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); T=lambda P:np.round(np.array(P,float)*k).astype(np.int32)
def tooth(p,q,h,s,col=(176,214,232)):
    p,q=np.array(p,float),np.array(q,float); e=q-p; nn=np.array([-e[1],e[0]])/np.hypot(*e)*s; tip=(p+q)/2+nn*h+e*.12; P=[p,p+(tip-p)*.55-e*.07,tip,q+(tip-q)*.5+e*.10,q]; cv2.fillPoly(big,[T(P)],col,cv2.LINE_AA); cv2.fillPoly(big,[T([q,q+(tip-q)*.5+e*.10,tip,(p+q)/2+e*.15])],tuple(v*.62 for v in col),cv2.LINE_AA); cv2.polylines(big,[T(P)],True,(18,10,22),7,cv2.LINE_AA)
tg=[(650,606),(680,560),(730,540),(790,548),(832,574),(800,592),(760,608),(700,612)]; cv2.fillPoly(big,[T(tg)],(48,42,176),cv2.LINE_AA); cv2.polylines(big,[T([(670,596),(720,568),(790,566)])],False,(24,16,90),9,cv2.LINE_AA)
U=[(668,520),(692,482),(716,456),(744,437),(778,430),(810,446),(838,462),(870,474),(900,482)]; [tooth(U[i],U[i+1],(40,46,58,46,50,40,46,34)[i],1) for i in range(8)]
LO=[(640,610),(672,615),(706,616),(740,616),(774,611),(808,598),(836,580),(858,560)]; [tooth(LO[i],LO[i+1],(30,44,32,46,34,46,36)[i],-1) for i in range(7)]
c=cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA).astype('f4'); b=np.maximum(b,poly(sh,[(640,560),(860,520),(862,566),(812,600),(774,615),(640,614)])*mo)
E=np.zeros((H*4,W*4,4),np.uint8)
def eye(cx,cy,rx,ry,px,py,pr):
    s=lambda x,y:(int(x*4),int(y*4)); cv2.ellipse(E,s(cx,cy),s(rx+4,ry+4),0,0,360,(14,10,30,255),-1,cv2.LINE_AA); cv2.ellipse(E,s(cx,cy),s(rx,ry),0,0,360,(40,176,255,255),-1,cv2.LINE_AA); cv2.ellipse(E,s(cx,cy),s(rx*.72,ry*.72),0,0,360,(120,236,255,255),-1,cv2.LINE_AA); cv2.ellipse(E,s(cx+px,cy+py),s(pr*.62,pr*1.1),0,0,360,(10,6,16,255),-1,cv2.LINE_AA)
eye(573,322,31,29,7,8,10); eye(752,246,24,31,-2,9,9); e=cv2.resize(E,(W,H),interpolation=cv2.INTER_AREA).astype('f4'); save(c,b,'bat_body.png'); save(e[...,:3]*255/np.maximum(e[...,3:],1),e[...,3]/255,'bat_eyes.png')
# brows: two heavy strokes that press on the eyes
cb=cv2.imread(D+'bat_body.png',-1); q=cb[...,:3].copy(); q=q.copy(); [cv2.fillPoly(q,[np.array(p_,np.int32)],(14,8,26),cv2.LINE_AA) for p_ in([(508,262),(548,256),(600,280),(650,326),(596,300),(546,278)],[(696,240),(726,210),(790,190),(738,224)])]; cb[...,:3]=q; cv2.imwrite(D+'bat_body.png',cb)
# forearm: laid straight, the arm part drawn out, the hand a little larger, with talons
M=cv2.getRotationMatrix2D((384,612),30.6,1.); M[:,2]+=np.array([60-384,90-612]); pa=ramp(l,SKIN); pm=np.dstack([pa*(al*fore)[...,None],al*fore]); r=cv2.warpAffine(pm,M,(460,190),flags=cv2.INTER_CUBIC); hx=60+215; L=560
X=np.arange(840).astype('f4'); sx=np.where(X<hx+L-314+0.,60+(X-60)*215./(215.+L-314),hx+(X-(hx+L-314))/1.0).astype('f4'); sx[:60]=X[:60]; hs=60+L-52; g_=1+.55*np.clip((X-hs+40)/40,0,1); sx=np.where(X>hs,sx[hs]+(X-hs)/1.55,sx).astype('f4'); mx=np.repeat(sx[None],300,0); my=(90+(np.arange(300)[:,None]-150)/g_[None]).astype('f4'); z=cv2.remap(r,mx,my,cv2.INTER_CUBIC,borderValue=0); al_=np.clip(z[...,3],0,1); co=z[...,:3]/np.maximum(al_,1e-2)[...,None]; dd=cv2.distanceTransform((al_>.5).astype(np.uint8),cv2.DIST_L2,5); co=co*(.62+.38*np.clip(dd/26,0,1))[...,None]*.95
print('grip at',60+L,90)
cl=np.dstack([co,al_*255]).clip(0,255).astype(np.uint8).copy(); hy=np.where(al_[:,60+L-20]>.5)[0]; print('hand rows',hy.min(),hy.max())
cl=cv2.copyMakeBorder(cl,0,0,0,40,cv2.BORDER_CONSTANT,value=(0,0,0,0)); big=cv2.resize(cl,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
for (x0,y0,ro_) in((676,118,-24),(688,148,2),(662,178,30),(626,196,66)):          # talons, bone, dark at the tip
    q=math.radians(ro_); T_=lambda u,v:[int(4*(x0+u*math.cos(q)-v*math.sin(q))),int(4*(y0+u*math.sin(q)+v*math.cos(q)))]; o_=np.array([T_(-6,-11),T_(20,-12),T_(44,-3),T_(58,14),T_(36,9),T_(14,11),T_(-6,11)],np.int32); cv2.fillPoly(big,[o_],(120,186,214,255),cv2.LINE_AA); cv2.fillPoly(big,[np.array([T_(26,-10),T_(44,-3),T_(58,14),T_(36,9),T_(22,10)],np.int32)],(34,40,70,255),cv2.LINE_AA); cv2.polylines(big,[o_],True,(16,8,22,255),9,cv2.LINE_AA)
cl=cv2.resize(big,(880,300),interpolation=cv2.INTER_AREA); cv2.imwrite(D+'bat_armL.png',cl); cv2.imwrite(D+'bat_armR.png',cl[::-1])
# ---------------------------------------------------------------- the ploughman, near
N=D+'ploughman_near/'; os.makedirs(N,exist_ok=True); R=json.load(open(D+'ploughman/rig.json')); P=R['parts']; rs=np.random.RandomState(3)
def clean(a,it,keep=None,lim=118):
    a=a.astype('f4'); o=(a[...,3]<=90).astype(np.uint8); lo=a[...,:3].min(2); br=a[...,1]; pale=((br>lim)&(a[...,2]-lo<95)).astype(np.uint8); reach=cv2.dilate(o,np.ones((3,3),np.uint8))
    for _ in range(it): reach=cv2.dilate(reach,np.ones((3,3),np.uint8))&(pale|o)
    m=1-np.maximum(reach,o)
    if keep is not None: m=np.where(keep,1-cv2.dilate(o,np.ones((3,3),np.uint8)),m)
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,lb,st,_=cv2.connectedComponentsWithStats(m); return (lb==1+np.argmax(st[1:,4])).astype('f4')
def fine(a,m,n,wood=.10):          # twice as large, its own lines sharpened, a dark painted contour in place of the pale rim
    f=2; c=a[...,:3].astype(np.uint8); hole=(m<.5).astype(np.uint8); c=cv2.inpaint(c,cv2.dilate(hole,np.ones((3,3),np.uint8))&cv2.dilate((m>.5).astype(np.uint8),np.ones((13,13),np.uint8)),3,cv2.INPAINT_TELEA); C=cv2.resize(c.astype('f4'),None,fx=f,fy=f,interpolation=cv2.INTER_LANCZOS4); A=cv2.resize(m,None,fx=f,fy=f,interpolation=cv2.INTER_LINEAR); A=np.clip((cv2.GaussianBlur(A,(0,0),2.2)-.5)*2.4+.5,0,1)
    C=cv2.GaussianBlur(C,(0,0),.8); C=C+.75*(C-cv2.GaussianBlur(C,(0,0),2.6))+.45*(C-cv2.GaussianBlur(C,(0,0),7)); g=cv2.GaussianBlur(rs.normal(0,1,C.shape[:2]).astype('f4'),(0,0),sigmaX=.9,sigmaY=6); C*=1+wood*(g/g.std())[...,None]; d=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5); C*=(.36+.64*np.clip(d/5.,0,1))[...,None]; cv2.imwrite(N+n+'.png',np.dstack([np.clip(C,0,255),A*255]).astype(np.uint8)); print(n,C.shape)
t=cv2.copyMakeBorder(cv2.imread(D+'torso.png',-1),0,0,0,40,cv2.BORDER_CONSTANT,value=(0,0,0,0)); h,w=t.shape[:2]; m=clean(t,8,keep=None); hand=np.zeros((h,w),bool); hand[325:392,308:]=1; q=cv2.imread(D+'ploughman/fore.png',-1); q=cv2.warpAffine(q,np.float32([[1,0,112],[0,1,-14]]),(w,h)); hm=(poly((h,w),[(p_[0]+112,p_[1]-14) for p_ in[(203,334),(262,338),(276,352),(270,384),(250,400),(203,382)]])>.5)&(q[...,3]>100); m[(np.arange(w)[None]>326)*np.ones((h,1),bool)]=0; t[hm]=q[hm]; m=np.where(hm,1,m).astype('f4')          # his far hand: the near one once more, the old one was hardly there
X=np.arange(w); hem=np.interp(X,[10,30,55,105,150,200,270],[480,512,526,520,508,496,484]); m=m*(np.arange(h)[:,None]<hem[None]); 
bk=np.zeros((h,w),np.uint8); cv2.fillPoly(bk,[np.array([(84,184),(96,146),(140,144),(150,184)])],255); t2=t.copy(); t2[142:186,82:152,:3]=t[186:230,82:152,:3][::-1]; t[bk>0]=np.dstack([t2[...,:3],t[...,3]])[bk>0]; fine(t,m,'torso')
for n in('up','fore'): q=cv2.imread(D+f'ploughman/{n}.png',-1); fine(q,(q[...,3]>120).astype('f4'),n)
KN=dict(legL=(110,120),legR=(76,122))
for n in('legL','legR'):
    q=cv2.imread(D+('' if n=='legL' else 'ploughman/')+n+'.png',-1); m=clean(q,8,lim=92); hh,ww=m.shape; g=q.copy()
    if n=='legL': m[:60,100:132]*=0; m=np.maximum(m,poly((hh,ww),[(100,62),(118,40),(150,14),(178,6),(204,24),(204,66),(100,80)])>.5).astype('f4'); s_=(slice(28,72),slice(96,152)); src=q[84:128,96:152,:3][::-1]; mk=poly((hh,ww),[(96,70),(104,28),(136,24),(146,72)],3)[s_][...,None]; g[s_][...,:3]=(g[s_][...,:3]*(1-mk)+src*mk).astype(np.uint8)
    m[30:52,200:]*=0; wh=((g[...,:3].min(2)>96)&(np.arange(hh)[:,None]<170)).astype(np.uint8); g[...,:3]=cv2.inpaint(g[...,:3].copy(),cv2.dilate(wh,np.ones((7,7),np.uint8)),4,cv2.INPAINT_TELEA); kx,ky=KN[n]; Y,XX=np.mgrid[0:hh,0:ww]; ch=1.3*np.maximum(0,abs(XX-kx)-30); rd=((XX-kx)**2+(Y-ky)**2)<34**2; fine(g,m*((Y<ky-ch)|rd),n); fine(g,m*((Y>ky+ch)|rd),'shin'+n[-1])
hd=cv2.imread(D+'man_near.png',-1); hd[:,int(1310):,3]=np.where(np.arange(hd.shape[0])[:,None]<600,0,hd[:,1310:,3]) if hd.shape[1]>1310 else hd[:,1310:,3]
n,lb,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx((hd[...,3]>120).astype(np.uint8),cv2.MORPH_OPEN,np.ones((13,13),np.uint8))); mk=cv2.GaussianBlur(cv2.dilate((lb==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((5,5))).astype('f4'),(0,0),1.); hd[...,3]=(hd[...,3]*np.clip(mk,0,1)).astype(np.uint8); g_=hd[...,:3].astype(int); wsp=(g_[...,2]-g_[...,0]<45)&(np.arange(hd.shape[1])[None]<135); hd[...,3][cv2.dilate(wsp.astype(np.uint8),np.ones((5,5),np.uint8))>0]=0; cv2.imwrite(N+'head.png',hd)
two=lambda v:[2*u for u in v]; Q={}
for n in('torso','up','fore','legL','legR'): p=dict(P[n]); p['pivot']=two(p['pivot']); p['at']=two(p['at']) if 'at' in p else None; p={k_:v for k_,v in p.items() if v is not None}; p['img']=n+'.png'; Q[n]=p
Q['legL']['at']=[300,1000]; Q['legR']['at']=[430,990]; Q['up']['z']=6; Q['fore']['z']=7
for n in'LR': kx,ky=KN['leg'+n]; Q['shin'+n]=dict(img=f'shin{n}.png',pivot=[2*kx,2*ky],at=[2*kx,2*ky],parent='leg'+n,z=-1)
Q['head']=dict(img='head.png',pivot=[4*v for v in P['head']['pivot']],scale=.5,z=5,parent='torso',at=two(P['head']['at'])); json.dump(dict(parts=Q,foot=two(R['foot']),height=2*R['height']),open(N+'rig.json','w'),indent=1)
