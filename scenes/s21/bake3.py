"""riders' mask, then the empty picture: no boat, no riders (clean.png)"""
from lib21 import *
from bake2 import ss
E=np.asarray(Image.open(F+'E.png').convert('RGB')).astype(np.float32); G=cv2.GaussianBlur(E,(0,0),.9); lum=G@np.array([.3,.59,.11],np.float32); sat=G.max(-1)-G.min(-1)
mm=lambda n: np.asarray(Image.open(F+'m_'+n+'.png')).astype(np.float32)/255
GAP=np.maximum(poly([(376,462),(412,470),(432,485),(430,565),(415,568),(404,520)],1),poly([(468,583),(578,583),(572,650),(430,648),(425,600)],1))
FEATH=poly([(684,338),(688,308),(735,292),(740,306),(706,338)],1)*ss(lum,88,120); ARM2=poly([(526,374),(546,374),(604,384),(604,402),(560,394),(530,388)],1.)*ss(lum,78,98)
if __name__=='__main__':
    P1=np.maximum.reduce([sam('r1'),sam('h1'),sam('body1'),GAP]); P2=np.maximum.reduce([sam('r2'),sam('h2'),sam('rump2'),FEATH,ARM2]); FO=np.maximum(sam('foot'),sam('birds')); FA=sam('falcon')
    for n,m in dict(P1=P1,P2=P2,FO=FO).items(): Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).save(F+'m_'+n+'.png')
    hole=np.maximum.reduce([grow(np.maximum.reduce([P1,P2,FO,FA]),7),poly([(275,325),(392,318),(392,400),(280,400)]),poly([(520,370),(610,370),(610,410),(520,400)]),poly([(690,345),(684,300),(742,288),(745,310)]),poly([(845,540),(895,520),(895,560),(850,570)]),poly([(330,600),(870,560),(870,632),(700,618),(650,648),(560,640),(330,650)])])
    a=lama(E,hole,1400); show('clean_r.png',a,(40,200,1140,760),1.6)
    WF=poly([(700,1090),(780,1150),(930,1285),(1090,1330),(1760,1338),(2060,1290),(2300,1190),(2400,1225),(2500,1250),(2470,1275),(2350,1285),(2330,1330),(2200,1340),(2100,1352),(1950,1380),(1800,1415),(1700,1430),(1500,1375),(960,1420),(960,1330),(640,1210)])
    B=mm('boatall'); hb=np.maximum.reduce([grow(B,11),WF,poly([(1230,880),(1240,750),(2010,740),(2100,730),(2100,760),(2230,790),(2230,1100),(1000,1100),(1040,900)])]); hb[:736]=0; hb[736:800]=np.maximum(grow(B,8),0)[736:800]
    b=lama(a,hb,1500); Image.fromarray(b.astype(np.uint8)).save(F+'clean.png'); show('clean_s.png',b,s=.68); show('hole.png',over(b,np.full_like(b,(255,0,0)),hb*.5),s=.4)
