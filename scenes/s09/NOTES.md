# s09 The ritual. 29.5 s, 708 frames

He wants all of it. From the top of his tower he draws his circle round the whole page and leans on the point until it goes through. The gold falls out of his eyes: what have I done? Then something pushes from behind, and the page tears.

## What happens (scene seconds)
**Greed (0 to 15.6), gold ring eyes**
- 0 the gold ring; 0.6 to 2.8 the sun and the paper wheels of heaven grow out of it. 1.7 to 4.5 the tower with the king comes up.
- 5.0 he plants the Compass, a thin gold ring springs up on the floor. 5.4 the drawing leg swings up and shoots out of the picture. 6.2 it draws a great circle; the camera goes back over the painted frame until we see the whole page on dark wood.
- 8.125 to 9.875 his face, close. The burning point passes behind him from left to right, its light runs over his face, the grin grows to 9.5 and stays.
- 9.875 the page again, planets click into line. 10.75 the circle closes. 11.4 to 11.9 he leans on the Compass with both hands.
- 12.1 the point on the painted sun: four dents (12.5, 12.75, 13.25, 13.75), 14.0 it goes through. 14.5 he bends in, grinning. 15.2 a thin thread of violet light stands up out of the hole.

**The turn (15.625 to 19.375)**
- Close. 16.0 the gold in his eyes dims, 16.375 it breaks and falls as leaf. His own white eyes, both brows up, mouth open. He holds still for three seconds.

**Behind the page (19.375 to 24.6)**
- The floor from above. 19.875 he lets the shut Compass fall. 20.1 to 20.5 a horned face rises under the skin. 20.875 he leaps, 21.375 presses it down; 21.75 two lumps run off from under his hands, he looks after them.
- 22.625 the sky: a huge horned head and two clawed hands lean against it from behind. 23.5 he ducks. 24.08 the first cracks, violet.

**It breaks (24.625 to 29.5)**
- 24.625 the beam bursts out, he is thrown back. 25.125 the whole page: light runs round his circle (25.16 to 25.93) and the page tears behind it. 26.0 the middle gives way. 26.125 he flies up, 26.25 the top of the tower breaks off.
- 26.875 near the tear: he falls across the light, lands on the broken tower 27.25. In the white heart dark shapes stand and wait: a giant hand, a tall one with many wings, a fan of arms, a horned one, a stepped pyramid. 28.5 they stir, 28.875 they come. 29.04 to 29.38 all goes white.

## First and last frame
- **First:** gold ring, centre (0,0), radius 300, on black: the last frame of s08.
- **Last:** flat #EDE3FF from 29.38 on: the first frame of s10.

## Sound events
- 0 the ring hums; 0.6 to 2.8 wheels start; wind from 2.6; 5.0 point planted, the ring springs; 5.4 to 6.05 the rod shoots out
- 6.2 to 8.125 the pen: gold scratch, rising; 8.125 it goes round behind him left to right, nearest at 8.85; 8.875 to 9.875 the grin; 9.875 to 10.75 the pen at its fastest; planet clicks 10.0, 10.09, 10.19, 10.28, 10.47, 10.56; 10.75 the ring closes: silence
- 11.375 he grips the Compass; 11.625 and 11.875 his weight, brass groans; 12.5, 12.75, 13.25, 13.75 skin creaks; 14.0 small pop, then nothing; 14.5 to 14.875 bells, he bends in
- 15.2 thin high tone, the thread, until 24.625; 16.0 to 16.375 the gold's tone sinks; 16.375 it breaks: a small breath, a lamp goes out; 16.4 to 17.6 leaf falls, tiny, dry; then only the thread until 19.375
- 19.75 to 20.25 something runs under the skin; 19.875 his hand opens; 20.25 Compass on the floor, quiet at 20.5; 20.125 to 20.5 skin creaks; 20.875 he leaps; 21.25 both hands slap on it; 21.375 to 21.875 groan of leather; 21.75 and 21.875 two run off to 22.6, two pitches
- 22.875 to 23.25 one great swelling creak behind the sky; 23.5 bells, he ducks; 24.08 to 24.5 dry cracks
- 24.625 IT BURSTS, the beam roars; 25.16 to 25.93 a fuse runs round the circle, tearing; 26.0 to 26.58 the deepest tear; 26.125 thrown up; 26.25 to 26.75 stone breaks and grinds; from 26.3 stitches pop, leaves and stems come off
- 26.875 cloth, falling; 27.25 thud, stone, Compass; 27.625 he pulls himself up, brass on stone; 27.6 to 28.5 almost silence, a deep breath behind the light; 28.5 they stir; 28.875 a rising rush of everything; 29.38 white

