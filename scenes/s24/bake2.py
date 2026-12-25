"""s24, round c1: the older man with his neck, apron and pole repaired and a hand by Bening himself (from his Baptism, Getty Ms. Ludwig IX 19); the younger man as one jointed figure out of his own painted body.
python scenes/s24/bake2.py men|small|ground|house|snow|flakes [OUT.jpg]     (after bake.py; new files only, the old rigs stay)"""
import sys,os,json,shutil; import numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bake import *
A=np.ascontiguousarray(rd(SRC)[...,:3])
def pg(shape,*ps): return loc(shape,*ps)/255.
def feather(m,s=1.1): return np.clip((cv2.GaussianBlur(m.astype(np.float32),(0,0),s)-.5)*1.7+.5,0,1)
def men2():
    # ---- the older man
    D=C+'red2_rig/'; shutil.rmtree(D,ignore_errors=True); shutil.copytree(C+'red_rig',D); j=json.load(open(D+'rig.json'))
    t=rd(D+'torso.png').copy(); m=np.zeros(t.shape[:2],np.uint8); L=lambda ps,w:cv2.polylines(m,[np.array(ps,np.int32)],False,255,w)
    L([(229,38),(228,84),(243,127),(277,150),(309,126)],13); L([(311,50),(311,372),(345,372)],12); L([(46,94),(105,100),(186,103)],5); L([(320,28),(318,8)],9)
    cv2.fillPoly(m,[np.array(q,np.int32) for q in([(214,505),(238,432),(262,424),(250,470),(205,530),(150,588),(98,584),(150,520)],[(236,470),(246,392),(262,368),(292,372),(276,430),(258,478)],[(228,40),(236,10),(248,24),(262,24),(262,44),(236,70)])],255)
    rgb=lama(bleed(t[...,:3],t[...,3]/255.).astype(np.uint8),m); al=t[...,3].copy(); op=cv2.morphologyEx(al,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))); al[:74]=np.minimum(al,op)[:74]; al=np.where(np.arange(al.shape[0])[:,None]<80,cv2.GaussianBlur(al,(0,0),1.2),al); wr(D+'torso.png',np.dstack([rgb,al])); ab=al/255.*(1-feather(pg(al.shape,[(350,300),(400,300),(400,452),(372,392),(356,366)]),1.5)); wr(D+'torso_b.png',np.dstack([rgb,ab*255]))
    h=rd(D+'head.png').copy(); k=pg(h.shape,[(-5,-5),(270,-5),(258,116),(240,120),(229,124),(216,152),(211,184),(202,209),(165,216),(138,215),(122,211),(108,203),(96,197),(82,192),(62,203),(48,180),(48,155),(-5,162)]); a=h[...,3]/255.*feather(k); c=np.dstack([bleed(h[...,:3],a),a*255]); wr(D+'head_clean.png',c)
    # his open eye, for the look at the sky and into the hand: a touch of white, a dark pupil, the lid
    import skia; e=np.clip(c,0,255).astype(np.uint8).copy(); Lx=4; b=np.zeros((e.shape[0]*Lx,e.shape[1]*Lx,4),np.uint8); s=skia.Surface(b); g=s.getCanvas(); g.scale(Lx,Lx); P_=lambda col,w=0:skia.Paint(AntiAlias=True,Color=skia.Color(*col),**(dict(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap) if w else {}))
    q=skia.Path(); q.moveTo(134,143); q.quadTo(147,131,161,137); q.quadTo(150,146,134,143); g.drawPath(q,P_((198,178,158,235))); g.drawCircle(146,138.5,4.2,P_((44,30,26,255))); q=skia.Path(); q.moveTo(131,143); q.quadTo(146,128,165,135); g.drawPath(q,P_((78,50,36,255),2.0)); s.flushAndSubmit(); b=b[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else b; b=cv2.resize(b.astype(np.float32),(e.shape[1],e.shape[0]),interpolation=cv2.INTER_AREA); f=e.astype(np.float32); f[...,:3]=f[...,:3]*(1-b[...,3:]/255)+b[...,:3]; wr(D+'head_up.png',f)
    j['parts']['torso']['faces']={'b':'torso_b.png'}; j['parts']['head']['faces']={'clean':'head_clean.png','up':'head_up.png'}
    # ---- the arm he holds out: red cloth from his own coat, the hand from Bening's Baptism (the baptist's open palm)
    B=rd('research/raw/landscapes/bening_baptism.jpg')[3280:3880,2150:2800,:3]; hp=[(330,258),(346,232),(362,206),(372,178),(388,156),(405,143),(440,130),(470,122),(505,112),(518,112),(526,122),(520,136),(500,152),(520,161),(540,156),(550,130),(546,104),(556,90),(568,90),(580,108),(598,130),(599,160),(590,196),(578,215),(545,238),(515,250),(470,250),(430,256),(405,268),(388,282),(366,290)]
    m=feather(pg(B.shape,hp),1.6); im=np.dstack([bleed(B,m),m*255]).astype(np.float32); hs=.45; ang=-7.      # his wrist rises, ours lies level
    M=cv2.getRotationMatrix2D((345,262),ang,hs); H=(150,190); M[:,2]+=np.array([22,92])-np.array([366,240]); im[...,:3]*=im[...,3:]/255; hd=cv2.warpAffine(im,M,(H[1],H[0]),flags=cv2.INTER_AREA); hd[...,:3]/=np.maximum(hd[...,3:]/255,1e-3)
    ref=rd(D+'head_clean.png')[140:200,115:175,:3].reshape(-1,3).astype(np.float32); ref=ref[ref.mean(1)>105]; sk=hd[...,3]>200; hp_=hd[...,:3][sk]; hi=hp_[hp_.mean(1)>np.median(hp_.mean(1))]; gain=(np.percentile(ref,70,0)/np.percentile(hi,60,0)); hd[...,:3]*=gain*np.array([1.03,1.0,.97])
    T=rgb.astype(np.float32); W_,H_=390,190; cl=T[150:340,40:290]; cl=cv2.rotate(cl.astype(np.uint8),cv2.ROTATE_90_CLOCKWISE)[:H_+60]; cl=cv2.resize(cl,(W_,H_),interpolation=cv2.INTER_LINEAR).astype(np.float32)
    A_=np.zeros((H_,W_,4),np.float32); sl=[(12,64),(26,46),(56,38),(84,44),(112,41),(150,54),(178,55),(206,63),(232,62),(240,78),(241,100),(237,119),(212,117),(190,124),(158,122),(130,134),(98,136),(66,146),(36,140),(16,118),(8,90)]
    ms=feather(pg((H_,W_),sl),2.2); yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); top=np.interp(xx,[14,62,160,240],[44,36,56,64]); bot=np.interp(xx,[14,66,160,240],[130,150,126,116]); u=np.clip((yy-top)/(bot-top),0,1); rs=np.random.RandomState(5); br=cv2.GaussianBlur(rs.normal(0,1,(H_,W_)).astype(np.float32),(0,0),sigmaX=9,sigmaY=1.1); br/=br.std(); br2=cv2.GaussianBlur(rs.normal(0,1,(H_,W_)).astype(np.float32),(0,0),sigmaX=1.1,sigmaY=8); br2/=br2.std()
    base=np.array([150.,52.,42.]); cl=cl*.85+base*.15; cl=cl*.88+cl.mean(2,keepdims=True)*.12; sh=1.16-.62*np.clip(u+.07*br,0,1)**1.7; cl*=sh[...,None]
    for (x0,y0,x1,y1,w,k) in((196,70,182,112,5,-.30),(176,64,158,116,6,-.26),(204,68,192,110,4,.22),(150,60,128,124,7,-.20),(166,66,146,112,4,.20),(76,50,96,134,7,-.24),(92,46,108,126,5,.18),(52,56,60,138,6,-.18)):      # folds, wet strokes across the sleeve
        f_=np.zeros((H_,W_),np.float32); cv2.line(f_,(x0,y0),(x1,y1),1.,w,cv2.LINE_AA); f_=cv2.GaussianBlur(f_,(0,0),3.4)*(1+.22*br2); cl*=(1+k*.95*f_)[...,None]
    d=cv2.distanceTransform((ms>.5).astype(np.uint8),cv2.DIST_L2,5); ln=np.clip(1-(d+.9*br)/(2.6+1.5*u),0,1)*np.clip((xx-30)/30,0,1); cl=cl*(1-.62*ln[...,None])+np.array([52,24,20])*.62*ln[...,None]      # his brown line, thinner on the lit side
    cu=np.clip(1-np.abs(xx-(236+.05*(yy-90)))/5,0,1)*ms; cl=cl*(1-.5*cu[...,None])+np.array([84,34,28])*.5*cu[...,None]
    A_[...,:3]=cl; A_[...,3]=ms*255; o=np.zeros((H_,W_,4),np.float32); hx,hy=206,4; hh,hw=hd.shape[:2]; hh=min(hh,H_-hy); hw=min(hw,W_-hx); o[hy:hy+hh,hx:hx+hw]=hd[:hh,:hw]; o[...,3]*=np.clip((xx-227)/5,0,1); o[...,3]*=1-np.clip((yy-(112+.0*xx))/3,0,1)*(xx<246); a0=A_[...,3:]/255; a1=o[...,3:]/255*(1-a0); at=a0+a1; o=np.dstack([(A_[...,:3]*a0+o[...,:3]*a1)/np.maximum(at,1e-3),at*255]); o[...,:3]=bleed(o[...,:3],o[...,3]/255); wr(D+'armO.png',o)
    hv=hd[::-1].copy(); a0=A_[...,3:]/255; o=np.zeros((H_,W_,4),np.float32); hy2=30; hh=min(hd.shape[0],H_-hy2); o[hy2:hy2+hh,hx:hx+hw]=hv[:hh,:hw]; o[...,3]*=np.clip((xx-227)/5,0,1); o[...,3]*=1-np.clip((66-yy)/3,0,1)*(xx<246); a1=o[...,3:]/255*(1-a0); at=a0+a1; o=np.dstack([(A_[...,:3]*a0+o[...,:3]*a1)/np.maximum(at,1e-3),at*255]); o[...,:3]=bleed(o[...,:3],o[...,3]/255); wr(D+'armO_down.png',o)
    j['parts']['armO']=dict(img='armO.png',faces={'down':'armO_down.png'},pivot=[44,92],z=4.3,parent='torso',at=[322,112])
    k_=rd(D+'hook.png').astype(np.float32).copy(); kc=k_[...,:3]; warm_=(kc[...,0]>kc[...,2]*1.22)|((kc.mean(2)>150)&(kc[...,0]>kc[...,2]*1.05)); k_[...,3]=np.minimum(k_[...,3],255*np.clip(1.5-2*cv2.GaussianBlur(cv2.morphologyEx(warm_.astype(np.float32),cv2.MORPH_OPEN,np.ones((5,5))),(0,0),1.),0,1)); wr(D+'hook_b.png',k_); j['parts']['beltk']=dict(img='hook_b.png',pivot=[142,193],z=2.5,parent='torso',at=[318,352],rest=196,scale=.86)      # the billhook in his belt when he needs his hands
    j['parts']['bundle'].update(z=1.5,at=[70,22],pivot=[262,140],rest=-35); wr(D+'bundle.png',rd(C+'bundle.png')); json.dump(j,open(D+'rig.json','w'),indent=1)
    # ---- the pole in one piece: its own bark goes on under the place where his hand was
    p=rd(C+'pole.png').astype(np.float32).copy(); x=np.arange(p.shape[1]); al=p[...,3]/255; p0=(np.array([360.,190.]),np.array([465.,75.])); q0=(np.array([230.,335.]),)
    ax=(np.array([462.,72.])-np.array([200.,372.])); L_=np.hypot(*ax); ax/=L_; nr=np.array([-ax[1],ax[0]])
    clean=p.copy(); clean[...,:3]=bleed(clean[...,:3],al); hot=pg(p.shape,[(384,190),(368,160),(392,118),(425,96),(452,80),(470,92),(455,118),(420,150),(396,205),(376,205)]); keep=1-hot; out=clean.copy(); out[...,3]*=keep
    yy,xx=np.mgrid[0:p.shape[0],0:p.shape[1]].astype(np.float32); o_=np.array([372.,176.]); s_=(xx-o_[0])*ax[0]+(yy-o_[1])*ax[1]; n_=(xx-o_[0])*nr[0]+(yy-o_[1])*nr[1]; band=(s_>-14)&(s_<122)&(np.abs(n_)<16)
    sp_=np.where(s_<54,s_-60,48-s_-54+0*s_)      # bark from below, there and back
    out[...,3]*=1-((s_>-20)&(s_<104)&(np.abs(n_)<34)&(clean[...,:3].mean(2)>40)&(s_<112-np.abs(n_))).astype(np.float32); mx=(o_[0]+sp_*ax[0]+n_*nr[0]).astype(np.float32); my=(o_[1]+sp_*ax[1]+n_*nr[1]).astype(np.float32); src=clean.copy(); src[...,:3]*=src[...,3:]/255; pc=cv2.remap(src,mx,my,cv2.INTER_LINEAR); pa=pc[...,3]/255*band; pr=pc[...,:3]/np.maximum(pc[...,3:]/255,1e-3); dk=np.clip((s_-40)/80,0,1)[...,None]*.45; pr=pr*(1-dk)+np.array([44,36,32])*dk; a0=pa[...,None]; a1=out[...,3:]/255*(1-a0); at=a0+a1; o=np.dstack([(pr*a0+out[...,:3]*a1)/np.maximum(at,1e-3),at*255]); zn=(s_>-40)&(s_<125)&(np.abs(n_)<15); cl_=cv2.morphologyEx(o[...,3],cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); na=np.where(zn,np.maximum(o[...,3],cl_),o[...,3]); o[...,:3]=np.where((o[...,3:]<200)&zn[...,None],bleed(o[...,:3],o[...,3]/255),o[...,:3]); o[...,3]=na; wr(C+'pole2.png',o)
    # ---- the younger man: his own painted body, now with hips
    D=C+'blue2_rig/'; shutil.rmtree(D,ignore_errors=True); shutil.copytree(C+'blue_rig',D); lo=rd(D+'lower.png').astype(np.float32); la=lo[...,3]/255; lc=bleed(lo[...,:3],la)
    def part(n,ps,ext=0,ps2=None):
        k=feather(pg(lo.shape,ps),1.2)*la; q=np.dstack([lc,k*255])
        if ext:      # the thigh goes on under the shirt
            Q=np.zeros((q.shape[0]+ext,q.shape[1],4),np.float32); Q[ext:]=q; yy=np.arange(Q.shape[0]); y1=min(y for _,y in ps)+34; s=np.where(yy<ext+y1,2*(ext+y1)-yy,yy); R=Q[np.clip(s,0,Q.shape[0]-1)]; w=pg(Q.shape,[(x,y+ext) for x,y in ps2]); use=(yy[:,None]<ext+y1)*w; tx=lc[205:235,280:320] if n=='legB' else lc[130:190,100:150]; tl=np.tile(np.vstack([np.hstack([tx,tx[:,::-1]]),np.hstack([tx,tx[:,::-1]])[::-1]]),(8,8,1))[:Q.shape[0],:Q.shape[1]]; Q=np.where((use>0)[...,None],np.dstack([np.where((R[...,3:]>200),R[...,:3],tl),np.maximum(use*255,Q[...,3])]),Q); q=Q
        wr(D+n+'.png',q)
    part('skirt',[(84,97),(150,72),(182,-5),(400,-5),(400,120),(380,190),(330,192),(236,176),(230,212),(188,206),(186,165),(196,140),(160,118),(110,104)])
    part('legF',[(95,84),(165,96),(184,140),(160,200),(143,250),(130,290),(120,312),(-5,326),(-5,283),(45,274),(60,240),(78,160)],60,[(98,74),(172,74),(172,150),(84,150)])
    part('legB',[(222,170),(322,183),(347,240),(367,300),(410,336),(410,364),(296,364),(302,330),(292,285),(238,214)],60,[(212,100),(318,100),(330,215),(232,215)])
    j=json.load(open(D+'rig.json')); ps=j['parts']; up=ps['upper']; ps.pop('lower'); ps['skirt']=dict(img='skirt.png',pivot=[290,150],z=1); ps['upper'].update(parent='skirt'); ps['legF']=dict(img='legF.png',pivot=[132,160],z=.5,parent='skirt',at=[132,100]); ps['legB']=dict(img='legB.png',pivot=[272,230],z=0,parent='skirt',at=[272,170])
    u=rd(D+'upper.png').copy(); u[...,3]=u[...,3]*(1-pg(u.shape,[(112,316),(134,318),(122,392),(96,392)])); wr(D+'upper.png',u); sk=rd(D+'skirt.png').copy(); sk[...,3]=sk[...,3]*feather(pg(sk.shape,[(150,104),(170,84),(182,-5),(400,-5),(400,200),(238,190),(180,165),(160,140)]),1.4); wr(D+'skirt_b.png',sk); ps['skirt']['faces']={'b':'skirt_b.png'}; fz=pg(u.shape,[(85,305),(128,285),(150,300),(120,345),(90,440),(15,440),(15,360),(60,345)]); wr(D+'hands.png',np.dstack([u[...,:3],u[...,3]*feather(fz,1.)])); ps['hands']=dict(img='hands.png',pivot=ps['upper']['pivot'],z=3.6,parent='upper',at=ps['upper']['pivot']); ps['backb']=dict(img='bundle.png',pivot=[262,140],z=.2,parent='upper',at=[318,128],rest=87,scale=.95); ps['bundle']=dict(img='bundle.png',pivot=[118,112],z=3,parent='upper',at=[92,322],rest=-92,scale=.95); wr(D+'bundle.png',rd(C+'bundle.png')); j['foot']=[201,344]; json.dump(j,open(D+'rig.json','w'),indent=1)

