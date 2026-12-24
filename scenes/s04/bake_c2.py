"""Round 2 of repairs: the acorn child for the close view of the sleeve, in parts that move on their own (brush of bake_figs.py / bake_grey.py, own drawing, no new source).
c2_body: the child with its left arm only | c2_stick: a painted arm, 300 units long, drawn between two points | c2_open, c2_palm, c2_fing: its hand open; closed, seen in two layers: palm and thumb go BEHIND his cuff, four fingers come over it in front
pg_D_end: the grey child of the last picture, its arm short enough to end before it touches him.   All at 2 px a unit."""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
src=open(os.path.join(HERE,'bake_grey.py'),encoding='utf-8').read(); exec(compile(src[:src.index("if 'heads' not in sys.argv")],'grey','exec'))

k=Ink2(9); k.line([(GX,262),(GX,190)],OC,34); body(k,'D'); arm(k,GX-82,300,103,86,OC,l1=200,l2=190,n=9); k.out('c2_body',flake=.24,seed=9)
k=Ink2(42); k.line([(GX,262),(GX,190)],OC,34); body(k,'D'); L=aim('D',-1,0,0,(-474,236),-34); arm(k,GX-82,300,L[0][0],L[0][1],OC,L[1][0],L[1][1],w=30,n=9,sp=138); arm(k,GX+82,300,14,-14,OC,120,115,w=30,n=9,sp=150); k.out('pg_D_end',flake=.26,seed=42)
def piece(name,w,h,fn,flake=.14,seed=77): k=Ink2(seed,w,h); fn(k); k.out(name,flake=flake,seed=seed)
def stick(k): k.line([(30,30),(180,31),(330,30)],WH,42,42); k.line([(30,30),(180,31),(330,30)],OC,31,31); [k.line([(62+i*46,20),(70+i*46,31),(60+i*46,41)],DK,6,4) for i in range(6)]
piece('c2_stick',360,60,stick)
def opened(k):      # wrist at (70,150), fingers to the right
    x,y=96,150; F=[(x+18,y-34,-46,82),(x+34,y-16,-20,104),(x+38,y+4,2,108),(x+32,y+22,23,98),(x+20,y+38,46,78)]; T=(x-4,y-36,-92,64); P=lambda c,g:[k.line([(a,b),(a+math.cos(math.radians(d))*l*.55,b+math.sin(math.radians(d))*l*.55),(a+math.cos(math.radians(d*.9))*l,b+math.sin(math.radians(d*.9))*l)],c,30+g,24+g) for a,b,d,l in F+[T]]
    k.line([(60,y),(x,y)],WH,46,54); k.ell(x+14,y,58,60,WH); P(WH,13); k.line([(60,y),(x,y)],OC,34,42); k.ell(x+14,y,47,49,OC); P(OC,0)
    for a,b,d,l in F[1:]: k.line([(a+8,b-13),(a-26,b-9)],DK,5,3)
piece('c2_open',280,300,opened)
def palm(k):      # the arm comes from above; the cuff will lie across the middle, from left to right
    k.line([(150,20),(150,92)],WH,48,60); k.shape([(74,96),(100,62),(200,62),(232,96),(232,140),(74,140)],WH); k.line([(96,130),(84,200),(110,236)],WH,44,40); k.line([(150,20),(150,92)],OC,36,48); k.shape([(84,100),(106,72),(194,72),(222,100),(222,140),(84,140)],OC); k.line([(96,130),(85,200),(110,235)],OC,31,27)
piece('c2_palm',300,280,palm)
def fing(k):
    X=[(96,150),(132,158),(168,156),(204,146)]
    for c,g in((WH,14),(OC,0)):
        for i,(x,b) in enumerate(X):
            if g==0: k.line([(x,78),(x+2,115),(x-1,b+34)],DK,38,35)
            k.line([(x,72),(x+2,112),(x-1,b+32)],c,31+g,28+g)
    for x,b in X: k.line([(x-9,112),(x+1,117),(x+11,112)],DK,5,4); k.ell(x-1,b+34,8,9,WH)
piece('c2_fing',300,240,fing)
# ---- his right hand once more (pen and skin of bake_v2.py): the open palm without its thumb, and the thumb alone, lying across the stick: the last thing that holds her
def lasthold():
    q=open(os.path.join(HERE,'bake_v2.py'),encoding='utf-8').read(); q=q[:q.index("if __name__=='__main__'")]
    def R(a,b):
        nonlocal q; assert q.count(a)==1,(q.count(a),a); q=q.replace(a,b)
    R("        if state=='fist':","        if state=='thumb': TH=[(150,170),(190,122),(252,100),(330,98),(394,104),(426,124),(428,154),(396,172),(322,176),(268,196),(236,240),(204,276),(168,262),(146,214)]; lay(TH,12,pink=[(262,118),(312,112),(312,160),(262,172)],shade=[(160,210),(220,200),(220,262),(180,262)],openend=[(120,150),(176,120),(226,300),(130,300)]); ink([(412,124),(384,122),(376,140),(384,154),(408,154)],8,61); ink([(290,112),(299,132),(292,156)],9,62)\n        elif state=='fist':")
    R("            else:\n                T=lambda P:rothand(P,196,140,-62)","            elif state!='palm':\n                T=lambda P:rothand(P,196,140,-62)"); R("for s in('fist','half','open'): draw(s)","for s in('palm','thumb'): draw(s)")
    g={'__name__':'v2','__file__':os.path.join(HERE,'bake_v2.py')}; exec(compile(q,'v2','exec'),g); g['hands']()
if 'hands' in sys.argv or len(sys.argv)<2: lasthold()
