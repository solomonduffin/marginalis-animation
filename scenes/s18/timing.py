"""s18 version 4 (round 2 of repairs): when things happen (seconds of the scene). The cut between two shots is always one of these names."""
DUR=53.0
HELL=1.5; BOW1=2.5; HELLG=4.125    # the hellmouth comes and stops at the edge; shuts its jaws, its fire goes out, it lowers its head to him; it is home
FORM=4.125; BOW2=5.25; FORMG=6.5   # the many-armed Form; it bows to him and he bows to it; it is home
CLOSE1=6.5; TIP=7.75; HANDG=9.125  # closer. The giant's hand (the one he refused in s14) comes to him; his hand on its finger tip; it is home
GEO=9.125; SHUTEYE=10.5; GEOG=11.25          # the white Geometer looks at him; shuts its eye; it is home
GONE=(HELLG,FORMG,HANDG,GEOG)
ANGEL=11.25; TAKE=12.5; PASS=14.0             # the little angel comes; he takes her hand; she goes behind his back and stays at his shoulder
HAND=14.75; HARE=15.0; MONK=16.125; WORR=99.; REST=17.125          # two over his open hand; then the other four, all together
CHILD=18.5; GRIP=19.375; RED=19.875; SMILE=20.875          # the painted child, alone: it looks over the edge; it has his hand; the red begins; it smiles
THREAD=21.5; TORN=21.875; PLUCK=22.625; SEES=23.25; KNOWS=24.0          # he looks at the hole; at his own torn sleeve; the Marotte has the end of the thread; he looks at the thread; he looks at the hole and knows
SEW=24.75; LIFT_=25.125; ST0=25.5; GAP=1.0; PULL=.5; N=5   # he calls them and they lift the thread; the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # 29.375, 30.0, 31.0: the last pull is slow: slit, line, nothing. Then a second in which nobody moves
PUT=32.25                          # the child puts the daisy into the seam
HEAL=33.375; PEN=33.5; WALK=34.25; WET=34.875          # the camera is at the seam; the drawing; he walks into it; the colour begins to run
CUE=[36.0,37.0,39.875,40.75,38.0,42.5]          # trees, brook, house, hats, eyes, poet (in the order: trees, brook, eyes, house, hats, poet)
CAMA=37.625; CAMB=39.125; CAMC=41.875          # to the castle; to the house; to the poet
OFFER=43.375; SMELL=44.125; DOWN=45.25; LINE=46.125; LEAP=47.125; CUT0=48.0      # the poet looks at him and holds out the daisy; he puts his nose into it; he looks down at his friends; one foot over the line; he jumps; he sits with them
BACK=49.5; ROUND=51.25; WIDE=51.625          # the vine runs round while the camera goes back; it is closed; the whole page
def windk(p): return min(1.,max(0.,(p-.25)/.4))*(1-min(1.,max(0.,(p-1.25)/.5)))