SMALL=dict(rider=[(1306,1500),(1322,1474),(1342,1500),(1372,1505),(1382,1470),(1386,1446),(1424,1446),(1427,1475),(1442,1510),(1462,1525),(1492,1530),(1524,1580),(1518,1592),(1502,1602),(1508,1650),(1330,1656),(1340,1590),(1336,1556),(1306,1552)],
 man=[(2168,1628),(2176,1614),(2206,1614),(2212,1640),(2216,1700),(2214,1760),(2166,1762),(2170,1700),(2150,1665),(2150,1650),(2168,1655)],wife=[(2938,1640),(2944,1580),(2976,1574),(2990,1600),(2990,1640),(2988,1706),(2940,1702)],
 hill=[(1428,1236),(1434,1206),(1448,1216),(1478,1236),(1500,1300),(1498,1312),(1480,1300),(1480,1336),(1434,1336),(1434,1290)],yel=[(2978,1350),(2984,1306),(3010,1306),(3020,1350),(3018,1402),(2984,1402)])
def ground2():
    """the far people stand on their own sheets, the grass beside the older man is Bening's again where nothing covered it"""
    a=rd(W+'bg1.png')[...,:3].copy(); f=rd(W+'m_fig.png'); t=np.zeros((H0,W0),np.uint8)
    for n in('red_raw','blue_raw','bundle_raw','hook_raw'):
        i=rd(C+n+'.png')[...,3]; o=json.load(open(C+n+'.json'))['origin']; t[o[1]:o[1]+i.shape[0],o[0]:o[0]+i.shape[1]]=np.maximum(t[o[1]:o[1]+i.shape[0],o[0]:o[0]+i.shape[1]],i)
    t=dil((t>24).astype(np.uint8)*255,8); i=rd(C+'pole.png')[...,3]; j=json.load(open(C+'pole.json')); q=np.zeros_like(t); q[j['y']:j['y']+j['h'],j['x']:j['x']+j['w']]=(i>16)*255; t=np.maximum(t,dil(q,5)); back=((f>0)&(t==0)).astype(np.float32); back[:,3055:]=0; back=cv2.erode(back,np.ones((3,3))); w=np.clip(cv2.GaussianBlur(back,(0,0),2.5)*2-1+back*0,0,1)[...,None]
    a=(a*(1-w)+A*w)
    band=((t>0)&(cv2.erode(t,np.ones((37,37),np.uint8))==0)&(f>0)).astype(np.uint8)*255; y0,y1,x0,x1=1440,2300,1420,2080; keep=a.copy(); r_=lama(a[y0:y1,x0:x1].astype(np.uint8),dil(band[y0:y1,x0:x1],2),'g'); a[y0:y1,x0:x1]=r_
    yy,xx=np.mgrid[0:H0,0:W0].astype(np.float32); h_=np.exp(-((xx-1905)/62)**2-((yy-2170)/150)**2)*np.clip((xx-1600)/200,0,1); g_=cv2.GaussianBlur(a[1900:2500,1800:2300].astype(np.float32),(0,0),16); tg=np.array([104.,112.,100.]); full=np.ones((H0,W0,3),np.float32); full[1900:2500,1800:2300]=np.clip(tg/np.maximum(g_,1),.62,1.); a=a*(1-h_[...,None]+h_[...,None]*full)      # the pale veil beside him (old damage) takes the tone of the grass
    m=np.zeros((H0,W0),np.uint8)
    for n,ps in SMALL.items(): m=np.maximum(m,dil(poly(ps),7))
    b=a.copy().astype(np.uint8)
    for n,ps in SMALL.items():
        p=np.array(ps); x0,y0=p.min(0)-170; x1,y1=p.max(0)+170; o=lama(b[y0:y1,x0:x1],m[y0:y1,x0:x1],'g'); b[y0:y1,x0:x1]=np.where(m[y0:y1,x0:x1,None]>0,o,b[y0:y1,x0:x1])
    for n in('man','wife'): al=matte(a.astype(np.uint8),b,dil(poly(SMALL[n]),3),16,70); al=np.maximum(al,cv2.morphologyEx(al,cv2.MORPH_CLOSE,np.ones((9,9))))*cv2.GaussianBlur((dil(poly(SMALL[n]),2)/255.).astype(np.float32),(0,0),1.5); put(P+n+'.png',a.astype(np.float32),al.astype(np.float32))
    wr(W+'bg2.png',b); wr(P+'bg2.png',b[Y0:Y1,X0:X1]); Image.fromarray(b[1400:2640,1300:3300]).save(sys.argv[2],quality=92)
