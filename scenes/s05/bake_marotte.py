"""The Marotte for its one big shot (11.125-12.5): the shared rig marotte_short with the broad, straight-cut paper edge trimmed to a thin one that follows the drawing.
Everything else (faces, stick, coil, thread, joints) is the shared one, by relative path. python scenes/s05/bake_marotte.py [checksheet.png]"""
import cv2,json,os,sys; import numpy as np
D='assets/cut/fool/marotte_short/'; O='assets/cut/s05/marotte_big/'; os.makedirs(O,exist_ok=True); r=json.load(open(D+'rig.json',encoding='utf-8')); REL='../../fool/marotte_short/'
def el(k): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1))
new={}
for n,rim,sc in(('head',9,3),('crest',4,1),('earL',4,1),('earR',4,1)):
    a=cv2.imread(D+n+'.png',-1); h,w=a.shape[:2]; P=12*sc; a=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_CONSTANT,value=(0,0,0,0)); A=a[...,3]; hs=cv2.cvtColor(cv2.GaussianBlur(a[...,:3],(0,0),.9*sc),cv2.COLOR_BGR2HSV).astype(int)
    pale=((hs[...,1]<100)&(hs[...,2]>172))|(A<128); lab,L=cv2.connectedComponents(pale.astype(np.uint8),connectivity=4); bg=L==L[0,0]        # the bare vellum that touches the outside
    fig=cv2.morphologyEx((~bg).astype(np.uint8),cv2.MORPH_OPEN,el(1*sc)); k,L,st,_=cv2.connectedComponentsWithStats(fig); fig=(L==1+np.argmax(st[1:,4])).astype(np.uint8); fig=cv2.morphologyEx(fig,cv2.MORPH_CLOSE,el(3*sc))
    m=cv2.dilate(fig,el(rim)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.6*sc); m=np.clip((m-.5)*3.2*sc**.5+.5,0,1); B=a.copy(); B[...,3]=np.minimum(A,(m*255)).astype(np.uint8); B=B[P:-P,P:-P]; cv2.imwrite(O+n+'.png',B); new[n]=B
for k,v in r['parts'].items():
    v['img']=v['img'] if k in new else REL+v['img']
    if 'faces' in v: v['faces']={a:REL+b for a,b in v['faces'].items()}
json.dump(r,open(O+'rig.json','w',encoding='utf-8'),indent=1)
if len(sys.argv)>1:
    row=[]
    for n,a in new.items(): k=min(560/a.shape[0],700/a.shape[1]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(float); q=a[...,3:]/255; im=a[...,:3]*q+np.array([120,60,20])*(1-q); c=np.full((560,im.shape[1]+8,3),20.); c[:im.shape[0],:im.shape[1]]=im; row.append(c)
    cv2.imwrite(sys.argv[1],np.hstack(row).astype(np.uint8))
