"""s26: the crowd of kit/flow.py with this scene's own look. Nothing in kit/ is changed on disk: four functions are read, a few numbers in them exchanged, and put back for this one process (render.py draws one scene in a process).
 1 the dark outline is half as thick   2 pale engravings and scrolls lose the yellow of their old paper and get one clear colour each instead of ochre   3 shadows fall AWAY from the light point L['at']  
 5 L["nr"]=(h0,h1,k): large = near = dark and low in colour, only its edge towards the light is bright   6 red bodies lose half their red: the strongest red is his gown
 4 L['hz']=(h0,h1,k): small = far = pale and cool, k at h0, nothing at h1"""
import inspect,zlib
from kit import flow as FL
COL=((.92,.66,.46),(1.02,.84,.58),(1.08,1.0,.86),(.64,.76,.86),(.74,.86,.64),(1.0,.82,.70),(.66,.60,.66),(.90,.70,.46),(1.05,.96,.84),(.60,.70,.72))
def _sub(fn,*R):
    s=inspect.getsource(getattr(FL,fn))
    for a,b in R:
        assert a in s,(fn,a); s=s.replace(a,b)
    exec(s,FL.__dict__)
def on():
    if getattr(FL,'_s26',0): return
    FL._s26=1; FL.TUNE_COL=COL
    _sub('_bake',('.016 if cell<200 else .011 if cell<700 else .0065','.012 if cell<200 else .0058 if cell<700 else .0030'),('|{VER}"','|s26g"'),
        ("elif e['washed']: C=np.clip(C*1.02,0,1)","""if line or e['washed'] or e['name'].split('_')[0] in('kk','cn','mask','potlid','lute','strap','stove','kasa','mirror','white','spiny','flame','cock','feather','flute','teeth','cloth','gong','straw'):
        mc=C[ins].mean(0); ml=float(mc.mean())
        if ml>.50 and float(mc.max()-mc.min())<.30:
            C=np.clip(C*((ml/np.maximum(mc,.05))**.85),0,1); tc=np.array(TUNE_COL[zlib.crc32(e['name'].encode())%len(TUNE_COL)],np.float32); C=np.clip(C*tc,0,1)
    mr=C[ins].mean(0)
    if mr[0]-mr[1]>.17: l_=(C@np.array([.299,.587,.114],np.float32))[...,None]; C=np.clip((l_+(C-l_)*.52)*np.array((.98,.96,.88),np.float32),0,1)"""),
        ("line=e['line'] or (grey<.10 and","line=e['line'] or (grey<.10 and e['name']!='hook_black' and"),('target=.40',"target=.24 if e['name'] in('hook_black','tr_jinn_green') else .44"),('C*=(vol+(1.08-vol)*B)','vol=vol+.12; C*=(vol+(1.10-vol)*B)'))
    # s29: bodies thrown out of the hole never fade in like ghosts; several places may be kept free (his face, his hand, the statue)
    _sub('rings',('np.clip(u*12,0,1)','np.ones(len(i))'),('    if keep: vx,vy=X-keep[0],Y-keep[1]; d=np.maximum(np.hypot(vx,vy),1.); e=np.sqrt(d*d+(keep[2]+.42*np.minimum(H,keep[2]*1.6))**2); X,Y=keep[0]+vx/d*e,keep[1]+vy/d*e'.strip(),'for kp in ([] if not keep else keep if isinstance(keep[0],(tuple,list)) else [keep]): vx,vy=X-kp[0],Y-kp[1]; d=np.maximum(np.hypot(vx,vy),1.); e=np.sqrt(d*d+(kp[2]+.42*np.minimum(H,kp[2]*1.6))**2); X,Y=kp[0]+vx/d*e,kp[1]+vy/d*e'))
    a_='r=mix(vec3(l2),r,sat)*fC.rgb;'; assert a_ in FL._FS; FL._FS=FL._FS.replace(a_,'r=mix(vec3(l2),r,sat*clamp(.30+.75*max(fC.r,max(fC.g,fC.b)),0.,1.))*fC.rgb;')
    _sub('_emit',("J[:,4]+=u*.035; J[:,5]+=u*.055","al=L.get('at'); q_=None if al is None else cam_(S,np.array([al[0]],float),np.array([al[1]],float),np.array([0.])); dx_,dy_=(np.full(len(I),.55),np.full(len(I),.85)) if q_ is None else (I[:,4]-q_[0][0],I[:,5]-q_[1][0]); m_=np.maximum(np.hypot(dx_,dy_),1); u=np.minimum(u*.085,24*S.ss); J[:,4]+=u*dx_/m_; J[:,5]+=u*dy_/m_"))
    _sub('draw_',("    tint=np.broadcast_to(np.asarray(tint,float),(n,3));","    if 'hz' in L: a_,b_,k_=L['hz']; haze=np.maximum(haze,k_*np.clip(1-(h-a_)/(b_-a_),0,1)**1.2)\n    tint=np.broadcast_to(np.asarray(tint,float),(n,3))\n    if 'nr' in L: a_,b_,k_=L['nr']; q_=k_*np.clip((h-a_)/(b_-a_),0,1)[:,None]; tint=tint*(1-q_*np.array([[.96,1.0,.88]]))\n   "))
