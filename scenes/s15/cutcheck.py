"""s15 -> s16: how far, in pixels, the last frame's solid is from the copy scene 16 works from (assets/plates/s16/solid.npz)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from geo import *
z=np.load(AP('assets/plates/s16/solid.npz')); V=z['V']; F=float(z['F']); ds=float(z['dist']); old=np.stack([V[:,0]*F/(ds+V[:,1]),-V[:,2]*F/(ds+V[:,1])],-1)
for t in (479/24,20.): new=px(ap(body(t),fold(t).reshape(-1,3)),t)[:,:2]; d=np.linalg.norm(old-new,axis=1); print('t %.3f on screen: mean %.1f px max %.1f px; best scale %.4f; middle off by %s; radius %.0f, theirs %.0f'%(t,d.mean(),d.max(),(old*new).sum()/(new*new).sum(),(new-old).mean(0).round(2),np.linalg.norm(new,axis=1).max(),np.linalg.norm(old,axis=1).max()))
