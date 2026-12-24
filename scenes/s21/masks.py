from lib21 import *
B=dict(tree=[1915,60,2782,720],boat=[640,735,2675,1395],lady=[1700,790,2010,1225],flut=[1430,835,1700,1325],orange=[1350,840,1480,1220],blue=[1030,850,1320,1225],boatman=[2005,785,2225,1185],pole=[2040,725,2095,1010],r1=[290,290,515,630],h1=[225,405,600,650],r2=[525,300,740,630],h2=[505,385,870,645],foot=[860,400,1080,625],barn=[1010,220,1680,570],castle=[1900,60,2460,640],wood=[40,45,790,560],bridge=[40,560,1370,1370],stork=[2500,765,2580,895],jug=[1185,915,1290,1010],bottle=[1660,1210,1765,1340],swanpole=[1025,1200,1190,1410])
if __name__=='__main__':
    im=P(); 
    for n,b in B.items(): sam(n,b)
    t=[]
    for n,b in B.items():
        m=sam(n); x0,y0,x1,y1=[int(v) for v in(max(0,b[0]-30),max(0,b[1]-30),b[2]+30,b[3]+30)]; o=over(np.full_like(im,(255,0,255)),im,m)[y0:y1,x0:x1]; s=min(470/o.shape[1],400/o.shape[0]); o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); q=np.zeros((400,470,3),np.float32); q[:o.shape[0],:o.shape[1]]=o[:400,:470]; q=q.astype(np.uint8); cv2.putText(q,n,(5,20),0,.6,(255,255,0),2); t.append(q)
    while len(t)%5: t.append(np.zeros((400,470,3),np.uint8))
    show('masks.png',np.vstack([np.hstack(t[i:i+5]) for i in range(0,len(t),5)]))
