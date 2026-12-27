"""reads a height picture inside Blender (no cv2 there) and looks it up at (u,v), mirrored beyond the edge"""
import bpy,os,numpy as np
_C={}
def height(p,uv):
    if p not in _C: im=bpy.data.images.load(os.path.abspath(p),check_existing=False); im.colorspace_settings.name='Non-Color'; a=np.empty(im.size[0]*im.size[1]*4,'f4'); im.pixels.foreach_get(a); _C[p]=a.reshape(im.size[1],im.size[0],4)[...,0]
    a=_C[p]; h,w=a.shape; q=np.abs((np.asarray(uv)+1)%2-1); x=q[:,0]*(w-1.001); y=q[:,1]*(h-1.001); i,j=x.astype(int),y.astype(int); f,g=x-i,y-j; return a[j,i]*(1-f)*(1-g)+a[j,i+1]*f*(1-g)+a[j+1,i]*(1-f)*g+a[j+1,i+1]*f*g
