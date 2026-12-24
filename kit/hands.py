"""The Fool's new closed hands (four fingers and a thumb round the shaft). One line after loading a puppet:
    from kit.hands import fists
    S.fool=fists(S,Puppet(S,'assets/cut/fool/motley'))          # the painted hands
    S.ink=fists(S,Puppet(S,'assets/cut/fool/outline'),'outline')  # the hands of the ink drawing
    fists(S,P,k=1.0,right=True,left=True)                        # k: size (1.0 = a little larger than the old fist)
What he holds stays in the middle of the fist. The picture is 4 times finer than the old one, so points in ITS pixels change: the middle of the fist is P.parts['handR']['pivot'], no longer (78,106)."""
import os
def fists(S,P,look='motley',k=1.,right=True,left=True):
    d=f'assets/cut/fool/{look}/'; W=1178.
    for n,on,f,pv,rest in(('handR',right,'handR_v4.png',(700.,516.),0.),('handL',left,'handL_v4.png',(W-700.,516.),-63.)):
        if not on or n not in P.parts: continue
        q=P.parts[n]
        if n=='handL' and 'rest' not in q: continue          # an open left hand of the scene's own: leave it
        base=q.get('scale',1.)/(1. if n=='handR' else .9); q.pop('faces',None); q.update(img=os.path.relpath(d+f,P.dir).replace('\\','/'),pivot=list(pv),scale=.272*k*base)
        if n=='handL': q['rest']=rest
        S.tex(d+f)
    return P
