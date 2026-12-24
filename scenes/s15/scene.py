"""s15 THE FOLDED LAND. The picture is made in Blender (scenes/s15/world.py; the paper itself is solved in sim.py); here it gets the light, the grain and the paper of the film."""
from kit import *
import numpy as np, os, glob
from PIL import Image
DUR=20.0
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); DIRS=[os.path.join(R,'out/frames3d/s15'),os.path.join(R,'out/frames3d/s15_rough')]
MOON='''uniform vec3 mp; vec4 image(vec2 p){ p=(p-vec2(mp.x,-mp.y)/540.)*300./mp.z; float R=.55556,r=length(p),a=1.5/540.; if(r>R+.02) return vec4(0.); vec3 n=vec3(p/R,sqrt(max(0.,1.-dot(p,p)/R/R))); float l=dot(n,normalize(vec3(-.62,.42,.66)))*.5+.5; vec3 c=mix(vec3(.62,.64,.63),vec3(.93,.90,.82),smoothstep(.30,.36,l)*.5+smoothstep(.52,.56,l)*.5);
 float lat=n.y*.92+n.x*.18; float w=smoothstep(.62,.10,l); float h=abs(fract(asin(clamp(lat,-1.,1.))*46.)-.5)*2.; c*=1.-.42*w*smoothstep(1.-w*.75,1.-w*.75+.22,h)*smoothstep(1.,.96,r/R); c*=1.-.035*step(.5,fbm(p*5.+3.))*smoothstep(.3,.6,l); c=mix(c,vec3(.20,.24,.28),smoothstep(R-3.*a,R-1.2*a,r)*.85); return vec4(c,smoothstep(R+a*.7,R-a*.7,r)); }'''      # the inked moon of scene 14, which turns into ours in the first second
SKY14='''uniform vec3 mp; uniform float T14; vec4 image(vec2 p){ float r=length(p); float y=p.y+.05*sin(p.x*1.3+T14*.05); vec2 q=vec2(p.x*.55,y*1.9)+vec2(T14*.006,0.); float f=fbm(q*1.5+fbm(q*2.1+3.)*1.1); float g=y*.5+.5+(f-.5)*.42-.07*exp(-3.*max(r-.37037,0.));
 vec3 b=mix(vec3(.80,.80,.74),vec3(.60,.67,.69),smoothstep(.05,.42,g)); b=mix(b,vec3(.42,.51,.57),smoothstep(.42,.75,g)); b=mix(b,vec3(.33,.42,.50),smoothstep(.75,1.1,g)); return vec4(b,smoothstep(mp.z/540.-.004,mp.z/540.,length(p-vec2(mp.x,-mp.y)/540.))); }'''      # the last sky of scene 14 (scenes/s14/sky.glsl, ecl=1): it dissolves into ours, round the moon, while the lens opens
def setup(S):
    import json; S.mp=json.load(open(os.path.join(R,'scenes/s15/moon.json')))
    S.have=[{int(os.path.basename(p)[:5]):p for p in glob.glob(d+'/?????.png')} for d in DIRS]; S.ft=None
def frame(S,n):
    """the final frames once there are enough of them (the nearest one where one is missing), before that the rough ones; never a mixture"""
    H=S.have[0] if len(S.have[0])>=60 or not S.have[1] else S.have[1]; return H[n] if n in H else H[min(H,key=lambda q:(abs(q-n),q))]
def draw(S,t):
    n=min(int(round(t*24)),479); im=Image.open(frame(S,n)).convert('RGBA'); im=im if im.size==(1920,1080) else im.resize((1920,1080),Image.BICUBIC); a=np.ascontiguousarray(np.asarray(im))
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
    S.camera(); S.sprite(S.ft,0,0,w=1920,screen=True)
    e=ramp(t,.05,1.9)
    if e<1: S.shader(SKY14,dict(mp=tuple(S.mp[min(n,47)]),T14=21.+t),opacity=1-e)
    o=1-ramp(t,.15,1.5)
    if o>0: S.shader(MOON,dict(mp=tuple(S.mp[min(n,47)])),opacity=o)
    d=ramp(t,15.2,18.9)
    mix=lambda a,b:a+(b-a)*e; w0=(.42,.30,.22); w1=(.34,.36,.40)      # from the finish of scene 14 to ours
    S.post.update(bloom=mix(.30,.12),vig=.30+.1*d,paper=mix(.30,.38)-.2*d,grain=.02,sat=1.0,contrast=mix(1.,1.03),sharpen=.10,vcol=tuple(mix(a,b) for a,b in zip(w0,w1)))
