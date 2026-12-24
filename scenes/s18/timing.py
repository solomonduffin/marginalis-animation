"""s18 version 2: when things happen (seconds of the scene). The cut between two shots is always one of these names."""
DUR=48.5
HELL=2.875; HELLG=4.625            # the hellmouth trots in; it is gone
FORM=4.625; FORMG=6.375            # the many-armed Form
CLOSE1=6.75; WIDE1=8.75            # close: the giant's hand passes over them
HANDG=9.75; PYR=9.875; PYRG=10.875 # the hand is gone; the four pyramids
GEO=10.75; GEOG=12.25              # the white Geometer, last
GONE=(HELLG,FORMG,HANDG,PYRG-.375,PYRG,GEOG)
ANGEL=12.75; TAKE=13.75            # the little angel comes; he takes her hand
HAND=15.0; HARE=15.75; MONK=16.625; WORR=17.5; REST=18.375; CHILD=18.875
SEW=20.125; ST0=20.875; GAP=1.25; PULL=.625      # the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL
HEAL=28.25; PEN=28.5; CUE=[29.75,31.0,32.25,33.5,34.75,36.0]      # the drawing; trees, brook, house, hats, eyes, poet
LOOK=37.5; DOWN=38.5; LEAP=39.625; SEAT=40.5
CUTA=42.875; CUTB=44.625; BACK=46.25
def windk(p): return min(1.,max(0.,(p-.25)/.4))*(1-min(1.,max(0.,(p-2.5)/.6)))
