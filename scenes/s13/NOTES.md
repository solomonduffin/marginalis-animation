# s13 THE BLUE HEAVEN (22.0 s)

Files: `scene.py` (camera, rings, acting, light), `sky.py` (the painted sky), `angels.py` (jointed angels), `build/parts.py` (cuts the angel parts from the scans; run it only to rebuild `assets/cut/s13/parts`), `warm.py` (fills the sky cache without the GPU). `build/divider.py` cuts the Compass with legs that open and close, `build/cracks.py` closes three panel cracks on the two nearest angels.

## Sources on screen (names as in research/sources)
- `getty_starnina_musical_angels` (heavenhell, CC0): seven heads, all hands, the dotted gold cloth, the green and red robes (gilded), the feathered wings, one halo rim, and every star in the sky (the star on the Virgin's shoulder).
- `montepulciano_angel_musicians` (heavenhell, CC0): three heads, one halo with rays, one robe (gilded).
- `getty_michael_devil` (heavenhell, CC0): the long yellow wing with the blue star border.
- The Fool and the Compass: `assets/cut/fool/motley`, with new forearms and hands (`build/arms.py`, rig in `assets/cut/s13/fool13`) by the same card painter: sleeve and gold cuff of `cloisters_knave_tethers`, open hand of `cloisters_king_nooses` (both CC0).
- The sky is computed: about 28,000 brush strokes that ride one steady flow. It replaces `heaven.glsl` in this scene; the director's palette and the idea of currents are kept.

## Decisions
- The Fool falls upward feet first, upside down, and rights himself as the heaven calms.
- "They make room" is played literally: a place opens in the ring of twelve next to the little angel. Her other hand is already held; the angel on the far side of the gap holds a hand out too. The Fool would complete the circle.
- The refusal, in the three plain steps of the director's note of 23:41 (that note is newer than the one of 21:51, so the measuring and the gold circle are gone). 1) She holds her hand out (10.5-11.0); he sees it, is delighted; he holds the Compass high out of the way and gives her his EMPTY open hand: the fingers stop a finger's width apart and stay there (11.875-12.875). 2) The light above throws its first thin rays and the Compass shines in his other hand; he looks up at it with gold eyes, his fingers slip back a little (13.0-13.75); he looks back at her hand, torn (13.875-14.375). 3) He takes the empty hand back and holds the Compass with BOTH hands (14.625-15.25). It jerks and pulls him up (15.375-15.5); he hangs from it and looks back at her, sad, until he is out of the picture (about 18.1). Then her open, empty hand and the gap in the ring, her face turned after him, to 19.25. The camera rises and he is small and black against the sun (20.0-20.65, before the paper discs open).
- The other version (he measures her hand with the two points of the Compass, then turns once and draws a gold circle round himself) is kept whole, code and finished video, in `out/versions/s13_measure/`. It follows the note of 21:51.
- The Compass in this scene has real legs (parts q_A, q_B, q_J, group 'divider', added to the Fool's rig in `setup`); `both()` puts both fists on it.
- In the fall he holds the crown on his cap with his left hand and it sits askew (0.5-4.2).
- The camera is locked from 14.5 to 19.25.
- The crown stays on his cap. His hand is my own open hand from the rig fool13 (made before the shared `openL` existed, same idea).
- He never stands with his arms straight out: in the centre he passes through three dancing poses (both arms up; one up and one down with a bent knee; one over the head with a raised knee).
- The light in the opening is where the Fool is drawn to: he goes on past her and ends as a small black figure in the orange.
- Angels, Fool and rings move at 8 poses a second. Sky, stars, light and camera are smooth.
- The cast angels of group heavenhell arrived after this scene was built. I kept my own: they are painted panel angels in real gold, and the cast's golden angel is an ink drawing. The little angel here is therefore NOT the cast's `little`. If a later scene wants her back, she is exported as an ordinary puppet: `assets/cut/s13/little_gold` (made by `build/little.py`, not yet tested on screen).
- Her face is repaired for the close shot: long cracks in the cheek closed, the bridge of the nose put back, and a painted closed eye added for blinks.
- There is no drawn circle round him any more. (The circles, thin and pale between the rings of angels, belong to the painted sky.)
- The two inner rings (24 and 36 angels) arrive folded, like a paper chain, and open round both sides until the last hands meet.
- From 20.65 to 21.8 five flat paper discs open one on top of the other from the middle, so that the light becomes the sun of s14 at the same place and size (measured on s14's own first frame at 20:18).

## Sound cues (seconds in the scene, which lasts 22.0)
Names are those in `research/sound_cues.json`. Music idea from `research/sound.md`: `vox_dufay_ave_regina` over the bowl, slow wings, no low end at all. The angels hum; nobody sings a word anyone can follow.

| time | what is seen | sound |
|---|---|---|
| 0.00-0.50 | flat lapis, stars, nothing moves | near silence; one long bowl note (`drone_singing_bowl_e`) |
| 0.25-3.00 | the paint wakes and begins to flow | soft air rising with it, no low end |
| 1.25 | the Fool's red shoes come up from below, one hand holding the crown on his cap | cap bells, small and slow (`bell_sleigh`, sparse), going on until 6.5 |
| 4.2 | he lets go of the crown | one tiny metal tap |
| 3.4, 3.6, 3.9, 4.1, 4.3, 4.6, 4.9, 5.3, 5.6, 5.8, 6.0, 6.2 | the twelve near angels arrive, one each | one slow cloth wing each (`sfx_wings_cloth`), one more voice each |
| the same times | a small gold light where two hands join | one very soft glass note (`bell_glass`); each pair sounds when the later of the two arrives |
| 5.0-7.1 | the ring of 24 opens like a paper chain | the choir gets distance: more and more reverb |
| 6.1-8.2 | the ring of 36 does the same inside it | the same, further off |
| 7.6-9.0 | the widest view, the whole rose turning | choir at its fullest |
| 9.0 / 9.4 | the Fool crouches, pushes off and sinks out of the centre | one cap bell / air |
| 8.9-10.9 | the camera goes down to the little angel, a place opens in the ring | the choir thins to a single hum |
| 11.0 | her hand is out | the hum stops moving and waits |
| 10.875 / 11.25 | the Fool notices / is delighted | one cap bell / two quick ones |
| 11.5-11.875 | he lifts the Compass out of the way and gives her his empty hand | cloth, two cap bells |
| 11.875-12.875 | his fingers and hers, a finger's width apart | the quietest moment of the scene so far; the choir holds one note |
| 13.0 | rays of light from above, the Compass shines, he looks up at it | one thin metal ring, high, swelling to 13.75 |
| 13.875-14.375 | he looks back at her hand, torn | the ring stays; the one held note is under it |
| 14.5 | he takes his hand back | cloth, short |
| 14.625 | both fists close on the Compass | one dry metal tick; the held note of the choir stops |
| 14.625-15.25 | he holds it against himself | only the ring of the Compass |
| 15.375 | it jerks and pulls him up | a tug: rope or cloth snapping tight, all cap bells at once |
| 15.5-18.1 | he hangs from it, rising, looking back | cap bells going away, irregular; thin gold light from above |
| 18.1-19.25 | her open, empty hand, the gap in the ring | one voice alone |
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
- The angels' arms are still tubes with a round overlap at the elbow, and five heads serve three rings; at the edges of the frame at 20.5-22 s neighbours can match.
- While he hangs from the Compass (15.5-18) his left arm comes from behind his neck, so his left shoulder is bare: the paper arm is too short to reach over his head from its own pin.
- From 14.6 to 15.25 one leg of the Compass runs close past his cheek.

## The two joins (checked)
- IN: s12 draws its last frame with this scene's own stars (`assets/plates/s12/stars.npz`, taken from the sky cache). Compared at 20:49's s12 preview: every star in the same place, same blue. So do not change the star block (seed 55) or the flow (seed 3) in `sky.py` without rebuilding s12's plate.
- OUT: disc centred at (0,0), radius 300, five flat bands with the radii and colours of the sun in s14's first frame (checked again against s14's final of 24 Dec 00:13: every band within a few levels). If s14 changes its sun, change the band colours in `SUN` in `scene.py`.

## PAUSE 00:43 (power cut announced)
- Done: out/scenes/s13.mp4 (00:35) is a complete final of the present scene.py (22.0 s; the refusal in three steps, no circle). scene.py runs, nothing in it is half changed.
- Half done: nothing on screen. Only read: both versions compared (the circle version is whole in out/versions/s13_measure/).
- Next: bring the measuring of her hand and the gold circle (1.0 s drawn, 0.75 s held) back between his empty hand and the pull; his face turned up to the Compass; a larger turn of her head; the crown slipping in the fall with his hand catching it. Then stills, strips, final, notes, handover.
