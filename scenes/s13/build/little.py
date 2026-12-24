"""Exports the little golden angel of s13 as an ordinary kit Puppet (assets/cut/s13/little_gold), so later scenes can bring her back. Arms rest straight out to the sides; positive degrees turn clockwise."""
import json,os
from PIL import Image
D='assets/cut/s13/parts/'; O='assets/cut/s13/little_gold/'; os.makedirs(O,exist_ok=True); P=json.load(open(D+'parts.json')); parts={}
def put(n,src,flip=False,parent=None,at=None,**k):
    im=Image.open(D+src+'.png'); p=list(P[src]['piv'])
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT); p[0]=im.size[0]-p[0]
    im.save(O+n+'.png'); parts[n]=dict(img=n+'.png',pivot=p,**k)
    if parent: parts[n].update(parent=parent,at=at)
    return p
b=put('torso','bodice_d',z=0); L=lambda x,y:[b[0]+x,b[1]+y]
put('skirt','skirt_d',parent='torso',at=L(0,296),z=-1)
put('wingR','wing_m',parent='torso',at=L(46,40),z=-3,scale=.70,rest=-6); put('wingL','wing_m',True,'torso',L(-46,40),z=-3,scale=.70,rest=6)
h=put('head','h_wreath',parent='torso',at=L(0,34),z=5,scale=1.137); put('halo','halo_s',parent='head',at=P['h_wreath']['hc'],z=-2,scale=.816)
u=put('armL','up_d',True,'torso',L(-78,62),z=3); f=put('foreL','fo_d',True,'armL',[u[0]-190,u[1]],z=4); put('handL','hand_offer',False,'foreL',[f[0]-192,f[1]],z=4.5,scale=.86)
u=put('armR','up_d',False,'torso',L(78,62),z=3); f=put('foreR','fo_d',False,'armR',[u[0]+190,u[1]],z=4); put('handR','hand_a',True,'foreR',[f[0]+192,f[1]],z=4.5,scale=.86,rest=26)
json.dump(dict(parts=parts,height=1400,foot=L(0,1000)),open(O+'rig.json','w'),indent=0); print('ok',len(parts))
