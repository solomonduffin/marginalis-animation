"""s18 version 5 (round 2 of repairs, after the second viewing): when things happen (seconds of the scene). The cut between two shots is always one of these names."""
DUR=56.75
# version 5 (the director, 19:47 and 20:45): the great ones go home one overlapping the other; the child and the thread have more time; the thread goes from hand to hand; the step into the margin is a scene of its own
HELL=.625; BOW1=1.5; HELLG=3.25          # the hellmouth comes and stops at the edge; shuts its jaws and lowers its head to him; is home
QGO=2.75; QHALT=3.75; QLOOK=4.125; QIN=4.5          # then the queue, alone: it sets off; the official stops at the edge and rolls up his rope; looks round once; runs in, the last
FORM=4.625; BOW2=5.0; GO2=5.75; FORMG=6.125             # the many-armed one comes while the hellmouth is getting small; bows its heads; is home
CLOSE1=6.125; TIP=6.75; LIFTP=7.375; LEAF=7.625; HOLDL=.625; HANDG=9.875          # the camera goes close; his palm lies on the learned hand of the Reader; he takes it away, the print shines; the hand comes apart into leaves; it is home
GEO=9.75; SHUTEYE=10.875; GEOG=11.5          # the white one; its eye has looked at him, the lid comes down; it is home
GONE=(HELLG,FORMG,HANDG,GEOG)
ANGEL=11.5; TAKE=12.625; PASS=13.75             # the little angel comes; he takes her hand; she goes behind his back and stays at his shoulder
HAND=14.5; HARE=14.75; MONK=15.625; WORR=99.; REST=16.5          # two over his open hand; then the other four, all together
CHILD=17.75; GRIP=18.625; RED=19.0; SMILE=19.875          # the painted child: it looks over the edge; it has his hand; the red begins; it smiles, and he sees it
THREAD=21.5; TORN=21.75; PLUCK=22.375; SEES=22.875; KNOWS=23.625; DRAW=24.125          # he looks at the hole; at his own torn sleeve; the Marotte has the end of the thread; he looks at the thread; he looks at the hole and knows
SEW=24.75; GIVE=[SEW+.5+.25*i for i in range(5)]; LIFT_=SEW+1.625; ST0=26.75; GAP=1.0; PULL=.5; N=5   # the end goes from hand to hand (angel, demon, cat, monk, hare); they stand in line and it is tight; the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # 30.0, 30.625, 31.625: the last pull is slow: slit, line, nothing
PUT=33.125                          # the child puts the daisy into the seam. Then a second in which nobody moves
HEAL=34.25; PEN=34.375; WALK=35.0; WET=36.0          # the camera is at the seam; the drawing; he walks into it; the colour begins to run
CUE=[37.375,37.875,40.75,41.625,39.0,43.375]          # trees, brook, house, hats, eyes, poet (in the order: trees, brook, eyes, house, hats, poet)
CAMA=38.5; CAMB=40.125; CAMC=42.75          # to the castle; to the house; to the poet
OFFER=44.25; SMELL=45.0; GO=46.0          # the poet looks at him and holds out the daisy; he takes it and smells it; he goes to the edge of the picture
STAND=46.875; REACH=47.5; SEEIT=48.0; TAKEH=48.5; OVER=49.625; STEPD=49.625; CUT0=51.25      # he stands there and looks back at them; the child below stretches out its hand; he sees it; takes it; one foot on the gold bar; steps down; (stands among them, hand in hand); cut: he sits with them
BACK=52.5; ROUND=55.125; WIDE=55.5          # the vine runs round while the camera goes back; it is closed; the whole page
def windk(p): return min(1.,max(0.,(p-.125)/.25))*(1-min(1.,max(0.,(p-.75)/.5)))
