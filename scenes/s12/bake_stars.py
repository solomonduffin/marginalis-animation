"""the stars of s13's first frame, exactly (positions at sky clock 0)"""
import pickle,glob,numpy as np
d=pickle.load(open(sorted(glob.glob('scenes/s13/build/sky_*.pkl'))[-1],'rb')); K=d['spath'].shape[1]
np.savez('assets/plates/s12/stars.npz',xy=d['spath'][:,(K-1)//2]*540,sz=d['ssz'],ph=d['sph'],ro=d['srot']); print(d['spath'].shape,d['ssz'].min(),d['ssz'].max())
