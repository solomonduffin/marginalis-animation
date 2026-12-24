"""Version 2 (24 December, after Solomon's first critique). Own drawing, no new source.
  python scenes/s04/bake_v2.py paint    flower and child hand in hand, the child waving, the child smiling (brush of bake_figs.py) -> assets/cut/s04/v2_*.png
  python scenes/s04/bake_v2.py hands    his right hand, large: closed, loosening, open (pen and skin of scenes/t_arm/build_fist.py) -> assets/cut/s04/rh_*.png
  python scenes/s04/bake_v2.py torn     the grey child, its hand parted from its sister's -> assets/cut/s04/pg_D_torn.png"""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
def paint():
    g=globals(); src=open(os.path.join(HERE,'bake_peak.py'),encoding='utf-8').read(); src=src[:src.index("if 'wall' not in sys.argv")].replace("elif mouth=='wob'","elif mouth=='smile': k.line([(mx-30,y0-10),(mx-14,y0+5),(mx+2,y0+8),(mx+18,y0+4),(mx+32,y0-12)],mc,9,8)\n    elif mouth=='wob'"); exec(compile(src,'peak','exec'),g)
    FT={'C':(-338.,100.,.236),'D':(-268.,98.,.172)}; SX={'C':62,'D':82}; J=(-301.,-14.)      # places on the wall as in FIG of scene.py; J: where the two hands meet
    def aim(kind,side,bend,short):
        fx,fy,s=FT[kind]; dx,dy=(J[0]-fx)/s-side*SX[kind],(J[1]-fy)/s+840; d=math.hypot(dx,dy)-short; m=math.degrees(math.atan2(dy,dx)); l=d/2/math.cos(math.radians(bend)); return m+bend,m-bend,l,l
    def fig2(name,kind,L,Q,n,seed,big=1.):
        k=Ink(seed); c={'C':RD,'D':OC}[kind]; sx=SX[kind]; k.line([(GX,262),(GX,190)],c,34); body(k,kind)
        for s,(a1,a2,l1,l2),b in((-1,L,1.),(1,Q,big)):
            x,y=GX+s*sx,290; ex,ey=x+math.cos(math.radians(a1))*l1,y+math.sin(math.radians(a1))*l1; hx,hy=ex+math.cos(math.radians(a2))*l2,ey+math.sin(math.radians(a2))*l2; k.line([(x,y),(ex,ey),(hx,hy)],c,28,20); hand(k,hx,hy,a2,n,c,l=80*b,w=13*b)
        k.out('v2_'+name,flake=.38,seed=seed)
    dn=(82,88,230,210); H_D=aim('D',-1,-24,16); fig2('D_hold','D',H_D,dn,9,40); fig2('C_hold','C',(98,92,230,210),aim('C',1,26,26),7,30)
    for i,(a1,a2) in enumerate(((-28,-122),(-34,-88),(-28,-52))): fig2(f'D_wave{i}','D',H_D,(a1,a2,215,215),9,41+i,1.45)
    headp('hD_smile','D',.50,.16,1.16,1.10,'smile',0,34); b=cv2.imread(C+'pk_hD_smile.png',cv2.IMREAD_UNCHANGED); cv2.imwrite(C+'v2_hD_smile.png',b); os.remove(C+'pk_hD_smile.png')
def torn():
    """the grey child after the line has gone through: its left hand is inside, empty, a hand's breadth from the line (brush and figures of bake_grey.py)"""
    g=globals(); src=open(os.path.join(HERE,'bake_grey.py'),encoding='utf-8').read(); g['__file__']=os.path.join(HERE,'bake_grey.py'); exec(compile(src[:src.index("if 'heads' not in sys.argv")],'grey','exec'),g)
    fig2('D_torn','D',aim('D',-1,0,0,(-474,236),-34),((6,-18),(225,200)),42,9)
