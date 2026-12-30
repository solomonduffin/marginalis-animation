"""s18 version 8 (after the third critique of 29 December: 35.5 s instead of 57.5; fewer beats, overlaps, the same gestures): when things happen (seconds of the scene). The cut between two shots is always one of these names. Everything is on the grid of 1/8 s and hangs on the name before it."""
# ---------------------------------------------------------------- the small ones come out, the great ones go home
HAND=0.; HARE=.125; MONK=.625; CATT=1.125; WORR=1.625; REST=.875          # four climb out over his open hand, close behind each other: hare, gong monk, cat, the worried one; the dog and the cock on the other side
HELL=1.25; BOW1=1.75; HELLG=HELL+2.125          # meanwhile the hellmouth comes and stops at the edge; shuts its jaws, looks at him and lowers its head; is home
QGO=HELL+1.125; QHALT=HELL+1.625; QLOOK=QHALT; QIN=QHALT          # the queue goes in with it; the official runs after them, the last
CLOSE1=3.125; TIP=3.75; LIFTP=4.75; LEAF=5.; HOLDL=.5; HANDG=LEAF+2.125          # the learned hand of the Reader; his palm lies on it for a whole second; he takes it away, the print shines; the hand comes apart into leaves; it is home
GEO=4.25; SHUTEYE=5.875; GEOG=6.5          # the white one, smaller, deep in the light behind the hand; its eye has looked at him, the lid comes down while the leaf nods and he nods back; it is home
GONE=(HELLG,HANDG,GEOG)
ANGEL=6.25; TAKE=7.375; PASS=8.125; BEHIND=PASS+.875             # the little angel comes; he takes her hand; she goes behind his back; stands at his shoulder
CHILD=8.125; GRIP=8.875; RED=9.25; SMILE=10.5          # the painted child looks over the edge while she goes; it has his hand; the red begins; it smiles, and he sees it
THREAD=11.375; NEARV=12.; SEES=12.75; PLUCK=13.25; DRAW=13.375; KNOWS=13.5; WRONG=SEES          # the child lets go and points to his breast; near view of the open seam with the red end; he looks down at it, surprised; he has the end between his fingers; draws it out, longer and longer; he is glad. After the near view the paper devil stands there
# ---------------------------------------------------------------- the seam
SEW=14.; GIVE=[SEW+.375+.125*i for i in range(5)]; LIFT_=SEW+1.; ST0=SEW+1.25; GAP=.75; PULL=.5; N=5   # he gets up while the end goes from hand to hand (angel, demon, cat, monk, hare); they stand in line and it is tight; the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # the last pull is slow: slit, line, nothing
PUT=SHUTT+1.875          # for one breath they all stand still and look at the seam; then the child puts the daisy into it
BYE=PUT+.25; LEAVE=BYE+.125; LAST=LEAVE+.25          # the farewell: the child turns to him and lifts its hand, he lifts his; one after the other they walk down over the edge to the margin (sew18.off); the child is the last to set off
# ---------------------------------------------------------------- the land gets well
HEAL=LAST+.5; PEN=HEAL+.125; WALK=HEAL+.375; WET=HEAL+1.25          # the drawing begins while the child is still going down; he walks into it; the colour begins to run
WAVE=WET+1.375          # colour runs out of the seam and nothing else happens; then all that was ill gets well, in two waves
CUE=[WAVE,WAVE+.125,WAVE+.625,WAVE+.875,WAVE+.25,WAVE+1.125]          # trees, brook, house, hats, eyes, poet (first wave: trees, brook, eyes; second: house, hats, poet)
CAMA=WAVE-.375; CAMC=CUE[5]+.25          # one slow movement from the seam over the whole land; to the poet
OFFER=CUE[5]+.75; SMELL=OFFER+.625; GO=SMELL+2.          # the poet looks at him and holds out the daisy (+.375); he takes it (SMELL+.25) and smells it; we stay on his face
STAND=GO+.375; REACH=GO-.5; SEEIT=GO+.875; TAKEH=GO+1.25; OVER=STEPD=TAKEH+.875; CUT0=STEPD+.75      # cut: he comes to the lower edge; the child below already stretches out its hand; he sees it; takes it; steps down; (stands among them, hand in hand); cut: he sits with them
# ---------------------------------------------------------------- one stroke of his brush
M1=1.5; DUR=CUT0+2.75          # the clock of the margin (scenes/s19/margin.py) at the last picture: the snail has just set off, scene 19 goes on from there
def margin_(t): return t-DUR+M1
BACK=DUR-M1-.875          # the camera begins to follow the tip of the branch
def windk(p): return min(1.,max(0.,(p-.125)/.25))*(1-min(1.,max(0.,(p-.75)/.5)))
