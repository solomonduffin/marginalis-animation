"""s32: every face of the many-headed one can shut its eyes: assets/cut/s32/form/half_NAME.png and shut_NAME.png, same size as the heads of assets/cut/s12/form. Painted lid in the colour of the skin over the eye, one dark lash line."""
import cv2,numpy as np,json,sys
D='assets/cut/s12/form/'; O='assets/cut/s32/form/'; P=json.load(open(D+'form.json'))['parts']; U=3
# the middle of each eye on the sheet of all heads (1.75 px = .5 of the scan, origin (2100,800))
E={'h0L':[(697,150),(600,152),(510,152),(412,155),(310,157),(212,155),(128,158)],'h0R':[(1135,160),(1222,157),(1312,153),(1425,152),(1525,146),(1640,152),(1758,142)],
 'h1L':[(698,451),(590,460),(490,461),(395,460),(292,458),(160,452)],'h1R':[(1160,452),(1260,452),(1370,452),(1478,446),(1578,435),(1740,441)],
 'h2L':[(712,757),(620,746),(543,743),(448,738),(357,743),(262,742),(165,745)],'h2R':[(1150,752),(1243,748),(1335,733),(1452,754),(1535,740),(1640,744),(1757,735)],
 'h3L':[(690,1022),(603,1020),(495,1014),(388,1014),(300,1007),(165,1011)],'h3R':[(1175,1030),(1275,1032),(1383,1020),(1490,1014),(1605,1011),(1757,1007)]}
Q={f'{a}{i}':[(e[0]/1.75-(P[f'{a}{i}']['box'][0]-2100)*.5,e[1]/1.75-(P[f'{a}{i}']['box'][1]-800)*.5)] for a,v in E.items() for i,e in enumerate(v)}
Q.update(h0C=[(222/3.196,268/3.196),(445/3.196,262/3.196)],h1C=[(187/2.834,226/2.834),(432/2.834,216/2.834)],h2C=[(266/3.084,244/3.084),(490/3.084,238/3.084)],h3C=[(216/2.564,226/2.564),(432/2.564,221/2.564)])
C={k:np.full((720,1100,3),90,np.float32) for k in('half','shut')}
for n in sorted(Q,key=lambda n:-abs((P[n]['box'][0]+P[n]['box'][2])/2-3155)):
    i=cv2.imread(D+n+'.png',-1).astype(np.float32); h,w=i.shape[:2]; big=cv2.resize(i,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC); mid=n.endswith('C'); r,ht=(24.,10.5) if mid else (22.,9.)
    for st in('half','shut'):
        o=big.copy()
        for x,y in Q[n]:
            q=i[max(0,int(y-ht-5)):int(y-ht-1),max(0,int(x-8)):int(x+9),:3].reshape(-1,3); sk=np.median(q,0); X,Y=x*U,y*U; u=np.linspace(-1,1,40); R_=r*U; hh=ht*U; low=lambda k:np.stack([X+R_*u,Y+hh*k*(1-u*u)],1); up=low(-1.08); dn=low(.92 if st=='shut' else .10)
            m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[np.concatenate([up,dn[::-1]]).round().astype(np.int32)],255,cv2.LINE_AA); a=(cv2.GaussianBlur(m,(0,0),1.3)/255.)[...,None]*(big[...,3:]>40); yy=np.mgrid[0:o.shape[0],0:o.shape[1]][0]; t=np.clip((yy-(Y-hh))/(2*hh),0,1)[...,None]; g=np.random.default_rng(int(X)).normal(0,3,o.shape[:2])[...,None]
            o[...,:3]=o[...,:3]*(1-a)+(sk*(1.07-.20*t)+cv2.GaussianBlur(g,(0,0),1.5)[...,None]*1.5)*a; l=np.zeros(o.shape[:2],np.uint8); cv2.polylines(l,[dn.round().astype(np.int32)],False,255,int(1.9*U),cv2.LINE_AA); l=(l/255.)[...,None]*(big[...,3:]>40); o[...,:3]=o[...,:3]*(1-l)+np.array((26,22,26.))*l
        o[...,:3]*=o[...,3:]/255; o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); o=np.clip(o,0,255); cv2.imwrite(O+f'{st}_{n}.png',o.astype(np.uint8)); b=P[n]['box']; x,y=int((b[0]-2100)*.5),int((b[1]-800)*.5); a=o[...,3:]/255; C[st][y:y+h,x:x+w]=C[st][y:y+h,x:x+w]*(1-a)+o[...,:3]*a
if len(sys.argv)>1: cv2.imwrite(sys.argv[1]+'/lids.png',np.vstack([cv2.resize(C[k],None,fx=1.5,fy=1.5) for k in('half','shut')]).astype(np.uint8))