def hands():
    import ast; g=globals(); sys.path.insert(0,'scenes/s07'); exec('from lib import *',g)
    src=open('scenes/s07/bake_r1.py',encoding='utf-8').read(); keep=[n for n in ast.parse(src).body if (isinstance(n,ast.FunctionDef) and n.name in('av','grade','curve','fill','grain','tongue','cloth','pen')) or (isinstance(n,ast.Assign) and n.lineno<12)]; exec(compile(ast.Module(keep,[]),'r1','exec'),g)
    F=2; W0,H0,OXY=800,640,(20,100); w,h=W0*F,H0*F; SK=np.array([.915,.745,.590],np.float32); INK=np.array([.27,.17,.12],np.float32); EDGE=np.array([.72,.60,.44],np.float32); gr=grain(h,w,2.2,2); th=17.; gg=.62
    q=lambda L:[((x+OXY[0])*F,(y+OXY[1])*F) for x,y in L]
    def rothand(L,x,y,a): a=math.radians(a); return [(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)) for u,v in L]
    def draw(state):
        c=SK*np.ones((h,w,3),np.float32); al=np.zeros((h,w),np.float32)
        def ink(L,wd,seed): z=np.zeros((h,w),np.float32); pen(z,q(L),wd,seed); over(c,INK,blur(z,.8)*al)
        def lay(L,seed,pink=None,shade=None,openend=None):
            nonlocal c,al
            m=fill(h,w,q(L)); f=SK*np.ones((h,w,3),np.float32)
            if shade is not None: over(f,SK*np.array([.79,.66,.60],np.float32),blur(fill(h,w,q(shade)),7*F)*gg)
            if pink is not None: over(f,np.array([.92,.53,.42],np.float32),blur(fill(h,w,q(pink)),8*F)*.5)
            sh=np.roll(np.roll(m,5*F,0),-3*F,1)*(1-m)*al; over(c,INK*1.6,blur(sh,1.5)*.5); c=c*(1-m[...,None])+f*m[...,None]; al=np.maximum(al,m); z=np.zeros((h,w),np.float32); pen(z,q(L),th,seed,True); z*=ss(0,2,blur(al,1))
            if openend is not None: z*=1-blur(fill(h,w,q(openend)),3*F)
            over(c,INK,blur(z,.8))
        def finger(x0,y0,x1,y1,r,i,nail=True):      # curled, tip towards us, as in build_fist.py
            L=[(x0,y0-r*.72),(x0+60,y0-r*.98),((x0+x1)/2+20,(y0+y1)/2-r*1.02),(x1-34,y1-r*1.04),(x1-4,y1-r*.62),(x1+6,y1+r*.1),(x1-10,y1+r*.75),(x1-50,y1+r),((x0+x1)/2,(y0+y1)/2+r*.94),(x0+44,y0+r*.92),(x0+4,y0+r*.66),(x0-12,y0)]
            lay(L,i+3,pink=[(x1-60,y1-r*.6),(x1-10,y1-r*.6),(x1-6,y1+r*.6),(x1-60,y1+r*.6)],shade=[(x0,y0+r*.3),(x1-60,y1+r*.4),(x1-60,y1+r),(x0,y0+r)]); jx=(x0+x1)/2+16
            ink([(x0+14,y0-r*.44),(x0+44,y0-r*.40),(x0+50,y0+r*.06),(x0+18,y0+r*.16)],7,i+20); ink([(jx,y0-r*.62),(jx+8,y0-r*.2),(jx+3,y0+r*.2)],7,i+30); ink([(x1-46,y1-r*.55),(x1-36,y1-r*.1),(x1-44,y1+r*.35)],8,i+40)
        def long(x,y,l,r,a,i):      # stretched, seen from the side of the palm
            T=lambda P:rothand(P,x,y,a); lay(T([(-40,-r*.9),(l*.25,-r*.98),(l*.5,-r*.90),(l*.78,-r*.92),(l*.93,-r*.66),(l,-r*.05),(l*.94,r*.62),(l*.78,r*.88),(l*.5,r*.86),(l*.25,r*.96),(-40,r*.9)]),i+3,pink=T([(l*.72,-r*.6),(l*.96,-r*.5),(l*.96,r*.5),(l*.72,r*.6)]),shade=T([(0,r*.25),(l*.9,r*.3),(l*.9,r),(0,r)]))
            for k,f in enumerate((.36,.66)): ink(T([(l*f-3,-r*.55),(l*f+5,-r*.05),(l*f-2,r*.5)]),8,i+20+k)
        if state=='fist':
            lay([(92,150),(128,96),(196,66),(262,84),(350,100),(440,122),(494,176),(504,250),(494,330),(452,392),(380,416),(300,418),(236,404),(186,356),(146,290),(108,222)],1,shade=[(150,250),(210,300),(300,400),(230,410),(170,340)])
            for i,v in enumerate(((236,384,452,392,30),(214,326,494,330,34),(206,262,514,258,36),(214,196,508,184,36))): finger(*v,i)
            TH=[(150,170),(190,122),(252,100),(330,98),(394,104),(426,124),(428,154),(396,172),(322,176),(268,196),(236,240),(204,276),(168,262),(146,214)]; lay(TH,12,pink=[(262,118),(312,112),(312,160),(262,172)],shade=[(160,210),(220,200),(220,262),(180,262)]); ink([(412,124),(384,122),(376,140),(384,154),(408,154)],8,61); ink([(290,112),(299,132),(292,156)],9,62)
        else:
            half=state=='half'; PALM=[(92,150),(124,104),(190,84),(262,92),(336,104),(392,134),(420,186),(430,260),(420,332),(392,396),(334,424),(262,418),(206,384),(164,332),(126,272),(102,216)]
            if not half:
                for i,v in enumerate(((388,376,176,29,17),(404,314,232,33,8),(408,242,258,34,-2),(394,170,226,33,-13))): long(*v,i)
            lay(PALM,1,shade=[(150,250),(210,300),(300,410),(230,416),(150,320)],openend=[(372,96),(470,96),(470,430),(372,430)] if not half else None,pink=[(330,150),(400,190),(400,350),(330,390)])
            # the hollow of the palm and its two lines
            zz=blur(fill(h,w,q([(230,190),(330,180),(366,250),(340,340),(260,340),(214,270)])),16*F)*.42; over(c,SK*np.array([.80,.64,.56],np.float32),zz*al); ink([(236,150),(262,214),(262,290),(230,362)],9,71); ink([(396,214),(340,232),(286,226)],8,72); ink([(400,300),(346,306),(296,290)],8,73)
            if half:
                for i,v in enumerate(((330,392,486,398,30),(316,332,536,336,34),(312,264,560,258,36),(322,196,546,180,36))): finger(*v,i)
                T=lambda P:rothand(P,206,150,-34); lay(T([(-66,30),(-40,-30),(20,-44),(90,-40),(160,-36),(200,-18),(206,12),(182,32),(110,36),(50,52),(6,84),(-40,84)]),12,shade=T([(-40,40),(20,30),(20,80),(-30,80)]),openend=T([(-90,20),(-20,30),(0,100),(-90,110)])); ink(T([(88,-34),(97,-8),(90,28)]),9,62)
            else:
                T=lambda P:rothand(P,196,140,-62); lay(T([(-70,34),(-40,-36),(24,-46),(92,-38),(160,-38),(206,-20),(216,8),(196,30),(110,36),(56,54),(10,86),(-44,84)]),12,pink=T([(150,-24),(206,-16),(206,20),(150,28)]),shade=T([(-40,40),(100,22),(100,40),(-30,80)]),openend=T([(-90,-60),(-34,-60),(-6,100),(-90,110)])); ink(T([(98,-32),(107,-4),(100,30)]),9,62)
        d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); over(c,EDGE,(1-ss(3,6,d))*.8); wr('assets/cut/s04/rh_'+state+'.png',np.clip(c*(1+(gr-1)*.7),0,1),blur(al,.9))
    for s in('fist','half','open'): draw(s)
if __name__=='__main__': (paint if 'paint' in sys.argv else torn if 'torn' in sys.argv else hands)()
