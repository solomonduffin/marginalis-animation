# s04 The relic. 26 s, 624 frames

A ruined vault. A giant stone hand holds the golden Compass. Four painted figures live on the wall. 2D, nine shots. Times are scene seconds (film time = + 91.5 s).

## What happens
- 0.0 wide: only a glint. 0.2 to 1.25 the camera draws near, the room shows. 0.625 to 1.75 he tiptoes in (`worry`). The figures (leaf, cat with a fish tail, flower, acorn child) sleep; the two smallest hold hands.
- 2.75 nearer. 3.375 behind his back all open their eyes, 3.75 lean over, 4.25 he turns, 4.375 they snap upright. 4.75 the child smiles and waves. 5.125 `delight`, 5.25 to 6.5 he waves back. 6.5 the point of the Compass lights up, 6.875 he turns to it (`wonder`). 7.375 the child's hand sinks.
- 7.875 he climbs the stone fingers, 8.5 stretches the Marotte towards the light.
- 8.875 close. 9.125 the child's arm leaves the wall, 9.625 its hand closes on his fingers. The stone hand is not in this picture. 10.125 he looks at it (`worry`), 11.125 at the light (`wonder`). 11.75 pulls, 12.25 is free; the child's open hand stays.
- 12.75 only his hand. 13.25 fingers loosen, 13.375 she takes fright, 13.5 open palm, his thumb still on her. 14.5 the thumb lifts, she falls. Empty palm to 15.75. 16.0 his hand is behind the leg of the Compass, 16.125 a fist, light.
- 16.5 floor; the whole stone hand stands on the right, five fingers and nails. 17.0 she hits the stone, 17.375 looks up at him. 17.625 he lifts the Compass, 17.75 rises. 18.0 to 19.0 he is whirled round once, the point draws a ring. 19.0 it closes.
- 19.5 his face, eyes shut. 20.25 open: gold rings (`power`). 21.375 grin (`mad`).
- 22.375 the child, afraid. 22.875 the ring jumps over it, 23.125 it is grey. 23.625 its hand is torn from the flower's. Still to 24.75.
- 24.75 wide, the camera draws back to 25.375 and rests. The stone hand has sunk into the dark and is not drawn.

## First and last frame
First: the glint that ends s03. Last: ring centre (0,-40), radius 330, he in pose FLOAT, gold eyes, darkness at the right (no stone finger since 29 December); s05 begins with the same ring, pose and eyes. If it changes: `out/handover/s04_last.png` and s05.

## Sound events
0.0 near silence, one high tone (the glint) | 0.1 to 1.2 the room breathes in, far water | 0.625 to 1.75 tiptoe, a soft step every half second | 2.2 a drop of water | 2.75 his breath, bells very small | 3.375 eight painted eyes open: one dry scrape | 3.75 long soft scrape, they lean | 4.25 he turns, bells | 4.375 one hard dry click; silence | 4.75, 5.0, 5.25, 5.5, 5.75 small scrapes, the child waves | 5.125 he is seen: a warm note, to 6.5 | 5.75, 6.0, 6.25 he waves, bells | 6.5 the high tone comes back and grows | 6.875 he turns, bells; the warm note is gone | 7.375 small falling scrape, the child's hand sinks | 7.875, 8.125, 8.5 climbing on stone | 9.125 to 9.5 an arm leaves the wall: dry scrape in four | 9.625 soft catch, bells | 10.125 the tone sinks back, 11.125 it is there again | 11.75 cloth stretches | 12.25 snap of cloth, bells, then nothing | 13.25 skin on wood | 13.375 her small gasp | 13.5 to 14.5 NOTHING, only at 14.0 wood slips a little | 14.5 to 15.0 she falls: wood on skin, bells going down | 15.0 to 15.75 empty palm: silence | 16.125 hand closes on metal, a deep hum begins | 16.5 hum far away | 17.0, 17.25 she hits the stone, loud, then small | 17.4 to 17.625 nothing | 17.625 hum swells | 17.75 off the stone, pebbles | 18.0 to 19.0 one rising tone goes round, eight soft metal ticks | 19.0 the ring closes: big gold chord | 19.5 muffled | 20.25 eyes open: bright click, the chord opens | 21.375 it turns sour and stays so | 22.625 low metal groan | 22.875 thud, the hardest hit; one voice of the chord goes out | 23.125 dry strain, two hands | 23.375, 23.5, 23.625 paper tears in three steps | 23.75 to 24.75 dead silence | 24.75 the chord without its one voice, to 26.0

## Sound now
`audio/cues/s04.json` (53 lines). Cave air, a high D for the glint. The warm note of the child is a soft choir on D, the only kind sound. At 6.5 the tone of s03 takes its place. Ring: gold chord 19.0, muffled to 20.25, sour from 21.375. The child's D goes out at 22.875 and comes back in s18. Two silences carry the scene: the empty hand (15.2 to 16.0) and the grey child (23.85 to 24.7).

## How it is built
- `scene.py`, one function per shot: wide, medium, climb, touch, hand, floor_shot, close, peak, final. Times stand above each.
- Bakes, in this order: set, hand, props, figs, fool, touch, clutch, eyes, arm, wide, wear, peak, grey, v2, c1, c2, grip. Room: `assets/plates/s04`. Figures and hands: `assets/cut/s04`, all our own drawing.
- Three puppets of the Fool: motley_w (small), motley2s (with stick), motley2g (with Compass).
- Look without the graphics card: `python scenes/s04/cpuview.py OUT.jpg t1,t2 [columns]`.
- s14 uses `rh_open.png`, s18 uses the child's pictures.

## Learned the hard way
- The bakes run slices of each other's text (figs, peak, grey, v2). `bake_v2` also needs `scenes/s07/bake_r1.py` and `scenes/t_arm/build_fist.py`. Do not rename or tidy them.
- The room keeps an old light clock, `s`, set by each shot. Never give it real time.
- The stone hand is either whole (other fingers and nails seen) or not in the picture: one round finger alone was misread by two viewers. In `floor_shot` the camera (y 57, z 612) and `FLIT`, `NAILS` (light on the hand) serve this.
- The thumb must lie on her stick while the palm is open, or she stands in the air. The gold lies between palm and fingers, in two layers.
- Never mirror him between close shots; only his head turns. `solid()` lights him as one sheet, or the joints shine through.
- A violet solid was taken out: AI viewers could not say what it was (`folded()` is what is left of it).

## Weak points
- The climb is three small poses; his face cannot be read.
- 17.6 to 19.5 he is a seventh of the picture high: the ring reads, his face does not.
- 16.0 the half closed hand has fingers like sausages. 9.625 to 12.2 his hand is hardly seen in the child's fist.
- Head turns (4.25, 6.875, 10.125, 11.125) are half as wide.
- 23.0 the light washes out the child's face for two poses.
- s05 opens with a calmer smile than the grin that ends here.
