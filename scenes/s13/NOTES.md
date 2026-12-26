# s13 The blue heaven. 26.0 s, 624 frames

He falls into a painted blue heaven. Angels link arms and catch him. One of them holds out her open hand. He wants to take it, but he will not let go of the Compass, and so he loses the hand.

## What happens (scene seconds)
- 0 deep blue, gold stars, the hole small at the upper right. From 0.4 he drops in head first, both fists on the Compass, `shock`. From 2.0 he looks up at the hole. Angels rise from below from 1.8; the four lowest join hands (2.4, 2.65).
- 3.25 the linked arms of the two lowest catch him, give and lift him (to 4.1). 3.875 `wonder`.
- 3.5 to 4.65 the ring closes over him; the camera goes back (4.1 to 6.4). A second ring of 24 angels (4.6 to 6.25), a third of 36 (5.6 to 7.25). From 7.25 a light in the middle, the full rose 7.75 to 8.5.
- 8.25 to 9.875 he sinks down to the smallest angel of the big ring, the camera with him. The hole is hidden from about 9.1.
- 9.5 to 10.375 her arm swings up, palm up. She keeps still. 11.375 he sees it: `happy`.
- 12.125 to 12.75 the camera goes to him and the Compass. 12.875 he looks at the Compass and the smile goes out.
- 14.0 he smiles again; one hand comes off the Compass and goes out to hers. 14.875 to 15.625 near: two hands that do not touch. 15.625 to 16.25 he stretches, almost nothing is left between them; in the other fist the Compass tips.
- 16.875 to 17.375 it runs down through his fist; he still smiles. 17.375 it falls, `shock`. 18.0 he dives and has it with both fists. 18.5 to 19.0 he pulls it to his breast. 19.125 `sad`. Her hand is open and empty.
- 20.0 to 20.5 the camera goes to her alone. Her head sinks, her fingers close (20.75, 21.0, 21.25), her eyes shut (21.125).
- 21.5 to 22.25 camera back; her arm goes down; the rose with a great sun stands behind him, orange light on his sad face.
- 23.0 to 24.1 he is drawn away backwards, still facing her. 24.0 to 25.75 he is a black shape before the sun, the sun comes to the middle, the rings open; from 25.5 he is a speck.

## First and last frame
- First = last frame of s12: same blue, same stars, hole at (640,-262), radius 66.
- Last: a sun of five flat bands, centre (0,0), radius 300, with him as a speck. The first frame of s14 has the same sun in the same place and size (its picture around it is new: hard cut on the sun). Numbers in `SUN`.

## Sound events
- 0 far crackle of the hole, gone by 4; 0.4 he drops in, air rushes to 3.2; 2.4, 2.65 hands join
- 3.25 he lands in their arms: soft, cloth, the bells of his cap; 3.35 to 3.75 they give and lift, the air stops
- 3.5, 4.0, 4.4, 4.65 hands join above him; 4.6 to 6.25 second ring; 5.6 to 7.25 third ring; 7.0 to 7.7 five soft discs of light; 7.25 to 8.25 the full rose
- 7.875 two hands let go; 8.25 to 9.875 down, the choir thins to one voice; 9.5 to 10.375 her arm, cloth; then stillness
- 11.375 he sees the hand (one bell); 12.875 to 14.0 the Compass hums; 14.0 a hand comes off it (small tick), cloth to 14.875
- 14.875 to 15.625 the quietest moment; 15.625 he stretches, the Compass creaks; 16.875 to 17.375 it runs through his fist; 17.375 to 17.9 it falls: nothing
- 18.0 two fists catch it (dry metal, all bells); 18.5 to 19.0 to his breast; 19.125 to 20.5 silence
- 20.75, 21.0, 21.25 her fingers close, almost nothing; 21.625 her sleeve; 21.9 to 25.6 one slow warm swell
- 23.0 he is drawn away, bells going off; 24.9 the last two hands of her ring meet without him (below the picture: only heard); 25.6 speck; 26.0 hard cut

## Sound now
`audio/cues/s13.json`. Thin open air, no low end. One plainchant voice without words begins with the catch, angels hum under it to 11, glass notes climb the chord of G with each pair of hands. Where his hand should have met hers there is no note. 15.0 to 16.85 and 17.4 to 18.0 are silent on purpose. The voice breaks off at the Compass (12.8) and comes back as her fingers close. The one swell of the scene (21.9 to 25.6) lies 0.7 s over the cut into s14. Loudest: 18.0.

## How it is built
- `scene.py`: all beats at the top, his acting in the list `ACT`. `angels.py`: the rings and the little angel. `sky.py`: 28,000 painted strokes. `warm.py` fills its cache (build/sky_*.pkl, 10 MB, not in git) without the graphics card. No CPU look tool.
- Cut-outs assets/cut/s13. Order in `build/`: parts, arms, divider (the Compass with moving legs), cracks, arms3 (his puppet fool13v3), sleeve, collar, eyes, cuff, cuffR, repair, fold (her closing hand); `little.py` makes the little gold angel for s18. Inputs of arms, cracks, repair: assets/cut/_inputs/s13.
- Sources (CC0): Starnina's angels and Michael with the devil (Getty), Montepulciano's angel musicians; in research/raw.
- Others use from here: s12 (his head, a star, the sky cache), s14 (puppet, Compass), s04, s07, s08 (hand_open, foreL, foreR), s09 (a wing), s18 (little_gold, angels.py).

## Learned the hard way
- In sky.py never change star seed 55 or flow seed 3, or run scenes/s12/bake_stars.py and render s12 again. After any edit of sky.py run warm.py first.
- Version 1 (he measures her hand, circles, gold eyes) was not understood by anyone. Do not bring it back.
- With the smile left on while he looks at the Compass nobody saw a doubt.
- He is drawn behind the near ring until 8.25, so that no face is covered, then in front of it.
- What he holds must lie in the fist; look at every pose from 16.75 to 19.
- The light in the middle of the rings moves away while the camera is near her (21.0 to 21.7).
- Gold mixed with much blue turns mauve; show distance by shadow.
- Her hand in profile is this scene's own; the shared open palm is worse. His cuff has pearls because a zigzag looked like a letter.
- The hole is there in the first seconds because AI viewers had not seen it for 80 s and forgot where the worlds come from.

## Weak points
- 21.0 to 22: her closed hand has a flat brown patch between the fingers.
- She has one painted face, with open or shut eyes; the sadness is in her head and hand only.
- He is small from 5.5 to 8.7.
- Her hand and face are a little softer than his in the nearest view.
