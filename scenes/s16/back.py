"""python scenes/s16/back.py   when the last plaster turn is over, puts the interpolated frames back wherever no real one was made."""
import os,time; R='out/frames3d/s16/'
while not any(k in open(R+'gap.log',errors='replace').read() for k in('ALL DONE','CHUNK DONE','Error')): time.sleep(.2)
n=[f for f in sorted(os.listdir(R+'hi_tw')) if not os.path.exists(R+'hi/'+f) and not os.replace(R+'hi_tw/'+f,R+'hi/'+f)]; print('put back',n)
print('missing',[f for f in list(range(456,629))+list(range(2883,3078)) if not os.path.exists(f'{R}hi/{f:05d}.png')])
