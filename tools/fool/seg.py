import json,urllib.request,numpy as np,cv2
from PIL import Image
I='research/raw/cards/deck_knave_nooses.jpg'; K=lambda x,y:[int(x*1.8+280),int(y*1.8+180)]
def call(j): return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/cut',json.dumps(j).encode()),timeout=200).read())
jobs={
 'body':dict(box=K(75,120)+K(910,1880),pos=[K(520,600),K(240,750),K(350,650),K(490,1300),K(560,1500),K(440,1730),K(470,860),K(660,620),K(600,1660),K(470,340),K(540,200)],neg=[K(300,1500),K(700,1500),K(850,400),K(300,300),K(650,480)]),
 'marotte':dict(box=K(665,405)+K(850,1660),pos=[K(735,540),K(750,1000),K(750,1500),K(740,450)],neg=[K(650,700),K(810,900),K(830,650)]),
}
for n,j in jobs.items():
    r=call(dict(src=I,out=f'assets/cut/fool/_{n}.png',border=0,refine=False,keep=3,**j)); print(n,r)
