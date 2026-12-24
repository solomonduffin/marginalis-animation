"""The good valley (s02, 06, 15, 18). One painted set in planes, back to front.
    import sys; sys.path.insert(0,'scenes/s02'); import valley
    def setup(S): S.V=valley.load(S)
    def draw(S,t): S.camera(x=valley.pan(t)); valley.draw_valley(S,t,S.V, acts={'far':fn,'mid':fn,'river':fn,'stage':fn,'front':fn}, skip=('frametree',))
The set is 3800 units of camera pan wide (x 0..3800). acts: your own drawing functions, called fn(S,t) at that depth. skip: names of planes to leave out.
Every plane is one entry in PLANES, so a scene can move, bend or drop any of them (pass planes=my_dict)."""
from kit import *
P='assets/plates/s02/'; HAZE=(.80,.88,.93)
# name: (file, x, y_top, scale, z, haze, flip)      x = left edge as seen with the camera at 0
PLANES=dict(
 sky=('sky.png',-1010,-548,.80,9000,0,0),
 far=('far.png',-700,-322,.62,5200,.10,0),
 leftcliff=('leftcliff.png',1180,-300,.42,3600,.22,0),
 castle=('castle.png',-815,-505,.54,2600,.05,0),
 rock=('rock.png',1235,-395,.42,2500,.10,0),
 knoll=('knoll.png',660,-330,.50,2200,.06,0),
 cliff=('cliff.png',1640,-520,.46,1700,.05,0),
 july=('july.png',-60,-190,.62,1500,.08,0),
 july2=('july.png',1050,-160,.60,1450,.08,1),
 july3=('july.png',2100,-185,.62,1400,.08,0),
 water_far=('water_far.png',430,30,.62,900,.0,0),
 water=('water.png',420,92,.74,420,.0,0),
 hedge=('hedge.png',-1000,-118,.50,700,.02,0),
 field=('field.png',-1250,140,.86,120,0,0),
 meadow=('meadow.png',300,205,.92,0,0,0),
)
ORDER=['sky','far','leftcliff','castle','rock','knoll','cliff','@far','july','july2','july3','@mid','water_far','water','@river','hedge','field','meadow','@stage','@front']
def load(S): return {k:S.tex(P+v[0]) for k,v in PLANES.items()}
def pan(t): return keys(t,[(0,0),(19,3800)])
def plane(S,V,n,planes=PLANES,**fx):
    f,x,y,s,z,h,fl=planes[n]; S.sprite(V[n],x,y,scale=s,anchor=(1,0) if fl else (0,0),flip=bool(fl),z=z,flat=h,flatcol=HAZE,**{**dict(shadow=0 if z>1000 else .22,shadow_off=(0,-3),shadow_blur=14),**fx})
def draw_valley(S,t,V,acts={},skip=(),planes=PLANES,fx={}):
    for n in ORDER:
        if n[0]=='@':
            if acts.get(n[1:]): acts[n[1:]](S,t)
            continue
        if n in skip or n not in planes: continue
        plane(S,V,n,planes,**fx.get(n,{}))
