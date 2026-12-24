"""poses of the king on the CPU: king_look.py out.jpg"""
import sys; _o=sys.argv[1]; sys.argv=['x']; exec(open('scenes/s07/cpu.py').read().split("if __name__=='__main__'")[0].replace("os.path.abspath(__file__)","os.path.abspath('scenes/s07/cpu.py')"))
from kit.puppet import Puppet
S=S_(); S.begin(0); F=Puppet(S,'assets/cut/s07/king')
L=eval(open('scenes/s07/king_poses.txt').read()); c=4; r=(len(L)+c-1)//c; O=Image.new('RGB',(c*620,r*560)); d=ImageDraw.Draw(O)
for i,(q,f,sw) in enumerate(L):
    S.begin(0); S.F[:]=(.75,.6,.25); S.camera(0,-300,0,1.2); F.draw(-8,650,1250,t=0,pose=q,face=f,swap=sw,show=('robe','crown'),jitter=0); im=Image.fromarray((np.clip(S.F,0,1)*255).astype(np.uint8)).crop((170,0,790,540)); O.paste(im,(i%c*620,i//c*560)); d.text((i%c*620+5,i//c*560+5),str(q),fill=(0,0,0))
O.save(_o,quality=88)
