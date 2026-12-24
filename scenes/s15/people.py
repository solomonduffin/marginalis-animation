# included by geo.py. Pop-ups stand on ridges (odd j); people: (time, row i from near to far, ridge j). They never hurry and never look up.
CI,CH=12.0,5.6
CUTS=(0,.168,.4136,.594,1)      # between the buildings: gate tower, keep, tall tower, wall with the round tower
for k,j in enumerate((9,11,13,15)): pop('castle',CI,j,CH,(max(0,CUTS[k]-.004),0,min(1,CUTS[k+1]+.004),1),dy=.06*(k%2))
rg=np.random.default_rng(4)
for i0,js,h0 in [(14.6,(3,5,7,17,19,21,23,25,27),2.9),(15.8,(1,3,5,7,9,17,19,21,23,25),3.1),(9.0,(23,25,27),2.3),(8.2,(1,3),2.4),(6.3,(25,27),2.0),(17.2,(1,4,8,18,22,26),2.7)]:
    for j in js: pop('tree_round' if rg.random()<.62 else 'tree_flora',i0+rg.uniform(-.35,.35),j,h0*rg.uniform(.82,1.18),flip=rg.random()<.5)
pop('house',10.4,19,3.4); pop('barn_may',7.6,5,2.1); pop('sheep1',5.0,23,.95); pop('sheep2',4.1,21,1.0); pop('sheep1',5.3,21,.9,flip=True); pop('cow1',3.3,7,.85)
pop('tree_round',11.35,15.4,2.3)      # round 1: before the straight-cut corner of the castle
walker('vil_redlady',[(7.0,3.0,17),(20,13.2,17)],ph=3,h=1.8)
walker('vil_yellow',[(7.0,4.5,7),(20,14,7)],ph=0,h=1.8)
walker('ploughman_rig',[(7.0,8.8,21),(20,-.4,21)],ph=5,h=1.8)
walker('vil_green',[(7.0,2.6,9),(20,11.5,9)],ph=2,h=1.8)
walker('poet_rig',[(7.0,12.8,19),(20,19.6,19)],ph=1,h=1.85)      # further back: the place beside the castle belongs to the Fool
walker('wrk_hod',[(7.0,8.0,3),(20,-.6,3)],ph=6,h=1.75)
walker('vil_redhood',[(7.0,6.5,23),(20,15.,23)],ph=4,h=1.75)
walker('marotte',[(8.61,1.6,19),(14.6,9.6,19),(20,11.4,19)],ph=0,h=3.3,out=15.75)      # it follows him up the folding land
walker('vil_pilgrim',[(7.0,1.0,5),(20,10.2,5)],ph=7,h=1.75)
walker('vil_astronomer',[(7.0,6.4,15),(20,16.0,15)],ph=2,h=1.8)
walker('vil_pointer',[(7.0,1.4,23),(20,9.0,23)],ph=3,h=1.75)
walker('vil_orange',[(7.0,3.8,25),(20,-.8,25)],ph=6,h=1.75)
# on the underside
walker('vil_pinkrobe',[(11.5,20.5,4),(20,12.,4)],ph=1,h=1.8,side=-1)
walker('vil_orange',[(11.5,14.0,2),(20,20.,2)],ph=4,h=1.75,side=-1)
walker('vil_yellow',[(11.5,17.5,8),(20,10.,8)],ph=2,h=1.75,side=-1)
