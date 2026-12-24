import json
G='research/raw/architecture/babel_getty_ms33.jpg'
def c(*q): return [[round(850+x*1.8265),round(410+y*1.8265)] for x,y in q]
json.dump([{"src":G,"poly":c((286,546),(296,540),(330,556),(352,562),(372,556),(400,540),(438,566),(442,592),(424,612),(388,614),(352,600),(340,584),(290,566)),"out":"assets/cut/s07/trowel.png","border":0},
{"src":G,"poly":c((480,60),(500,38),(540,36),(576,52),(590,84),(580,116),(552,136),(516,134),(488,112)),"out":"assets/cut/s07/pulleyL.png","border":0},
{"src":G,"box":c((1005,80),(1140,212))[0]+c((1005,80),(1140,212))[1],"pos":c((1070,110),(1100,170),(1040,170)),"out":"assets/cut/s07/pulley.png","border":2}],open('scenes/s07/cut5.json','w'))
