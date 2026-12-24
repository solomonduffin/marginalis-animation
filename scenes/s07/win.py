import sys; exec(open('scenes/s07/cpu.py').read().split("if __name__=='__main__'")[0].replace("os.path.abspath(__file__)","os.path.abspath('scenes/s07/cpu.py')"))
import importlib.util as u; src=open('scenes/s07/scene.py').read(); O=Image.new('RGB',(6*300,320)); S=None
for i,(x,dy) in enumerate(((226,335),(220,335),(214,335),(220,350),(226,350),(210,345))):
    ns={'__name__':'sc'}; exec(compile(src.replace("S.green.draw(262,y0+590+448",f"S.green.draw({x},y0+590+{dy}"),'sc','exec'),ns)
    if S is None: S=S_(); ns['setup'](S)
    S.begin(5.3); ns['draw'](S,5.3); O.paste(Image.fromarray((np.clip(S.F,0,1)*255).astype(np.uint8)).crop((570,190,670,296)).resize((300,318),3),(i*300,0))
O.save('out/frames/_s07/win.jpg',quality=90)
