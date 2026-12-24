f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80]; s=s.replace(a,b)
# time: the insert starts one pose earlier
rep("CUT0,CUT1=13.25,14.875","CUT0,CUT1=13.125,14.875"); rep("(10.75,11.5),(13.25,14.),","(10.75,11.5),(13.125,14.),")
# camera: closer to the defenders, and still easing back until the very cut
rep("(5.15,(-535,-104,1.66)),(7.5,(-566,-128,1.86)),(7.95,(-566,-128,1.88))","(5.15,(-545,-124,1.88)),(7.5,(-574,-146,2.04)),(7.95,(-574,-146,2.06))")
rep("(16.3,(0,0,1.)),(17,(0,0,1.))]\ndef cam","(16.75,(0,0,1.)),(17,(0,0,1.))]\ndef cam")
# the tower
a=s.index("FX_,FY_,FK="); b=s.index("def far_pose(R):"); s=s[:a]+'''FX_,FY_,FK=-226,-286,.275      # middle of the red wheel on top of the Fool's round tower, and its scale (FK*660 = width of its crown)
TWR='assets/cut/s09/tower.png'
def ftower(S,p,x,y,k,z,fx,ffx,pose,face,flip,hf=1.12,**fk):
    """the one tower of the film (s09): floor centre at pixel (567,267) of 1134x2148; his feet near (450,300)"""
    q=k*660/1134; S.sprite(TWR,x,y,h=2148*q,anchor=(.5,267/2148),z=z,**fx); X,Y=x-60*q,y+46*q
    if z<100: S.points([[X+14*q,Y-6*q],[X+6*q,Y-4*q]],[[330*q,44*q],[190*q,26*q]],[(.10,.03,.02,.45),(.08,.02,.02,.55)],z=z)
    return S.fool.draw(X,Y,480*k*hf,t=p,z=z,flip=flip,seed=2,pose=pose,face=face,show=('robe','crown','compass','openL'),sleeves='front',**{**ffx,**fk})
'''+s[b:]
rep("return dict(root=(3*sin(2*pi*q),0,0),armR=-74+w,foreR=-60+.6*w,h_compass=22,armL=42-w,foreL=20,head=-6),'delight',True","return dict(root=(3*sin(2*pi*q),0,0),armR=-72+.4*w,foreR=-42+.4*w,h_compass=-69-.8*w,armL=104,foreLo=24+1.6*w,head=-6),'delight',True")
rep("h_compass=66,armL=8,foreL=4),'sad',False","h_compass=15,armL=9,foreLo=4),'sad',False")
rep("hz=ramp(t,4.4,4.9)*(1-ramp(t,8.1,8.5))","hz=1.-(t>=8.25)")       # he comes into the picture with the pan behind the near tree
rep("    d=dusk(t); x,y,k_=FX_,FY_,FK; hz=1.-(t>=8.25)","    if t<8.25: return      # behind the tilt up the wall there is only sky\n    d=dusk(t); x,y,k_=FX_,FY_,FK; hz=0.")
rep("X,Y=x+62,y-96\n","X,Y=x-88,y-92\n"); rep("[[X-20,Y+20]]","[[X+20,Y+20]]")
rep("rot=9,z=3000,blend='add')","rot=-9,z=3000,blend='add')")
rep("dict(flat=lerp(.05+.4*w,.94,d),flatcol=f['flatcol'],opacity=1-hz)","dict(flat=lerp(.05+.4*w,.70,d),flatcol=(lerp(.46,.13,d),lerp(.60,.015,d),lerp(.78,.03,d)))")
# the insert
rep("W_=(-130,-5,-89,100)","W_=(-72,-42,-69,104)")
rep("armR=W_[0]+w,foreR=W_[1]+w*.8,h_compass=W_[2]-w,armL=W_[3]-w,foreL=16,crest=-8)","armR=W_[0]+.4*w,foreR=W_[1]+.4*w,h_compass=W_[2]-.8*w,armL=W_[3]+.3*w,foreLo=20+2.2*w,crest=-8)")
rep("h_compass=lerp(W_[2],64,a),armL=lerp(W_[3],9,a),foreL=lerp(16,4,a))","h_compass=lerp(W_[2],15,a),armL=lerp(W_[3],9,a),foreLo=lerp(20,4,a))")
rep("fc,True,hf=1.16,back='tower_back',front='tower_front',d='assets/cut/s10/',parts_fx","fc,True,hf=1.16,parts_fx")
# defenders stand on their tower; hats get the aged edge
rep("('sol_green',-342,","('sol_green',-358,")
rep("    sh=dict(z=235,**FX(t,.95,shadow=.3","    sh=dict(z=235,edge=.85,**FX(t,.95,shadow=.3"); rep("anchor=(.5,.74),z=235,**FX","anchor=(.5,.74),z=235,edge=.85,**FX")
rep("dm.shell_fill(S,3600,x=-VSH*R,screen=True,","dm.shell_fill(S,3600,x=-VSH*R,screen=True,edge=.85,")
# rabbits: shadows under the soles, the noise of the horn in front of its mouth
rep("contact(S,x+dx,g+2,w_,16,.42 if dx!=10 else .22,z=z)","contact(S,x+dx,g-(6 if dx!=-385 else 11) if dx!=10 else g+2,w_,16,.5 if dx!=10 else .22,z=z)")
rep("S.rabbit_spear.draw(x-385,g-3,","S.rabbit_spear.draw(x-385,g+1,")
rep("blast(S,hx-168,hy-216,z)","blast(S,hx-150,hy-248,z)")
a=s.index("        g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=4.4"); b=s.index("    S.draw2d(f,key='blast'"); s=s[:a]+'''        for wd,col in((8.,0xFF2A1612),(4.2,0xFFF0E2BE)):
            g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=wd,Color=col)
            for a in(-34,0,34): r=math.radians(180+a); c.drawLine(44+16*cos(r),16*sin(r),44+(46 if a else 56)*cos(r),(46 if a else 56)*sin(r),g)
'''+s[b:]
rep("for f in('easel_back','easel_A','easel_B','ftower_front','ftower_back',","S.tex(TWR)\n    for f in('easel_back','easel_A','easel_B',")
open(f,'w',encoding='utf-8').write(s)