DOOR=[(3735,1641),(3822,1641),(3823,1952),(3733,1952)]
def house2():
    j=json.load(open(P+'house.json')); x0,y0,w,h=j['x'],j['y'],j['w'],j['h']; q=rd(P+'house.png').astype(np.float32).copy(); d=poly(DOOR)[y0:y0+h,x0:x0+w]/255.; d=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.); o=q.copy(); o[...,3]*=1-d; wr(P+'house_open.png',o)
    full=np.zeros((H0,W0,3),np.float32); full[y0:y0+h,x0:x0+w]=q[...,:3]; lo=poly([(3733,1785),(3823,1785),(3824,1953),(3732,1953)])/255.; put(P+'doorlow.png',full,cv2.GaussianBlur(lo.astype(np.float32),(0,0),.9))
    wm=poly([(3500+x/2,1500+y/2) for x,y in [(498,385),(520,374),(548,369),(580,376),(603,395),(610,425),(602,465),(622,515),(634,545),(634,577),(520,579),(478,556),(476,484),(490,474),(505,488),(512,470),(494,436)]])/255.; put(P+'woman.png',full*1.0,cv2.GaussianBlur(wm.astype(np.float32),(0,0),.9))
    # the room behind the door: a wall of planks in lamplight, darker towards the posts, a dark floor, the lamp somewhere to the right
    rs=np.random.RandomState(3); X,Y=3725,1632; W_,H_=106,328; yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); st=cv2.GaussianBlur(rs.normal(0,1,(H_,W_)).astype(np.float32),(0,0),sigmaX=1.6,sigmaY=20); st/=st.std(); s2=cv2.GaussianBlur(rs.normal(0,1,(H_,W_)).astype(np.float32),(0,0),sigmaX=7,sigmaY=1.5); s2/=s2.std()
    u=.40+.52*np.exp(-((xx-64)/52)**2-((yy-105)/95)**2)+.05*st; u=np.where(yy>262,.34+.24*np.exp(-((xx-58)/36)**2)+.045*s2-.0012*(yy-262),u); u-=.16*np.exp(-((yy-262)/5)**2); u-=.34*np.exp(-(xx-9)/7.)+.26*np.exp(-(98-xx)/6.)+.30*np.exp(-(yy-8)/9.)
    rp=np.array([[52,20,8],[150,64,18],[226,134,42],[250,196,92],[255,232,160]],np.float32); k=np.clip(u,0,.999)*4; i=k.astype(int); f=(k-i)[...,None]; c=rp[i]*(1-f)+rp[i+1]*f; wr(P+'room.png',np.dstack([c,np.full((H_,W_),255.)])); json.dump(dict(x=X,y=Y,w=W_,h=H_),open(P+'room.json','w'))
    l=rd(P+'lit.png').copy(); jl=json.load(open(P+'lit.json')); l[:,:3848-jl['x'],3]=0; wr(P+'lit2.png',l)
