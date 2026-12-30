import json,sys; sys.path[:0]=['scenes/s40']; import loop
old=json.load(open('scenes/s40/cues_v3.json',encoding='utf-8')); T1=loop.T1; D=T1-8.0; at=lambda z:next(t/1000 for t in range(8300,20000) if loop.Z(t/1000)>=z); L=2.343; TG,E=loop.TG,18.75   # E: the dark has closed round the gold (18.5 to 18.95)
o=[]
for c in old:
    if c['t']<4.5 and c['s'] not in('amb_wind_slow_howl','syn:flat','syn:swell'): o.append(c)
    if c['t']>=8.0:
        c=dict(c); t=c['t']+D
        if c['s'] in('mute','hold'): continue                    # version 3 cut to black here; now the dark closes slowly
        if t<18.8: t=18.72+(t-18.525)*.75                         # the first rings are seen from 18.72 on
        c['t']=round(t,3); o.append(c)
G=lambda t,rate,g,key,pan=0,l=2.0: {"t":round(t,2),"s":"bell_glass","g":g,"hit":.163,"in":.13,"len":l,"rate":rate,"r":.6,"pan":pan,"rev":.2,"key":key,"note":"large glass bell"}
o+= [{"t":-.1,"s":"amb_wind_slow_howl","g":-20,"in":20.23,"len":round(E+.1,2),"a":.7,"r":.3,"rate":.7,"lp":1400,"bus":"amb","env":[[0,-3],[2.9,-2],[4.1,2],[4.4,-6],[7.6,-4],[8.4,-8],[11,-3],[TG,-2],[E,-24]],"note":"ONE PLACE: the night air of s39 blows on, the same recording from the same second. Softer inside the red room, nearly still while the window hangs"},
 {"t":-.4,"s":"syn:flat","g":-21,"k":{"d":round(E+.4,2),"f":98.,"g":[1,.5,.45]},"len":round(E+.4,2),"a":.8,"r":.3,"bus":"music","env":[[0,0],[1.5,1],[3.2,2],[4.4,-1],[9,0],[TG,0],[E,-24]],"note":"the window hums: low G with its octave and D"},
 {"t":5.8,"s":"syn:gongrev","g":-17,"k":{"d":1.9},"len":1.9,"r":.05,"env":[[0,-6],[1.9,0]],"note":"the walls of the room come back and close BEHIND the window: metal that sounds backwards"},
 G(7.7,.488,-15,"THE ROOM IS BEHIND THE WINDOW"),
 {"t":8.35,"s":"syn:stars","g":-24,"k":{"d":1.6,"n":20,"seed":421,"lo":16,"hi":48},"rev":.2,"env":[[0,-8],[1.2,0],[2.6,-10]],"note":"the middle of the window opens: the red room"},
 {"t":8.7,"s":"syn:outsider","g":-18,"k":{"d":round(E-8.7+1,2),"shep":2.2},"len":round(E-8.7,2),"a":1.2,"r":.3,"bus":"music","env":[[0,-8],[2,-3],[TG-8.7,0],[E-8.7,-26]],"note":"THE LOOP: a tone that rises for ever and is never any higher, because it is always the same window. One piece, slow"},
 {"t":12.6,"s":"syn:swell","g":-16,"k":{"d":round(E-12.6,2),"f":49.},"len":round(E-12.6,2),"env":[[0,2],[2,0],[TG-12.6,0],[E-12.6,-26]],"a":.4,"r":.3,"bus":"music","note":"the organ opens while all bends into the spiral; it goes out with the glass"},
 {"t":round(TG,2),"s":"syn:stars","g":-19,"k":{"d":1.7,"n":46,"seed":424,"lo":10,"hi":40},"rev":.25,"env":[[0,-4],[.6,0],[1.9,-12]],"note":"THE PANES GO OUT one after the other, the gold stays"}]
for n,z,rate,g,key,pan in((0,1.39,.732,-17,'the gold front of the red room leaves the picture: we are in it',-.2),(1,2.6,.976,-17,'through its door: the window again',.2),(2,1.39+L,1.22,-18,'the next room, now bent',-.25),(3,2.6+L,1.464,-18,'the next rim, now a spiral',.25)): o.append(G(at(z),rate,g,key,pan,1.8))
for z,s in((1.39,422),(2.6,423)): t=at(z); o.append({"t":round(t-1.1,2),"s":"syn:gust","g":-20,"k":{"d":1.7,"seed":s,"lo":90,"hi":1300,"peak":.65},"pan":[[0,0],[1.7,0]],"note":"something large and golden goes past, slowly"})
o.sort(key=lambda c:c['t']); open('audio/cues/s40.json','w',encoding='utf-8',newline='\n').write('[\n'+',\n'.join(json.dumps(c,ensure_ascii=False) for c in o)+'\n]\n'); print(len(o),[ (c['t'],c.get('key','')) for c in o if c.get('key')])
