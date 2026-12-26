# s11 The town besieged. 21.0 s, 504 frames

Small devils plague a town by day. He tries to shut the hole with the Compass, then has an idea: he stops it with the sun, like a cork. It holds for one breath. Then the sun turns red, slips out and is gone, and it is night.

## What happens (scene seconds)
- 0 to 0.875 the snail shell slides off left. Under it the town: people in red hats, painted eyes in the houses, his portraits on the walls. Over it the hole, black and dead with a thin glowing edge, the sun beside it. He stands on his broken tower at the upper right, `worry`.
- 1.5 and 1.75 the hole sputters, 2.0 to 2.25 it blazes. His head goes up, then his hand.
- 2.25 to 3.0 a devil falls out behind the roofs. A rabbit with a horn sits in the hole at 2.75, jumps at 3.0, lands beside the man in the red hat at 3.625, fills its cheeks at 3.875.
- 4.25 one blast. The man's hat flies off, at 4.5 those of the three women. The hats open wings and are red birds, gone by 5.6. Everybody stares; from 5.5 they laugh.
- 6.25 to 6.75 pan to a lady who paints a devil. 6.75 to 7.125 she turns the panel: his true likeness. He is shocked, at 7.875 insulted, takes her brush (8.375 to 8.625), paints over it from the top in five strokes (8.75 to 9.375). Now it is she, with his horns and teeth. 9.5 he is pleased, she is shocked.
- 10.5 to 18.75 one long near shot of him on his tower, hole at left, sun above. `worry`; one devil falls out, another climbs up in the hole. 12.0 `concentrate`, the Compass up. 12.25 its points on the rim. 12.5 to 12.875 he presses, it gives and springs back. 13.0 he looks at the sun and smiles. 13.5 to 14.0 the Compass, just as open, closes on the sun; the sun is shocked. 14.375 to 15.5 he swings it down. 15.5 it sits in the hole, the light goes out. 16.0 `happy`, one second.
- 16.75 the sun reddens from its edge. 17.0 `shock`. 16.875 to 17.875 the sky goes red. 17.875 to 18.6 the red sun slips out and sinks behind the hills; the violet light is back.
- 18.75 to 21 night, everything a black shape. Only the Marotte, near, has light, `worry`. 19.125 to 19.875 the eyes in the windows go out in six groups. 19.875 she turns and looks up at his tower. Held.

## First and last frame
First: the spiral shell, centre at (0,0), x = -1400*t for the first 0.25 s; it is the last frame of s25. Last: red half sun, small hole above, black roofs, his black tower at the right, black snail on the round tower at the left, the Marotte lit. s12 rolls this very picture up like paper. It takes it by itself from out/scenes/s11.mp4 (scenes/s12/last11.py). So: after every new final of s11, render s12 again.

## Sound events
- 0.0 to 0.875 heavy wet slide to the left, faster and faster; to 1.5 silence, very low breath of the black hole
- 1.5 sputter, 1.625 nothing, 1.75 second sputter, 1.875 nothing, 2.0 to 2.25 it roars up; hum of the hole, far, to 10.5
- 2.5 thin falling wail, 3.1 soft thud behind roofs; 2.75 sniff; 3.0 squeal; 3.625 thump on grass; 3.875 deep breath in
- 4.25 horn, rude, to 4.9; 4.25 one hat pops, 4.5 three more; 4.625 to 5.6 wings up and away; 5.5 to 6.3 belly laugh, three women with him
- 6.25 to 6.75 pan; 6.75 to 7.125 wood turning; 7.125 gasp; 7.875 growl; 8.5 tugging; 8.625 snatch; 8.75 to 9.375 five wet strokes; 9.5 her gasp, his chuckle
- 10.5 hum near and strong, one wail falling; 11.0 low snuffling
- 12.0 metal rises; 12.25 two small clicks; 12.5 leather creaks; 12.875 springs back; 13.0 small "ah!"
- 13.5 metal swings up; 14.0 closes on the sun, tiny squeak; 14.375 to 15.5 one long heavy drag, right to left; 15.5 a cork; to 16.0 the hum dies
- 16.0 one relieved breath; 16.75 crackle like paper on embers; 17.0 his breath stops; 16.875 to 17.875 a deep note grows
- 17.875 wet slip; 18.0 to 18.5 the hum comes back; 18.6 dull boom behind the hills
- 18.75 night, wind, birds; 19.125 to 19.875 six soft wooden shutters; 19.875 one small bell of the Marotte

## Sound now
`audio/cues/s11.json`. A carnival piper plays the first half (2.1 to 10.5), holds his breath for the horn and stops dead at the cut to him. Then only the hum of the hole (B flat) is there, until the sun closes it. 15.95 to 16.75 is meant to be the quietest place: one lark and his breath, he believes it is done; the lark stops dead when the sun reddens. The gong at 18.6 is the loudest and rings 1.3 s over the cut into s12. The shell's slide begins before the cut, in s25; no second attack.

## How it is built
- `scene.py` is the whole scene, three shots: town, near shot, night. Constants stand on N = t - `LATE` (1.0). The poses of the near shot count from its cut (`N0`, constants C..).
- `cpu.py`: look without the graphics card (`python scenes/s11/cpu.py 4.5 12.0`, `strip T0 N`). No light in it. Set `S11SP` to a folder with `/` at the end, else it writes to an old scratch path.
- Loads moves.py of t_drolleries, t_villagers, t_heavenhell; kit.tear, kit.hands, kit.acting.
- Cut-outs assets/cut/s11, plates assets/plates/s11. Order: `tools/cut.py` with cuts1 to cuts4.json, `bake.py`, `bake_tower.py`, `bake_city.py`, `bake_last.py`, `bake_r2.py` (inputs in assets/cut/_inputs/s11), `bake_heart.py`, `bake_c1.py`, `bake_c2.py`. bake_tower needs scenes/s10/bake3.py, bake_heart needs scenes/s02/bakelib.py and bake9.py.
- eye_white, eye_pup, eye_shut, eye_lid and splat.png are made by no script. Do not lose them.
- Borrows: s10 (shell, snail skin), s05 (sun2_*), s06/port0, s09/tower, plates of s02, cast puppets, fool/motley, fool/compass, marotte_short. s12 uses from here the last frame, sun.png and ftower_*.

## Learned the hard way
- The hole must be black at first: s25 has just blown it out. Before that, AI viewers thought they had missed something.
- First the Compass on the hole, then, just as open, on the sun. Else nobody sees that they are the same size.
- All hats at one blast, and the laugh only afterwards. The panel turns only once. One joke at a time; a snail in a boot was thrown out.
- The giant snail belongs only to the last, black picture. By day there were two snails with the shell.
- No stars at night: the horn blew them off in s10.
- `HP()`: crisp h_ plates by day, the old plates in the last picture, because that frame belongs to s12.
- `head_c.png` is only for the near shot (it hides a blue block under his chin). The small turret in `middle()` hides a seam.
- The broken gold arcs round the hole are his own circle of s10. Keep them.

## Weak points
- 3.6 to 6.3: the two men on the round tower are cut by the upper edge.
- The three women share one drawing.
- The painter and the devil have nothing to do with him.
- 16.9 to 18.0: from day to red night in about one second.
- The Marotte is suddenly there at 18.75; she is not seen before in this scene.
- He is tiny in the first wide view.
