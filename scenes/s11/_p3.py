f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b)
rep("(12.0,105,508),(15.25,105,508),(15.625,92,440),(16.0,76,378),(16.375,62,324),(99,62,324)","(12.0,62,508),(15.25,62,508),(15.625,54,440),(16.0,44,378),(16.375,34,324),(99,34,324)")
rep("(11.625,-70,508)","(11.625,-80,508)")
rep("if not late else {}); po['root']","if not late else dict(horn=62,head=-8,armR=16)); po['root']")
rep("FX_,FY_,FK=-252,-262,.275","FX_,FY_,FK=-250,-286,.275")
rep("flare=(1+1.3*prog","flare=(1+.8*prog"); rep("[(.80,.45,1.25,.75*k),(1.5,1.25,1.7,k),(1.8,1.8,1.9,k)]","[(.72,.22,1.15,.62*k),(1.15,.62,1.5,.8*k),(1.5,1.3,1.7,k)]"); rep("(.62,.42,1.,.46*k),z=3000","(.60,.26,1.,.42*k),z=3000")
rep("dict(armL=-96,foreL=-46,torso=-9,head=-6),dict(armL=-34,foreL=-8,torso=9,head=4),dict(armL=6,foreL=14,","dict(armL=-132,foreL=-34,torso=-9,head=-6),dict(armL=-40,foreL=-8,torso=9,head=4),dict(armL=6,foreL=14,")
rep("('vil_overseer',-392,-34,292","('vil_overseer',-394,-34,292"); rep("('sol_green',-338,-34,280","('sol_green',-342,-20,282"); rep("('vil_yellow',-456,","('vil_yellow',-462,")
rep("S.sprite('assets/plates/s02/near_branch.png',1000+4*sin(R*.7),-690,","S.sprite('assets/plates/s02/near_branch.png',1000+4*sin(R*.7),-726,")
rep("    # the house\n","    S.sprite(C+'bushB.png',-70,335,w=190,anchor=(.5,1),z=900,flat=.25,flatcol=(.50,.62,.76))\n    # the house\n")
open(f,'w',encoding='utf-8').write(s)
