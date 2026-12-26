# s14 THE BUILDERS OF THE IMPOSSIBLE: 21 s, 504 frames

All times are scene seconds, checked on the final. The film time is 6:17 plus the scene time.

## What happens
- **0 to 3.0, wide.** An orange sun, the small violet tear up left of it, giants made of buildings all round. A black speck in the sun grows: he falls out of the light on the broken top of his tower. 2.0 it lands wedged between two houses, dust; a tiny crowd on the green strip throws up its arms.
- **3.0 cut, the giant's face** beside him, before the pale sun. 3.25 its eyes open, 3.75 they go down to him, the head turns until 4.5. 4.625 his piece of tower sinks with a jerk.
- **5.25 cut, both.** A great stone palm comes from the right, stands still from 6.375, the giant smiles. 6.875 a crack runs through his floor, wide open at 7.125. 7.375 that side breaks away, gone at 8.0. 8.0 he looks up at the hand.
- **8.5 cut, close, still camera:** he, the Compass, the giant's fingers. 8.5 `happy`: hope. 9.5 to 9.75 he looks down at the Compass, the smile goes. 10.0 the gold flashes. 10.75 eyes shut, 11.125 he holds it to his breast with both arms. Held to the cut.
- **12.5 cut, both.** 12.83 the giant's eyes sink, 12.94 its smile falls. 13.375 to 14.56 the hand closes, little finger first. 14.25 the head turns away, both go out right by 15.3. 14.75 he opens his eyes: `shock`.
- **15.375 cut, near.** At once his open hand goes out after them, the other fist still on the Compass. The tower sinks slowly. 17.25 it falls. From 17.875 only his hand is left above the cloud.
- **18.25 cut, wide.** Dust between leaning houses. 19.25 the colours drain, a pale ball rises. By 20.9 the world and the tear are gone: a pale ball on a blue sky.

## First and last frame
- **First:** sun centre (0,0), radius 300, a black speck in it, small tear at (-128,-338) radius 50. s13 ends in the same flat paper sun with him as the same speck. Change one, change both.
- **Last:** pale ball centre (0,0), radius 300, rising 14 px a second, empty sky. s15 begins with a copy of this sky (`SKY14` in its `scene.py`).

## Sound events
0 the sun, wind, a low note | 0.3 to 1.9 he falls: air, bells, a cry from 1.0 | **2.0 lands**, knocks 2.125, 2.25, stones to 2.7 | 2.15 crowd cries out | 3.0 nearly silent, the tear hums far away | 3.25 stone eyelids | 3.875 to 4.5 the head turns | 4.625 jerk, crack, stones to 5.25 | 5.25 to 6.375 the great hand slides in | 6.375 still, a warm hum to 12.9 | 6.875, 7.0, 7.125 the crack runs | **7.375 the side breaks away**, stones to 8.3 | 8.0 he looks up, one bell | 9.5 he bends, cloth | **10.0 gold flashes: one thin ping** | 10.75 to 11.125 pressed to the breast, then he holds his breath | 12.83 to 13.275 eyelids sink, the hum ends | 13.475, 13.595, 13.715, 13.835 fingers, 14.175 thumb, 14.56 shut | 14.25 to 15.3 they turn and go, stone | 14.75 he looks up, one bell | 15.375 the arm shoots out | 15.75 to 17.25 creaking, stones 15.875, 16.5 | **17.25 it falls**, bells going down to 17.9 | 17.875 only wind | 18.25 last stones to 18.8 | 19.25 to 20.7 colour drains into one high cold tone, over the cut.

## Sound now
Temporary, measured, never heard by anybody. One slow wind runs through and 1.6 s into s15. The hum is the same recording as the angels' in s13: it is the offer, and it ends with the smile, not with the hand. The gold ping is the Compass (D), as in s07 and s13. After the hum no music until 19.25: one high cold D, 1.85 s into s15, which relies on it. Silences: 11.5 to 12.5 and just before the fall at 17.25. Nothing warm when he stretches out his own hand. The cry is not in the temporary sound; the made voices are its weakest part.

## How it is built
No Blender. The giants are 3D models drawn by our own renderer as inked paper.
- `scene.py`: camera, the wide views, colour drain, ball. `clock.py`: cuts and the two clocks. `palm.py`: everything from 3.0 to 18.25; its times are named constants at the top.
- `him.py`: the Fool from 3.0 (rig `assets/cut/s13/fool13v3`, Compass `assets/cut/s13/divider`, open hand `assets/cut/s04/rh_open.png`). `fool14.py`: the small Fool of the wide views. `paper.py`: green strip, crowd, falling tower, dust, birds. `vmoves.py`: crowd moves.
- `ink3d.py` (renderer), `gods.py` (giants, blocks, roads), `close.py` (the great hand), `atlas.py` (engraved ornament; also builds `assets/cut/s14/atlas.npz`), `sky.glsl`. The tear is `kit.tear.small`.
- Bakes into `assets/cut/s14/` (not in git), in this order: `dial.py` (from `assets/cut/s09/tower.png`), `broken.py`, `piece.py`, `fine.py`, `break3.py`. Apart: `clouds.py` (also used by s10), `stones.py` (now used only by s15). No script makes `strip.png`, `turf.png` and `divider/`: do not lose those files.
- Look without the graphics card: `python scenes/s14/cpu.py out.jpg 3,8.5,12 [columns]`.
- Others use from here: s13 (the sun must match), s15 (`chunk0`, `stone0-2`), s18 (`bake_hand.py` loads `scene.py`, `palm.py`, `close.py` for the giant's hand), s10 (clouds).

## Learned the hard way
- **Two clocks.** The wide views run on an older clock through `clock.old()`; `palm.py` uses scene seconds. `old()` rounds, else a cut lands one frame off.
- Fast 3D is blended from up to ten moments a frame, or the dense lines flicker. The blend must never look across a cut. Paper people are never blurred.
- The close view has three lenses (he, sky, hand). With one, sun and hand grow with him.
- In the wide views he needs a calm pale cloud behind him, or nobody finds him.
- The parapet hides his lower legs: the kneeling leg looked like a loose plank. The shared mitten hand is not an open hand; use the painted one.
- The Compass must be the brightest gold in the picture.
- Ornament from old prints carries captions and numerals: painted out.
- **Taken out because AI viewers did not read it:** measuring the giant's fingernail, a ring on the nail, the giant setting the tower straight, waving. They later understood the offer but not why he refuses. That is why the floor breaks and why there is a close view.
- His reach must start at once at 15.375. If it waits, the "too late" is lost.

## Weak points
- 0 to 3.0 and 18.25: the giant is a small, plainer drawing than the one of the close views.
- 5.25 to 8.5 and 12.5 to 15.3: he is small. The hope at 8.0 can only be read after the cut.
- 8.5 to 12.5: the head of the Compass covers his chin.
- 14.0: the closing hand is a dark heap of blocks for a moment.
- 15.5 to 17.0: the stretched arm is one long tan sleeve that seems to come out of the chest.
- 19.75 to 20.5: the world leaves in a plain cross-fade.
- Between 5.25 and 18.25 the tear is not in the sky.
