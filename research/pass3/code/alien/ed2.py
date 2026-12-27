from PIL import Image,ImageDraw,ImageFilter; import numpy as np
p='out/check/alien/bl.py'; c=open(p).read()
c=c.replace("Hh=15.; cam((0,-15.5,5.4),(0,20,6.6),30)","Hh=11.6; cam((0,-16.5,3.4),(0,20,6.7),30)").replace("n=15000;","n=6800;").replace("ring=np.arange(0,1500); r[ring]=R*.99; a[ring]=ring/1500*2*np.pi; r[1500:2600]=R*.72; a[1500:2600]=np.arange(1100)/1100*2*np.pi; r[2600:3300]=R*.44; a[2600:3300]=np.arange(700)/700*2*np.pi","r[:900]=R*.99; a[:900]=np.arange(900)/900*2*np.pi; k_=np.floor(r[900:]/R*5.99)/6+.14; r[900:]=R*np.clip(k_,.1,.98)")
c=c.replace("th=.0125*(1+.5*rng.random(n))","th=.011*(1+1.1*rng.random(n)**2)").replace("hs.inputs['Saturation'].default_value=1.25; hs.inputs['Value'].default_value=1.25","hs.inputs['Saturation'].default_value=1.05; hs.inputs['Value'].default_value=1.15")
c=c.replace("    # the being: black blades round","""    # the sky end: the same round of land, woven again, every ring turned further than the one outside it
    q1=np.linspace(.02,1,60); q2=np.linspace(0,2*np.pi,181)[:-1]; VV=[];UU=[]
    for f_ in q1:
        tt=np.radians(152)+np.radians(60)*(1-f_)
        for a_ in q2: rr_=R*f_; VV.append((C[0]+rr_*1.16*math.cos(a_+tt),C[1]+rr_*1.16*math.sin(a_+tt),Hh+.02)); UU.append(w2(C[0]+rr_*math.cos(a_),C[1]+rr_*math.sin(a_)))
    FF=[(i*180+j,i*180+(j+1)%180,(i+1)*180+(j+1)%180,(i+1)*180+j) for i in range(59) for j in range(180)]; o=obj('top',VV,FF,gm,uv=UU); gb=[n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
    em_=bpy.data.lights.new('up','AREA'); em_.energy=900; em_.size=14; lo=bpy.data.objects.new('up',em_); s.collection.objects.link(lo); lo.location=(C[0],C[1]-3,1.); lo.rotation_euler=(math.pi,0,0); lo.visible_camera=False
    # the being: black blades round""",1)
c=c.replace("for k in range(9): blade(k+.15,9,zc[iw],r0+.35,r0+2.5,.30,.55)","for k in range(11): blade(k+.15,11,zc[iw],r0+.35,r0+4.2,.16,1.0)").replace("for k in range(7): blade(k+.4,7,zc[iw]+1.15,r0+.75,r0+1.7,.16,-.5)","for k in range(7): blade(k+.4,7,zc[iw]+1.0,r0+.7,r0+2.4,.10,-.7)").replace("for k in range(7): blade(k+.1,7,zc[iw]-1.15,r0+.75,r0+1.7,.16,-.5)","for k in range(5): blade(k+.1,5,zc[iw]-.9,r0+.7,r0+1.6,.10,-.7)")
c=c.replace("e.inputs[0].default_value=(.012,.030,.13,1); L.new(e.outputs[0]","t.image=img(W+'night.png'); L.new(t.outputs[0],e.inputs[0]); L.new(e.outputs[0]").replace("q.color=(.23,.06,.42,1)","q.color=(.10,.035,.22,1)")
c=c.replace("('assets/plates/s02/cliff2.png',18,30,10,0)","('assets/plates/s02/cliff2.png',19,33,8,0)")
open(p,'w').write(c)
# the night only the mirror knows: painted blue, gold stars, a second sun
rng=np.random.default_rng(5); sky=Image.open('assets/plates/s15/sky_strokes.jpg').convert('L').resize((4096,2048)); g=np.asarray(sky).astype('f4')/255; g=(g-g.mean())*.5+.42; col=np.array([22,34,104.])[None,None]*(g[...,None]*2.0); im=Image.fromarray(col.clip(0,255).astype('u1')); d=ImageDraw.Draw(im)
for i in range(420):
    x,y=rng.random()*4096,rng.random()*1100; r=rng.uniform(5,20)*(1.8 if rng.random()<.1 else 1)
    k=int(rng.choice([6,8])); a0=rng.random()*6
    for j in range(k): a=a0+j*2*np.pi/k; d.line((x,y,x+r*np.cos(a),y+r*np.sin(a)),fill=(232,182,82),width=3)
im.save('out/check/alien/w/night.png')
