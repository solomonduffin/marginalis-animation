# s13 THE BLUE HEAVEN (21.0 s)

Files: `scene.py` (camera, rings, acting, light), `sky.py` (the painted sky), `angels.py` (jointed angels), `build/parts.py` (cuts the angel parts from the scans; run it only to rebuild `assets/cut/s13/parts`), `warm.py` (fills the sky cache without the GPU).

## Sources on screen (names as in research/sources)
- `getty_starnina_musical_angels` (heavenhell, CC0): seven heads, all hands, the dotted gold cloth, the green and red robes (gilded), the feathered wings, one halo rim, and every star in the sky (the star on the Virgin's shoulder).
- `montepulciano_angel_musicians` (heavenhell, CC0): three heads, one halo with rays, one robe (gilded).
- `getty_michael_devil` (heavenhell, CC0): the long yellow wing with the blue star border.
- The Fool and the Compass: `assets/cut/fool/motley`, with new forearms and hands (round 2, `build/arms.py`, rig in `assets/cut/s13/fool13`) by the same card painter: sleeve and gold cuff of `cloisters_knave_tethers`, open hand of `cloisters_king_nooses` (both CC0).
- The sky is computed: about 28,000 brush strokes that ride one steady flow. It replaces `heaven.glsl` in this scene; the director's palette and the idea of currents are kept.

## Decisions
- The Fool falls upward feet first, upside down, and rights himself as the heaven calms.
- "They make room" is played literally: a place opens in the ring of twelve next to the little angel. Her other hand is already held; the angel on the far side of the gap holds a hand out too. The Fool would complete the circle.
- The refusal is staged as three clear actions (round 2). 1) He reaches with the fist that holds the Compass and a spike arrives in her palm. 2) He sees it, lifts the Compass out of the way and gives her his empty hand: the fingers stop a finger's width apart. 3) The Compass swings round like a needle, points to the middle of the rings and pulls him up; thin gold rays, as painters draw the light of heaven, shoot down from there; his eyes go gold; he looks back at her once. He never lets go of the Compass.
- He never stands with his arms straight out: in the centre he passes through three dancing poses (both arms up; one up and one down with a bent knee; one over the head with a raised knee).
- The light in the opening is where the Fool is drawn to: he goes on past her and ends as a small black figure in the orange.
- Angels, Fool and rings move at 8 poses a second. Sky, stars, light and camera are smooth.
- The cast angels of group heavenhell arrived after this scene was built. I kept my own: they are painted panel angels in real gold, and the cast's golden angel is an ink drawing. The little angel here is therefore NOT the cast's `little`. If a later scene wants her back, she is exported as an ordinary puppet: `assets/cut/s13/little_gold` (made by `build/little.py`, not yet tested on screen).
- Her face is repaired for the close shot: long cracks in the cheek closed, the bridge of the nose put back, and a painted closed eye added for blinks.
- The thin white circle of round 1 is gone; nobody could read it. (The circles, thin and pale between the rings of angels, belong to the painted sky.)
- The two inner rings (24 and 36 angels) arrive folded, like a paper chain, and open round both sides until the last hands meet.
- From 19.45 to 20.65 five flat paper discs open one on top of the other from the middle, so that the light becomes the sun of s14 at the same place and size (measured on s14's own first frame at 20:18).

## Sound cues (seconds in the scene, which lasts 21.0)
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
| 9.0-11.0 | the camera goes down to the little angel, a place opens in the ring | the choir thins to a single hum |
| 11.875 | her hand is out | the hum stops moving and waits |
| 11.75 / 12.4 | the Fool notices / is delighted | one cap bell / two quick ones |
| 9.0 / 9.4 | the Fool crouches, pushes off and sinks out of the centre | one cap bell / air |
| 12.5-13.0 | he reaches with the fist that holds the Compass | cloth |
| 13.0 | the point of the Compass arrives in her palm | one tiny metal tick, dry and close |
| 13.25 | he sees what he has given her; she draws back a little | nothing |
| 13.625-14.0 | he lifts the Compass away and swings his empty hand across | cloth, two cap bells |
| 14.25-14.75 | his fingers and hers, a finger's width apart | the quietest moment of the scene |
| 14.875-15.125 | the Compass swings round like a needle and pulls him up; the gold rays shoot down | one pure sine-like tone, a little off the choir's note, held until 17.5 |
| 15.125-15.6 | he looks up, eyes gold | the tone |
| 15.625-16.5 | he looks back at her, hand still out | nothing else; hold the breath |
| 16.5-18.5 | he is drawn up and through the rings | cap bells going away |
| 16.3-17.6 | her hand comes down; 17.25 she closes her eyes and bows | the hum returns, one voice short |
| 18.0-19.0 | the ring closes | `bell_glass` once at 18.95, when the last hands meet |
| 16.4-20.6 | the light grows (in view from 18.2) | warmth and brightness swell; this is the only crescendo |
| 18.5-20.2 | the Fool, black and tiny, goes into the light | last cap bell at 20.1 |
| 19.45, 19.7, 19.9, 20.2, 20.4 | five paper discs open on the light, one on the other | five soft paper sounds, rising; s14's sound may begin underneath |
| 21.0 | cut on the disc | hard cut |

## Known weak spots
- The Fool crosses in front of the inner rings twice (9.5-10.2 going down, 17.3-18.0 going up). A deeper shadow lifts him off them, but it is still the busiest moment.
- The little angel has one drawn eye open and one shut state, no other expression. Her hand and her head do the acting.
- Close to the lens (14-15 s) the heads and hands of the panel angels are enlarged beyond their scan and are a little soft.
- `sky.py` keeps a cache of about 10 MB in `build/sky_*.pkl`. After any edit of `sky.py` run `warm.py` first, or the next render builds it while it holds the GPU.

## The two joins (checked)
- IN: s12 draws its last frame with this scene's own stars (`assets/plates/s12/stars.npz`, taken from the sky cache). Compared at 20:49's s12 preview: every star in the same place, same blue. So do not change the star block (seed 55) or the flow (seed 3) in `sky.py` without rebuilding s12's plate.
- OUT: disc centred at (0,0), radius 300, five flat bands with the radii and colours of the sun in s14's first frame (still of 20:18; checked again against s14's final of 20:54). If s14 changes its sun, change the band colours in `SUN` in `scene.py`.
