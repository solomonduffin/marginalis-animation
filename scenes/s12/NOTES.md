# s12 The ten thousand forms. 31.0 s, 744 frames

Strangers from the paintings of other lands come through the hole. They are friendly. He panics and draws a circle with the Compass; everything it passes over turns to blank paper. Then something without end stands behind him, and he falls.

## What happens (scene seconds)
- 0.3 to 1.6 the last picture of s11 rolls up like paper, right to left. Under it a Japanese scroll: the same red sun, the hole large at left, he on his tower.
- 0.875 to 2.25 a monk with a gong steps out of the light. 2.0 to 3.0 a lord of old Mexico leaps in an arc over the tower.
- 3.0 to 6.25 he is large in front, `worry`. A big white man with a turtle shell comes in the light at 3.0, lands beside him at 4.0, bends down to him. A winged Ethiopian head flies over his crown and hovers at 5.5. All look at him.
- 6.25 to 10.5 near. 7.125 the white man smiles. 7.5 he shrinks. 8.25 panic (`shock`, tiny eyes). 8.875 to 9.125 he thrusts the Compass at the guest's breast. 9.625 to 10.0 its legs open: a gold circle, and inside it the guest is already blank.
- 10.5 to 13.125 wide. A gold ring runs out from the guest (10.75 to 12.25). Each figure turns once like a card and is white paper; land, sea and sun too. Only the hole keeps its colours.
- 13.125 to 18.125 near. 13.625 he sees it (`shock`). One finger (14.125) touches the paper cheek (14.625); it gives, he lets go at 15.125, it rocks to 15.9. `sad`. Blue rises behind him (seen from 16.8). He lifts his head at 16.875, turns at 17.375, `wonder`.
- 18.125 to 22.5 wide. The many-headed Form stands whole at 20.375; nine pairs of arms open from below (20.625 to 22.4).
- 22.5 to 25.375 he is small before rows of faces, leans back, his robe slides off (23.75 to 24.9).
- 25.375 the broken edge, robe on the floor. 26.0 cracks. 26.75 the floor gives way, he drops with it (26.875), one hand up to the hole. 27.4 to 28.5 the tower shoots up past him. He falls on his back into the starry breast, a speck at 30.1, gone at 30.25. A star flashes (30.3 to 30.65). The hole shrinks.

## First and last frame
- First = last frame of s11. `last11.py` fetches it in setup from out/scenes/s11.mp4 when that file is newer than assets/plates/s12/end11.png. Render s12 after every new s11.
- Trap: the 18 pictures in out/handover/s11_tail keep birds and branch of s11 moving under the roll for 0.7 s. setup uses them only if they are not more than 15 minutes older than s11.mp4. They still fit the picture, but their date is too old now, so the next render would show a still picture there. Before it: `touch out/handover/s11_tail/*.jpg`. If the last picture of s11 changes, render its 18 next frames (t beyond DUR) and save them there as 00.jpg to 17.jpg.
- Last = first frame of s13: lapis #101F5C, the same stars (assets/plates/s12/stars.npz, made by bake_stars.py from the sky of s13), the hole at (640,-262), radius 66.

## Sound events
- 0.3 to 1.6 a long roll of paper; 1.6 the light of the hole, near; 1.75 the monk steps off, 2.25 lands (gong, very soft); 2.375 the lord leaps, swish to 3.0
- 4.0 the white man lands, heavy and soft; 4.625 to 5.5 wings; 5.5 all still; 6.625 cloth; 7.125 small friendly sound
- 8.25 he gasps, the Compass rattles; 8.875 to 9.125 thrust; 9.625 to 10.0 the legs open, thin ringing
- 10.75 to 12.25 the ring runs out; paper flaps, turns begin 10.9 (white man), 11.4 (monk), 11.65 (lord), 12.15 (head), each white 0.25 s later; then silence to 16.5
- 13.625 breath in; 14.625 fingertip on paper; 15.125 lets go, rocks to 15.9
- 16.5 a very low breath begins; 17.375 swish of the robe; 18.125 to 20.4 one tone opens, the hole crackles far away; 20.625 to 22.4 nine pairs of arms
- 23.125 leans back; 23.75 to 24.9 robe slides; 26.0 floor cracks; 26.75 gives way, gasp; 26.875 stones
- 27.4 to 28.4 air, the tower rushes past; to 30.3 falling, all far away; 30.3 to 30.65 one star rings; then the night of s13

## Sound now
`audio/cues/s12.json`. Each guest hums one note as they arrive: monk G, lord D, white man B, winged head a high G. Each note stops when its owner is paper. 12.6 to 13.55 nothing at all, then almost nothing. From 16.5 a very low G; at 18.0 the same hum, enormous, and with the arms the wiped-out notes come back in it. It takes no notice of his fall. Loudest: the arms. Gong and hum of s11 lie over the first 1.3 s; the wind of the fall is already the air of s13.

## How it is built
- `scene.py`: shots at N0 3.0, B0 6.25, C0 10.5, D0 13.125, E0 18.125, F0 22.5, G0 25.375. `form.py`: the Form, from form.json (s10/bake_six.py and s18/great18.py use it too). `world.py`: the painted land, washed out by the ring. `fall.py`: the whole fall. `fool12.py`: one puppet for all shots, assets/cut/s12/foolhug. `last11.py`: first frame.
- `cpu.py`: look without the graphics card (`python scenes/s12/cpu.py 9.5,14.7 .5 name`). Set `OUT` at its top to an existing folder first: it names an old scratch folder, and if that is gone the picture is silently not written.
- Form: `cut_form.py`, `patch_cheeks.py`, `bake_hair.py`, breast (`bake_world2.py`, `bake_world3.py`), `bake_wheel.py`, `bake_body.py`, `bake_hair3.py`. Source: Vishvarupa, Minneapolis Institute of Art (research/raw).
- Land: `bake_world.py`, 2, 3, in this order. Paper and sky: `bake_paper.py`, `bake_sky.py`, `bake_stars.py`. Finger: `bake_finger.py`. `bake_back.py`, then `bake_back2.py`: his back view, also used by s09 and s02.
- Borrows: s13 (head_b, star), s11 (sun, ftower_*), cast (mask_lady is the white man, lord_jaguar, ethiopian_halo), fool/motley, t_world/moves.py.
- Some bake scripts write a test picture to an old scratch path. Harmless.

## Learned the hard way
- A blow with shut eyes and raised palm read as pride. Open-eyed panic, with the Compass at the guest and the circle starting on the guest, is what made it clearer.
- One puppet in all shots. An exchange was visible in the fall.
- He must drop with the floor; he stood in the air before.
- A blank guest is drawn as one sheet (`sheet`), else the joints show. `backing` closes the gaps so that no blue shines through.
- The pendant of the crown is thrown aside (`TL`); it must never hang over his eyes.
- Few guests, one after the other, nobody flies behind his head.
- He does not try the Compass on the Form. No joke there. Its painting had a leaf with writing: covered.

## Weak points
- 10.4 to 10.55: the white circle on the guest is gone after the cut to wide; he is all coloured again.
- 2.9: the lord leaves over the tower to the right; after the cut he stands behind him.
- He is tiny from 18.1 to 22.5. The Form's faces are a little soft, 22.5 to 25.4.
- 25.375: the hole jumps from upper left to upper right.
- 28.0 to 28.8: his shoes cross the giant fingers.
- What becomes of the paper guests is not shown. Why they turn to paper is still the least clear use of the Compass.
