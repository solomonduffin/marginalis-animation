import numpy as np
def evert(nu,nv,t,n=2,q=0.,xi=1.,eta=1.,al=1.,be=1.,lam=1.,om=2.,eps=2e-2):
    """a sphere on its way inside out (ruled surfaces, after Bednorz and Bednorz 2017/19). t<0 one side out, t>0 the other"""
    th,ph=np.meshgrid(np.linspace(-np.pi/2+eps,np.pi/2-eps,nu),np.linspace(-np.pi,np.pi,nv),indexing='ij'); k=(n-1)/(2*n); p=1-abs(q*t); h=om*np.sin(th)/np.cos(th)**n
    x=t*np.cos(ph)+p*np.sin((n-1)*ph)-h*np.sin(ph); y=t*np.sin(ph)+p*np.cos((n-1)*ph)+h*np.cos(ph); z=h*np.sin(n*ph)-t/n*np.cos(n*ph)-q*t*h
    r=xi+eta*(x*x+y*y); x1,y1,z1=x*r**-k,y*r**-k,z/r; g=2*np.sqrt(al*be); r2=x1*x1+y1*y1; e=np.exp(g*z1); d=al+be*r2
    return np.stack([x1*e/d,y1*e/d,(al-be*r2)/d*e/g-(al-be)/(al+be)/g],-1)
def look(P,az=25,el=25,sz=360,front=(200,150,70),back=(60,80,190),fit=None):
    import cv2
    a,b=np.radians([az,el]); R=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]])@np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); P=P-(P.reshape(-1,3).max(0)+P.reshape(-1,3).min(0))/2; Q=P@R.T; Q=Q/(fit or abs(Q).max())*sz*.46; p=np.stack([Q[...,0]+sz/2,sz/2-Q[...,2]],-1); q=np.stack([Q[:-1,:-1],Q[1:,:-1],Q[1:,1:],Q[:-1,1:]],2); s2=np.stack([p[:-1,:-1],p[1:,:-1],p[1:,1:],p[:-1,1:]],2).reshape(-1,4,2); nn=np.cross(q[:,:,2]-q[:,:,0],q[:,:,3]-q[:,:,1]).reshape(-1,3); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12; dep=q.mean(2)[...,1].reshape(-1); im=np.full((sz,sz,3),20,np.uint8)
    for i in np.argsort(-dep):
        f=nn[i,1]>0; l=.25+.75*abs(nn[i]@np.array([-.5,-.6,.62])); c=np.array(front if f else back)*l; cv2.fillConvexPoly(im,s2[i].astype(np.int32),tuple(int(x) for x in c))
    return im
if __name__=='__main__':
    from PIL import Image
    rows=[]
    for n in(2,3,5):
        rows.append(np.hstack([look(evert(150,240,t,n)) for t in(0.,.3,.7,1.2,1.5)]))
    Image.fromarray(np.vstack(rows)).save('out/check/dim/evert.jpg')
