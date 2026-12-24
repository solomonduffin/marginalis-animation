"""Loose hats: the hat of Order and a few hats to throw. python scenes/t_villagers/hats.py"""
from build import *
from masks import *
def cut(f,poly,out,rim=5,seed=1,flip=False,add=None):
    A=np.asarray(Image.open(W+f+'.jpg' if '/' not in f else f).convert('RGB')); p=P(poly); o=np.floor(p.min(0)-30).astype(int); o=np.maximum(o,0); e=np.ceil(p.max(0)+30).astype(int); rgb=grade(A[o[1]:e[1],o[0]:e[0]]); m=cv2.GaussianBlur(pm(rgb.shape[:2],poly,o),(0,0),.9); d=cv2.GaussianBlur(cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5),(0,0),1.5); al=np.maximum(np.clip(rim*(1+.16*noise(m.shape,20,seed))-d+.5,0,1),m); mm=np.clip(m,0,1)[...,None]; rgb=rgb*mm+(PAPER+(noise(m.shape,1.2,5)*5)[...,None])*(1-mm); ys,xs=np.where(al>.02); a=np.dstack([np.clip(rgb,0,255),al*255]).astype(np.uint8)[max(0,ys.min()-3):ys.max()+4,max(0,xs.min()-3):xs.max()+4]; a=a[:,::-1] if flip else a; os.makedirs(os.path.dirname(out),exist_ok=True); Image.fromarray(a).save(out); print(out,a.shape)
C='assets/cut/cast/'
if __name__=='__main__':
    cut('golden_calf',"403,280 410,258 432,249 455,254 468,275 463,299 453,317 500,331 532,345 562,372 586,404 594,427 577,439 550,433 530,423 490,415 440,419 400,426 370,433 340,441 300,443 275,436 261,425 280,407 310,384 345,359 375,344 410,322 425,317 409,301",C+'hat_of_order.png',rim=4)
    cut('golden_image',SPEC['yellow']['parts']['hat']['poly'],C+'hat_mauve.png',rim=6)
    cut('babel',"1955,2420 1975,2395 2060,2350 2110,2335 2150,2290 2210,2268 2280,2283 2320,2308 2345,2320 2330,2345 2387,2390 2340,2408 2280,2388 2230,2378 2190,2388 2140,2428 2040,2438 1970,2435",C+'hat_straw.png',rim=6)
    cut('slavery',SPEC['overseer']['parts']['hat']['poly'],C+'hat_grey.png',rim=6)
