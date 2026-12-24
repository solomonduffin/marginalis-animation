"""gives the two white faces beside the lowest centre face their cheeks back (small holes left by cut_form.py). Run after cut_form.py."""
import cv2,json,numpy as np
O='assets/cut/s12/form/'; J=json.load(open(O+'form.json')); K=J.get('K',.5); im=cv2.imread('research/raw/asia/vishvarupa_mia.jpg')
for n,(x0,y0,x1,y1) in dict(h3L0=(2880,2050,3000,2163),h3R0=(3330,2050,3440,2163)).items():
    b=J['parts'][n]['box']; q=cv2.imread(O+n+'.png',-1); B=[min(b[0],x0),min(b[1],y0),max(b[2],x1),max(b[3],y1)]; B=[B[0]//2*2,B[1]//2*2,(B[2]+1)//2*2,(B[3]+1)//2*2]
    s=cv2.resize(im[B[1]:B[3],B[0]:B[2]],None,fx=K,fy=K,interpolation=cv2.INTER_AREA); a=np.zeros(s.shape[:2],np.uint8); ox,oy=int((b[0]-B[0])*K),int((b[1]-B[1])*K); h,w=min(q.shape[0],a.shape[0]-oy),min(q.shape[1],a.shape[1]-ox); o=s.copy(); m=q[:h,:w,3]>0; o[oy:oy+h,ox:ox+w][m]=q[:h,:w,:3][m]; a[oy:oy+h,ox:ox+w]=q[:h,:w,3]
    r=np.zeros_like(a); r[int((y0-B[1])*K):int((y1-B[1])*K),int((x0-B[0])*K):int((x1-B[0])*K)]=255; a=np.maximum(a,cv2.GaussianBlur(r,(0,0),.7)); cv2.imwrite(O+n+'.png',np.dstack([o,a])); J['parts'][n]['box']=B; cv2.imwrite(f'C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s12/{n}.png',cv2.resize(o,None,fx=2,fy=2))
json.dump(J,open(O+'form.json','w'),indent=0); print(J.get('K'),B)
