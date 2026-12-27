def sub(p,L):
    s=open(p,encoding='utf-8').read()
    for a,b in L:
        assert a in s,(p,a); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
D='out/check/reader/'
sub(D+'loomtex2.py',[("b_=L[960:2700,900:6750]; hor=np.concatenate([b_[:,::-1],b_],1); hor=rs(hor,int(hor.shape[1]*.40),int(1740*.40))[:,2050:5890]; hor=hor if hor.shape[1]==3840 else np.concatenate([hor,hor[:,::-1]],1)[:,:3840];","hor=rs(L[1240:2700,900:6750],3840,958);"),("y0=960\n","y0=740\n"),("(np.arange(hs)-20)/230.","(np.arange(hs)-20)/420.")])
sub(D+'bl_loom2.py',[(".60+.46*ease((t+.8)/4.6)",".30+.76*ease((t+.45)/4.2)"),("aa=a0+rng.normal(0,.20,NT); rr_=np.sqrt(rng.random(NT))*.95","ii=np.tile(np.arange(PER),NL); aa=a0+((ii//4)/(PER/4-1.)-.5)*2*np.pi/NL*.98+rng.normal(0,.008,NT); rr_=np.array([.95,.74,.52,.30])[ii%4]+rng.normal(0,.012,NT)"),
 ("fan=(np.tile(np.arange(PER),NL)/(PER-1.)-.5)*2*math.pi/NL*1.02","fan=((ii//4+(ii%4)/4.)/(PER/4.)-.5+1/(2.*PER))*2*math.pi/NL")])
