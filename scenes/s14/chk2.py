import os,sys; os.environ['NOINK']='1'
import numpy as np, cpu, scene as SC
SC.Ink=cpu.FakeInk; S=cpu.Fake(); SC.setup(S); S.d['I'].S=S; d=S.d
nm=lambda k:[n for n,v in d.items() if v is k or (isinstance(v,list) and any(w is k for w in v))]
for t in [float(x) for x in sys.argv[1].split(',')]:
    a,b=SC.world(S,t-1/96),SC.world(S,t+1/96); R=[]
    for (k,A),(_,C) in zip(a['W'],b['W']):
        if any(k is w for w in a['walk']): continue
        for o in((0,0,0,1.),(0,5.,0,1.)):
            P=(A@np.array(o))[:,:3]-a['cam'].eye; Q=(C@np.array(o))[:,:3]-b['cam'].eye; u=P[:,:2]/np.maximum(P[:,2:],4)*a['cam'].foc; v=Q[:,:2]/np.maximum(Q[:,2:],4)*b['cam'].foc
            for i in range(len(u)):
                if P[i,2]>4 and abs(u[i,0])<1150 and abs(u[i,1])<700: R.append((round(float(np.linalg.norm(u[i]-v[i])),1),nm(k)[0],i,[int(u[i,0]),int(-u[i,1])]))
    R.sort(key=lambda r:-r[0]); print(t,R[:5])
