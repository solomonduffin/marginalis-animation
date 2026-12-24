"""Round 2 of repairs (24 Dec): from art already in this scene. Run after bake_r1.py.
portal.png, portar.png   the king's portrait when it has seen the poppy: the friendly grin of portgl/portgr goes, brows down, mouth down, the gold eyes stay
pt_fear.png              the painter caught: eye wide open towards the portrait, brow up at the inner end (her red smile is still painted on)"""
import sys; sys.path[:0]=['scenes/s06','.']
import numpy as np,cv2; from PIL import Image
from bake_paint import stroke,noise,rgba,O
sv=lambda a,n:Image.fromarray(np.clip(a,0,255).round().astype(np.uint8)).save(O+n+'.png')
def wipe(G,shapes,r=6,grain=4,seed=5):
    u=np.zeros(G.shape[:2],np.uint8)
    for (c,ax,an) in shapes: cv2.ellipse(u,c,ax,an,0,360,255,-1)
    sk=cv2.inpaint(np.clip(G[...,:3],0,255).astype(np.uint8),u,r,cv2.INPAINT_TELEA).astype(np.float32); s=cv2.GaussianBlur((u>0).astype(np.float32),(0,0),1.5)[...,None]; G[...,:3]=G[...,:3]*(1-s)+(sk+grain*noise(u.shape,.9,seed)[...,None])*s
def king():
    ink=(46,24,20)
    for a,b in(('portgl','portal'),('portgr','portar')):
        G=rgba(O+a+'.png'); wipe(G,[((193,216),(19,7),-8),((250,214),(22,8),6),((220,312),(33,17),4)])
        stroke(G,[(174,207),(188,215),(206,231)],4.2,ink,seed=3,alpha=.97,dry=.1,hairs=5,taper=(.25,.12)); stroke(G,[(275,203),(255,213),(230,232)],4.6,ink,seed=4,alpha=.97,dry=.1,hairs=5,taper=(.25,.12))
        for x0,y0,x1,y1 in((213,212,216,228),(221,211,219,227)): stroke(G,[(x0,y0),(x1,y1)],1.3,(96,48,36),seed=8+x0,alpha=.85,dry=.2,hairs=2)
        stroke(G,[(192,325),(203,312),(221,306),(240,311),(250,324)],3.6,ink,seed=6,alpha=.97,dry=.1,hairs=5,taper=(.2,.2)); stroke(G,[(211,330),(222,326),(234,330)],1.7,(120,58,44),seed=7,alpha=.8,dry=.2,hairs=3)
        sv(G,b)
def fear():
    G=rgba(O+'pt_head.png'); wipe(G,[((443,365),(33,25),0),((432,333),(36,10),-8)],7,3); G[...,3]=rgba(O+'pt_head.png')[...,3]
    lay=G.copy(); c=(444,365); cv2.ellipse(lay,c,(24,16),4,0,360,(220,214,202,255),-1,cv2.LINE_AA); cv2.circle(lay,(455,364),9,(40,30,32,255),-1,cv2.LINE_AA); cv2.circle(lay,(452,360),3,(236,232,224,255),-1,cv2.LINE_AA); al=G[...,3].copy(); G[...,:3]=lay[...,:3]; G[...,3]=al
    stroke(G,[(417,366),(425,350),(444,344),(462,350),(470,364)],2.9,(44,34,36),seed=6,alpha=.97,dry=.1,hairs=4,taper=(.12,.12)); stroke(G,[(420,372),(432,384),(448,386),(464,378)],1.7,(70,54,54),seed=7,alpha=.9,dry=.1,hairs=3)
    stroke(G,[(404,342),(424,328),(446,320),(468,312)],3.0,(60,46,46),seed=8,alpha=.95,dry=.15,hairs=4,taper=(.2,.2)); G[...,3]=al; sv(G,'pt_fear')
king(); fear()
def smiles():
    """the same red painted smile for the two of the town who stand near, on their face of Order"""
    for n,pts,ch in(('vil_orange',[(184,171),(196,186),(213,192),(228,185),(240,169)],(160,158)),('vil_green',[(173,176),(185,191),(203,198),(219,190),(230,175)],(136,152))):
        G=rgba(f'assets/cut/cast/{n}/head_order.png'); al=G[...,3].copy()
        if n=='vil_orange': wipe(G,[((213,185),(25,12),0)],4,2)
        stroke(G,[(x,y+2) for x,y in pts],3.3,(196,70,44),seed=5,alpha=.95,dry=.1,hairs=5,taper=(.15,.15)); stroke(G,pts,1.8,(92,26,20),seed=6,alpha=.97,dry=.1,hairs=4,taper=(.12,.12))
        for i in range(6): x=ch[0]-14+i*6; stroke(G,[(x+4,ch[1]-9),(x,ch[1]),(x-4,ch[1]+9)],1.4,(196,70,50),seed=40+i,alpha=.6,dry=.4,hairs=2)
        G[...,3]=al; sv(G,n+'_smile')
smiles()
