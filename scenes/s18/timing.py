"""s18 version 5 (round 2 of repairs, after the second viewing): when things happen (seconds of the scene). The cut between two shots is always one of these names."""
DUR=57.0          # 53 + 4: the page moves in a loop of 4 seconds, so the last picture is the one scene 19 begins on
# version 5 (the director, 19:47 and 20:45): the great ones go home one overlapping the other; the child and the thread have more time; the thread goes from hand to hand; the step into the margin is a scene of its own
HELL=1.0; BOW1=1.875; HELLG=3.625          # the hellmouth comes and stops at the edge; shuts its jaws and lowers its head to him; is home
FORM=3.125; BOW2=4.0; FORMG=5.5             # the many-armed one comes while the hellmouth is getting small; bows its heads; is home
CLOSE1=5.25; TIP=6.25; HANDG=7.625          # the camera goes close; his hand on the giant's finger tip; it is home
GEO=7.125; SHUTEYE=8.625; GEOG=9.375          # the white one; its eye has looked at him, the lid comes down; it is home
GONE=(HELLG,FORMG,HANDG,GEOG)
ANGEL=9.125; TAKE=10.375; PASS=11.875             # the little angel comes; he takes her hand; she goes behind his back and stays at his shoulder
HAND=12.625; HARE=12.875; MONK=14.0; WORR=99.; REST=15.0          # two over his open hand; then the other four, all together
CHILD=16.375; GRIP=17.25; RED=17.75; SMILE=18.75          # the painted child: it looks over the edge; it has his hand; the red begins; it smiles, and he sees it
THREAD=20.375; TORN=20.75; PLUCK=21.5; SEES=22.25; KNOWS=23.125          # he looks at the hole; at his own torn sleeve; the Marotte has the end of the thread; he looks at the thread; he looks at the hole and knows
SEW=24.125; GIVE=[SEW+.5+.25*i for i in range(5)]; LIFT_=SEW+1.625; ST0=26.125; GAP=1.0; PULL=.5; N=5   # the end goes from hand to hand (angel, demon, cat, monk, hare); they stand in line and it is tight; the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # 30.0, 30.625, 31.625: the last pull is slow: slit, line, nothing
PUT=32.5                          # the child puts the daisy into the seam. Then a second in which nobody moves
HEAL=34.25; PEN=34.375; WALK=35.125; WET=35.75          # the camera is at the seam; the drawing; he walks into it; the colour begins to run
CUE=[36.875,37.875,40.75,41.625,38.875,43.375]          # trees, brook, house, hats, eyes, poet (in the order: trees, brook, eyes, house, hats, poet)
CAMA=38.5; CAMB=40.0; CAMC=42.75          # to the castle; to the house; to the poet
OFFER=44.25; SMELL=45.0; GO=46.0          # the poet looks at him and holds out the daisy; he takes it and smells it; he goes to the edge of the picture
STAND=46.875; REACH=47.75; SEEIT=48.25; TAKEH=49.25; OVER=49.875; STEPD=50.25; CUT0=51.875      # he stands there and looks back at them; the child below stretches out its hand; he sees it; takes it; one foot on the gold bar; steps down; (stands among them, hand in hand); cut: he sits with them
BACK=53.375; ROUND=55.125; WIDE=55.5          # the vine runs round while the camera goes back; it is closed; the whole page
def windk(p): return min(1.,max(0.,(p-.125)/.25))*(1-min(1.,max(0.,(p-.75)/.5)))
