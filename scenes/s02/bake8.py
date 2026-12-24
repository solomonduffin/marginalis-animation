"""the two builders: vellum rims, a loose cap with a bald head under it, a loose shovel; writes rig4.json.  python bake8.py <scratch>"""
from bakelib import *; from bake_rim import addrim,noise; import json
K='assets/cut/s02/'
def strokes(shape,seed,s=2): return noise(shape[0],shape[1],s,seed)
if __name__=='__main__':
    a=src(K+'b_red0.png'); h,w=a.shape[:2]
    # cap in this cut's pixels: everything purple or blue-grey on the head
    capP=[(176,2),(300,2),(334,60),(330,120),(300,128),(303,104),(268,86),(222,86),(206,100),(196,130),(172,124),(140,100),(160,40)]; cp=poly((h,w),capP,0); g=cv2.GaussianBlur(a[...,:3],(0,0),1.6); skin=np.clip((g[...,0]-g[...,2]-4)/14,0,1); Y0=np.mgrid[0:h,0:w][0]; cm=cp*(a[...,3]/255)*np.where(Y0<74,1,1-skin); cm=specks(cm,200); cm=np.clip(cv2.GaussianBlur(cv2.morphologyEx(cm,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),(0,0),1)*1.6-.3,0,1)*cp
    ys,xs=np.where(cm>.5); cx0,cx1,cy0,cy1=xs.min()-2,xs.max()+3,max(0,ys.min()-2),ys.max()+3; cap=np.dstack([a[...,:3],cm*255])[cy0:cy1,cx0:cx1]; cap,cpad=addrim(cap,5,3); save(K+'b_cap.png',cap); print('cap at',cx0,cy0,cx1,cy1,'pad',cpad)
    # bald head: his own forehead colour, rounded, a fringe of grey hair over the ear
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); fore=a[96:118,236:290,:3].reshape(-1,3); base=np.percentile(fore,62,axis=0); cx,cy,rx,ry=251,92,59,62; ang=-.12; U=((X-cx)*np.cos(ang)+(Y-cy)*np.sin(ang))/rx; V=(-(X-cx)*np.sin(ang)+(Y-cy)*np.cos(ang))/ry; d=U*U+V*V; dome=np.clip((1-np.sqrt(d))*rx/1.6+.5,0,1)*(Y<118)
    light=1.10-.30*np.clip(np.hypot(U+.0,V+.45)-.25,0,1)-.10*(U<-.5); sk=base[None,None]*light[...,None]+strokes((h,w),5,2)[...,None]*4+strokes((h,w),6,7)[...,None]*4; hi=np.exp(-(((X-262)/17)**2+((Y-50)/9)**2)); sk+=34*hi[...,None]; ink=np.clip(1-np.abs(np.sqrt(d)-.975)*rx/1.7,0,1)*(Y<112); sk=sk*(1-.62*ink[...,None])+np.array([70,44,34])*.62*ink[...,None]
    b=a.copy(); rem=(cm>.02)|((cp>.5)&(Y<104)&(g[...,2]>g[...,0]-6)); m=a[...,3]/255; m=np.where(rem,0,m); use=dome*np.where((m>.5)&(Y>92),0,1); al=np.maximum(m,use); b[...,:3]=sk*use[...,None]+a[...,:3]*(1-use[...,None]); b[...,3]=al*255
    hair=poly((h,w),[(196,72),(206,66),(214,84),(212,104),(204,124),(192,132),(183,120),(186,92)],1.2); st=.5+.5*np.sin((X*.9+Y*.35)+3*strokes((h,w),8,5)); hc=np.array([124,120,118])[None,None]*(.88+.22*cv2.GaussianBlur(st,(0,0),1.2)[...,None]); b[...,:3]=b[...,:3]*(1-hair[...,None])+hc*hair[...,None]; b[...,3]=np.maximum(b[...,3],hair*255)
    for (x0,y0,x1,y1,x2,y2) in ((248,32,240,14,256,6),(256,31,262,12,276,10),(252,31,252,16,246,2)):       # three hairs
        for t in np.linspace(0,1,40): px=(1-t)**2*x0+2*t*(1-t)*x1+t*t*x2; py=(1-t)**2*y0+2*t*(1-t)*y1+t*t*y2; cv2.circle(b,(int(px*1),int(py)),1,(92,86,88,255),-1,cv2.LINE_AA)
    keep=(dome>.4)|(hair>.3)|(Y>132)|((Y<40)&(X>236)&(X<282))|((X>205)&(Y>96)); b[...,3]*=keep; b[...,3]=specks(b[...,3]/255,60)*255; b[...,:3]=np.clip(b[...,:3],0,255)
    b=grade(b,(1.05,1.04,1.0),1.06,1.06,4); o,p=addrim(b,6,4); save(K+'builder1.png',o)
    q=lambda L:[[x+p,y+p] for x,y in L]; pt=lambda x,y:[x+p,y+p]; rig=[]
    rig.append(dict(src=K+'builder1.png',out='assets/cut/cast/builder1_rig',foot=pt(196,772),parts=dict(
      torso=dict(rest=True,pivot=pt(170,520),z=2,fill=['head','shovel']),
      head=dict(poly=q([(150,-20),(350,-20),(350,125),(312,150),(296,172),(262,184),(226,176),(196,156),(176,132),(160,110)]),pivot=pt(240,166),parent='torso',z=5,cap=20),
      shovel=dict(poly=q([(212,418),(224,406),(270,448),(262,470),(300,500),(312,486),(336,520),(400,640),(480,740),(480,830),(380,830),(340,740),(372,700),(330,590),(296,520),(250,470)]),pivot=pt(300,486),parent='torso',z=6),
      legL=dict(poly=q([(24,520),(100,532),(166,542),(172,620),(176,790),(10,790),(20,600)]),pivot=pt(88,534),parent='torso',z=0,cap=30),
      legR=dict(poly=q([(166,542),(196,536),(262,498),(310,506),(322,600),(308,690),(344,740),(338,800),(176,800),(172,620)]),pivot=pt(252,520),parent='torso',z=1,cap=30)),
      extra=dict(cap=dict(img=K+'b_cap.png',pivot=[cpad+(cx1-cx0)//2,cpad+(cy1-cy0)-20],parent='head',at=pt(cx0+(cx1-cx0)//2,cy1-20),z=9))))
    c=grade(src(K+'b_blue0.png'),(1.05,1.04,1.0),1.05,1.06,4); c,p=addrim(c,6,5); save(K+'builder2.png',c); g=cv2.GaussianBlur(c[...,:3],(0,0),1.2); hp=poly(c.shape,[(x+p,y+p) for x,y in [(338,96),(350,64),(394,60),(432,140),(424,190),(380,192),(366,150),(352,118)]],.6)*np.clip((g[...,0]-g[...,2]+14)/16,0,1)*c[...,3]/255; save(K+'b_hands.png',c,specks(hp,60))
    rig.append(dict(src=K+'builder2.png',out='assets/cut/cast/builder2_rig',foot=pt(200,712),parts=dict(
      torso=dict(rest=True,pivot=pt(170,440),z=2,fill=['head']),
      head=dict(poly=q([(110,102),(120,40),(200,-20),(300,-20),(350,40),(350,72),(322,84),(314,112),(298,132),(268,142),(236,136),(212,112),(170,106),(140,102)]),pivot=pt(232,126),parent='torso',z=6,cap=16),
      legL=dict(poly=q([(84,484),(170,478),(172,520),(168,560),(186,630),(192,700),(40,700),(40,600),(84,560)]),pivot=pt(146,494),parent='torso',z=0,cap=30),
      legR=dict(poly=q([(160,478),(258,470),(276,560),(284,650),(360,680),(350,745),(188,745),(192,690),(186,630),(168,560),(172,520)]),pivot=pt(208,494),parent='torso',z=1,cap=36)),
      extra=dict(hands=dict(img=K+'b_hands.png',pivot=pt(384,140),parent='torso',at=pt(384,140),z=5),beam=dict(img=K+'beam.png',pivot=[400,37],parent='torso',at=pt(384,118),z=4))))
    json.dump(rig,open('scenes/s02/rig4.json','w'),indent=0,default=lambda v:v.item())
    a=grade(src(K+'pig0.png'),(1.05,1.0,.97),.92,1.12,8); a,_=addrim(a,4,6); save(K+'pig.png',a)
    look(sys.argv[1]+'/k8.jpg',K+'builder1.png',K+'b_cap.png',K+'builder2.png',K+'pig.png',H=900)
