from kit import *
DUR=4.
F=['calm','delight','happy','curious','wonder','sad','cry','worry','shock','smug','blink','asleep','blank','power','mad','cruel','concentrate','angry','laugh','stare']
def setup(S):
    import os; d=os.environ.get('FOOL_OUT','assets/cut/fool')+'/'
    S.fool=Puppet(S,d+'motley'); S.line=Puppet(S,d+'outline'); S.mar=Puppet(S,d+'marotte'); S.marS=Puppet(S,d+'marotte_short'); S.comp=Puppet(S,d+'compass'); S.bg=S.tex('research/raw/book/vellum_ljs225_endleaf.jpg')
def draw(S,t):
    S.sprite(S.bg,0,0,w=2600); k=dict(shadow=.4,rim=.4)
    if t<1:      # the Fool with each prop
        S.fool.draw(-760,490,900,t=t,face='calm',show=('marotte',),mface='smug',**k)
        S.fool.draw(-390,490,900,t=t,pose=add(walk(.15),dict(foreR=-20)),face='happy',show=('marotte',),mface='laugh',seed=1,**k)
        S.fool.draw(0,490,900,t=t,pose=dict(armR=-30,foreR=-40,h_compass=70),face='wonder',show=('compass',),seed=2,**k)
        S.fool.draw(390,490,900,t=t,face='blank',show=('robe','crown'),seed=3,**k)
        S.fool.draw(760,490,900,t=t,pose=dict(armR=-60,foreR=-50,armL=70,foreL=30,h_compass=70),face='mad',show=('robe','crown','compass'),seed=4,**k)
    elif t<2:    # props alone
        S.mar.draw(-800,500,960,t=t,face='calm',**k); S.mar.draw(-600,500,960,t=t,face='delight',pose=dict(crest=14,earL=-20,earR=20),**k)
        S.marS.draw(-380,300,700,t=t,face='sad',**k); S.marS.draw(-160,300,700,t=t,face='mad',**k)
        S.comp.draw(120,460,820,t=t,**k); S.comp.draw(560,460,820,t=t,pose=dict(legB=-22),gild=1.,glint=.5,**k)
    else:
        for i,(q,f) in enumerate([({},'calm'),(walk(.15),'happy'),(dict(armL=70,foreL=35,armR=-75,foreR=-40),'shock')]): S.line.draw(-700+i*420,490,880,t=t,pose=q,face=f,seed=i,**k)
        S.line.draw(560,490,880,t=t,face='sad',show=('marotte',),mface='worry',seed=9,**k)
