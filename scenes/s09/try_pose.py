"""poses of the king side by side: python scenes/s09/try_pose.py out.jpg name name ... (names from acts.POSES)"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,R); sys.path.insert(0,os.path.join(R,'scenes','s09')); os.chdir(R)
from kit.gpuq import gpu_slot
from PIL import Image
import world as Wd, acts
with gpu_slot('s09_try frames'):
    from kit.engine import Stage
    S=Stage(ss=1); Wd.load(S); Wd.rodtex(S); Wd.glowtex(S); N=sys.argv[2:]; F=[]
    for i in range(0,len(N),3):
        S.begin(1.); S.camera(0,-60,0,1.55); S.sprite(S.w_dark,0,0,w=6000,flat=1.,flatcol=(.42,.44,.55))
        for j,n in enumerate(N[i:i+3]): X=-400+400*j; S.points([[X,114]],[[330,50]],(.2,.16,.2,.8)); acts.show(S,1.+j*.375,n,X+(0 if 'drag' not in n else 10),114.)
        F.append(Image.fromarray(S.finish()))
W=Image.new('RGB',(1920,1080*len(F)))
for i,f in enumerate(F): W.paste(f,(0,1080*i))
W.save(sys.argv[1],quality=92)
