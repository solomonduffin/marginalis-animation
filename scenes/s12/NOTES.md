# s12 THE TEN THOUSAND FORMS (25.0 s, 600 frames)

**Idea.** The evening over the besieged town is rolled away like a sheet of paper: the red sun was painted on a Japanese scroll all along. Every people of the world's books walks past on its own strip of its own paper. At 12.0 they stop, at 12.25 they all turn round together, and we see what no reader sees: the blank backs of the cut-outs. Only the Fool, the Marotte and the sun keep their colour. Then the Universal Form unfolds, smooth and slow, and we fly into the night in its breast, at the side of its heart.

## Sources (all "use": film)
- The Form: `vishvarupa_mia` (Minneapolis Institute of Art). Cut by `cut_form.py`, `patch_cheeks.py`, `bake_hair.py` into 26 arms, 50-odd faces, 13 pieces of crown, body. Faces, arms and crown are the painter's own pixels. What is NOT in the painting: the black back of one round shield is painted in where two hands hid it; the brown strands turn to lapis with stars; the rings of arms behind repeat its own arms, somewhat longer; the blue ground is rebuilt from patches of its ground; the gold rays are drawn by `bake_sky.py`.
- Night parade: `night_parade_mia` (silk, strip, four extra demons) and the cast puppets of docs/cast/world.md.
- Book strip and folded book: `nuttall_75`, the cast screenfold (Codex Borgia).
- Front strips: `w659_archangel_michael` (Walters W.659, CC BY-NC-SA, credit Walters Art Museum), `w838_canon_table_birds` (Walters W.838).
- Tower: `babel_weltchronik_tall`. Rabbits: Walters W.102. Opening picture: the finished last frame of `out/scenes/s11.mp4` (`last11.py`).
- Looked at, not used on screen: `vishvarupa_bilaspur`. One hand, one style.

## Sound cues (seconds)
- 0.12 to 1.5 a long paper roll, right to left; lowest hiss at 0.8
- 1.5 to 12.0 procession: small drum on the oni's step (every 0.5), shuffles, tongues; one more people, one more instrument
- 4.75 the folded book slaps on; leaves open 4.9 to 8.2, one clack about every 0.65
- 6.75, 7.375, 8.0, 8.625, 9.125 five landings, one for each figure that jumps out of the book
- 8.6 to 12.0 great bird, long sweep right to left; 9.6 and 10.0 two big winged angels come down
- 10.0 to 11.75 rabbits, late, hopping
- **12.0 everything stops: silence**
- **12.25 to 12.625 one single dry flap: all the paper turns at once.** Then nothing at all until 13.4
- 13.4 very low breath begins; the blue ground rises until 17.3
- 15.2 the crown comes up behind the tower; 14.9 to 17.5 the four tiers of faces unfold, lowest first
- 14.9 to 17.5 the crowd bows, from the middle outwards, paper creak
- **17.6 to 19.0 nothing moves but the gold: a held breath**
- 18.9 the emperor's robe slides off by itself
- 19.05, 19.4, 19.8 three ranks of arms open, one behind another; they rest at 20.4, 20.7, 21.0
- 20.0 the crown tips, falls until 21.5, tiny and far away
- 19.5 to 21.3 stars kindle in the breast
- 21.0 to 22.2 the whole Form, open and still: the longest note
- gold breathes with a period of 4.6 s, brightest at 17.2 and 21.8
- 21.95 the flight begins (felt from 22.2), fastest at 23.5, at rest at 25.0: only stars

## Decisions
- Director's note (21:08) done: ink shows through all the blank backs, strongest on the two winged heads; the heads hold still before the arms open.
- The Form keeps its own calm camera and 24 poses a second; everybody else is paper at 8.
- The Fool turns his back to us at 16.25 and loses the robe and the crown without a gesture. No joke is played on the Form.

## Weak spots
- 1.5 to 4.7: the parade is charming but plain; the upper half of the silk is empty on purpose.
- 15.5 to 16.0: the Fool stands for a moment in front of the rising faces.
- The arms of the outer rings are the painted arms again, so a patient eye will find repeats.
- 14.9 to 17.5: the faces unfold faster than the script's "slowly"; that is the price of the pause at 17.6.
- 19.2 to 19.5: the square-cut shoulders of the first arms show at the sides of the body.

## If a neighbour changes
- s11's last frame: run `last11.py` (it takes the last frame out of `out/scenes/s11.mp4`, no GPU), then render s12 again.
- s13's stars: run `bake_stars.py`, then render s12 again.
