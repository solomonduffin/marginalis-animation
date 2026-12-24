"""director 00:03: the Fool 2 s in three poses, the small torn hole; the red hat clearer. Applied once; do not run again"""
f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
rep("CUT0,CUT1=13.125,14.875","CUT0,CUT1=13.0,15.0"); rep("(13.125,14.),","(13.0,14.),")
# ---- the insert: command, nothing, he shakes the Compass, his face drops
a=s.index("    if v<.875: n=int(v*8+1e-6); w=(0,16"); b=s.index("    ll=dict(shadow=.4,shadow_blur=11")
s=s[:a]+'''    n=int(v*8+1e-6); sw=None
    if n<4: ps=dict(root=(0,0,0) if n!=1 else (3,8,-8),torso=(4,-5,-4,-4)[n],head=(4,-9,-7,-7)[n],crest=(8,-14,-8,-8)[n],armR=-72,foreR=-42,h_compass=-69,armL=(40,84,80,80)[n],foreLo=(78,6,10,9)[n]); fc='smug' if n<1 else 'angry'; sw=None if n<1 else {'mouth':'o','eyes':'wide'}      # look at me!
    elif n<8: ps=dict(torso=-4+(n-4),head=(-7,-3,0,4)[n-4],crest=(0,4,10,16)[n-4],armR=-72+3*(n-4),foreR=-42,h_compass=-69,armL=(80,78,66,48)[n-4],foreLo=(9,10,16,24)[n-4]); fc=('blank','shock','blink','worry')[n-4]; fc='shock' if n==4 else fc      # nothing happens
    elif n<13: q=1 if n%2 else -1; ps=dict(root=(1.5*q,0,-3*(n%2)),torso=3,head=7+2*q,crest=14*q,armR=-60+7*q,foreR=-58-9*q,h_compass=-66+24*q,armL=26,foreLo=58-6*q); fc='concentrate'; sw={'eyes':'right','brows':'angry'}      # is it broken? he shakes it
    else: a=(.5,.95,1.05)[min(n-13,2)]; ps=dict(root=(2*a,0,0),torso=5*a,head=13*a,crest=24*a,armR=lerp(-60,-14,a),foreR=lerp(-58,-12,a),h_compass=lerp(W_[2],15,a),armL=lerp(26,9,a),foreLo=lerp(58,4,a)); fc='sad'; sw={'eyes':'down'} if n>13 else None
'''+s[b:]
rep("add(dangle(R,1.2 if v<.875 else .4,1.5),ps),fc,True,hf=1.16,parts_fx=dict(crown=dict(glint=.5)),swap={'eyes':'down'} if v>=1.25 else None)","add(dangle(R,1.2 if n<4 or 8<=n<13 else .4,1.5),ps),fc,True,hf=1.16,parts_fx=dict(crown=dict(glint=.5)),swap=sw)")
rep("((234,252,126,.625),(330,252,126,.75))","((234,252,126,.5),(330,252,126,.625))"); rep("if v<.375 else (-.55,-.6)","if v<.25 else (-.55,-.6)")
rep("c_=smoother(clamp((u-.7)/1.05))","c_=smoother(clamp((u-.85)/1.1))")
rep('"""13.25-14.875. The Fool on his tower, crown on, Compass held up high: look at me! The last house with open eyes looks at him, and shuts them. His face drops."""','"""13.0-15.0. The Fool on his tower, crown on, Compass up: look at me! The last house with open eyes looks at him, and shuts them. He waits; he shakes the Compass; his face drops."""')
# ---- the small torn hole in the wide shot
a=s.index("    flare=(1+.8*prog"); b=s.index("    ftower(S,R,x,y,k_,3000,"); s=s[:a]+'''    fl_=prog(p,11.875,12.0)*(1-prog(p,12.6,13.0)); k=(1-.5*d)*(.8+.8*fl_+.12*sin(p*7.3)); X,Y=x-112,y-104; rr=44*(1+.14*fl_)
    S.points([[X,Y]],[[360+150*fl_,360+150*fl_]],(.50,.26,.95,.40*k),z=3000,blend='add')
    if not getattr(S,'cpu',0):
        if S.w10 is None: S.w10=_mod('s11_w10','scenes/s10/world.py')
        sx,sy=S.project(X,Y,3000); x0,y0=sx/S.cam[3]+S.cam[0],sy/S.cam[3]+S.cam[1]      # the same place on the screen, given for depth 0
        with S.group(keep=True) as g: S.w10.rift(S,x0,y0,rr*1.75,side=1.)
        with S.group(keep=True) as h: S.w10.tear(S,x0,y0,rr,R,.85,5,g)
        S.layer(h,tint=(1-.30*d,1-.52*d,1-.42*d))
'''+s[b:]
# ---- the Marotte: everything one pose earlier, then back
rep("WIDE=[(10.5,-540,508),(10.875,-390,508),(11.25,-240,508),(11.625,-80,508),(12.0,62,508)","WIDE=[(10.375,-540,508),(10.75,-390,508),(11.125,-240,508),(11.5,-80,508),(11.875,62,508)")
rep("wide=q>=10.5;","wide=q>=10.375;"); rep("if wide and q>=12.0:","if wide and q>=11.875:")
rep("[(12.,'worry'),(12.125,'us'),(12.25,'blink'),(12.375,'shock'),(12.5,'wonder'),(CUT1,'sad'),(15.,'happy'),(15.125,'delight')]); flip=q>=12.375; th=.45 if 12.25<=q<12.375 else 1.","[(11.,'worry'),(12.,'us'),(12.125,'blink'),(12.25,'shock'),(12.375,'wonder'),(CUT1,'sad'),(15.125,'happy'),(15.25,'delight')]); flip=q>=12.25; th=.45 if 12.125<=q<12.25 else 1.")
rep("        if 12.375<=q<CUT0: ear=26; lean=(4,-7,-15,-17,-17,-16,-17)[min(6,int((q-12.375)*8+1e-6))]; up=(10,0,0,0,0,0,0)[min(6,int((q-12.375)*8+1e-6))]","        if 12.25<=q<CUT0: ear=26; lean=(4,-7,-15,-17,-17,-16,-17)[min(6,int((q-12.25)*8+1e-6))]; up=(10,0,0,0,0,0,0)[min(6,int((q-12.25)*8+1e-6))]")
# ---- one gag at a time: the horn only blows the hat off; the carrier starts, then is delighted by the laughing man
rep("BLAST=(2.625,3.5)       # the horn rabbit walks backwards and blows into the face of the first carrier","BLAST=(99.,99.5)       # (not used now: the horn rabbit turned round and blew at the first carrier)")
rep("hit=2.75<=p<3.5;","hit=1.875<=p<2.375;"); rep("[int((p-2.75)*8+1e-6)] if hit else 0)","[int((p-1.875)*8+1e-6)] if hit else 0)")
rep("if 3.5<=p<3.875: pa=dict(root=(3,0,0),head=8,earL=10,earR=4,legL=4,legR=-4)","if 2.875<=p<3.875: pa=add(w(.0,1.5,1.25),dict(head=-15,earL=60,earR=52))      # he looks up at the laughing man")
rep("(2.75,'shock'),(3.,'blink'),(3.125,'shock'),(3.375,'blink'),(3.5,'angry'),(4.25,'smug')","(1.875,'shock'),(2.25,'blink'),(2.375,'shock'),(2.75,'blink'),(2.875,'happy'),(3.875,'smug')")
rep("(2.75,'shock'),(3.5,'scared'),","(1.875,'shock'),(2.75,'scared'),"); rep("(1 if 2.6<p<3.6 or 3.8<p<4.4 else .15)","(1 if 1.8<p<2.8 or 3.6<p<4.4 else .15)")
# ---- the man in the red hat
rep("q=clamp((p-2.5)/.5); x=lerp(GX+(6,16,22,22,20)[min(4,j)],-300,q); y=lerp(GY,330,q)","q=clamp((p-2.125)/.375); x=lerp(GX+(6,16,20,20,20)[min(4,j)],-306,q); y=lerp(GY,316,q)")
rep("elif j<4: po=","elif j<5: po="); rep("elif j<8: w=(0,-3,-5,-4)[j-4]","elif j<9: w=(0,-3,-5,-4)[j-5]"); rep("if 0<=j<8 and j%2==0: wind(S,GX-22+(0 if j<2 else 6*j),GY-GH*.90,z-5)","if 0<=j<9 and j in(0,1,3,5,7): wind(S,*( (GX-24,GY-GH*.90) if j<2 else (x-2,y-GH*k-16-4*(j%4))),z-5)")
rep("SX,SY=-178,318","SX,SY=-164,322"); rep("S.snail.draw(SX+26,SY-60-15*u,58,","S.snail.draw(SX-3,SY-52-15*u,60,")
open(f,'w',encoding='utf-8').write(s)
