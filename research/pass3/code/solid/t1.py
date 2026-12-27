import sys; sys.path[:0]=['out/check/solid']; from prep_suns import *
for th in((43,-4,-6),(30,-2,-4),(22,0,0)):
    POSE['thumb']=th
    for n,J,r,Rs in HD.bones('suns'): print(n,(world(J)).round(2).tolist()[1:] if n=='thumb' else '',end=' ')
    for z_ in(1.36,1.42,1.5):
        D=section(z_,np.linspace(-1.9,1.5,340),np.linspace(-1.2,1.2,240)); lab,n=nd.label(D<0); print(z_,[(round(float(-1.9+x*.01),2),round(float(-1.2+y*.01),2)) for y,x in nd.center_of_mass(D<0,lab,range(1,n+1))],nd.sum(D<0,lab,range(1,n+1)))
