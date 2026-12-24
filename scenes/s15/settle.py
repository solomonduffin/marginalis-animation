"""s15, last step of the fold: python scenes/s15/settle.py fold12s.npz fold12_raw.npz fold12.npz
1 The solver centres the sheet on its crest line, a flat shift of 2.97 units against the rest position. The sheet starts from there, so nothing pops at 7.0 s.
2 A light smoothing over time. 3 From 16.2 to 17.6 s it goes over to the raw solve, which is calm by then and whose final solid does not push its facets through each other."""
import sys, numpy as np; from scipy.ndimage import gaussian_filter1d as g
D=np.load(sys.argv[1]); V=D['V'].astype(float); Q=np.load(sys.argv[2])['V'].astype(float); t=D['t']; V[:86]=V[86]; W=g(V,1.5,axis=0,mode='nearest'); f=np.clip((t-7.05)/.8,0,1)[:,None,None,None]; W=W*f+V*(1-f); W[:86]=V[86]
x=np.clip((t-16.2)/1.4,0,1); x=(x*x*x*(x*(6*x-15)+10))[:,None,None,None]; W=W*(1-x)+Q*x
np.savez_compressed(sys.argv[3],V=W.astype('f4'),t=t,uv=D['uv'],quads=D['quads'],tris=D['tris'])
a=np.linalg.norm(np.diff(W,n=2,axis=0),axis=-1).reshape(len(W)-2,-1).max(1); print('worst jerk %.2f at %.2f; after 16 s %.2f'%(a.max(),t[a.argmax()+1],a[192:].max()))
