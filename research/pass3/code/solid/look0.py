import sys; sys.path[:0]=['.','out/check/dim']
from prep_worm import comp
from PIL import Image
im=Image.new('RGBA',(1500*2,1700),(120,120,120,255))
a=comp({},'curious',(),k=4); b=comp(dict(armL=50,foreLo=30,armR=-20,foreR=-20),'shock',('crown','openL'),k=4); im.alpha_composite(a,(0,0)); im.alpha_composite(b,(1300,0)); im.convert('RGB').resize((1500,850)).save('out/check/solid/look/a.jpg',quality=92)
hs=Image.new('RGBA',(2200,1300),(120,120,120,255))
from prep_fool import P,DR
def head(face):
    hd=Image.open(DR+P.parts['head']['img']).convert('RGBA')
    if face:
        for n in('mouth','eyes','brows'):
            im=Image.open(DR+P.parts[n]['faces'][face]).convert('RGBA'); a_,p=P.parts[n]['at'],P.parts[n]['pivot']; hd.alpha_composite(im,(max(0,round(a_[0]-p[0])),max(0,round(a_[1]-p[1]))))
    return hd
h=head(None); print(h.size); hs.alpha_composite(h,(0,0)); hs.alpha_composite(head('wonder'),(1100,0)); hs.convert('RGB').save('out/check/solid/look/b.jpg',quality=92)
fs=['shock','delight','sad','wonder','curious','laugh','happy','worry','calm','smug']; W=Image.new('RGBA',(5*520,2*600),(120,120,120,255))
for i,f in enumerate(fs): q=head(f); q=q.resize((q.width//2,q.height//2)); W.alpha_composite(q,((i%5)*520,(i//5)*600))
W.convert('RGB').save('out/check/solid/look/c.jpg',quality=92)
