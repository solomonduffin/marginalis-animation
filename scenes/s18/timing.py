"""s18 version 9 (second round after the third critique: 33.9 s; one thing after the other): when things happen (seconds of the scene). The cut between two shots is always one of these names. Everything is on the grid of 1/8 s and hangs on the name before it."""
# ---------------------------------------------------------------- the small ones come out, the great ones go home
HAND=0.; HARE=.125; CATT=.5; WORR=.25; REST=.25; MONK=.5          # hare and cat climb out over his open hand; the worried one, the dog, the cock and (behind those two) the gong monk jump over the edge by themselves
PALMS=CATT+1.          # his hand has carried the last one
HELL=1.625; BOW1=HELL+.5; HELLG=HELL+2.375          # the hellmouth comes and stops at the edge, its jaws go shut and the fire goes out, it lowers its head to him and goes in: one movement; is home
CLOSE1=3.375; TIP=3.875; LIFTP=4.5; LEAF=4.625; HANDG=LEAF+.5          # the learned hand of the Reader; his palm lies on it; he takes it away, the print of his hand shines in it, and it sinks back into the light with it; it is home
GEO=3.5; SHUTEYE=GEO+.875; GEOG=GEO+1.5          # meanwhile the white one, small, far behind the hand; the lid comes down; it is home
GONE=(HELLG,HANDG,GEOG)
ANGEL=4.875; TAKE=ANGEL+1.125; PASS=ANGEL+1.875; BEHIND=PASS+.875             # the little angel comes; he takes her hand; she goes behind his back; stands at his shoulder
CHILD=PASS; GRIP=CHILD+.75; RED=CHILD+1.125; SMILE=CHILD+2.375          # the painted child looks over the edge while she goes; it has his hand; the red begins; it smiles, and he sees it
THREAD=CHILD+3.25; NEARV=THREAD+.625; SEES=NEARV+.75; PLUCK=SEES+.5; DRAW=PLUCK+.125; TIE=DRAW+1.; KNOWS=PLUCK; WRONG=SEES          # the child lets go and points to his breast; near view of the open seam with the red end; he looks down at it, surprised; he has the end between his fingers; draws it out, longer and longer; he is glad; he carries it over to the Marotte in his other hand and lays it round her stick: she is the needle
# ---------------------------------------------------------------- the seam
SEW=TIE+.5; GIVE=[SEW+.375+.125*i for i in range(4)]; LIFT_=SEW+.875; ST0=SEW+1.125; GAP=.75; PULL=.5; N=5   # cut: he stands. The small ones come up behind him while the end goes from hand to hand (angel, demon, cat, hare); it is tight; the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # the last pull is slow: slit, line, nothing
PUT=SHUTT+1.25          # for one breath they all stand still and look at the seam; then the child puts the daisy into it
BYE=PUT+.25; LEAVE=BYE+.125; LAST=LEAVE+.25          # the farewell: the child turns to him and lifts its hand, he lifts his; one after the other they walk down over the edge to the margin (sew18.off); the child is the last to set off
# ---------------------------------------------------------------- the land gets well
HEAL=LAST+.75; PEN=HEAL+.125; WALK=HEAL+.625; WET=HEAL+1.25          # the drawing begins while the child is still going down; he walks into it; the colour begins to run
WAVE=WET+1.375          # colour runs out of the seam and nothing else happens; then all that was ill gets well
CUE=[WAVE,WAVE+.125,WAVE+.375,WAVE+.5,WAVE+.125,WAVE+.75]          # trees, brook, house, hats, eyes, poet
CAMA=WAVE-.375; CAMC=CUE[5]+.25          # one slow movement from the seam over the whole land; to the poet
OFFER=CUE[5]+.625; HANDC=OFFER+.625; BOTH=HANDC+.375; SMELL=BOTH+.625; GO=SMELL+1.75          # the poet looks at him and holds out the daisy (+.375); the open hand of the Fool comes; both hold the stem, the poet smiles; he lets go: the Fool draws it to him, smells it, looks up at him; the poet nods
STAND=GO+.625; REACH=GO-.5; SEEIT=STAND+.125; TAKEH=SEEIT+.25; OVER=STEPD=TAKEH+.875; CUT0=STEPD+.625      # cut: he walks to the lower edge with his flower; the child below already stretches out its hand; he sees it; takes it; steps down; cut: he sits with them
# ---------------------------------------------------------------- one stroke of his brush
M1=3.875; DUR=CUT0+2.5          # the clock of the margin (scenes/s19/margin.py) at the last picture: the branch has come to the snail; it turns in scene 19
def margin_(t): return t-DUR+M1
BACK=DUR-M1+1.875          # margin.SL0: the camera begins to follow the tip of the branch
def windk(p): return min(1.,max(0.,(p-.125)/.25))*(1-min(1.,max(0.,(p-.75)/.5)))
