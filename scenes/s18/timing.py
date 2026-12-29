"""s18 version 7 (last order of 29 December): when things happen (seconds of the scene). The cut between two shots is always one of these names."""
DUR=57.5
HELL=.5; BOW1=1.0; HELLG=2.625          # the hellmouth comes and stops at the edge; shuts its jaws, looks at him and lowers its head; is home
QGO=1.625; QHALT=2.125; QLOOK=2.125; QIN=2.125          # the queue goes in with it; the official runs after them, the last
CLOSE1=2.75; TIP=3.375; LIFTP=5.0; LEAF=5.25; HOLDL=.625; HANDG=7.5          # the camera goes close; his palm lies on the learned hand of the Reader, and stays there for more than a second and a half; he takes it away, the print shines; the hand comes apart into leaves; it is home
GEO=7.375; SHUTEYE=8.5; GEOG=9.125          # the white one; its eye has looked at him, the lid comes down; it is home
GONE=(HELLG,HANDG,GEOG)
ANGEL=9.125; TAKE=10.25; PASS=11.375             # the little angel comes; he takes her hand; she goes behind his back and stays at his shoulder
HAND=12.125; HARE=12.375; MONK=13.25; CATT=14.125; WORR=14.75; REST=14.875         # four climb out over his open hand, one after the other: hare, gong monk, cat, the worried one; the dog and the cock on the other side
CHILD=16.125; GRIP=17.0; RED=17.375; SMILE=18.625; WRONG=19.625          # the painted child: it looks over the edge; it has his hand; the red begins; it smiles, and he sees it; when that has been seen, the paper devil
THREAD=20.375; NEARV=21.125; SEES=22.125; PLUCK=22.875; KNOWS=23.125; DRAW=23.0          # the child lets go and points to his breast; near view of the open seam with the red end; he looks down at it, surprised; he has the end between his fingers; he is glad; he draws it out, longer and longer
SEW=23.875; GIVE=[SEW+.5+.25*i for i in range(5)]; LIFT_=SEW+1.625; ST0=25.75; GAP=.875; PULL=.5; N=5   # the end goes from hand to hand (angel, demon, cat, monk, hare); they stand in line and it is tight; the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # the last pull is slow: slit, line, nothing
PUT=SHUTT+2.          # for one breath, until SHUTT+1.25, they all stand still and look at the seam; then the child puts the daisy into it
BYE=PUT+.375; LEAVE=BYE+.125; LAST=LEAVE+.375          # the farewell: the child turns to him and lifts its hand, he lifts his; one after the other they walk down over the edge to the margin (sew18.off); the child is the last to set off
HEAL=34.5; PEN=34.625; WALK=35.25; WET=36.25          # the drawing; he walks into it; the colour begins to run
CUE=[37.625,38.125,41.0,41.875,39.25,43.125]          # trees, brook, house, hats, eyes, poet (in the order: trees, brook, eyes, house, hats, poet)
CAMA=38.75; CAMB=40.375; CAMC=42.5          # to the castle; to the house; to the poet
OFFER=44.0; SMELL=45.0; GO=47.25          # the poet looks at him and holds out the daisy (44.5); he takes it (45.25) and smells it; he goes to the edge of the picture
STAND=48.125; REACH=48.75; SEEIT=49.25; TAKEH=49.75; OVER=50.875; STEPD=50.875; CUT0=52.0      # he stands there and looks back at them; the child below stretches out its hand; he sees it; takes it; steps down; (stands among them, hand in hand); cut: he sits with them
BACK=53.25; ROUND=55.875; WIDE=56.25          # the vine runs round while the camera goes back; it is closed; the whole page
def windk(p): return min(1.,max(0.,(p-.125)/.25))*(1-min(1.,max(0.,(p-.75)/.5)))
