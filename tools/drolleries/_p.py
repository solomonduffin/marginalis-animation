import prev
W=dict(legL=16,legR=-14,armR=-10,head=8,tail=12)
V=dict(legL=-16,legR=14,armR=12,head=-10,tail=-12)
def two(ns,out,H=420):
    A=[]
    for n,x in ns: A+=[(n,H,{},'calm',False),(n,H,{**W,**x},'us',False),(n,H,V,'shock',False)]
    prev.show(out,A,(640,480),3)
two([('dog',{}),('cat',{}),('wolf',dict(earL=15)),('bull',{})],'C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/a1.jpg')
two([('boar',dict(head=5)),('sheep',dict(bellR=10,armL=-8))],'C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/a3.jpg')
two([('rabbit',dict(earL=12,earR=-10)),('cock',dict(lamp=15,wing=20)),('elephant',dict(trunk=15)),('centaur',dict(torso=-8,legF=10,legB=-10))],'C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/a2.jpg')
prev.show('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/h1.jpg',[('hellmouth',640,{},'calm',False),('hellmouth',640,dict(head=-16,legL=18,legR=-16,legL2=-18,legR2=16,demon=(0,0,-20)),'angry',False),('hellmouth',640,dict(head=6,legL=-18,legR=16,legL2=18,legR2=-16,woman=(0,0,20),flames=4),'shock',True)],(700,760),3)
