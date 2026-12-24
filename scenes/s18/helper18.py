"""who frees the golden poet: the Fool's own hand (scene 19's puppet, his shared arm and closed hand) comes up from the foot of the page with his brush, this time with blue on it, touches the hem of the coat, and the blue spreads from the tip.
 rows: film time, tip x, tip y (page units), turn of the brush (degrees, the way it points: -90 = straight up). blots(r): the blue spots, page units: x, y, radius"""
import os,math
import numpy as np
from kit import *
from kit.puppet import mat
H=1450.; GRIP=345.; BEND=0.          # size of the hand, where he holds the brush (pixel along the shaft), turn of the wrist
ROWS=[(24.125,(24,446,-136)),(24.25,(-92,338,-132)),(24.375,(-126,301,-128)),(24.5,(-137,292,-132)),(24.625,(-152,252,-127)),(24.75,(-180,190,-131)),(24.875,(-158,172,-127)),(25.0,(-172,126,-131)),(25.125,(-142,116,-127)),(25.25,(-96,142,-125)),(25.375,(-20,276,-129)),(25.5,(62,430,-133))]; GONE=25.625
SPOTS=[(24.5,-140,300,(20,58,92,118,140,170,230)),(24.75,-180,196,(34,72,108,140,200)),(25.0,-172,118,(42,90,135,240)),(25.125,-146,100,(50,110,270))]          # each touch leaves a spot; how large it is, pose by pose
def blots(r):
    o=[]
    for t0,x,y,R in SPOTS:
        i=int(round((r-t0)*8))
        if i>=0: o.append((x,y,float(R[min(i,len(R)-1)])))
    return o
def draw(S,P,brush,r):
    if not ROWS[0][0]<=r<GONE: return None
    x,y,a=pick(r,ROWS); M=P.solve(0,0,H,dict(armL=(20,0,0),foreL=(20,0,0)),True,0,1.,0.,11,r); hx,hy=P.parts['handL']['at']
    w=mat(hx,hy,BEND,1,1,hx,hy); B=M['foreL']@w@mat(hx,hy,-76,1.02,1.02,GRIP,45); tip=B@np.array([2.,45,1]); end=B@np.array([500.,45,1]); d=math.degrees(math.atan2(tip[1]-end[1],tip[0]-end[0])); c,s=math.cos(math.radians(a-d)),math.sin(math.radians(a-d))
    G=np.array([[1,0,x],[0,1,y],[0,0,1.]])@np.array([[c,-s,0],[s,c,0],[0,0,1.]])@np.array([[1,0,-tip[0]],[0,1,-tip[1]],[0,0,1.]])
    e=G@M['foreL']@np.array([81.,81,1]); h=G@M['foreL']@np.array([hx,hy,1.]); u=G@M['armL']@np.array([265.,82,1]); f=lambda p,q:math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])); g=f(h,e)-9-f(e,u);
    c,s=math.cos(math.radians(g)),math.sin(math.radians(g)); c*=1.14; s*=1.14; AR=np.array([[1,0,e[0]],[0,1,e[1]],[0,0,1.]])@np.array([[c,-s,0],[s,c,0],[0,0,1.]])@np.array([[1,0,-e[0]],[0,1,-e[1]],[0,0,1.]])@G          # the upper arm goes on, nearly straight, down to the edge of the picture
    fx=dict(shadow=.40,shadow_off=(9,14),shadow_blur=13,rim=.35); im=lambda n:os.path.join(P.dir,P.parts[n]['img'])
    for n in('armL','foreL'):
        if n in M: S.sprite_m(im(n),(AR if n=='armL' else G)@M[n],**fx)
    S.sprite_m(brush,G@B,shadow=.36,shadow_off=(6,10),shadow_blur=9)
    S.sprite_m(im('handL'),G@M['foreL']@w@np.linalg.inv(M['foreL'])@M['handL'],edge=.62,shadow=0)          # the fingers lie over the shaft
    return G
