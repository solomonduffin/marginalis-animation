"""s15 THE FOLDED LAND. The picture is made in Blender (scenes/s15/world.py; the paper itself is solved in sim.py); here it gets the light, the grain and the paper of the film."""
from kit import *
import numpy as np, os, glob
from PIL import Image
DUR=20.0
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); DIRS=[os.path.join(R,'out/frames3d/s15'),os.path.join(R,'out/frames3d/s15_rough')]
MOON='''uniform vec3 mp; vec4 image(vec2 p){ p=(p-vec2(mp.x,-mp.y)/540.)*300./mp.z; float R=.55556,r=length(p),a=1.5/540.; if(r>R+.02) return vec4(0.); vec3 n=vec3(p/R,sqrt(max(0.,1.-dot(p,p)/R/R))); float l=dot(n,normalize(vec3(-.62,.42,.66)))*.5+.5; vec3 c=mix(vec3(.62,.64,.63),vec3(.93,.90,.82),smoothstep(.30,.36,l)*.5+smoothstep(.52,.56,l)*.5);
 float lat=n.y*.92+n.x*.18; float w=smoothstep(.62,.10,l); float h=abs(fract(asin(clamp(lat,-1.,1.))*46.)-.5)*2.; c*=1.-.42*w*smoothstep(1.-w*.75,1.-w*.75+.22,h)*smoothstep(1.,.96,r/R); c*=1.-.035*step(.5,fbm(p*5.+3.))*smoothstep(.3,.6,l); c=mix(c,vec3(.20,.24,.28),smoothstep(R-3.*a,R-1.2*a,r)*.85); return vec4(c,smoothstep(R+a*.7,R-a*.7,r)); }'''      # the inked moon of scene 14, which turns into ours in the first second
def setup(S):
    import json; S.mp=json.load(open(os.path.join(R,'scenes/s15/moon.json')))
    S.have=[{int(os.path.basename(p)[:5]):p for p in glob.glob(d+'/?????.png')} for d in DIRS]; S.ft=None
def frame(S,n):
    for h in S.have:                      # final frames first, rough ones where the final is missing
        if n in h: return h[n]
    H=S.have[0] if len(S.have[0])>=60 or not S.have[1] else S.have[1]; k=min(H,key=lambda q:abs(q-n)); return H[k]
def draw(S,t):
    n=min(int(round(t*24)),479); im=Image.open(frame(S,n)).convert('RGBA'); im=im if im.size==(1920,1080) else im.resize((1920,1080),Image.BICUBIC); a=np.ascontiguousarray(np.asarray(im))
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
    S.camera(); S.sprite(S.ft,0,0,w=1920,screen=True)
    o=1-ramp(t,.15,1.5)
    if o>0: S.shader(MOON,dict(mp=tuple(S.mp[min(n,47)])),opacity=o)
    d=ramp(t,15.2,18.9)
    S.post.update(bloom=.12,vig=.30+.1*d,paper=.38-.2*d,grain=.02,sat=1.0,contrast=1.03,sharpen=.10,vcol=(.34,.36,.40))
