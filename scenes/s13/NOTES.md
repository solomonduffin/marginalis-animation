# s13 THE BLUE HEAVEN (21.0 s)

Files: `scene.py` (camera, rings, acting, light), `sky.py` (the painted sky), `angels.py` (jointed angels), `build/parts.py` (cuts the angel parts from the scans; run it only to rebuild `assets/cut/s13/parts`), `warm.py` (fills the sky cache without the GPU).

## Sources on screen (names as in research/sources)
- `getty_starnina_musical_angels` (heavenhell, CC0): seven heads, all hands, the dotted gold cloth, the green and red robes (gilded), the feathered wings, one halo rim, and every star in the sky (the star on the Virgin's shoulder).
- `montepulciano_angel_musicians` (heavenhell, CC0): three heads, one halo with rays, one robe (gilded).
- `getty_michael_devil` (heavenhell, CC0): the long yellow wing with the blue star border.
- The Fool and the Compass: `assets/cut/fool/motley`.
- The sky is computed: about 28,000 brush strokes that ride one steady flow. It replaces `heaven.glsl` in this scene; the director's palette and the idea of currents are kept.

## Decisions
- The Fool falls upward feet first, upside down, and rights himself as the heaven calms.
- "They make room" is played literally: a place opens in the ring of twelve next to the little angel. Her other hand is already held; the angel on the far side of the gap holds a hand out too. The Fool would complete the circle.
- The Fool reaches with the fist that holds the Compass, so the point of the Compass arrives in her palm instead of a hand.
- The light in the opening is where the Fool is drawn to: he goes on past her and ends as a small black figure in the orange.
- Angels, Fool and rings move at 8 poses a second. Sky, stars, light and camera are smooth.
- The cast angels of group heavenhell arrived after this scene was built. I kept my own: they are painted panel angels in real gold, and the cast's golden angel is an ink drawing. The little angel here is therefore NOT the cast's `little`. If a later scene wants her back, she is exported as an ordinary puppet: `assets/cut/s13/little_gold` (made by `build/little.py`, not yet tested on screen).
- Her face is repaired for the close shot: long cracks in the cheek closed, the bridge of the nose put back, and a painted closed eye added for blinks.
- When the Fool takes the Compass to his chest, one thin perfect circle draws itself round him alone. It fades as he leaves. (The other circles, thin and pale between the rings of angels, belong to the painted sky.)
- In the last second the light settles into flat printed bands, inwards from the rim, so that it becomes the sun of s14 at the same place and size (measured on s14's own first frame at 20:18).

## Sound cues (seconds in the scene, which lasts 21.0)
Names are those in `research/sound_cues.json`. Music idea from `research/sound.md`: `vox_dufay_ave_regina` over the bowl, slow wings, no low end at all. The angels hum; nobody sings a word anyone can follow.

| time | what is seen | sound |
|---|---|---|
| 0.00-0.50 | flat lapis, stars, nothing moves | near silence; one long bowl note (`drone_singing_bowl_e`) |
| 0.25-3.00 | the paint wakes and begins to flow | soft air rising with it, no low end |
| 1.25 | the Fool's red shoes come up from below | cap bells, small and slow (`bell_sleigh`, sparse), going on until 6.5 |
| 3.4, 3.6, 3.9, 4.1, 4.3, 4.6, 4.9, 5.3, 5.6, 5.8, 6.0, 6.2 | the twelve near angels arrive, one each | one slow cloth wing each (`sfx_wings_cloth`), one more voice each |
| the same times | a small gold light where two hands join | one very soft glass note (`bell_glass`); each pair sounds when the later of the two arrives |
| 5.0-6.5 | ring of 24, then of 48, fade in deep inside | the choir gets distance: more and more reverb |
| 7.6-9.0 | the widest view, the whole rose turning | choir at its fullest |
| 9.0-11.0 | the camera goes down to the little angel, a place opens in the ring | the choir thins to a single hum |
| 11.875 | her hand is out | the hum stops moving and waits |
| 11.75 / 12.4 | the Fool notices / is delighted | one cap bell / two quick ones |
| 12.5-13.0 | he reaches | cloth |
| 13.0 | the point of the Compass arrives in her palm | one tiny metal tick, dry and close |
| 13.375 | he looks down at the Compass | nothing |
| 13.4-14.2 | the Compass glints | a thin high shimmer, or nothing |
| 14.25-15.0 | he looks at her | the quietest moment of the scene |
| 15.125-15.75 | he draws the Compass to his chest | cloth, one cap bell |
| 15.2-15.95 | the circle draws itself round him | one pure sine-like tone, a little off the choir's note; it fades 16.7-17.5 |
| 16.25-16.75 | he looks back at her, whole in the frame, inside his circle | nothing; hold the breath |
| 16.75-17.6 | he rises out of the picture | cap bells going away |
| 16.5-17.75 | her hand comes down; 17.375 she closes her eyes and bows | the hum returns, one voice short |
| 18.0-19.0 | the ring closes | `bell_glass` once at 18.95, when the last hands meet |
| 16.4-20.6 | the light grows (in view from 18.2) | warmth and brightness swell; this is the only crescendo |
| 18.5-20.2 | the Fool, black and tiny, goes into the light | last cap bell at 20.1 |
| 19.75-20.7 | the light settles into flat bands | s14's sound may begin underneath |
| 21.0 | cut on the disc | hard cut |

## Known weak spots
- The Fool overlaps the inner rings while the camera goes down (9.3-10.3): he crosses in front of the ring of 48.
- 18.1-18.4: the Fool turns from colour to black silhouette just as he crosses the inner rings; for about a third of a second he is hard to read.
- The little angel has one drawn eye open and one shut state, no other expression. Her hand and her head do the acting.
- Close to the lens (14-15 s) the heads and hands of the panel angels are enlarged beyond their scan and are a little soft.
- `sky.py` keeps a cache of about 10 MB in `build/sky_*.pkl`. After any edit of `sky.py` run `warm.py` first, or the next render builds it while it holds the GPU.

## The two joins (checked)
- IN: s12 draws its last frame with this scene's own stars (`assets/plates/s12/stars.npz`, taken from the sky cache). Compared at 20:49's s12 preview: every star in the same place, same blue. So do not change the star block (seed 55) or the flow (seed 3) in `sky.py` without rebuilding s12's plate.
- OUT: disc centred at (0,0), radius 300, five flat bands with the radii and colours of the sun in s14's first frame (still of 20:18; checked again against s14's final of 20:54). If s14 changes its sun, change the band colours in `SUN` in `scene.py`.
