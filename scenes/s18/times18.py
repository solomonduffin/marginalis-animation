"""prints every exact time of the scene (for sound and for the notes); no gpu"""
import sys; sys.path[:0]=['.','scenes/s18']
from cpu18 import *
import pagecast as P0
P0._ribbons=ribbons; P0.outsider=lambda *a,**k:None
X=P0._load('s18scene','scenes/s18/scene.py'); X.PC._ribbons=ribbons
S=C(.1); S.w,S.h=1920,1080; X.setup(S)
print('needle pricks',[round(float(q),3) if not hasattr(q,'__len__') else q for q in X.PRK])
print('hits',X.HIT if hasattr(X,'HIT') else '')
T=S.cast.T; D=getattr(S.cast,'dur',{})
for k,v in sorted(T.items(),key=lambda a:a[1]): print(k,round(float(v),2),'->',round(float(v)+float(D.get(k,0) if isinstance(D,dict) else 0),2))
for c in X.CROWD: print(c if not isinstance(c,dict) else {k:c[k] for k in list(c)[:6]})
