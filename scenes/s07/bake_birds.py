"""two birds of Codex Manesse 30r in three parts each: far wing, body, near wing. All parts keep the size of the whole crop, so one hinge point is enough."""
from lib import *
SRC='people/manesse_poet_among_birds_flowers.jpg'
B=dict(black=((1070,1980,1325,2330),400/255.,
        dict(wingA=[(20,10),(212,40),(212,110),(172,172),(150,178),(60,135),(15,60)],body=[(150,150),(175,140),(225,150),(232,75),(262,70),(292,110),(290,150),(262,215),(222,235),(236,360),(330,505),(262,530),(236,500),(180,290),(104,262),(100,150)],wingB=[(212,222),(290,160),(312,165),(368,368),(300,366),(240,335),(210,260)]),[(196,178,96,70)]),
       green=((745,820,1060,1095),400/315.,
        dict(wingA=[(425,30-0),(470,30),(560,30),(562,95),(575,128),(520,130),(430,110)],body=[(572,30),(632,34),(636,120),(660,200),(728,322),(680,310),(612,222),(520,190),(522,110),(566,120),(600,90)],wingB=[(624,120),(655,60),(700,70),(760,226),(700,215),(620,186)]),[]))
def main():
    for n,(b,s,parts,solid) in B.items():
        im=crop(SRC,*b); im=im[...,:3]; H,W=im.shape[:2]; l=im@np.array([.3,.59,.11],np.float32); sat=im.max(-1)-im.min(-1); a=np.maximum(ss(.60,.42,l),ss(.25,.38,sat)); off=400 if n=='green' else 0
        for x,y,w,h in solid: q=np.zeros((H,W),np.float32); cv2.ellipse(q,(int((x+w/2)/s),int((y+h/2)/s)),(int(w/2/s),int(h/2/s)),-35,0,360,1.,-1,cv2.LINE_AA); a=np.maximum(a,q)
        for k,p in parts.items():
            m=polym(H,W,[((x-off)/s,y/s) for x,y in p],.6); A=a*m; nn,lb,st,_=cv2.connectedComponentsWithStats((A>.3).astype(np.uint8)); keep=np.isin(lb,[i for i in range(1,nn) if st[i,4]>60]); A=A*blur(keep.astype(np.float32),1.); c=np.minimum(im,im*(1-.0)); wr(f'{C}bird_{n}_{k}.png',cv2.resize(c,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC),cv2.resize(A,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC))
main()
