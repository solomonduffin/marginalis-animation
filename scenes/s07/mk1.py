import json
G='research/raw/architecture/babel_getty_ms33.jpg'
def c(*q): return [[round(850+x*1.8265),round(410+y*1.8265)] for x,y in q]
def b(x0,y0,x1,y1): return c((x0,y0),(x1,y1))[0]+c((x0,y0),(x1,y1))[1]
o='assets/cut/s07/'
jobs=[
 {"op":"patch","src":G,"out":"assets/plates/s07/_wall.jpg","polys":[
   c((300,1500),(300,1870),(1000,1900),(1000,1200),(690,1200),(690,1400),(640,1700),(560,1400),(420,1390),(400,1560)),
   c((0,560),(0,760),(210,1050),(440,1080),(540,1010),(850,1065),(1080,900),(1060,560)),
   c((0,1050),(0,1900),(90,1900),(90,1100)), c((130,1600),(130,1880),(330,1880),(330,1600)) ],"boxes":[]},
 {"src":G,"box":b(310,1405,650,1845),"out":o+"tub.png","border":3,"neg":c((660,1500),(200,1700))},
 {"src":G,"box":b(965,1610,1335,1885),"out":o+"heap.png","border":3},
 {"src":G,"box":b(905,1050,1205,1455),"out":o+"load.png","border":3,"pos":c((1050,1330),(960,1390),(1150,1360)),"neg":c((900,1250),(1150,1150))},
 {"src":G,"box":b(105,215,445,865),"out":o+"pinkhat.png","border":4},
 {"src":G,"box":b(325,585,765,995),"out":o+"layer.png","border":4},
 {"src":G,"box":b(330,35,480,480),"out":o+"redbucket.png","border":4},
 {"src":G,"box":b(700,250,890,375),"out":o+"peek.png","border":4},
 {"src":G,"box":b(1055,850,1350,1700),"out":o+"greyman.png","border":4},
 {"src":G,"poly":c((497,12),(553,0),(562,280),(588,480),(608,560),(505,575),(528,300),(520,100)),"out":o+"post.png","border":0},
 {"src":G,"box":b(550,60,1140,450),"out":o+"jib.png","border":2,"pos":c((800,190),(700,240),(1070,140),(860,150)),"neg":c((780,300),(600,300))},
]
A='research/raw/people/weltchronik_ark_carpenters.jpg'; k=2049/1000
bb=lambda *v:[round(q*k) for q in v]
jobs+=[{"src":A,"box":bb(630,50,950,540),"out":o+"hammer.png","border":4},{"src":A,"box":bb(385,405,810,860),"out":o+"axeman.png","border":4},{"src":A,"box":bb(20,245,300,805),"out":o+"greencarp.png","border":4}]
json.dump(jobs,open('scenes/s07/cut1.json','w'))
