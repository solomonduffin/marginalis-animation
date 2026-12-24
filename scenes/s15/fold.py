"""The folding land. A painted sheet folded by Miura-ori, a rigid origami tiling. Design by the director.
miura(ni,nj,a,b,gam,theta) -> grid (ni,nj,3); theta 0 flat .. pi/2 shut; theta may be an array (ni,nj) so the fold can travel over the land like weather."""
import numpy as np
def miura(ni,nj,a=1.,b=1.,gam=np.radians(62),theta=.6):
    i,j=np.meshgrid(np.arange(ni),np.arange(nj),indexing='ij'); th=np.broadcast_to(np.asarray(theta,float),(ni,nj)); c=np.cos(th); tg=np.tan(gam); q=np.sqrt(1+c*c*tg*tg); S=b*c*tg/q; V=b/q; L=a*np.sqrt(1-np.sin(th)**2*np.sin(gam)**2); H=a*np.sin(th)*np.sin(gam)
    x=np.cumsum(S,0)-S; y=np.cumsum(L,1)-L+(i%2)*V; z=(j%2)*H; P=np.stack([x,y,z],-1); return P-P.reshape(-1,3).mean(0)*[1,1,0]
def flat_uv(ni,nj,a=1.,b=1.,gam=np.radians(62)): P=miura(ni,nj,a,b,gam,1e-6)[...,:2]; m=P.reshape(-1,2); return (P-m.min(0))/(m.max(0)-m.min(0))