## Sound now
Table: `audio/cues/s09.json` (63 cues). First half: a low engine and one slow gong roll whose top is the closing ring; one low D grows with the grin and gets its G when the ring closes. From 15.2 to 24.6 no music but the thread, one high D (2352 Hz). Real silences: 14.2 to 14.5, 17.6 to 19.375 (thread only), 23.8 to 24.6 (one crack). Loudest: 26.0 to 26.7, meant as the loudest moment of the film; the tear there (`syn:rip`, seed 2) is THE tear and comes back in s17. From 24.62 the light sounds (G sliding to B flat, the key of the flood); it runs 1.5 s into s10. The hum of s08 runs 0.45 s in here. Nobody has listened to it; checked with meters.

## How it is built
- `scene.py` (0 to 15.625, and the burst 24.625 to 25.125), `act3.py` (his greedy face, everything from 15.625 on), `world.py` (heavens, town, tower, Compass), `actor.py` (the king on two legs) with `acts.py` (his poses) and `king.py` (hands), `macro.py` (dents and hole), `tear.py` (the burst), `star.py`, `loose.py` (leaves come off).
- From 25.125 the hole is `kit/tear.py`, its light `kit/riftlight.py`.
- Pictures: `assets/cut/s09/`. Bakes, in order: `measure.py`, `prep.py` (wheels from `research/raw/cosmos/apian_*`), `words.py`, `letters.py`, `roman.py`, `stamp.py` (take the lettering off), `cape.py`, `build_king.py` (`king/`), `vanes.py` (from `assets/cut/_inputs/s09/`), `tower_card.py` (`tower.png`, needs the graphics card).
- **No script makes `eyes_own.png`, `floor_big.jpg`, `d_floor_in.png`. Never delete them.**
- Used by others: s10 (`king/`, `cape.png`, crown, shaft, floor), s11 and s14 (`tower.png`), s17 (this `scene.py`, for its picture of the page). Borrowed: tower halves of s10, `fool_back` of s12, a wing of s13, cast.
- `try_sticks.py out.jpg`: stick figures of all poses, without the graphics card.

## Learned the hard way
- Old clocks: the first shots and the burst run on older times. `v4()`, `old1()`, `oldc()`, `old2()` at the end of `scene.py` translate. Numbers in the code (12.6, 16.95) are not scene seconds.
- One circle, one push from below. A small circle first, or a second round of lumps, only repeated the idea.
- Fear needs both brows up; one low brow turned it into anger. Brows and mouth are drawn once more dark over the coloured light.
- A Compass standing open on the tower is a yellow letter A. It lies, or it is shut.
- Bright cracks look like lightning unless the thickness of the torn skin is seen first. Blurred rays look like stock pictures: use the drawn light. Coloured light only along torn edges, else the parchment turns grey.
- Two capes made of robe copies looked like extra people.

## Weak points
- 5.4 the leg of the Compass swings up in two poses: too quick to understand.
- 22.0 to 22.6 his look after the two lumps is short.
- 26.0 to 26.9 he is tiny on the whole page; that he is thrown up is hard to see. The fall (26.875) has three poses.
- The shapes in the light are dark and clear for about 1.3 s only, their coming for 0.4 s. The pyramid does not come out in s10.
- The wheels still carry numerals and signs of planets and stars: an open question for Solomon ("no words").