def fbm(rs,h,w,s,o=4,ax=1.):
    z=np.zeros((h,w),np.float32); a=1.
    for i in range(o): q=cv2.GaussianBlur(rs.normal(0,1,(h,w)).astype(np.float32),(0,0),sigmaX=max(.6,s*ax),sigmaY=max(.6,s)); z+=a*q/q.std(); a*=.55; s/=2.1
    return z/z.std()
def tile(rs,n,s,o=4,ax=1.):
    """the same clouds without a seam: they close on themselves"""
    z=np.zeros((n,n)); a=1.; f=np.fft.fftfreq(n)
    for i in range(o): q=np.fft.ifft2(np.fft.fft2(rs.normal(0,1,(n,n)))*np.exp(-2*(np.pi**2)*((f[:,None]*s)**2+(f[None]*s*ax)**2))).real; z+=a*q/q.std(); a*=.55; s/=2.1
    return (z/z.std()).astype(np.float32)
def snow2():
    rs=np.random.RandomState(24); sm=lambda z,s,sy=None:cv2.GaussianBlur(z.astype(np.float32),(0,0),s,sigmaY=sy or s); un=lambda z:z/z.std()
    def out(n,o,sh,st): wr(P+'s2_'+n+'.png',np.dstack([np.clip(o,0,1)*255,np.clip(sh,0,1)*255,np.clip(st,0,1)*255,np.clip(sm((o>.02)*1.,.7),0,1)*255])); print('snow',n)
    # the two trees keep their white upper edges
    for n in('ltree','oak'):
        i=rd(P+'sn_'+n+'.png').astype(np.float32)/255; q=rd(P+n+'.png')[...,3]/255.; c=cap(q,13 if n=='ltree' else 15,3,rs); c[:22]=0
        if n=='ltree': c[1100:]*=.8
        else: c[560:,900:1500]=0
        g=sm(rs.normal(0,1,q.shape),1.2,5); sp=np.clip(un(sm(rs.normal(0,1,q.shape),3.2,4.5))*.5-.62,0,1)*(sm(q,2)>.8); tr=np.zeros(q.shape,np.uint8); tr[400:2255,(1040 if n=='oak' else 560):(1400 if n=='oak' else 860)]=1; 0
        if n=='oak': yy=np.arange(q.shape[0])[:,None]; ft=np.clip((yy-2205)/110.,0,1)+.22*fbm(rs,*q.shape,16,3,1.6); c=np.where((ft>.45)&(q>.4)&(yy>2190),np.maximum(c,np.clip(.34+.26*np.clip(ft,0,1)+.13*un(sm(rs.normal(0,1,q.shape),7,1.8)),0,.9)),c)
        out(n,c,.86+.10*un(g)*.5,(c>.02)*1.)
    # the cottage: snow in the thatch, thicker along the ridge, the straw shows through in strokes
    j=json.load(open(P+'house.json')); hs=rd(P+'house.png'); q=hs[...,3]/255.; g=hs[...,:3].astype(np.float32).mean(2); Z=lambda *ps:loc(q.shape,*ps,o=(j['x'],j['y']))/255.
    big=cap(q,34,5,rs,26.,face=7); roof=Z([(3540,1500),(3800,1245),(3900,1110),(4000,1040),(4640,1040),(4640,1695),(4200,1695),(4130,1580),(4060,1500),(3800,1470)]); roof=sm(roof,1.5)*(q>.5); hp=g-sm(g,9); hp/=hp.std(); str_=un(sm(rs.normal(0,1,q.shape),1.8,16)); lowf=fbm(rs,*q.shape,46,3,1.5); ed=cv2.distanceTransform((roof>.5).astype(np.uint8),cv2.DIST_L2,5)
    r_=.68+.045*lowf+.10*hp+.045*un(sm(rs.normal(0,1,q.shape),1.3,5.))+.035*fbm(rs,*q.shape,12,3,1.3)+.17*np.exp(-ed/70.)-.12*np.exp(-ed/4.); o=np.where(roof>.5,np.clip(r_,.05,.97),0); o=np.maximum(o,big)
    hm=sam('heap_sam')[j['y']:j['y']+q.shape[0],j['x']:j['x']+q.shape[1]]; hm=np.pad(hm,((0,q.shape[0]-hm.shape[0]),(0,q.shape[1]-hm.shape[1]))); hb=(hm>.5)*1.; o=np.where(cv2.dilate(hb,np.ones((9,9)))>0,0,o); tw_=un(sm(rs.normal(0,1,q.shape),12,1.6)); ytop=np.where(hb.any(0),hb.argmax(0),q.shape[0]); dy=np.arange(q.shape[0])[:,None]-ytop[None]; o=np.maximum(o,np.maximum(cap(hm,34,3,rs,14.,face=7),hb*np.clip(.74-.0036*dy+.10*tw_+.08*hp,0,.95)*(dy>=0)))
    wl=Z([(3560,1500),(4200,1580),(4640,1690),(4640,2250),(3300,2250),(3300,1470),(3540,1470)])*(1-cv2.dilate((hb>0)*1.,np.ones((7,7)))); o=np.where((wl>.5)&(roof<.5)&(big<.05),0,o); out('house',o,.86+.012*un(str_)+.05*np.clip(hp,-2,2)+.05*lowf,(o>.02)*1.)
    # the land: drifts that grow smaller towards the hills, grass blades and twigs stay dark in them
    b=rd(P+'bg2.png')[...,:3]; sh=b.shape[:2]; G=lambda *ps:loc(sh,*ps,o=(X0,Y0))/255.; g=b.astype(np.float32).mean(2); Yy,Xx=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32); Yy+=Y0; Xx+=X0
    land=G([(290,900),(700,850),(1000,960),(1330,1010),(1560,960),(1700,1040),(2000,980),(2600,990),(3000,990),(3200,1060),(3600,1230),(4552,1300),(4552,2640),(290,2640)]); water=G([(290,1090),(700,1080),(960,1060),(1330,1090),(1200,1200),(900,1300),(620,1360),(420,1480),(290,1560)]); land=np.where(water>.5,0,land)
    s=np.interp(Yy,[950,1200,1500,1800,2100,2400,2640],[.10,.16,.27,.45,.72,1.,1.18]).astype(np.float32); dep=np.interp(Yy,np.linspace(950,2640,40),np.cumsum(np.r_[0,42./np.interp(np.linspace(950,2640,40)[1:],[950,1200,1500,1800,2100,2400,2640],[.10,.16,.27,.45,.72,1.,1.18])])).astype(np.float32)
    N1=tile(rs,2048,62,4,2.4); N2=tile(rs,2048,7,3,3.4); sp=lambda N,k:cv2.remap(N,((Xx-2400)/s*k+4096)%2048,(dep*1.7*k)%2048,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); n1=sp(N1,1.); n2=sp(N2,1.)
    hp=g-sm(g,11); hp=np.clip(hp/hp[land>.5].std(),-3,2.); clos=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)).astype(np.float32); tw=np.clip((clos-g-22)/34,0,1)
    o=np.clip(.63+.115*n1+.055*n2+.055*hp-.42*tw,.04,.97)*(land>.5); land_s=sm(land,14); lw=sm(g,40); lw=(lw-lw[land>.5].mean())/lw[land>.5].std(); shd=.80+.045*n1+.05*n2+.05*np.clip(hp,-2,2)+.035*np.clip(lw,-2,2); st=np.interp(Yy,[950,1250,1500,1900,2200],[.50,.62,.78,.93,1.]).astype(np.float32)
    # bushes and woods of the distance: only a breath of white on them
    ds=sm(np.clip(np.abs(hp),0,2),16); bush=np.clip((ds-ds[land>.5].mean()*1.35)/ds[land>.5].std()/1.2,0,1)*(Yy<1790); o*=1-.30*bush
    K=lambda ps:[(x+1300,y+1400) for x,y in ps]; wall=G(K([(690,245),(800,205),(832,150),(900,125),(1000,170),(1062,235),(1245,205),(1240,338),(1060,358),(700,352)]),K([(1252,160),(1290,140),(1345,205),(1345,255),(1262,240)])); o=np.where(sm(wall,1.5)>.5,0,o)
    rf=G(K([(878,28),(900,18),(1105,33),(1258,232),(1062,238),(1000,172),(905,122),(835,150),(800,212),(655,248),(768,128)]),K([(1185,62),(1305,70),(1434,207),(1342,207),(1290,143),(1250,162)])); ed=cv2.distanceTransform((rf>.5).astype(np.uint8),cv2.DIST_L2,5); ro=np.clip(.74+.06*un(sm(rs.normal(0,1,sh),1.4,9))+.05*hp+.10*np.exp(-ed/14.)-.25*np.exp(-ed/2.5),.05,.97); o=np.where(rf>.5,ro,o); shd=np.where(rf>.5,.90+.05*hp,shd); st=np.where(rf>.5,.94,st*np.clip(land_s*2-1,0,1)**.7)
    far=G([(3200,470),(4400,470),(4400,1100),(3900,1100),(3600,1480),(3200,1480)]); o=np.maximum(o,cap(tw,4,2,rs)*.8*(far>.5))      # the thin trees behind the cottage
    fen=sm(G([(1880,2360),(3150,2360),(3150,2640),(1880,2640)],[(300,2000),(1500,2000),(1500,2640),(300,2640)],[(3400,2000),(4552,2000),(4552,2640),(3400,2640)]),45)+.18*fbm(rs,*sh,22,1); o=np.maximum(o,cap((clos-g>34)*1.,7,1,rs)*.9*(fen>.5))      # white on the upper side of rails and twigs
    for cx,cy,rx,ry in((520,1735,92,46),(600,2110,108,54),(1035,2520,100,50),(2247,1905,78,54),(2480,1920,76,50),(3450,2010,62,32)):      # a soft cap on every stump: round, lit from above, blue below; the rim of the wood stays
        y0_,y1_,x0_,x1_=[int(v_) for v_ in (cy-Y0-2*ry,cy-Y0+2.2*ry,max(0,cx-X0-2*rx),cx-X0+2*rx)]; W1=(slice(y0_,y1_),slice(x0_,x1_)); X_,Y_=Xx[W1],Yy[W1]; nn=fbm(rs,*X_.shape,rx*.22,3,1.5); bl=fbm(rs,*X_.shape,rx*.05,2,3.); r=np.hypot((X_-cx)/rx,(Y_-(cy-ry*.12))/(ry*.94))+.055*nn; v=np.clip((Y_-(cy-ry))/(2*ry),0,1); q_=np.clip(.80-.24*v+.085*nn+.05*bl+.05*hp[W1],.3,.96); side=(np.hypot((X_-cx)/(rx*1.10),(Y_-(cy+ry*.10))/(ry*1.18))<1)&(Y_>cy-ry*.2); o[W1]=np.where(r<.93,q_,np.where(side,o[W1]*.42,o[W1])); shd[W1]=np.where(r<.93,1.0-.34*v**1.7+.05*bl-.20*np.clip((r-.72)/.22,0,1)*(v>.45),shd[W1]); st[W1]=np.where(r<.93,1.,st[W1])
    out('bg',o,shd,st*(land>.5)+(far>.5)*(o>.02)*1.*(land<.5))
def trim2():
    """a scrap of the pale sky hung on the end of the billhook's handle and showed when the arm came down"""
    from PIL import Image; import cv2
    p='assets/cut/s24/red2_rig/hook.png'; a=np.array(Image.open(p).convert('RGBA')); m=np.zeros(a.shape[:2],np.float32); cv2.fillPoly(m,[np.array([(189,205),(183,219),(174,222),(166,222),(170,259),(239,259),(239,205)],np.int32)],1.); a[...,3]=(a[...,3]*(1-cv2.GaussianBlur(m,(0,0),.8))).astype(np.uint8); Image.fromarray(a).save(p)
if __name__=='__main__':
    globals()[sys.argv[1]+'2']()
    if sys.argv[1]=='men': trim2()
