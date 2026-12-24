from kit import *
import math
DUR=10.
SKY='''vec4 image(vec2 p){ float y=p.y; vec3 a=vec3(.98,.72,.30),b=vec3(.90,.34,.09),c=vec3(.42,.10,.10),d=vec3(.07,.20,.24); float g=y*.5+.5+.05*sin(p.x*2.+T*.1); vec3 s=mix(a,b,smoothstep(.05,.55,g)); s=mix(s,c,smoothstep(.55,.85,g)); s=mix(s,d,smoothstep(.82,1.08,g));
 vec2 q=vec2(p.x*.9,y*2.6)+vec2(T*.012,0); float f=fbm(q*1.6+fbm(q*2.3)*.8); float band=floor(f*7.)/7.; s*=.80+.42*band; float e=abs(fract(f*7.)-.5)*2.; s*=1.-.55*smoothstep(.90,1.,e)*smoothstep(-.9,.2,y); float r=length(p); vec3 sun=vec3(1.5,1.18,.62); s=mix(s,sun,smoothstep(.5556,.5520,r)); s+=vec3(.5,.22,.05)*exp(-3.*max(r-.55,0.)); for(int i=1;i<5;i++) s*=1.-.35*smoothstep(.006,.002,abs(r-.5556-.035*float(i)-.02*float(i*i)*.4)); return vec4(s,1.);}'''
G=open('scenes/s14/god.glsl').read()
def setup(S): pass
def draw(S,t):
    S.shader(SKY,dict(T=t)); k=dict(T=t,fov=1.9,lift=.55+.1*math.sin(t*.4),lean=-.28,turn=.0,seed=0.)
    S.shader(G,{**k,'camp':(0.,-6.5,-17.),'camt':(0.,1.0,0.)}); S.post.update(bloom=.35,paper=.25,vig=.3)
import math
