"""Step 1: the yard without its people. Canvas = the scan from (1160,3720), 3160 x 1880 px. Figures come from tools/cut.py (assets/cut/s23/raw)."""
import cv2,numpy as np,json,os,sys
cv2.setNumThreads(4); sys.path.insert(0,'tools'); from cut import call
W='assets/plates/s23/work/'; RAW='assets/cut/s23/raw/'
c=cv2.imread(W+'canvas.png'); H,Wd=c.shape[:2]
def alpha(n):
    a=cv2.imread(RAW+n+'.png',-1); o=json.load(open(RAW+n+'.json'))['origin']; m=np.zeros((H,Wd),np.float32); m[o[1]:o[1]+a.shape[0],o[0]:o[0]+a.shape[1]]=a[...,3]/255.; return m
def fill(img,mask,grow=9,name='x'):
    m=(mask>.3).astype(np.uint8); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,)*2)); cv2.imwrite(W+'t.png',img); cv2.imwrite(W+'t_m.png',m*255)
    r=call('patch',dict(src=W+'t.png',mask=W+'t_m.png',out=W+'t_o.png'));
    if 'error' in r: print(name,r)
    return cv2.imread(W+'t_o.png')
def poly(p): z=np.zeros((H,Wd),np.uint8); cv2.fillPoly(z,[np.array(p,np.int32)],255); return z/255.
if __name__=='__main__':
    red=np.maximum(alpha('red'),alpha('rflail')); blue=np.maximum(alpha('blue'),alpha('bflail'))
    g=c
    for n in('pigA','pigB'): g=fill(g,alpha(n),7,n)
    g=fill(g,blue,10,'blue'); g=fill(g,red,10,'red')
    for n in('pigC','pigD'): g=fill(g,alpha(n),8,n)
    g=fill(g,np.maximum(alpha('womR'),alpha('basket')),10,'womR')
    g=fill(g,np.maximum(alpha('womL'),poly([(405,965),(455,965),(470,1100),(478,1190),(455,1190),(400,1080)])),9,'womL')
    cv2.imwrite(W+'empty1.png',g); cv2.imwrite('out/tmp_s23/empty1.jpg',cv2.resize(g,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
