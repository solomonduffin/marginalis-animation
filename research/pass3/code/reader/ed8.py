p='research/pass3/reader.md'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
r("LOOMVERDICT","""**Verdict.** It reaches the quality of the first proof of the hand (`alien_2.jpg`). Keep it. The strongest second is about half way, when the bare warp stands round a small finished land like the rays of a sun.

**Still weak.** The front of the picture is full: leaves, threads, weaving and landscape at once. In the scene the land below should be emptier, so that the eye rests on the round. The dark leaves cover the lower ground. Two of the rocks on the rim read as posts; choose other things for those places. The Fool is not in this test; small, on the ground, he would give the size.""")
r("Afterwards it was checked against drawings: length of palm to fingers with Camillo Procaccini's sheet of hands, the swelling of the forearm with Dürer's *Arm of Eve*. It agrees with both. It was not traced from either.","The proportions come from general anatomy. Afterwards they were compared, roughly and by eye, with two drawings: palm and fingers with Camillo Procaccini's sheet of hands, the swelling of the forearm with Dürer's *Arm of Eve*. No correction was needed. It was not traced from either.")
r("| The hand | `reader_hand.jpg` |","| The hand | `reader_hand.jpg`, closed: `reader_fist.jpg` |")
open(p,'w',encoding='utf-8',newline='\n').write(s)
