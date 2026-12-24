import os,sys; os.environ['NOINK']='1'
import cpu, scene as SC
SC.Ink=cpu.FakeInk; S=cpu.Fake(); SC.setup(S); S.d['I'].S=S
for t in [float(x) for x in sys.argv[1].split(',')]:
    S.reset(); S.T=t; SC.draw(S,t); (x,y,k),(tx,ty)=S.d['tip']; print(t,'tip',round(x),round(y),'tower',round(tx),round(ty))
