import json
o='assets/cut/s07/'; GI='research/raw/people/weltchronik_golden_image.jpg'; TH='research/raw/fool/throne_frondenberg_coronation.jpg'
q=lambda pts:[[round(400+(x-1288)*1.638),round(y*1.647)] for x,y in pts]
jobs=[
 {"src":'research/raw/cosmos/miracles_three_moons.jpg',"box":[1758,168,2150,546],"out":o+"moon.png","border":0},
 {"src":GI,"box":[2380,838,4094,2475],"pos":[[2548,1618],[3268,1559],[3892,1559],[3346,1910],[3677,1286],[2859,1131],[2859,1300],[3830,2150]],"neg":[[3200,1000],[3400,2250],[4150,1300],[2700,2450]],"out":o+"stretcher.png","border":4,"keep":3},
 {"src":'research/raw/people/manesse_basket_hoist.jpg',"box":[1390,1330,1930,2430],"pos":[[1660,1850],[1650,2100],[1700,1650]],"neg":[[1450,1500],[1660,2350]],"out":o+"basketman.png","border":3},
 {"src":'research/raw/people/alexandre_tomb_builders.jpg',"box":[4640,560,5700,2050],"pos":[[5250,1200],[5000,800],[5350,760],[5260,1700]],"neg":[[5500,1500],[4760,1300]],"out":o+"blueman.png","border":4},
 {"src":TH,"poly":q([(1288,262),(1345,290),(1340,120),(1400,98),(1490,55),(1560,42),(1620,48),(2020,52),(2095,58),(2105,95),(2200,130),(2205,280),(2310,225),(2530,232),(2532,500),(2510,530),(2485,480),(2440,440),(2370,450),(2335,520),(2320,900),(2330,1032),(2150,1032),(2140,420),(2050,375),(1950,362),(1860,372),(1790,430),(1770,470),(1420,452),(1410,1032),(1345,1032),(1335,480),(1288,420)]),"out":o+"throne_raw.png","border":0},
 {"op":"patch","src":TH,"out":"assets/plates/s07/_throne.jpg","boxes":[],"polys":[q([(1430,455),(2140,455),(2150,1032),(1400,1032)])]},
]
json.dump(jobs,open('scenes/s07/cut2.json','w'))
