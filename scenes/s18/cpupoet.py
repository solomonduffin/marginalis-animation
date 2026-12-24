import sys; sys.path[:0]=['.','scenes/s18']
from cpu18 import *
import val18,math; from kit import *
from kit.puppet import mat
S=C(1.); N=val18.setup(S); ims=[]
for f,h,tr in ((13,9,4),(16,6,3),(6,14,6),(0,19,9),(-3,21,10),(8,12,5)):
    S.F[:]=(.8,.85,.6); S.T=1.; N._S.camera(0,170,0,1.); M=N.poet.draw(0,372,408,t=1.,pose=dict(torso=tr,head=h,armL=8,foreR=f),seed=4,hide=('book',),shadow=.4)
    N.sprite_m('assets/cut/s08/flower.png',M['foreR']@mat(66,96,14,1,1)@mat(0,0,-4,.56,.56,372,640)); ims.append((np.clip(S.F[300:800,760:1160],0,1)*255).astype(np.uint8))
Image.fromarray(np.hstack(ims)).save(sys.argv[1],quality=90)
