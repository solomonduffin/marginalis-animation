from kit import *
import skia,numpy as np
DUR=2.
def setup(S):
    a=np.zeros((400,300,4),np.uint8); a[40:360,40:260]=(200,60,40,255); S.box=S.tex(a,key='box')
SH='''vec4 image(vec2 p){ float d=length(p); vec3 c=mix(vec3(.1,.2,.5),vec3(.9,.8,.5),smoothstep(1.,0.,d)); return vec4(c*(.8+.4*fbm(p*4.+T)),1.); }'''
def draw(S,t):
    S.camera(x=60*t)
    S.shader(SH)
    S.sprite(S.box,-400,0,h=400,rot=10,shadow=.5,rim=1,z=400)
    S.sprite(S.box,0,0,h=400,gild=1,shadow=.5,rim=1)
    S.sprite(S.box,400,0,h=400,dissolve=.5,shadow=.5)
    def d(c): c.drawCircle(0,0,180,skia.Paint(Color=skia.Color(255,210,80),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    S.draw2d(d,emit=1.5,x=100)
    with S.group(keep=True) as g: S.sprite(S.box,0,300,h=200)
    S.layer_sprite(g,-600,300,w=500,shadow=.4)
    S.points(np.random.RandomState(1).uniform(-900,900,(400,2)),8,(2,1.6,.6,1),blend='add')
    u,v=np.meshgrid(np.linspace(0,1,20),np.linspace(0,1,20)); S.mesh(S.box,np.stack([600+200*u+30*np.sin(v*6),-400+300*v],-1),shade=.6+.6*u)
