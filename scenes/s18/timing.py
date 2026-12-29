"""s18 version 6 (finishing round): when things happen (seconds of the scene). The cut between two shots is always one of these names."""
DUR=55.5
HELL=.5; BOW1=1.0; HELLG=2.5          # the hellmouth comes and stops at the edge; shuts its jaws and lowers its head to him; is home
QGO=1.5; QHALT=2.25; QLOOK=2.25; QIN=2.25          # the queue goes in with it; the official runs after them, the last
FORM=1.625; BOW2=2.125; GO2=2.75; FORMG=3.125             # the many-armed one comes while the hellmouth is getting small; bows its heads; is home
CLOSE1=3.125; TIP=3.75; LIFTP=4.375; LEAF=4.625; HOLDL=.625; HANDG=6.875          # the camera goes close; his palm lies on the learned hand of the Reader; he takes it away, the print shines; the hand comes apart into leaves; it is home
GEO=6.75; SHUTEYE=7.875; GEOG=8.5          # the white one; its eye has looked at him, the lid comes down; it is home
GONE=(HELLG,FORMG,HANDG,GEOG)
ANGEL=8.5; TAKE=9.625; PASS=10.75             # the little angel comes; he takes her hand; she goes behind his back and stays at his shoulder
HAND=11.5; HARE=11.75; MONK=12.625; WORR=99.; REST=13.5          # two over his open hand; then the other four, all together
CHILD=14.75; GRIP=15.625; RED=16.0; SMILE=17.25; WRONG=18.25          # the painted child: it looks over the edge; it has his hand; the red begins; it smiles, and he sees it; when that has been seen, the paper devil
THREAD=19.0; NEARV=19.75; SEES=21.25; PLUCK=22.0; KNOWS=22.25; DRAW=22.125          # the child lets go and points to his breast; near view of the open seam with the red end; he looks down at it, surprised; he has the end between his fingers; he is glad; he draws it out, longer and longer
SEW=23.0; GIVE=[SEW+.5+.25*i for i in range(5)]; LIFT_=SEW+1.625; ST0=25.0; GAP=1.0; PULL=.5; N=5   # the end goes from hand to hand (angel, demon, cat, monk, hare); they stand in line and it is tight; the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # the last pull is slow: slit, line, nothing
PUT=31.375                          # the child puts the daisy into the seam
BYE=31.75; LEAVE=32.25              # the farewell: the child turns to him and lifts its hand, he lifts his; then they go down to the margin, and the thread with them
HEAL=32.5; PEN=32.625; WALK=33.25; WET=34.25          # the drawing; he walks into it; the colour begins to run
CUE=[35.625,36.125,39.0,39.875,37.25,41.625]          # trees, brook, house, hats, eyes, poet (in the order: trees, brook, eyes, house, hats, poet)
CAMA=36.75; CAMB=38.375; CAMC=41.0          # to the castle; to the house; to the poet
OFFER=42.5; SMELL=43.5; GO=45.0          # the poet looks at him and holds out the daisy (43.0); he takes it (43.75) and smells it; he goes to the edge of the picture
STAND=45.875; REACH=46.5; SEEIT=47.0; TAKEH=47.5; OVER=48.625; STEPD=48.625; CUT0=50.0      # he stands there and looks back at them; the child below stretches out its hand; he sees it; takes it; steps down; (stands among them, hand in hand); cut: he sits with them
BACK=51.25; ROUND=53.875; WIDE=54.25          # the vine runs round while the camera goes back; it is closed; the whole page
def windk(p): return min(1.,max(0.,(p-.125)/.25))*(1-min(1.,max(0.,(p-.75)/.5)))
