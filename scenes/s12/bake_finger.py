"""The hand with one finger put out: the fist he has in the whole scene (fool/motley/handL_v4.png), its forefinger stretched out to the left, same skin, same pen. -> assets/cut/s12/foolhug/hand_finger.png"""
import cv2,numpy as np
a=cv2.imread('assets/cut/fool/motley/handL_v4.png',-1).astype(np.float32); h,w=a.shape[:2]; PAD=500; SS=2
o=np.zeros((h,w+PAD,4),np.float32); o[:,PAD:]=a
# the shape of the finger: thick at the hand, a little thinner to the tip, a slight bend at the joints
xs=np.linspace(170,PAD+430,60); u=(xs-170)/(PAD+360); yc=372+10*np.sin(u*3.1)-6*u; r=66+16*u-5*np.sin(u*9.4)
up=np.stack([xs,yc-r],1); dn=np.stack([xs,yc+r],1)[::-1]; an=np.linspace(np.pi/2,3*np.pi/2,24)[1:-1]; tip=np.stack([xs[0]+np.cos(an)*r[0]*.95,yc[0]+np.sin(an)*r[0]],1)
P=np.concatenate([up,dn,tip]); q=np.round(P*16).astype(np.int32); m=np.zeros((h,w+PAD),np.uint8); cv2.fillPoly(m,[q],255,cv2.LINE_AA,4)
s=a[492:562,440:585,:3]; s=np.concatenate([s,s[:,::-1]],1); s=np.concatenate([s,s[::-1]],0); tx=np.tile(s,(16,8,1))[:h,:w+PAD]; tx=tx-cv2.GaussianBlur(tx,(0,0),40)+a[492:562,440:585,:3].mean((0,1))     # clean skin of the same fist
X,Y=np.meshgrid(np.arange(w+PAD),np.arange(h)); yy=np.interp(X[0],xs,yc); rr=np.interp(X[0],xs,r); v=np.abs(Y-yy[None])/rr[None]; tx*=(1.03-.20*np.clip(v,0,1)**3*(Y>yy[None])-.08*np.clip(v,0,1)**3)[...,None]
pink=np.exp(-(((X-250)/70.)**2+((Y-372)/60.)**2))[...,None]; tx=tx*(1-pink*np.array([.16,.13,.0])*1.)
edge=np.clip((X-(PAD+300))/110.,0,1); k=(m/255.*(1-edge))[...,None]; al=np.maximum(o[...,3:],m[...,None]*(1-edge[...,None])); o[...,:3]=o[...,:3]*(1-k)+tx*k; o[...,3:]=al
ink=np.array([44,62,92],np.float32)                       # the brown of its pen (BGR)
def line(p,wd,a_=.9):
    l=np.zeros((h,w+PAD),np.uint8); cv2.polylines(l,[np.round(np.asarray(p)*16).astype(np.int32)],False,255,wd,cv2.LINE_AA,4); l=(cv2.GaussianBlur(l,(0,0),1.6)/255.*a_)[...,None]; o[...,:3]=o[...,:3]*(1-l)+ink*l
o3=o[...,3].copy(); line(np.concatenate([dn[8:],tip,up[:46]]),15); line([(222,346),(198,350),(186,372),(196,394),(224,398)],8); line([(400,336),(390,362),(396,384)],8,.8); line([(422,340),(413,362),(418,380)],7,.6); line([(PAD+90,330),(PAD+80,362),(PAD+88,392)],8,.7); o[...,3]=o3
bd=cv2.dilate(o3,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); rim=np.clip(bd-o3,0,255)[...,None]/255.; o[...,:3]=np.where(o3[...,None]>20,o[...,:3],np.array([150,190,208],np.float32)); o[...,3]=np.maximum(o3,bd)
cv2.imwrite('assets/cut/s12/foolhug/hand_finger.png',np.clip(o,0,255).astype(np.uint8)); print(o.shape)
