import prev,sys
which=sys.argv[1:]
W=dict(legL=16,legR=-14,armR=-10,head=8,tail=12); V=dict(legL=-16,legR=14,armR=12,head=-10,tail=-12)
X=dict(wolf=dict(earL=15),cock=dict(lamp=15,wing=20),elephant=dict(trunk=15),centaur=dict(torso=-8,legF=10,legB=-10),boar=dict(armL=-8,tool=0),sheep=dict(bellR=10,armL=-8),rabbit=dict(earL=12,earR=-10),rabbit_horn=dict(earL=12),rabbit_spear=dict(earL=12))
def two(ns,out,H=440,cell=(640,500),f=('calm','us','shock')):
    A=[]
    for n in ns: h=H*(.62 if n=='boar' else .8 if n in('cock','centaur') else 1); A+=[(n,h,{},f[0],False),(n,h,{**W,**X.get(n,{})},f[1],False),(n,h,V,f[2],False)]
    prev.show(out,A,cell,3)
if __name__=='__main__':
    o=which[0]; two(which[1:],'C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/'+o)
