"""s18 version 3 (round 1 of repairs): when things happen (seconds of the scene). The cut between two shots is always one of these names."""
DUR=53.0
HELL=1.75; HELLG=4.125             # the hellmouth comes in, shuts its mouth, goes home
FORM=4.125; FORMG=6.5              # the many-armed Form
CLOSE1=6.5; WIDE1=8.5; HANDG=9.75  # close: the giant's hand passes over them; it is gone
GEO=9.75; GEOG=11.75               # the white Geometer, last
GONE=(HELLG,FORMG,HANDG,GEOG)
ANGEL=11.75; TAKE=13.125; PASS=15.0           # the little angel comes; he takes her hand; she goes behind him and stays
HAND=15.625; HARE=16.0; MONK=16.875; WORR=17.75; REST=18.625
CHILD=19.5; GRIP=20.375; RED=20.875; SMILE=21.875          # the painted child, alone: it looks over the edge; it has his hand; the red begins; it smiles
THREAD=22.5; PLUCK=23.0; SEES=23.5            # the torn sleeve; the Marotte has the end of the thread; he understands
SEW=24.5; ST0=25.0; GAP=1.125; PULL=.5; N=5   # the first prick; from stitch to stitch; from the prick to the pull
CLOSE2=ST0+4*GAP-.125; LASTPULL=ST0+4*GAP+PULL; SHUTT=LASTPULL+1.          # the last pull is slow: slit, line, nothing
HEAL=32.0; PEN=32.25; CUE=[34.25,35.375,36.25,37.375,39.125,41.375]          # the drawing; trees, brook, house, hats, eyes, poet
CAMB=38.375; CAMC=40.5             # closer to the castle; closer to the poet
OFFER=42.5; DOWN=44.75; LINE=45.75; LEAP=47.0; CUT0=47.875      # the poet looks at him and holds out the daisy; he looks down at his friends; one foot over the line; he jumps; he sits with them
BACK=50.0; ROUND=51.625; WIDE=52.125          # the vine runs round while the camera goes back; it is closed; the whole page
def windk(p): return min(1.,max(0.,(p-.25)/.4))*(1-min(1.,max(0.,(p-1.875)/.6)))
