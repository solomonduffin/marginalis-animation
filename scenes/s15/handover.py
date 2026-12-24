"""Writes scenes/s15/fold.npz for scene 16: the last frame's solid as the last camera sees it (x right, y away, z up), centred, same faces and uv."""
import numpy as np, json
D=np.load('scenes/s15/fold12.npz'); L=json.load(open('scenes/s15/last.json')); B=np.array(L['body']); p,tg=np.array(L['cam'][0]),np.array(L['cam'][1])
v=D['V'][-1].reshape(-1,3); v=v@B[:3,:3].T+B[:3,3]; f=tg-p; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); c=(v.max(0)+v.min(0))/2; v=np.stack([(v-c)@r,(v-c)@f,(v-c)@u],-1)
np.savez_compressed('scenes/s15/fold.npz',V=v.reshape(1,*D['V'].shape[1:]).astype('f4'),t=np.array([20.]),uv=D['uv'],quads=D['quads'],tris=D['tris']); print('radius',np.linalg.norm(v,axis=1).max())
