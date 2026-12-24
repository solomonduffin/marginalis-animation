"""s18: where everything on the finished page lives. Page units: (0,0) = centre of the picture frame, page centre at (0,80). No GPU here.
 s17's own units: page = H + F*w, with w = s17 stage units (hole centre at 0,0)."""
import math
HX,HY=60.,835.; F=.66                                   # the hole / the seam on the page, and how big s17's world is on it
SEAM=(HX,HY-133,HX,HY+133)
SEED=7; WIDTH=520.; CLIP=(-1558.,-988.,1558.,1136.); INNER=(-990.,-570.,990.,570.)
def path():
    """the way round the margins. The stem swings about it by some 100 units, so the hero corner at the foot is bent the other way to come out level"""
    X,Y0,Y1=1274,-778,852; c=200
    return [(HX-6,HY+146),(HX-50,HY+176),(-150,935),(-290,985),(-430,1085),(-600,960),(-X+c,Y1+10),(-X+c*.3,Y1-c*.3),(-X,Y1-c),(-X,0),(-X,Y0+c),(-X+c*.3,Y0+c*.3),(-X+c,Y0),(0,Y0),(X-c,Y0),(X-c*.3,Y0+c*.3),(X,Y0+c),(X,0),(X,Y1-c),(X-c*.3,Y1-c*.3),(X-c,Y1+10),(620,930),(450,1040),(330,1100),(210,1035),(140,1012)]
HERO=[(-450.,650.,-60.,980.),(-60.,690.,175.,980.),(180.,800.,470.,985.)]
ROOMS=[(-1000,735,-560,985),(-1545,790,-1230,1105),(-1530,430,-1040,770),(-1530,170,-1130,385),(-1530,-345,-1090,-45),(-1540,-960,-1040,-590),
 (-930,-930,-590,-640),(-500,-900,-170,-690),(-110,-950,230,-625),(330,-850,650,-635),(730,-920,930,-640),(1020,-900,1540,-610),
 (1040,-520,1540,-70),(1020,0,1540,240),(1020,320,1540,590),(1180,640,1540,1105),(560,690,1080,975)]        # clear skin for the people of the margin
def build(): return dict(clip=CLIP,avoid=tuple([INNER]+HERO+list(ROOMS)),fill=True,rooms=2)
def border(S=None):
    from kit.page import plan
    return plan(S,path(),seed=SEED,width=WIDTH,style='acanthus',**build())
