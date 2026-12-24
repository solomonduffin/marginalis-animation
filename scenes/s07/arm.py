"""try arm poses for the Fool on the CPU"""
import sys; sys.argv=['x']; exec(open('scenes/s07/cpu.py').read().split("if __name__=='__main__'")[0].replace("os.path.abspath(__file__)","os.path.abspath('scenes/s07/cpu.py')"))
import importlib.util as u; sp=u.spec_from_file_location('sc','scenes/s07/scene.py'); m=u.module_from_spec(sp); sp.loader.exec_module(m); S=S_(); S.begin(0); F=m.Puppet(S,'assets/cut/fool/motley')
L=[(-66,-20),(-66,10),(-66,40),(-80,20),(-80,50),(-95,40),(-95,70),(-110,60),(-34,6),(-45,30),(-55,45),(-30,-20)]; O=Image.new('RGB',(4*480,3*420)); d=ImageDraw.Draw(O)
for i,(a,f) in enumerate(L):
    S.begin(0); S.F[:]=.45; S.camera(100,-300,0,1.0); M=F.draw(-8,650,1250,t=0,pose=dict(armR=a,foreR=f,head=10),face='happy',show=('robe','crown'),hide=('legL','legR','shinL','shinR','tasC','tasD')); im=Image.fromarray((np.clip(S.F,0,1)*255).astype(np.uint8)).crop((240,60,720,480)); O.paste(im,(i%4*480,i//4*420)); d.text((i%4*480+5,i//4*420+5),f'{a},{f}',fill=(255,255,0))
O.save('out/frames/_s07/arm.jpg',quality=88)
