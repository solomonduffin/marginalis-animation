f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)>=1,a[:80]; s=s.replace(a,b)
rep("dm.shell_fill(S,3600,x=-VSH*R,screen=True,edge=.85,","S.sprite(C+'shell_aged.png',-VSH*R,0,w=3600,anchor=dm.SHELL_ANCHOR,screen=True,")
rep("tx,ty,k=-300,262,.92","tx,ty,k=-236,262,.92"); rep("S.w10.rift(S,-800,-330,520,side=1.)","S.w10.rift(S,-830,-350,520,side=1.)"); rep("S.w10.tear(S,-800,-330,300","S.w10.tear(S,-830,-350,300")
rep("dict(flat=lerp(.05+.4*w,.70,d),flatcol=(lerp(.46,.13,d),lerp(.60,.015,d),lerp(.78,.03,d)))","dict(flat=lerp(.05+.4*w,.52,d),flatcol=(lerp(.46,.12,d),lerp(.60,.01,d),lerp(.78,.02,d)))")
rep("hx,hy,hk=195,-300,1.42","hx,hy,hk=225,-300,1.42")
rep("S.tex(TWR)\n","S.tex(TWR); S.tex(C+'shell_aged.png')\n")
open(f,'w',encoding='utf-8').write(s)
