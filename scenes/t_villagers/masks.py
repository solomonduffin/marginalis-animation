"""Step 1: figure masks (SAM) for the villagers. python scenes/t_villagers/masks.py [names]"""
import sys,os,json,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path.insert(0,R+'/tools')
from cut import call
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
W='research/raw/people/weltchronik_'; T='assets/cut/_tmp/vil/'
F=dict(  # file, box, pos, neg
 pointer=('manna',(1440,1380,1990,3000)), orange=('log_hut',(1480,570,2035,1705)), yellow=('golden_image',(3230,1080,4100,2465),[(3700,1650),(3700,2020),(3450,2250),(3770,2250),(3750,2400),(3950,1200),(3350,2440)]), green=('golden_image',(2270,1200,2850,2390)),
 fright=('grapes_giant',(1290,1160,1965,2580),[(1500,1500),(1480,2050),(1350,2400),(1590,2400),(1450,1700),(1440,2540)]), astro=('astronomer',(45,310,1060,1700)), redlady=('temple',(2230,940,2860,2460)), overseer=('slavery',(40,295,590,1495)),
 pilgrim=('kneeling_brothers',(160,235,800,1720)), pinkrobe=('two_walkers',(775,250,1440,1625)), hod=('slavery',(480,430,900,1490)), mason=('babel',(1820,2260,2380,3440)), crank=('miller',(530,150,1200,1960)),
 trumpink=('grapes_giant',(2170,915,2795,2590),[(2550,1100),(2600,1200),(2400,1500),(2300,2000),(2280,2400),(2700,1320),(2700,1770),(2480,1050)]), trumred=('grapes_giant',(3360,1040,4000,2620)), sol1=('soldiers',(230,4310,985,6010)), sol4=('soldiers',(2030,4340,2750,6010),[(2330,4550),(2300,5000),(2300,5300),(2200,5700),(2400,5700),(2270,4870)]),
 crownL=('adam_working',(1715,410,2390,1520)), crownR=('adam_working',(2470,345,3115,1540)), kblue=('fire_worship',(300,325,920,1545)), kred=('fire_worship',(65,360,590,1545)), kdark=('fire_worship',(670,360,1290,1575)), kgreen=('fire_worship',(990,395,1690,1560)), kbeard=('golden_image',(430,1355,1060,2365)), hoist=('babel',(1990,545,2745,1760)), pomhat=('golden_calf',(140,300,560,480)))
def go(n):
    f,b=F[n][:2]; r=call('cut',dict(src=W+f+'.jpg',box=list(b),out=T+n+'_m.png',border=0,keep=1,holes=.0005,**({'pos':F[n][2]} if len(F[n])>2 else {}))); print(n,r.get('score'),r.get('w'),r.get('h'),r.get('error'))
if __name__=='__main__':
    [go(n) for n in (sys.argv[1:] or F)]
