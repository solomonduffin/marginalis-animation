import numpy as np, itertools as it
f=(1+5**.5)/2
def signs(v): 
    s=set()
    for sg in it.product((1,-1),repeat=4): s.add(tuple(round(a*b,9)+0. for a,b in zip(v,sg)))
    return s
def perms(v,even=False):
    s=set()
    for p in it.permutations(range(4)):
        if even and sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2: continue
        s|=signs([v[i] for i in p])
    return s
V=set()
for v in((0,0,2,2),(1,1,1,5**.5),(f**-2,f,f,f),(1/f,1/f,1/f,f**2)): V|=perms(v)
for v in((0,f**-2,1,f**2),(0,1/f,f,5**.5),(1/f,1,f,2)): V|=perms(v,True)
V=np.array(sorted(V))/8**.5; print(len(V)); D=np.linalg.norm(V[:,None]-V[None],axis=-1); L=2*f**-2/8**.5; A=abs(D-L)<1e-5; E=np.argwhere(np.triu(A)); print('edges',len(E))
C=set()
for v in((1,0,0,0),(.5,.5,.5,.5)): C|=perms(v)
C|=perms((.5,f/2,1/f/2,0),True); C=np.array(sorted(C)); print('cells',len(C)); dt=C@V.T; own=dt>dt.max()-1e-6; print('verts a cell',own.sum(1)[:4])
nb=[np.flatnonzero(a) for a in A]; F=set()
for i in range(600):
    for j,k in it.permutations(nb[i],2):
        for l in nb[k]:
            if l==i: continue
            for m in nb[j]:
                if m!=i and A[l,m]: 
                    c=[i,k,l,m,j]; s=c.index(min(c)); c=c[s:]+c[:s]; c=c if c[1]<c[-1] else [c[0]]+c[1:][::-1]; F.add(tuple(c))
F=np.array(sorted(F)); print('faces',len(F))
def q(a,b): w,x,y,z=a; W,X,Y,Z=np.moveaxis(b,-1,0); return np.stack([w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W],-1)
g=C[np.argmin(abs(C[:,0]-f/2)+0*C[:,1])]; ring=-np.ones(len(C),int); r=0
for i in range(len(C)):
    if ring[i]>=0: continue
    c=C[i]
    for _ in range(10): j=np.argmax(C@c); ring[j]=r; c=q(g,c[None])[0] if False else q(c,g[None])[0]
    r+=1
print('rings',r,np.bincount(ring)); fc=[[c for c in range(120) if own[c][list(x)].all()] for x in F]; print(set(map(len,fc)))
np.savez('out/check/dim/c120.npz',V=V,E=E,C=C,F=F,ring=ring,fc=np.array(fc),own=own)
