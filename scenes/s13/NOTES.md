> STATE at the pause, 24 Dec 00:08
> Done: out/scenes/s13.mp4 (22.0 s, 00:04) is complete: he measures her hand and draws the circle round himself. Its code and video are also in out/versions/s13_measure/.
> Half done: scene.py now holds the three plain steps of the director's 23:41 note (empty hand reaches; the Compass shines; he holds it with both hands and it pulls him up, looking back; crown held on his cap in the fall). It compiles but has not been rendered once.
> Next: stills at 1.75, 2.75, 12.75, 13.5, 15.0, 15.375, 15.5, 16.25, 17.0; strips 11-18; then --final and the sound cues below (they still describe the measuring version).

# s13 THE BLUE HEAVEN (22.0 s)

Files: `scene.py` (camera, rings, acting, light), `sky.py` (the painted sky), `angels.py` (jointed angels), `build/parts.py` (cuts the angel parts from the scans; run it only to rebuild `assets/cut/s13/parts`), `warm.py` (fills the sky cache without the GPU). `build/divider.py` cuts the Compass with legs that open and close, `build/cracks.py` closes three panel cracks on the two nearest angels.

## Sources on screen (names as in research/sources)
- `getty_starnina_musical_angels` (heavenhell, CC0): seven heads, all hands, the dotted gold cloth, the green and red robes (gilded), the feathered wings, one halo rim, and every star in the sky (the star on the Virgin's shoulder).
- `montepulciano_angel_musicians` (heavenhell, CC0): three heads, one halo with rays, one robe (gilded).
- `getty_michael_devil` (heavenhell, CC0): the long yellow wing with the blue star border.
- The Fool and the Compass: `assets/cut/fool/motley`, with new forearms and hands (round 2, `build/arms.py`, rig in `assets/cut/s13/fool13`) by the same card painter: sleeve and gold cuff of `cloisters_knave_tethers`, open hand of `cloisters_king_nooses` (both CC0).
- The sky is computed: about 28,000 brush strokes that ride one steady flow. It replaces `heaven.glsl` in this scene; the director's palette and the idea of currents are kept.

## Decisions
- The Fool falls upward feet first, upside down, and rights himself as the heaven calms.
- "They make room" is played literally: a place opens in the ring of twelve next to the little angel. Her other hand is already held; the angel on the far side of the gap holds a hand out too. The Fool would complete the circle.
- The refusal (director, 21:51; round 3, 23:50). 1) She holds her hand out (11.0-11.5); he sees it, is delighted (11.375, 11.875). 2) He holds the Compass high out of the way and gives her his empty open hand: the fingers stop a finger's width apart and stay there for seven poses (12.5-13.25). 3) The light above throws its first thin rays, the Compass lights up and tugs at his arm; he looks up with gold eyes, his fingers slip back a little (13.375-13.75); he looks back at her hand, torn (13.875-14.125). 4) His hand goes home to his own breast; the Compass comes down, its legs close, and he sets both points on her hand, fingers and wrist, tongue between his teeth: he measures it (14.625-15.25). She looks down at the points. 5) He turns once about his own middle like the leg of a compass and the point draws the gold circle round him, 15.5-16.5, anticlockwise, at the real place of the point. 6) The circle is shut, her hand is still open just outside it: nothing moves, camera locked, hand on his hip, pleased with himself for three poses, then he looks at her hand (16.5-17.25). 7) Sad, he drifts up in his circle and out of the picture (17.25-18.25). 8) Her open hand and the gap, her face turned after him, the light from above made quiet so that only the hand counts, to 19.25. Then the camera rises and he is small and black against the sun (20.0-20.65, before the paper discs open).
- The Compass in this scene has real legs (parts q_A, q_B, q_J, group 'divider', added to the Fool's rig in `setup`); `measure()` in scene.py sets its two points on two given places and bends the arm to fit. The pose value `cl` closes the legs (0 = as cut).
- The camera is locked from 14.5 to 19.25.
- The crown stays on his cap. His hand is my own open hand from the rig fool13 (made before the shared `openL` existed, same idea).
- He never stands with his arms straight out: in the centre he passes through three dancing poses (both arms up; one up and one down with a bent knee; one over the head with a raised knee).
- The light in the opening is where the Fool is drawn to: he goes on past her and ends as a small black figure in the orange.
- Angels, Fool and rings move at 8 poses a second. Sky, stars, light and camera are smooth.
- The cast angels of group heavenhell arrived after this scene was built. I kept my own: they are painted panel angels in real gold, and the cast's golden angel is an ink drawing. The little angel here is therefore NOT the cast's `little`. If a later scene wants her back, she is exported as an ordinary puppet: `assets/cut/s13/little_gold` (made by `build/little.py`, not yet tested on screen).
- Her face is repaired for the close shot: long cracks in the cheek closed, the bridge of the nose put back, and a painted closed eye added for blinks.
- The thin white circle of round 1 is gone; nobody could read it. The gold circle at 15.5 is a new thing: the line of his own Compass. (The circles, thin and pale between the rings of angels, belong to the painted sky.)
- The two inner rings (24 and 36 angels) arrive folded, like a paper chain, and open round both sides until the last hands meet.
- From 20.65 to 21.8 five flat paper discs open one on top of the other from the middle, so that the light becomes the sun of s14 at the same place and size (measured on s14's own first frame at 20:18).

## Sound cues (seconds in the scene, which lasts 22.0)
Names are those in `research/sound_cues.json`. Music idea from `research/sound.md`: `vox_dufay_ave_regina` over the bowl, slow wings, no low end at all. The angels hum; nobody sings a word anyone can follow.

| time | what is seen | sound |
|---|---|---|
| 0.00-0.50 | flat lapis, stars, nothing moves | near silence; one long bowl note (`drone_singing_bowl_e`) |
| 0.25-3.00 | the paint wakes and begins to flow | soft air rising with it, no low end |
| 1.25 | the Fool's red shoes come up from below | cap bells, small and slow (`bell_sleigh`, sparse), going on until 6.5 |
| 3.4, 3.6, 3.9, 4.1, 4.3, 4.6, 4.9, 5.3, 5.6, 5.8, 6.0, 6.2 | the twelve near angels arrive, one each | one slow cloth wing each (`sfx_wings_cloth`), one more voice each |
| the same times | a small gold light where two hands join | one very soft glass note (`bell_glass`); each pair sounds when the later of the two arrives |
| 5.0-7.1 | the ring of 24 opens like a paper chain | the choir gets distance: more and more reverb |
| 6.1-8.2 | the ring of 36 does the same inside it | the same, further off |
| 7.6-9.0 | the widest view, the whole rose turning | choir at its fullest |
| 9.0 / 9.4 | the Fool crouches, pushes off and sinks out of the centre | one cap bell / air |
| 8.9-10.9 | the camera goes down to the little angel, a place opens in the ring | the choir thins to a single hum |
| 11.5 | her hand is out | the hum stops moving and waits |
| 11.375 / 11.875 | the Fool notices / is delighted | one cap bell / two quick ones |
| 12.125-12.5 | he lifts the Compass out of the way and gives her his empty hand | cloth, two cap bells |
| 12.5-13.25 | his fingers and hers, a finger's width apart | the quietest moment of the scene so far; the choir holds one note |
| 13.375 | rays of light from above, the Compass flashes and tugs, he looks up at it | one thin metal ring, high, swelling to 13.75 |
| 13.875-14.125 | he looks back at her hand, torn | the ring fades; the one held note is still there |
| 14.25-14.5 | he takes his hand back to his breast and brings the Compass down | cloth; the legs of the Compass close: a dry metal slide |
| 14.625 | both points of the Compass on her hand; she blinks | one tiny metal tick, dry and close |
| 14.875 / 15.0 | he lifts one point and sets it again | nothing / a second, smaller tick |
| 15.25-15.5 | he lifts the Compass away and opens it | metal slide the other way |
| 15.5-16.5 | he turns once, the point draws the gold circle | the ring sound of the Compass (as in s04 and s09), one turn, no choir under it |
| 16.5 | the circle shuts | a small click, then silence |
| 16.5-17.25 | nothing moves; her hand is open outside the line | silence, 0.75 s |
| 17.25-18.25 | he drifts up and away in his circle | cap bells going away; thin gold light from above |
| 18.25-19.25 | her open hand, the gap in the ring | one voice alone |
| 19.25-20.25 | the camera rises, her hand comes down | the hum returns, one voice short |
| 20.75 | the ring closes, the last hands meet | `bell_glass` once |
| 18.3-21.5 | the light grows (first seen at 19.9) | warmth and brightness swell; this is the only crescendo |
| 19.9-21.4 | the Fool, black and tiny, goes into the light | last cap bell at 21.1 |
| 20.65, 20.9, 21.1, 21.35, 21.6 | five paper discs open on the light, one on the other | five soft paper sounds, rising; s14's sound may begin underneath |
| 22.0 | cut on the disc | hard cut |

## Known weak spots
- The Fool crosses in front of the inner rings once (9.4-10.2 going down). The rings now step back into shadow just before (8.8-9.7), so he reads, but it is still the busiest moment.
- The little angel has one drawn eye open and one shut state, no other expression. Her hand and her head do the acting.
- Close to the lens (11-19 s) the heads and hands of the panel angels are enlarged beyond their scan and are a little soft.
- `sky.py` keeps a cache of about 10 MB in `build/sky_*.pkl`. After any edit of `sky.py` run `warm.py` first, or the next render builds it while it holds the GPU.

## The two joins (checked)
- IN: s12 draws its last frame with this scene's own stars (`assets/plates/s12/stars.npz`, taken from the sky cache). Compared at 20:49's s12 preview: every star in the same place, same blue. So do not change the star block (seed 55) or the flow (seed 3) in `sky.py` without rebuilding s12's plate.
- OUT: disc centred at (0,0), radius 300, five flat bands with the radii and colours of the sun in s14's first frame (still of 20:18; checked again against s14's final of 20:54). If s14 changes its sun, change the band colours in `SUN` in `scene.py`.
- The angels' arms are still tubes with a round overlap at the elbow, and five heads serve three rings; at the edges of the frame at 20.5-22 s neighbours can match.
- At 14.375 (one pose) his fist passes close to his own cheek while the Compass swings down.
