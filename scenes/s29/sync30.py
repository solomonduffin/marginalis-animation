"""python scenes/s29/sync30.py : takes the flight of s30 as it is now into scenes/s29/flight0 and puts the changes of s29 back in. All of them act before second 0 only, so that the picture at 0 is the first picture of s30:
 the camera is thrown back from close by and rolls; the king stands at the right (where he stood in the near picture), is swept to the middle and reaches; his statue is hoisted by its porters behind him; who comes out of the hole grows, nobody fades in
python scenes/s29/sync30.py FOLDER takes another state of the flight, for example out/versions/s30_v3r1/flight"""
import shutil,sys,glob,os
a,b=(sys.argv[1].rstrip('/')+'/' if len(sys.argv)>1 else 'scenes/s30/flight/'),'scenes/s29/flight0/'
def put(f,R):
    s=open(a+f,encoding='utf8').read()
    for o,n in R: assert s.count(o)==1,(f,s.count(o),o[:80]); s=s.replace(o,n)
    open(b+f,'w',encoding='utf8',newline='\n').write(s)
for f in map(os.path.basename,glob.glob(a+'*.py')):
    if f not in('bake.py','pack.py','ready.py','tune.py','flight.py','places.py'): shutil.copy(a+f,b+f)
put('flight.py',[('def cam(t):\n    s,u,y=CS(t),','''def pose_n(t):      # s29: poses before second 0: -7 .. 0
    return int(math.floor(t*8+1e-6)) if t<0 else 0
def sweep(n):       # s29: how far to the right of his place he still is (his own heights)
    return {-7:.62,-6:.62,-5:.46,-4:.17,-3:.03,-2:-.02}.get(n,.62 if n<-7 else 0.)
def cam(t):      # s29: before 0 the blast throws us back from close by
    s,u,y=CS(t)-(.44*(min(-t,.9)/.83)**1.5 if t<0 else 0.),'''),
 ('def bank(t):\n','def bank(t):\n    if t<0: return -8.*(min(-t,.83)/.83)**1.3+(2.2*math.exp(t*0-(t+.83)*4.)*math.sin((t+.83)*34) if t>-.83 else 0)*min(1,-t*4)\n'),
 ("return dict(s=s,u=u,y=y+max(0,float(height(np.array(s),np.array(u)))*.6),X=float(X),Z=float(Z),yaw=yaw,pitch=CP(t))","return dict(s=s,u=u,y=y+max(0,float(height(np.array(s),np.array(u)))*.6),X=float(X),Z=float(Z),yaw=yaw,pitch=CP(t)-(5.5*math.sin(math.pi*min(1.,-t/.66)) if t<0 else 0.))      # s29: it looks down to the thieves of the statue for a moment"),
 ("SY(t)\n    return s,u,y","SY(t)\n    if t<0: y+=(.10,.30,.52,.62,.60,.42,.20,0.)[7+max(-7,pose_n(t))]*(1 if t<-.01 else 0)      # s29: the porters hoist it\n    return s,u,y")])
put('places.py',[("if p>=m[0]-1e-6][-1]","if max(p,0.)>=m[0]-1e-6][-1]"),
 ("f=lambda:CF.fool(S,x2,y2+.10*k,h,t,REACH,'shock',flip=True,look='right',wind=1.,seed=3)","f=lambda:before0(S,x2,y2,k,h,t) if t<0 and F.pose_n(t)<0 else CF.fool(S,x2,y2+.10*k,h,t,REACH,'shock',flip=True,look='right',wind=1.,seed=3)"),
 ("k=W.foc/z2; h=1.36*k; w=1.9*k\n","k=W.foc/z2; h=1.36*k; w=1.9*k; x2=x2+F.sweep(F.pose_n(t))*k if t<0 else x2\n"),
 ("*np.clip(age*25,0,1)*","*(np.clip(age*25,0,1) if t>=0 else 1.)*"),
 ("ro=an*0+np.sin(h(6)*50","gr=np.clip(age*7,.12,1) if t<0 else 1.; ro=an*0+np.sin(h(6)*50"),
 ("w=r.h[i]*r.asp[i]*np.where(h(6)<.5,-1,1);","w=gr*r.h[i]*r.asp[i]*np.where(h(6)<.5,-1,1);"),
 ("up=(up*co+ri*si)*r.h[i][:,None],uv=r.uv[i]","up=(up*co+ri*si)*(gr*r.h[i])[:,None],uv=r.uv[i]"),
 ("def fool_place(S):","""def before0(S,x,y,k,h,t):
    \"\"\"s29: hands on the head at the right, as before the sun flew past; the blast takes him off his feet; spun once round he comes to stand and throws his hand after the statue\"\"\"
    n=F.pose_n(t); y=y+.10*k
    if n<=-6: return CF.fool(S,x,y,h,t,'HEAD','shock',look='left',wind=1.,seed=3)
    if n==-5: return CF.fool(S,x,y-.09*k,h,t,{**CF.P['HEAD'],'pose':'HEAD','lean':14,'hL':(-24,-330),'hR':(62,-318)},'shock',rot=-17,look='right',wind=1.,seed=3)      # off his feet
    if n==-4: return CF.fool(S,x,y-.07*k,h,t,'BACKHEAD','shock',rot=9,wind=1.,seed=3)      # spun round: his back
    u={-3:0.,-2:.6,-1:.92}[n]; g=lambda a,b:a+(b-a)*u
    return CF.fool(S,x,y,h,t,{**REACH,'hL':(g(-96,-200),g(-262,-236)),'zL':g(2.6,4.6),'aL':g(-20,-52),'lean':g(4,-14)},'shock',flip=True,look='right',wind=1.,seed=3)
def fool_place(S):""")])
s=open(b+'w3d.py',encoding='utf8').read(); open(b+'w3d.py','w',encoding='utf8',newline='\n').write(s.replace('near=smoothstep(.35,1.0,d)','near=smoothstep(.80,.84,d)').replace('near=smoothstep(.80,1.05,d)','near=smoothstep(.80,.84,d)')); print('ok')      # no half transparent paper close to the lens
