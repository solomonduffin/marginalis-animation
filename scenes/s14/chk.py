"""python scenes/s14/chk.py times : where the fingertip and the tower are, and how many moments a frame is blended from"""
import os,sys,time; os.environ['NOINK']='1'
import cpu, scene as SC
SC.Ink=cpu.FakeInk; S=cpu.Fake(); SC.setup(S); S.d['I'].S=S
for t in [float(x) for x in sys.argv[1].split(',')]:
    S.reset(); S.T=t; a=time.time(); v=SC.speed(SC.world(S,t-1/96),SC.world(S,t+1/96)); a=time.time()-a; SC.draw(S,t); (x,y,k),(tx,ty)=S.d['tip']; print(t,'tip',round(x),round(y),'tower',round(tx),round(ty),'px',round(v,1),'n',S.d['n'],round(a*1000),'ms')
