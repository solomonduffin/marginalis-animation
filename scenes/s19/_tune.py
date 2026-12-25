import sys; sys.path[:0]=['scenes/s19','scenes/s01']
import pull19 as Q, path as PT, math
print('len',Q.WL[-1]*2320,'turn at',Q.WTURN*2320, 'turn t',next(k/8 for k in range(50,90) if Q.walk(k/8)>=Q.WTURN))
for t in [6.5,6.75,7,7.125,7.25,7.375]: x,y,z=Q.flat(t); a=Q.at(Q.walk(t)); X=(a[0]-PT.FC[0])*2320; Y=(PT.FC[1]-a[1])*2320; print(t,[round(float(v),3) for v in(x,y,z)],'bottom',round(y+540/z),'snail scr',round((X-x)*z),round((Y-y)*z)) if t<Q.TN else 0
t=Q.TN; pv=None
while t<10.6:
    P=Q.cam(t); pp=lambda q:[round(float(x)) for x in PT.project(P,q)[:2]]; w=Q.walk(t); a=Q.at(w); z=PT.project(P,(*a,0))[2]
    print(round(t,3),'el',round(math.degrees(P['el'])),'az',round(math.degrees(P['az']),1),'d',round(float(P['dist']),2),'z',round(1.149/float(P['dist']),2),'tg',[round(float(x),2) for x in P['target']],'lv',[round(x,2) for x in P['leaves'][3:]],'snail',pp((*a,0)),'w',round(w*2320), 'TL',pp((0,.5,.26)),'BL',pp((0,-.5,.26)),'BR',pp((1.42,-.5,.26)),'TR',pp((1.42,.5,.26)))
    t+=.25
